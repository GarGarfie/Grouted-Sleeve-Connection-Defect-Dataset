# Data Dictionary

All CSV files use UTF-8 encoding, comma delimiters, standard decimal periods, and empty cells (`""`) for missing or not-applicable values. Every `study_id` across Tables `01` through `10` maps directly to a verified bibliographic record and DOI in `data/11_source_study_references.csv`.

## 1. Core Normalization & Metric Definitions

| Symbol / Column | Unit | Definition |
|---|---|---|
| `f_y_MPa`, `f_u_MPa` | MPa | Measured yield strength and ultimate tensile strength of the connected reinforcing bar |
| `f_cu_MPa` | MPa | Measured compressive strength of the sleeve grout at test age |
| `L_e_mm` | mm | Embedded (nominal) anchorage length of the rebar in the grouted cavity |
| `l_res_over_db` | dimensionless | Residual effective anchorage length normalized by nominal rebar diameter ($l_{\mathrm{res}}/d_{\mathrm{b}}$) |
| `defect_ratio_pct` | % | Defect severity ratio as defined by the defect class (length ratio for axial/end/middle/uniform voids, cross-sectional/area ratio for lateral/circumferential voids, volume/density deficit for density defects). Negative value (`-25.0`) denotes excess anchorage ($10d_{\mathrm{b}}$ vs. $8d_{\mathrm{b}}$ nominal control in `WangTX2024`). Empty when the defect is non-percentage (explained in `defect_condition_note`). |
| `f_ust_MPa` | MPa | Ultimate tensile stress of the grouted sleeve connection ($F_{\max}/A_{\mathrm{s}}$) |
| `f_yst_MPa` | MPa | Yield stress of the grouted sleeve connection ($F_{\mathrm{y}}/A_{\mathrm{s}}$) |
| `R_fust` | dimensionless | Ultimate strength retention ratio relative to the matched defect-free control in the same test series ($f_{\mathrm{ust,def}}/f_{\mathrm{ust,ctrl}}$) |
| `R_delta_u` | dimensionless | Ultimate displacement retention ratio relative to the matched defect-free control ($\delta_{\mathrm{u,def}}/\delta_{\mathrm{u,ctrl}}$) |
| `R_y` | dimensionless | Ratio of measured connection yield stress to nominal rebar yield strength ($f_{\mathrm{yst}}/f_{\mathrm{yk}}$) |
| `R_fust_linear_sum` | dimensionless | Linear superposition benchmark for two combined defects: $R_{\mathrm{add}} = R_A + R_B - 1$ |
| `observed_minus_linear_pct` | percentage points | $(R_{\mathrm{combined}} - R_{\mathrm{add}}) \times 100$; negative values indicate strength loss exceeding the linear sum of single-defect losses |

## 2. Categorical Code Tables

### Sleeve Types (`sleeve_type`)
- `HGS`: Half-grouted sleeve connection (one threaded end + one grouted end)
- `FGS`: Full-grouted sleeve connection (both ends grouted)
- Empty (`""`): Not explicitly specified in source study

### Failure Mode Codes (`failure_mode`)
- `T`: Rebar tensile fracture outside the grouted bond zone
- `P`: Rebar pullout / bond-slip failure
- `S`: Threaded-end slip or thread shear failure (half-grouted sleeves)
- `M`: Mixed failure modes within a reported replicate group mean
- Empty (`""`): Excluded loading error or outlier in the source study (see `failure_mode_label`)

## 3. File-by-File Column Schema

