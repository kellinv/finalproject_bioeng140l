**Genetic Engineering Strategies in E. coli-Based Anticancer Therapeutics**

**Reproducible dataset and figure package (2015–2026)**

This package accompanies a literature analysis of live, genetically engineered Escherichia coli used as direct anticancer therapeutic agents. It excludes diagnostic-only systems and E. coli used only to manufacture drugs outside the patient.

**Contents**
- data/designs.csv: one row per distinct therapeutic genetic design (8 designs).
- data/feature_summary.csv: present / determinable counts; NR is excluded from denominators.
- scripts/build_dataset.py: validates feature coding and regenerates the summary table.
- scripts/analysis.py: regenerates the heatmap, frequency plots, strategy network, and similarity matrix.
- figures/: rendered PNG figures.
- metadata/zenodo.json: draft Zenodo deposition metadata.\n- requirements.txt: Python dependencies.\n- CITATION.cff: citation metadata template.\n- FIGURE_CAPTIONS.md: manuscript-ready figure captions.\n- LICENSE.txt: intended CC BY 4.0 terms; confirm before release.

**Reproduce**
Python 3.10+ is recommended.
python -m pip install pandas numpy matplotlib
python scripts/build_dataset.py
python scripts/analysis.py

**Figures**
1. figure1_engineering_heatmap.png — ten engineering features across eight designs. Green = present; light grey = absent in the described design; dark grey = not reported (NR).
2. figure2a_payload_frequency.png and figure2b_chassis_frequency.png — descriptive counts by payload class and normalized base chassis (EcNe is grouped under EcN).
3. figure3_strategy_network.png — chassis-to-strategy-to-payload conceptual network.
4. figure4_design_similarity.png — pairwise Jaccard similarity over features known for both designs.

**Coding rules**

Binary features use 1 (present), 0 (explicitly absent in the described design), and NR (not reported or not determinable). NR is never recoded as zero. Frequency denominators vary by feature and are shown in feature_summary.csv. These are descriptive counts, not a meta-analysis of efficacy.
Important review caveats
- The unit of analysis is a distinct engineered therapeutic design, not a publication. The 2023 SYNB1891 clinical report is additional evidence for the Leventhal 2020 design and is not counted as a second design.
- The 2024 Gurbatri study includes a clinical colonization component involving unengineered EcN; that is not human efficacy evidence for the engineered payload.
- The eSLC strain in Chowdhury et al. should not be assigned the cloning host genotype.
- For Lim et al., Noxa MTD is constitutively expressed; IPTG/AHL regulate the engineered secretion system.
- For Chiang & Huang, no engineered secretion route is reported; the release mechanism is coded NR.
- Patents are discussed separately and are not included in the eight-design efficacy dataset.
- The network is a categorical map. Its edge weights are schematic counts and should not be interpreted as a mechanistic or statistical inference.

**Sources**

Full citations and extraction notes are in the accompanying literature review manuscript. Key papers include Chowdhury et al. (2019), Gurbatri et al. (2020, 2024), Lim et al. (2020), Chiang & Huang (2021), Leventhal et al. (2020), Canale et al. (2021), and Yang et al. (2024).
Data status
This is a curated, manually extracted teaching/research dataset. It has not undergone independent double-coding. Before public release, compare each row against the final cited article and supplement, confirm all NR decisions, and update the version/date in the Zenodo metadata.
