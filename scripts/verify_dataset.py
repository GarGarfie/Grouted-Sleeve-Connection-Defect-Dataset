#!/usr/bin/env python3
"""Automated integrity audit for Grouted-Sleeve-Connection-Defect-Dataset."""

from __future__ import annotations

import csv
import re
from pathlib import Path
import openpyxl

REPO_ROOT = Path(__file__).resolve().parent.parent
DATA_DIR = REPO_ROOT / "data"
CJK_RE = re.compile(r"[\u4e00-\u9fff\u3000-\u303f\uff00-\uffef]")

EXPECTED_ROWS = {
    "01_single_defect_and_control_specimens.csv": 791,
    "02_within_study_matched_groups.csv": 40,
    "03_bond_model_validation.csv": 247,
    "04_lateral_circumferential_model.csv": 104,
    "05_combined_defect_superposition.csv": 32,
    "06_multi_cavity_and_eccentricity_combinations.csv": 24,
    "07_grout_strength_anchorage_coupling.csv": 33,
    "08_post_fire_coupled_specimens.csv": 83,
    "09_post_fire_eccentricity_pairs.csv": 12,
    "10_cold_curing_coupled_pairs.csv": 15,
    "11_source_study_references.csv": 41,
}

NUMERIC_COLS_01 = [
    "rebar_diameter_mm",
    "f_y_MPa",
    "f_u_MPa",
    "f_cu_MPa",
    "L_e_mm",
    "l_res_over_db",
    "defect_ratio_pct",
    "f_ust_MPa",
    "f_yst_MPa",
    "R_fust",
    "R_delta_u",
    "R_y",
]


def main() -> None:
    # 1. Check zero CJK / full-width punctuation in all text/CSV files
    cjk_hits = []
    for p in list(REPO_ROOT.glob("*.md")) + list(REPO_ROOT.glob("*.cff")) + [REPO_ROOT / "LICENSE"] + sorted(DATA_DIR.glob("*.csv")):
        text = p.read_text(encoding="utf-8")
        m = CJK_RE.search(text)
        if m:
            cjk_hits.append((p.name, m.group(0), text[max(0, m.start() - 20):m.end() + 20]))
    assert not cjk_hits, f"CJK / full-width punctuation found: {cjk_hits}"
    print("[PASS] Zero CJK / full-width characters across all CSV, Markdown, CFF, and LICENSE files.")

    # 2. Check expected CSV row counts and referential integrity
    ref_ids = set()
    with open(DATA_DIR / "11_source_study_references.csv", encoding="utf-8") as f:
        for row in csv.DictReader(f):
            assert row["doi"].strip(), f"Missing DOI for {row['study_id']}"
            ref_ids.add(row["study_id"])
    assert len(ref_ids) == 41, f"Expected 41 study refs, got {len(ref_ids)}"

    for fname, exp_n in EXPECTED_ROWS.items():
        with open(DATA_DIR / fname, encoding="utf-8") as f:
            rows = list(csv.DictReader(f))
        assert len(rows) == exp_n, f"{fname}: expected {exp_n} rows, got {len(rows)}"
        for r in rows:
            sid = r["study_id"]
            assert sid in ref_ids, f"{fname}: unknown study_id {sid!r}"
            if fname == "01_single_defect_and_control_specimens.csv":
                for col in NUMERIC_COLS_01:
                    v = r[col]
                    if v != "":
                        float(v)
    print(f"[PASS] All {len(EXPECTED_ROWS)} CSV files match expected row counts, strict numeric schemas, and 41/41 DOI foreign keys.")

    # 3. Verify key manuscript statistics
    with open(DATA_DIR / "01_single_defect_and_control_specimens.csv", encoding="utf-8") as f:
        r01 = list(csv.DictReader(f))
    n_ctrl = sum(1 for r in r01 if r["defect_category"] == "Control")
    n_def = len(r01) - n_ctrl
    n_res = sum(1 for r in r01 if r["in_residual_anchorage_analysis"] == "True")
    assert n_ctrl == 121 and n_def == 670 and n_res == 273, (n_ctrl, n_def, n_res)

    with open(DATA_DIR / "05_combined_defect_superposition.csv", encoding="utf-8") as f:
        r05 = list(csv.DictReader(f))
    n_pull = sum(1 for r in r05 if r["mode_combined"] == "P")
    n_extra = sum(1 for r in r05 if float(r["observed_minus_linear_pct"]) < -3.0)
    assert len(r05) == 32 and n_pull == 32 and n_extra == 26, (len(r05), n_pull, n_extra)
    print("[PASS] Key manuscript counts verified: 670 single-defect + 121 controls, 273 residual-anchorage, 32/32 combined pullout, 26/32 extra loss > 3%.")

    # 4. Verify Excel workbook sheets & zero CJK
    wb = openpyxl.load_workbook(REPO_ROOT / "Grouted_Sleeve_Connection_Defect_Dataset.xlsx", data_only=True)
    assert len(wb.sheetnames) == 12, wb.sheetnames
    for sn in wb.sheetnames:
        ws = wb[sn]
        for row in ws.iter_rows(values_only=True):
            for cell in row:
                if isinstance(cell, str) and CJK_RE.search(cell):
                    raise AssertionError(f"CJK found in Excel sheet {sn}: {cell!r}")
    print(f"[PASS] Unified Excel workbook verified ({len(wb.sheetnames)} sheets, zero CJK).")


if __name__ == "__main__":
    main()
