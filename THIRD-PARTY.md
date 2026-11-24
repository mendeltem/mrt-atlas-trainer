# Drittanbieter-Daten & Lizenzen (THIRD-PARTY)

> **Wichtig:** Der **Code** dieses Projekts steht unter der MIT-Lizenz (siehe `LICENSE`).
> Die unten genannten **Daten** (Hirn-Atlanten und MRT-Vorlagen) stehen unter
> ihren **eigenen** Lizenzen und werden hier nur eingebettet/weiterverteilt.
>
> ## ⚠️ NUR NICHT-KOMMERZIELLE NUTZUNG
> Weil Teile der eingebetteten Daten (FSL/Harvard-Oxford, AAL) ausschließlich
> für die **nicht-kommerzielle** Nutzung freigegeben sind, darf das Gesamtwerk
> **nur kostenlos und nicht-kommerziell** verbreitet werden: keine Werbung,
> keine Paywall, kein Verkauf, keine bezahlten Dienste. Bei kommerziellem
> Interesse müssen Lizenzen direkt mit den jeweiligen Rechteinhabern verhandelt
> werden (FSL: Oxford University Innovation).

---

## 1. AAL-Atlas (Automated Anatomical Labeling)
- **Quelle:** GIN, CNRS UMR5296, Bordeaux/Caen (FR) — https://www.gin.cnrs.fr/en/tools/aal/
- **Status:** Copyright-Freeware für die Forschungsgemeinschaft, Nutzung mit Zitierpflicht, nicht-kommerziell.
- **Zitat:** Tzourio-Mazoyer N. et al. *Automated Anatomical Labeling of activations in SPM…* NeuroImage 15(1):273–289, 2002.

## 2. Harvard-Oxford-Atlas (kortikal + subkortikal)
- **Quelle:** FMRIB / University of Oxford, verteilt mit FSL.
- **Lizenz:** FSL-Lizenz — **nur nicht-kommerziell** (https://fsl.fmrib.ox.ac.uk/fsl/docs/license.html).
- **Zitate:** Desikan R.S. et al. *NeuroImage* 31(3):968–980, 2006; Makris N. et al. *Schizophr. Res.* 83(2-3):155–171, 2006.

## 3. MNI152-Vorlage(n)
- **ICBM152 (nonlinear 2009):** Montreal Neurological Institute / McGill —
  http://www.bic.mni.mcgill.ca/ServicesAtlases/ICBM152NLin2009 — frei für Forschung/Lehre mit Attribution.
- **FSL MNI152_T1_2mm:** verteilt mit FSL (FSL-Lizenz, nicht-kommerziell);
  hier bezogen über das HCP-Pipelines-Repository (Washington University).
- **FSL MNI152_T1_0.5mm:** dieselbe Vorlage mit 0,5-mm-Voxeln, aus der FSL-Distribution 6.0.7
  (`data/standard`, FSL-Lizenz, nicht-kommerziell). Daraus ist seit 23.11.2026 das angezeigte Graubild
  geschnitten (`build/01_grey_sheets.py`).
- **Zitat:** Fonov V. et al. *Unbiased average age-appropriate atlases…* NeuroImage 54(1):313–327, 2011.

## 4. Demo-/Beispieldaten
- **NiiVue** (mni152.nii.gz, aal.nii.gz, Label-Tabelle): BSD-2-Clause —
  https://github.com/niivue/niivue

## 5. Schriftarten
- **Bricolage Grotesque, JetBrains Mono, Newsreader**: SIL Open Font License 1.1,
  frei nutzbar. Die Dateien liegen im Ordner `fonts/` (aus Fontsource 5.3.0,
  Teilmengen latin und latin-ext), die Lizenztexte daneben als `OFL-*.txt`.
  Die Seite lädt sie nicht mehr von Google Fonts, damit beim Öffnen keine
  IP-Adresse an Google geht.

---

## Hinweise zur sauberen Veröffentlichung
1. Diese Datei und `LICENSE` ins Repository legen; im README auf beide verlinken.
2. Den Quellen-Footer in der App belassen (Attribution ist Pflicht).
3. Keinerlei Monetarisierung.
4. Re-Hosting der Atlas-Dateien ist eine Grauzone der Nutzungslizenz; für eine
   kostenlose Lehr-Demo üblich. Im Zweifel die Daten von der Originalquelle laden
   oder die Atlas-Koordinatoren um Erlaubnis fragen.

*Keine Rechtsberatung. Stand: Juni 2026 — Lizenzbedingungen können sich ändern;
im Zweifel die verlinkten Originalquellen prüfen.*

## 6. Normvolumen-Seite (`norms.html`)
- **Daten:** Dallas Lifespan Brain Study (DLBS), OpenNeuro ds004856 — **CC0** —
  https://openneuro.org/datasets/ds004856 ; Zitat: Park D.C. et al. *Sci Data* 12:846, 2025 (doi:10.1038/s41597-025-04847-7).
- Auf der Seite stehen nur Mediane und Quartile je Struktur (keine Bilder, keine Einzelpersonen),
  berechnet mit SynthSeg 2.0 (FreeSurfer 8.2.0, `mri_synthseg --parc --robust`).
