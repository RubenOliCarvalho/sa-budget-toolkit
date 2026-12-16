"""The 'Savings' tab: emergency fund target and progress, and sinking funds."""

from .. import styles as s
from ..text_en import GROUPS, SAVINGS as T
from . import common as c
from .budget import REF as BUDGET, SHEET as BUDGET_SHEET
from .setup import REF as SETUP

SHEET = T["sheet_name"]
N_FUNDS = 10
NOT_ESSENTIAL = {"savings"}

_ROW_EF_HEAD = 5
_ROW_EF_NOTE = 6
_ROW_EF_COLS = 7
_ROW_G_FIRST = 8
_ROW_G_LAST = _ROW_G_FIRST + len(GROUPS) - 1
_ROW_ESSENTIAL = _ROW_G_LAST + 1
_ROW_MONTHS = _ROW_ESSENTIAL + 2
_ROW_TARGET = _ROW_MONTHS + 1
_ROW_BALANCE = _ROW_TARGET + 1
_ROW_COVERED = _ROW_BALANCE + 1
_ROW_PROGRESS = _ROW_COVERED + 1
_ROW_SAVING = _ROW_PROGRESS + 1
_ROW_TO_GO = _ROW_SAVING + 1
_ROW_SF_HEAD = _ROW_TO_GO + 2
_ROW_SF_NOTE = _ROW_SF_HEAD + 1
_ROW_SF_COLS = _ROW_SF_NOTE + 1
SF_FIRST = _ROW_SF_COLS + 1
SF_LAST = SF_FIRST + N_FUNDS - 1
_ROW_SF_TOTAL = SF_LAST + 1

REF = {
    "essential": f"{SHEET}!$C${_ROW_ESSENTIAL}",
    "target": f"{SHEET}!$C${_ROW_TARGET}",
    "covered": f"{SHEET}!$C${_ROW_COVERED}",
    "progress": f"{SHEET}!$C${_ROW_PROGRESS}",
    "to_go": f"{SHEET}!$C${_ROW_TO_GO}",
    "reach_by": f"{SHEET}!$E${_ROW_TO_GO}",
    "per_month": [f"{SHEET}!$G${SF_FIRST + i}" for i in range(N_FUNDS)],
    "months_left": [f"{SHEET}!$F${SF_FIRST + i}" for i in range(N_FUNDS)],
    "sf_total": f"{SHEET}!$G${_ROW_SF_TOTAL}",
}