### `data/01_single_defect_and_control_specimens.csv` (791 rows)
Unified database of single-defect specimens (670 rows across manuscript Sections 4.1-6.2) and matched defect-free controls (121 rows) from 41 studies.
- `record_id`: Sequential integer row identifier (`1..791`)
- `study_id`: Source study identifier (foreign key to `11_source_study_references.csv`)
- `specimen_id`: Specimen or replicate-group label from the source study
- `manuscript_section`: Manuscript section (`4.1`–`6.2`, or `Control`)
- `defect_category`: Major defect group (`Control`, `Grouting Voids and Density`, `Rebar Positioning, Anchorage and Connection`, `Grout Material Quality`)
- `defect_subtype`: Fine physical defect subtype (21 standardized classes)
- `loading_protocol`: Standardized loading regime
- `sleeve_type`: `HGS`, `FGS`, or empty
- `rebar_diameter_mm`: Nominal rebar diameter $d_{\mathrm{b}}$ (mm)
- `rebar_grade`: Reported rebar steel grade (`HRB400`, `HRB400E`, `HRB500`, or empty)
- `rebar_grade_assumed_HRB400`: Boolean flag indicating `HRB400` assumed for code-acceptance check when unreported
- `f_y_MPa`, `f_u_MPa`, `f_cu_MPa`, `L_e_mm`, `l_res_over_db`: Geometry and material properties
- `defect_ratio_pct`: Pure numeric defect ratio (%) or empty
- `defect_condition_note`: Text description for non-ratio defects (e.g., `w/b = 0.16`, `Standing time 30 min after mixing`, `Early-age loading at 1 d`)
- `f_ust_MPa`, `f_yst_MPa`, `R_fust`, `R_delta_u`, `R_y`: Measured and normalized mechanical response
- `failure_mode`, `failure_mode_label`: Standardized failure code and human-readable label
- `is_cold_curing`: Boolean flag for sub-zero / low-temperature curing specimens
- `in_residual_anchorage_analysis`: Boolean flag identifying the 273 length-type specimens used in the unified $l_{\mathrm{res}}/d_{\mathrm{b}}$ transition analysis
- `digitized_from_figure`: Boolean flag indicating values extracted via figure digitization rather than source tables

### `data/02_within_study_matched_groups.csv` (40 rows)
Within-study matched comparison groups evaluating multiple single-defect types at identical defect ratio, sleeve type, and loading protocol.
- Columns: `group_id`, `study_id`, `loading_protocol`, `sleeve_type`, `is_cold_curing`, `defect_ratio_pct`, `num_defect_types`, `severity_ranking_low_to_high`, `most_severe_defect_type`, `max_minus_min_R_fust`.

### `data/03_bond_model_validation.csv` (247 rows)
Length-type defect specimens used to evaluate the bi-uniform bond-stress analytical model and the empirical $6d_{\mathrm{b}}$ anchorage criterion.
- Columns: `record_id`, `study_id`, `specimen_id`, `manuscript_section`, `observed_mode`, `l_res_over_db`, `l_req_over_db_model`, `l_res_over_l_req`, `model_predicted_mode`, `empirical_6db_predicted_mode`, `R_fust`, `tau_av_MPa`, `tau_av_over_sqrt_fcu`, `f_cu_MPa`.

### `data/04_lateral_circumferential_model.csv` (104 rows)
Lateral (`4.2`) and circumferential (`4.8`) void specimens evaluated against the Liu et al. (2022) bond-reduction prediction model (`R_fust_predicted_LiuQZ2022`).

### `data/05_combined_defect_superposition.csv` (32 rows)
Same-segment combined-defect specimens paired with their exact single-defect controls from the same study (`R_fust_A`, `R_fust_B`) and linear superposition benchmark (`R_fust_linear_sum`).

### `data/06_multi_cavity_and_eccentricity_combinations.csv` (24 rows)
Extended combination datasets comparing multi-cavity specimens (15 rows, including same-rebar vs. opposite-rebar anchorage segments in full-grouted sleeves) and eccentricity-plus-void/anchorage combinations (9 rows).

### `data/07_grout_strength_anchorage_coupling.csv` (33 rows)
Parametric coupling curves showing strength retention `R_fust` versus residual anchorage ratio `l_res_over_db` stratified by grout compressive strength (`C50`/`C70`/`C85`) and water-to-binder ratio (`0.12`/`0.16`/`0.20`).

### `data/08_post_fire_coupled_specimens.csv` (83 rows)
Elevated-temperature and post-fire specimens (`20` to `640` deg C) coupled with lateral or circumferential grouting voids under monotonic, cyclic, and impact tension, providing both ambient-control retention (`R_fust_ambient_ctrl`) and same-temperature-control retention (`R_fust_same_temp_ctrl`).

### `data/09_post_fire_eccentricity_pairs.csv` (12 rows)
Matched concentric vs. eccentric rebar splice retention pairs across rebar diameters (`14` to `25` mm) and exposure temperatures (`25`, `300`, `600` deg C) from `ZhangW2022`.

### `data/10_cold_curing_coupled_pairs.csv` (15 rows)
Ambient-curing vs. cold-curing paired grouted sleeve specimens under monotonic and cyclic tension from `ZhaoGD2025`.

### `data/11_source_study_references.csv` (41 rows)
Complete bibliographic reference table mapping each `study_id` to `first_author`, `year`, `title`, `journal`, `volume_issue_pages`, and `doi`.
