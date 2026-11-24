# 01_grey_sheets.py
#
# Makes the grey brain pictures of the page (one sheet per view: axial, coronal, sagittal)
# and writes them into index.html.
#
# The pictures are cut from the FSL template MNI152_T1_0.5mm (0.5 mm voxels). Every slice is
# drawn with 3 x 3 picture points per point of the label map, so the brain looks sharp while
# the label maps (which region is where) stay exactly as they are.
#
# Needs: FSL (for the template), Python with numpy, scipy, nibabel, pillow.
# Run:   python build/01_grey_sheets.py            (from the folder of the repository)
#
# Licence of the template: FSL licence, non-commercial (see THIRD-PARTY.md).

import base64
import io
import json
import os
import re

import nibabel as nib
import numpy as np
from PIL import Image
from scipy import ndimage

# ----------------------------------------------------------------------------------------------
# 1. Settings
# ----------------------------------------------------------------------------------------------
PAGE = "index.html"
TEMPLATE = os.path.join(os.environ.get("FSLDIR", os.path.expanduser("~/fsl")), "data/standard/MNI152_T1_0.5mm.nii.gz")

FACTOR = 3                 # picture points per point of the label map, in each direction
JPEG_QUALITY = 90

# The part of MNI space that one cell of a sheet shows (mm). The label maps use the same box.
BOX_X = (-90, 90)          # left ... right
BOX_Y = (-126, 90)         # back ... front
BOX_Z = (-70, 86)          # bottom ... top

# Grey window: template value (0 .. 255) -> grey on the page. White is reached at about 215,
# the 99.5th percentile of the head, the same window as in the first version of the page.
GAIN = 1.178
OFFSET = 1.5

# ----------------------------------------------------------------------------------------------
# 2. Read the page: slice positions and cell size come from the page itself
# ----------------------------------------------------------------------------------------------
page = open(PAGE, encoding="utf-8").read()
views_line = re.search(r"^window\.VIEWS = (\{.*\});?\s*$", page, flags=re.M)
views = json.loads(views_line.group(1))

# ----------------------------------------------------------------------------------------------
# 3. Read the template
# ----------------------------------------------------------------------------------------------
template = nib.as_closest_canonical(nib.load(TEMPLATE))
mm_to_voxel = np.linalg.inv(template.affine)
# cubic spline coefficients once for the whole volume, then every slice is only a lookup
coefficients = ndimage.spline_filter(np.asarray(template.dataobj, np.float32), order=3, mode="nearest")


def from_high_to_low(box, steps):
    """Positions (mm) of the picture points along one side of the cell, starting at the upper end of the box."""
    share = (np.arange(steps) + 0.5) / steps
    return box[1] - share * (box[1] - box[0])


def one_slice(view, position_mm, width, height):
    """One slice as the page shows it. Rows run from the top, columns from the left."""
    if view == "axial":        # top = front, left = right side of the head
        x, y, z = from_high_to_low(BOX_X, width)[None, :], from_high_to_low(BOX_Y, height)[:, None], position_mm
    if view == "coronal":      # top = top of the head, left = right side of the head
        x, y, z = from_high_to_low(BOX_X, width)[None, :], position_mm, from_high_to_low(BOX_Z, height)[:, None]
    if view == "sagittal":     # top = top of the head, left = front
        x, y, z = position_mm, from_high_to_low(BOX_Y, width)[None, :], from_high_to_low(BOX_Z, height)[:, None]
    x, y, z = np.broadcast_arrays(x, y, z)
    voxel = [mm_to_voxel[a, 0] * x + mm_to_voxel[a, 1] * y + mm_to_voxel[a, 2] * z + mm_to_voxel[a, 3] for a in range(3)]
    values = ndimage.map_coordinates(coefficients, voxel, order=3, mode="nearest", prefilter=False)
    return np.clip(np.round(GAIN * values + OFFSET), 0, 255).astype(np.uint8)


# ----------------------------------------------------------------------------------------------
# 4. One sheet per view, written into the page
# ----------------------------------------------------------------------------------------------
for view, layout in views["orient"].items():
    width, height = layout["cellW"] * FACTOR, layout["cellH"] * FACTOR
    rows = int(np.ceil(layout["n"] / layout["cols"]))
    sheet = np.zeros((rows * height, layout["cols"] * width), np.uint8)
    for number, position_mm in enumerate(layout["sliceMM"]):
        top, left = (number // layout["cols"]) * height, (number % layout["cols"]) * width
        sheet[top:top + height, left:left + width] = one_slice(view, position_mm, width, height)

    jpeg = io.BytesIO()
    Image.fromarray(sheet).save(jpeg, format="JPEG", quality=JPEG_QUALITY, optimize=True, progressive=True)
    views["gray"][view] = "data:image/jpeg;base64," + base64.b64encode(jpeg.getvalue()).decode("ascii")
    print(f"{view}: sheet {sheet.shape[1]} x {sheet.shape[0]} points, {len(jpeg.getvalue()) / 1e6:.2f} MB")

views["grayScale"] = FACTOR      # the page needs it to find a slice on the larger sheet

new_line = "window.VIEWS = " + json.dumps(views, separators=(",", ":"), ensure_ascii=False) + ";"
page = page[:views_line.start()] + new_line + page[views_line.end():]
open(PAGE, "w", encoding="utf-8").write(page)
print(f"written: {PAGE}, {len(page.encode('utf-8')) / 1e6:.2f} MB")
