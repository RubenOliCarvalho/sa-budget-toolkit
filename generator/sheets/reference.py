"""The 'Reference' tab: South African figures with tax year and source,
NCA maximum interest rates, and a calendar of yearly increases.

Figures come from reference/sa_figures_*.yaml, never from code.
"""

from datetime import date
from pathlib import Path

import yaml

from .. import styles as s
from ..text_en import REFERENCE as T
from . import common as c

SHEET = T["sheet_name"]
FIGURES_FILE = Path(__file__).resolve().parents[2] / "reference" / "sa_figures_2026_27.yaml"

REF = {"figure": {}, "repo": None, "nca_max": []}


def load_figures(path=FIGURES_FILE):
    with open(path, encoding="utf-8") as f:
        return yaml.safe_load(f)


def build(wb, data=None):
    fig = load_figures()
    ws = c.new_sheet(wb, SHEET, T["title"], T["subtitle"],
                     {"A": 3, "B": 54, "C": 14, "D": 12, "E": 34, "F": 24, "G": 60})
    ws.sheet_properties.tabColor = s.MUTED

    c.text(ws, "B5", T["tax_year"], s.body_bold)
    c.text(ws, "C5", f'{fig["tax_year"]} ({fig["tax_year_note"]})')
    c.text(ws, "B6", T["checked_on"])
    c.text(ws, "C6", fig["checked_on"])

    status = {"official": T["status_official"], "secondary": T["status_secondary"]}
    fmts = {"rand": s.FMT_RAND, "pct": "0.0%"}

    r = 8
    c.heading(ws, f"B{r}", T["figures_heading"])
    r += 1
    for col, key in zip("BCDEFG", ("col_figure", "col_value", "col_period", "col_source", "col_status", "col_note")):
        cell = c.text(ws, f"{col}{r}", T[key], s.body_bold)
        cell.fill = s.total_fill
    for f in fig["figures"]:
        r += 1
        c.text(ws, f"B{r}", f["label"], wrap=True)
        c.formula(ws, f"C{r}", f["value"], fmts[f["format"]])
        c.text(ws, f"D{r}", f["period"])
        c.text(ws, f"E{r}", f["source"], wrap=True)
        st = c.text(ws, f"F{r}", status[f["status"]], s.note)
        if f["status"] != "official":
            st.fill = s.warn_fill
        c.note(ws, f"G{r}", f.get("note", ""))
        REF["figure"][f["key"]] = f"{SHEET}!$C${r}"

    # ---- NCA caps ----------------------------------------------------------
    r += 2
    c.heading(ws, f"B{r}", T["nca_heading"])
    r += 1
    c.note(ws, f"B{r}", T["nca_note"])
    ws.merge_cells(f"B{r}:G{r}")
    r += 1
    repo = fig["repo_rate"]
    c.text(ws, f"B{r}", T["repo"], s.body_bold)
    c.input_cell(ws, f"C{r}", repo["value"], "0.00%")
    c.text(ws, f"D{r}", T["repo_as_at"], s.note)
    c.text(ws, f"E{r}", date.fromisoformat(repo["as_at"]).strftime("%Y-%m-%d") + ", " + repo["source"], wrap=True)
    c.text(ws, f"F{r}", status[repo["status"]], s.note).fill = s.warn_fill
    repo_cell = f"$C${r}"
    REF["repo"] = f"{SHEET}!{repo_cell}"
    r += 1
    for col, key in zip("BCDEF", ("col_credit", "col_margin", "col_max", "col_source", "col_status")):
        c.text(ws, f"{col}{r}", T[key], s.body_bold).fill = s.total_fill
    caps = fig["nca_caps"]
    for cap in caps["per_year"]:
        r += 1
        c.text(ws, f"B{r}", cap["label"], wrap=True)
        c.formula(ws, f"C{r}", cap["margin"], "0.00%")
        c.formula(ws, f"D{r}", f"={repo_cell}+C{r}", "0.00%", bold=True)
        c.text(ws, f"E{r}", caps["source"], s.note)
        c.text(ws, f"F{r}", status[caps["status"]], s.note).fill = s.warn_fill
        REF["nca_max"].append(f"{SHEET}!$D${r}")
    for cap in caps["per_month"]:
        r += 1
        c.text(ws, f"B{r}", cap["label"], wrap=True)
        c.formula(ws, f"D{r}", cap["rate"], "0.00%", bold=True)
        c.text(ws, f"C{r}", T["per_month"], s.note)
        c.text(ws, f"E{r}", caps["source"], s.note)
        c.text(ws, f"F{r}", status[caps["status"]], s.note).fill = s.warn_fill
        c.note(ws, f"G{r}", cap.get("note", ""))
    r += 1
    c.note(ws, f"B{r}", T["nca_more"])
    ws.merge_cells(f"B{r}:G{r}")
    ws.row_dimensions[r].height = 30

    # ---- Calendar ----------------------------------------------------------
    r += 2
    c.heading(ws, f"B{r}", T["calendar_heading"])
    r += 1
    c.text(ws, f"B{r}", T["col_when"], s.body_bold).fill = s.total_fill
    c.text(ws, f"C{r}", T["col_what"], s.body_bold).fill = s.total_fill
    for when, what in T["calendar"]:
        r += 1
        c.text(ws, f"B{r}", when)
        c.text(ws, f"C{r}", what)

    s.protect(ws)