def build(wb, data=None):
    sv = (data or {}).get("savings", {})
    funds = sv.get("funds", [])
    ws = c.new_sheet(wb, SHEET, T["title"], T["subtitle"],
                     {"A": 3, "B": 34, "C": 16, "D": 15, "E": 15, "F": 12, "G": 16})
    ws.sheet_properties.tabColor = s.ACCENT
    ref_date = f'IF({SETUP["start"]}="",TODAY(),{SETUP["start"]})'

    # ---- Emergency fund ----------------------------------------------------
    c.heading(ws, f"B{_ROW_EF_HEAD}", T["ef_heading"])
    c.note(ws, f"B{_ROW_EF_NOTE}", T["ef_note"])
    ws.merge_cells(f"B{_ROW_EF_NOTE}:G{_ROW_EF_NOTE}")
    ws.row_dimensions[_ROW_EF_NOTE].height = 30
    for col, key in (("B", "col_group"), ("C", "col_monthly"), ("D", "col_essential"), ("E", "col_counted")):
        cell = c.text(ws, f"{col}{_ROW_EF_COLS}", T[key], s.body_bold)
        cell.fill = s.total_fill
        cell.alignment = s.wrap
    ws.row_dimensions[_ROW_EF_COLS].height = 30
    essential = sv.get("essential", {})
    for i, g in enumerate(GROUPS):
        r = _ROW_G_FIRST + i
        c.text(ws, f"B{r}", g["name"])
        c.formula(ws, f"C{r}", f"={BUDGET['group_total_abs'][g['key']]}", s.FMT_RAND)
        default = T["no"] if g["key"] in NOT_ESSENTIAL else T["yes"]
        c.input_cell(ws, f"D{r}", essential.get(g["key"], default))
        c.formula(ws, f"E{r}", f'=IF(D{r}="{T["yes"]}",C{r},0)', s.FMT_RAND)
    c.list_validation(ws, f"D{_ROW_G_FIRST}:D{_ROW_G_LAST}", [T["yes"], T["no"]])
    c.text(ws, f"B{_ROW_ESSENTIAL}", T["essential_total"], s.body_bold)
    c.formula(ws, f"C{_ROW_ESSENTIAL}", f"=SUM(E{_ROW_G_FIRST}:E{_ROW_G_LAST})", s.FMT_RAND, bold=True)
    for col in "BCDE":
        ws[f"{col}{_ROW_ESSENTIAL}"].border = s.total_border

    ess = f"$C${_ROW_ESSENTIAL}"
    c.text(ws, f"B{_ROW_MONTHS}", T["months_target"])
    c.input_cell(ws, f"C{_ROW_MONTHS}", sv.get("months_target", 3), "0")
    c.note(ws, f"D{_ROW_MONTHS}", T["months_target_note"])
    c.number_validation(ws, f"C{_ROW_MONTHS}", "decimal", 0, 24)
    c.text(ws, f"B{_ROW_TARGET}", T["target"], s.body_bold)
    c.formula(ws, f"C{_ROW_TARGET}", f"={ess}*N(C{_ROW_MONTHS})", s.FMT_RAND, bold=True)
    c.text(ws, f"B{_ROW_BALANCE}", T["balance"])
    c.input_cell(ws, f"C{_ROW_BALANCE}", sv.get("ef_balance"), s.FMT_RAND)
    c.number_validation(ws, f"C{_ROW_BALANCE}")
    bal, tgt = f"N(C{_ROW_BALANCE})", f"C{_ROW_TARGET}"
    c.text(ws, f"B{_ROW_COVERED}", T["covered"])
    c.formula(ws, f"C{_ROW_COVERED}", f'=IF({ess}=0,"",{bal}/{ess})', "0.0")
    c.text(ws, f"B{_ROW_PROGRESS}", T["progress"])
    c.formula(ws, f"C{_ROW_PROGRESS}", f'=IF({tgt}=0,"",MIN(1,{bal}/{tgt}))', "0%")
    c.text(ws, f"B{_ROW_SAVING}", T["saving"])
    ef_row = BUDGET["line_row"]["emergency"]
    c.formula(ws, f"C{_ROW_SAVING}", f"=N({BUDGET_SHEET}!$E${ef_row})", s.FMT_RAND)
    sav = f"C{_ROW_SAVING}"
    c.text(ws, f"B{_ROW_TO_GO}", T["to_go"], s.body_bold)
    c.formula(
        ws, f"C{_ROW_TO_GO}",
        f'=IF({tgt}=0,"",IF({bal}>={tgt},"{T["reached"]}",IF({sav}<=0,"{T["no_saving"]}",'
        f'ROUNDUP(({tgt}-{bal})/{sav},0))))', "0", bold=True,
    )
    c.text(ws, f"D{_ROW_TO_GO}", T["reach_by"], s.note)
    c.formula(ws, f"E{_ROW_TO_GO}",
              f'=IF(ISNUMBER(C{_ROW_TO_GO}),EDATE({ref_date},C{_ROW_TO_GO}),"")', s.FMT_MONTH)

    # ---- Sinking funds -----------------------------------------------------
    c.heading(ws, f"B{_ROW_SF_HEAD}", T["sf_heading"])
    c.note(ws, f"B{_ROW_SF_NOTE}", T["sf_note"])
    ws.merge_cells(f"B{_ROW_SF_NOTE}:G{_ROW_SF_NOTE}")
    ws.row_dimensions[_ROW_SF_NOTE].height = 30
    for col, key in (("B", "col_what"), ("C", "col_target"), ("D", "col_due"), ("E", "col_saved"),
                     ("F", "col_months"), ("G", "col_per_month")):
        cell = c.text(ws, f"{col}{_ROW_SF_COLS}", T[key], s.body_bold)
        cell.fill = s.total_fill
        cell.alignment = s.wrap
    ws.row_dimensions[_ROW_SF_COLS].height = 30
    for i in range(N_FUNDS):
        r = SF_FIRST + i
        e = funds[i] if i < len(funds) else {}
        c.input_cell(ws, f"B{r}", e.get("what"))
        c.input_cell(ws, f"C{r}", e.get("target"), s.FMT_RAND)
        c.input_cell(ws, f"D{r}", e.get("due"), s.FMT_MONTH)
        c.input_cell(ws, f"E{r}", e.get("saved"), s.FMT_RAND)
        c.formula(ws, f"F{r}",
                  f'=IF(OR(C{r}="",D{r}=""),"",MAX(1,(YEAR(D{r})-YEAR({ref_date}))*12+MONTH(D{r})-MONTH({ref_date})))',
                  "0")
        c.formula(ws, f"G{r}", f'=IF(F{r}="","",MAX(0,C{r}-N(E{r}))/F{r})', s.FMT_RAND)
    c.number_validation(ws, f"C{SF_FIRST}:C{SF_LAST} E{SF_FIRST}:E{SF_LAST}")
    r = _ROW_SF_TOTAL
    c.text(ws, f"B{r}", T["sf_total"], s.body_bold)
    c.formula(ws, f"G{r}", f"=SUM(G{SF_FIRST}:G{SF_LAST})", s.FMT_RAND, bold=True)
    for col in "BCDEFG":
        ws[f"{col}{r}"].border = s.total_border
    c.note(ws, f"B{r + 1}", T["sf_total_note"])
    ws.merge_cells(f"B{r + 1}:G{r + 1}")

    s.protect(ws)
