# Grouted Sleeve Connection Defect Mechanical Performance Dataset

[![License: CC BY 4.0](https://img.shields.io/badge/License-CC%20BY%204.0-lightgrey.svg)](https://creativecommons.org/licenses/by/4.0/)
[![DOI](https://zenodo.org/badge/DOI/10.5281/zenodo.24850210.svg)](https://doi.org/10.5281/zenodo.24850210)

A structured, machine-readable experimental dataset of defective **grouted sleeve (GS)** reinforcing-bar connections compiled from **41 peer-reviewed experimental studies (2018–2026)**. All defect classifications, residual anchorage ratios, and strength/displacement retention metrics have been harmonized onto unified physical definitions to enable cross-study benchmarking, failure-mode boundary calibration, and data-driven performance modeling.

This dataset accompanies the manuscript:

> **Causes, Performance Degradation, and Failure-Mode Transition of Grouted Sleeve Connections with Multiple Defect Types**
> Shuoting Xiao\*, Nikita Igorevich Fomin, Haihui Xin, Yulia Dmitrievna Kolmakova, Chong Liu, and Pengcheng Zhang
> *Institute of Civil Engineering and Architecture, Ural Federal University (Yekaterinburg, Russia); Faculty of Safety Engineering, China University of Mining and Technology (Xuzhou, China)*
> Correspondence: `Shotin.siao@urfu.ru`

Companion bibliometric de-duplication tool: **[CIDMET](https://github.com/GarGarfie/CIDMET)**

---

## Repository Contents

```text
Grouted-Sleeve-Connection-Defect-Dataset/
├── README.md
├── DATA_DICTIONARY.md
├── CITATION.cff
├── LICENSE
├── Grouted_Sleeve_Connection_Defect_Dataset.xlsx
├── data/
│   ├── 01_single_defect_and_control_specimens.csv
│   ├── 02_within_study_matched_groups.csv
│   ├── 03_bond_model_validation.csv
│   ├── 04_lateral_circumferential_model.csv
│   ├── 05_combined_defect_superposition.csv
│   ├── 06_multi_cavity_and_eccentricity_combinations.csv
│   ├── 07_grout_strength_anchorage_coupling.csv
│   ├── 08_post_fire_coupled_specimens.csv
│   ├── 09_post_fire_eccentricity_pairs.csv
│   ├── 10_cold_curing_coupled_pairs.csv
│   └── 11_source_study_references.csv
└── scripts/
    ├── build_excel_workbook.py
    └── verify_dataset.py
```

## Dataset Summary

| File | Rows | Scope |
|---|---:|---|
| `data/01_single_defect_and_control_specimens.csv` | 791 | 670 single-defect specimens (grouting voids, rebar positioning/bond/thread, grout material quality) + 121 matched defect-free controls across 41 studies |
| `data/02_within_study_matched_groups.csv` | 40 | Within-study multi-type severity comparison groups tested at identical defect ratios |
| `data/03_bond_model_validation.csv` | 247 | Length-type defect specimens for bi-uniform bond-stress model and $l_{\mathrm{res}}/d_{\mathrm{b}}$ threshold evaluation |
| `data/04_lateral_circumferential_model.csv` | 104 | Lateral and circumferential void specimens evaluated against the Liu et al. (2022) bond-reduction model |
| `data/05_combined_defect_superposition.csv` | 32 | Same-segment combined defects paired with single-defect controls and linear superposition benchmarks |
| `data/06_multi_cavity_and_eccentricity_combinations.csv` | 24 | Multi-cavity (same vs. opposite anchorage segments) and eccentricity combination pairs |
| `data/07_grout_strength_anchorage_coupling.csv` | 33 | Grout compressive strength / $w/b$ ratio coupled with residual anchorage length curves |
| `data/08_post_fire_coupled_specimens.csv` | 83 | Post-fire / elevated-temperature (20–640 °C) specimens coupled with lateral and circumferential voids |
| `data/09_post_fire_eccentricity_pairs.csv` | 12 | Post-fire concentric vs. eccentric splice pairs across rebar diameters (14–25 mm) |
| `data/10_cold_curing_coupled_pairs.csv` | 15 | Cold-curing vs. ambient-curing paired grouted sleeve specimens |
| `data/11_source_study_references.csv` | 41 | Full English bibliographic metadata and verified DOIs for every `study_id` |

All 11 tables are also bundled into a single formatted workbook: [`Grouted_Sleeve_Connection_Defect_Dataset.xlsx`](Grouted_Sleeve_Connection_Defect_Dataset.xlsx). Full column definitions, units, and categorical codes are documented in [`DATA_DICTIONARY.md`](DATA_DICTIONARY.md).

---

## Quick Start (Python)

```python
import pandas as pd

# Load unified single-defect and control specimen database
df = pd.read_csv("data/01_single_defect_and_control_specimens.csv")
refs = pd.read_csv("data/11_source_study_references.csv")

# Join with full bibliographic citations & DOIs
df_full = df.merge(refs[["study_id", "first_author", "year", "doi"]], on="study_id", how="left")

# Summarize strength retention by defect subtype
summary = (
    df[df["defect_category"] != "Control"]
    .groupby("defect_subtype")["R_fust"]
    .agg(["count", "median", "min", "max"])
    .sort_values("median")
)
print(summary)
```

Run the automated integrity audit:

```bash
python scripts/verify_dataset.py
```

---

## Citation

If you use this dataset in your research, machine-learning models, or engineering assessments, please cite both the Zenodo dataset archive (version v1.0.0 DOI: [`10.5281/zenodo.24850210`](https://doi.org/10.5281/zenodo.24850210); all-versions Concept DOI: [`10.5281/zenodo.24850209`](https://doi.org/10.5281/zenodo.24850209)) and the associated manuscript, as well as the original experimental source studies listed in `data/11_source_study_references.csv`:

```bibtex
@dataset{Xiao2026_GS_Defect_Dataset,
  author    = {Xiao, Shuoting and Fomin, Nikita Igorevich and Xin, Haihui and Kolmakova, Yulia Dmitrievna and Liu, Chong and Zhang, Pengcheng},
  title     = {Grouted Sleeve Connection Defect Mechanical Performance Dataset},
  version   = {1.0.0},
  publisher = {Zenodo},
  year      = {2026},
  doi       = {10.5281/zenodo.24850210},
  url       = {https://doi.org/10.5281/zenodo.24850210}
}

@article{Xiao2026_GS_Defects,
  author  = {Xiao, Shuoting and Fomin, Nikita Igorevich and Xin, Haihui and Kolmakova, Yulia Dmitrievna and Liu, Chong and Zhang, Pengcheng},
  title   = {Causes, Performance Degradation, and Failure-Mode Transition of Grouted Sleeve Connections with Multiple Defect Types},
  journal = {Materials},
  year    = {2026},
  note    = {Dataset DOI: 10.5281/zenodo.24850210}
}
```

## License

This dataset is released under the **Creative Commons Attribution 4.0 International License (CC BY 4.0)**. See [`LICENSE`](LICENSE) for details. No copyrighted full-text PDFs are included; all numerical data are curated from published open or cited peer-reviewed studies with complete attribution in `data/11_source_study_references.csv`.
