Virtual Screening of Natural Products Against ALDH1A1 and PARP1

Pharmacophore-guided virtual screening of the COCONUT 2.0 natural product database against two oncology targets, ALDH1A1 (ovarian cancer chemoresistance) and PARP1 (DNA damage repair), with docking, independent pipeline validation, and ADMET-based candidate prioritization.

This project extends earlier undergraduate thesis work on ALDH1A1, applying the same pipeline at larger scale and adding a second target for comparison.

Motivation

Cancer drug resistance is frequently linked to enzymes such as ALDH1A1, while PARP1 remains a validated target for DNA-repair-deficient tumors. Natural products are a relatively underexplored source of chemical diversity for these targets compared to synthetic libraries. This project asks: can a pharmacophore-guided, structure-based screening pipeline identify plausible natural-product candidates against both targets, and where does that pipeline succeed or fail?

Methodology

1. Library curation

Started from the full COCONUT 2.0 database (738,823 compounds)
Filtered by Lipinski and PAINS criteria, retaining 470,927 compounds
Built a 100,000-compound working library using RDKit for downstream screening

2. Pharmacophore-guided screening

Built ligand-derived pharmacophore models in Pharmit using co-crystallized reference ligands for each target
Screened the working library against both pharmacophores
Retrieved 150 hits for ALDH1A1 and 93 hits for PARP1

3. Molecular docking

Docked all pharmacophore hits against both targets using AutoDock Vina
Ranked hits by predicted binding affinity

4. Pipeline validation

Re-docked three previously confirmed ALDH1A1 actives (from prior thesis work) to test whether the pipeline could recover known binders
The pharmacophore step failed to recover these actives, while independent docking of the same three compounds still correctly identified them as strong binders
This isolated the limitation to the ligand-based pharmacophore filtering step specifically, not the docking method

5. ADMET and druglikeness triage

Evaluated seven priority compounds using SwissADME (druglikeness) and pkCSM (toxicity prediction)
Prioritized candidates on combined docking score, druglikeness, and toxicity profile rather than docking score alone
Key Findings
Hopeanol — top PARP1 candidate. Mechanistic plausibility supported by independent literature showing its parent compound, resveratrol, binds PARP1 at the same site as the clinical reference ligand talazoparib.
Olivacine — top overall ALDH1A1 candidate. Selected over higher-docking-score compounds due to a clean toxicity profile and zero Lipinski violations.
Marinocyanin F — flagged as a dual-target hit against both ALDH1A1 and PARP1; discussed as a candidate for either genuine polypharmacology or a possible pharmacophore artifact, pending further validation.
Several pharmacophore hits showed a shared DNA-intercalation-like structural signature, raising the question of selectivity bias introduced by the reference ligand choice — discussed as a methodological limitation.
Limitations
Pharmacophore-based filtering, while efficient at scale, missed known true positives that docking alone recovered — a recall/precision trade-off worth flagging for anyone reusing this pipeline
ADMET predictions (SwissADME, pkCSM) are computational estimates, not experimental data
No molecular dynamics or free-energy validation performed yet (see Future Work)
Future Work
Short-timescale MD simulations on top candidates (Hopeanol, Olivacine) to assess binding pose stability over time, beyond the static snapshot docking provides
Experimental (in vitro) validation of top-ranked candidates
Investigation of the DNA-intercalation signature bias using an alternative, more diverse pharmacophore reference set
Repository Structure
├── data/                  # Filtered/working compound libraries (raw COCONUT data not included - too large for GitHub)
├── scripts/                # RDKit filtering, docking automation, ADMET data processing
├── results/                 # Docking scores, ADMET summaries, top candidate tables
├── figures/                # Property distribution plots, docking score visualizations
└── README.md
Tools Used
RDKit — compound filtering, descriptor calculation
Pharmit — pharmacophore model building and screening
AutoDock Vina — molecular docking
SwissADME — druglikeness prediction
pkCSM — toxicity prediction
COCONUT 2.0 — natural product source database
Author

Rushail Nazish BS Biotechnology, University of Management and Technology, Lahore ORCID: 0009-0002-5397-0708 Contact: rushail.nazish@gmail.com
