#!/usr/bin/env python3
"""Generate formatted multi-sheet Excel workbook from the CSV files in data/."""

from __future__ import annotations

import csv
from pathlib import Path
import openpyxl
from openpyxl.styles import Alignment, Font, PatternFill
from openpyxl.utils import get_column_letter

REPO_ROOT = Path(__file__).resolve().parent.parent
DATA_DIR = REPO_ROOT / "data"

SHEETS = [
    ("01_Single_and_Control", "01_single_defect_and_control_specimens.csv"),
    ("02_Matched_Groups", "02_within_study_matched_groups.csv"),
    ("03_Bond_Model_Val", "03_bond_model_validation.csv"),
    ("04_Lateral_Circ_Model", "04_lateral_circumferential_model.csv"),
    ("05_Combined_Superpos", "05_combined_defect_superposition.csv"),
    ("06_MultiCavity_Ecc", "06_multi_cavity_and_eccentricity_combinations.csv"),
    ("07_Grout_Anchorage", "07_grout_strength_anchorage_coupling.csv"),
    ("08_PostFire_Coupled", "08_post_fire_coupled_specimens.csv"),
    ("09_PostFire_Ecc", "09_post_fire_eccentricity_pairs.csv"),
    ("10_ColdCuring_Pairs", "10_cold_curing_coupled_pairs.csv"),
    ("11_Study_References", "11_source_study_references.csv"),
]


def parse_cell(val: str):
    if val == "":
        return None
    try:
        if "." in val:
            return float(val)
        return int(val)
    except ValueError:
        return val


def main() -> None:
    wb = openpyxl.Workbook()
    ws_ov = wb.active
    ws_ov.title = "00_Overview"

    navy_fill = PatternFill("solid", fgColor="1E3A5F")
    hdr_font = Font(name="Calibri", size=11, bold=True, color="FFFFFF")
    bold_font = Font(name="Calibri", size=11, bold=True, color="0F172A")
    body_font = Font(name="Calibri", size=10, color="0F172A")

    ws_ov.append(["Field", "Description"])
    meta = [
        ("Dataset Title", "Grouted Sleeve Connection Defect Mechanical Performance Dataset (v1.0.0)"),
        ("Associated Manuscript", "Causes, Performance Degradation, and Failure-Mode Transition of Grouted Sleeve Connections with Multiple Defect Types"),
        ("Authors", "Shuoting Xiao, Nikita Igorevich Fomin, Haihui Xin, Yulia Dmitrievna Kolmakova, Chong Liu, Pengcheng Zhang"),
        ("License", "Creative Commons Attribution 4.0 International (CC BY 4.0)"),
        ("Repository", "https://github.com/GarGarfie/Grouted-Sleeve-Connection-Defect-Dataset"),
    ]
    for k, v in meta:
        ws_ov.append([k, v])
    for c_idx in range(1, 3):
        c = ws_ov.cell(1, c_idx)
        c.fill = navy_fill
        c.font = hdr_font
    for r_idx in range(2, len(meta) + 2):
        ws_ov.cell(r_idx, 1).font = bold_font
        ws_ov.cell(r_idx, 2).font = body_font
    ws_ov.column_dimensions["A"].width = 24
    ws_ov.column_dimensions["B"].width = 105
    ws_ov.freeze_panes = "A2"

    for sheet_name, csv_name in SHEETS:
        ws = wb.create_sheet(sheet_name)
        with open(DATA_DIR / csv_name, encoding="utf-8") as f:
            rows = list(csv.reader(f))
        headers = rows[0]
        ws.append(headers)
        for c_idx in range(1, len(headers) + 1):
            c = ws.cell(1, c_idx)
            c.fill = navy_fill
            c.font = hdr_font
            c.alignment = Alignment(horizontal="center", vertical="center", wrap_text=True)
        for row in rows[1:]:
            ws.append([parse_cell(v) for v in row])
        for r_idx in range(2, len(rows) + 1):
            for c_idx in range(1, len(headers) + 1):
                ws.cell(r_idx, c_idx).font = body_font
        for c_idx, h in enumerate(headers, start=1):
            max_len = max([len(h)] + [len(r[c_idx - 1]) for r in rows[1:201]])
            ws.column_dimensions[get_column_letter(c_idx)].width = min(max(max_len + 3, 10), 46)
        ws.freeze_panes = "A2"
        ws.auto_filter.ref = f"A1:{get_column_letter(len(headers))}{len(rows)}"

    out_path = REPO_ROOT / "Grouted_Sleeve_Connection_Defect_Dataset.xlsx"
    wb.save(out_path)
    print(f"Exported {out_path}")


if __name__ == "__main__":
    main()
