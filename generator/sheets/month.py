"""The 'Month' tab: planned vs spent by group for one budget month,
projected money left, and the closed-months record that carries the leftover.
"""

from openpyxl.formatting.rule import FormulaRule

from .. import styles as s
from ..text_en import GROUPS, MONTH as T, TRANSFER
from . import common as c
from . import spending_log as log
from .budget import REF as BUDGET
from .setup import REF as SETUP

SHEET = T["sheet_name"]
N_CLOSED = 24

_ROW_SEL_HEAD = 5
_ROW_SEL_START = 6
_ROW_SEL_END = 7
_ROW_SHOWING = 9
_ROW_DATES = 10          # C = effective start, D = effective end
_ROW_DAYS = 11
_ROW_GONE = 12
_ROW_TABLE_HEAD = 14
_ROW_TABLE_COLS = 15
_ROW_FIRST = 16
_ROW_TOTAL = _ROW_FIRST + len(GROUPS)       # 24
_ROW_TRANSFERS = _ROW_TOTAL + 1
_ROW_USED_NOTE = _ROW_TRANSFERS + 1
_ROW_END_HEAD = _ROW_USED_NOTE + 2          # 28
_ROW_INCOME = _ROW_END_HEAD + 1
_ROW_PLAN_LEFT = _ROW_INCOME + 1
_ROW_PROJ_LEFT = _ROW_PLAN_LEFT + 1
_ROW_CLOSED_HEAD = _ROW_PROJ_LEFT + 2        # 33
_ROW_CLOSED_NOTE = _ROW_CLOSED_HEAD + 1
_ROW_CLOSED_COLS = _ROW_CLOSED_NOTE + 1
CLOSED_FIRST = _ROW_CLOSED_COLS + 1          # 36
CLOSED_LAST = CLOSED_FIRST + N_CLOSED - 1

START = f"$C${_ROW_DATES}"
END = f"$D${_ROW_DATES}"

REF = {
    "start": f"{SHEET}!{START}",
    "end": f"{SHEET}!{END}",
    "spent": {},
    "remaining": {},
    "total_spent": f"{SHEET}!$D${_ROW_TOTAL}",
    "total_expected": f"{SHEET}!$G${_ROW_TOTAL}",
    "transfers": f"{SHEET}!$D${_ROW_TRANSFERS}",
    "projected_left": f"{SHEET}!$C${_ROW_PROJ_LEFT}",
    "closed_end": f"{SHEET}!$C${CLOSED_FIRST}:$C${CLOSED_LAST}",
    "closed_left": f"{SHEET}!$F${CLOSED_FIRST}:$F${CLOSED_LAST}",
    "closed_spent": [f"{SHEET}!$E${CLOSED_FIRST + i}" for i in range(N_CLOSED)],
}


def _spent(group_expr, start, end):
    """SUMIFS of log amounts for one group between two dates (inclusive)."""
    return (
        f'SUMIFS({log.rng("amount")},{log.rng("group")},{group_expr},'
        f'{log.rng("date")},">="&{start},{log.rng("date")},"<="&{end})'
    )


def build(wb, data=None):
    closed = (data or {}).get("closed_months", [])
    # "today" is only set when building screenshots, to show a month part-way through.
    fixed = (data or {}).get("today")
    today = f"DATE({fixed.year},{fixed.month},{fixed.day})" if fixed else "TODAY()"
    ws = c.new_sheet(
        wb, SHEET, T["title"], T["subtitle"],
        {"A": 3, "B": 34, "C": 15, "D": 15, "E": 15, "F": 15, "G": 15, "H": 30},
    )
    ws.sheet_properties.tabColor = s.ACCENT

    # ---- Month to show -----------------------------------------------------
    c.heading(ws, f"B{_ROW_SEL_HEAD}", T["select_heading"])
    c.text(ws, f"B{_ROW_SEL_START}", T["select_start"])
    c.input_cell(ws, f"C{_ROW_SEL_START}", None, s.FMT_DATE_LONG)
    c.text(ws, f"B{_ROW_SEL_END}", T["select_end"])
    c.input_cell(ws, f"C{_ROW_SEL_END}", None, s.FMT_DATE_LONG)
    c.note(ws, f"D{_ROW_SEL_START}", T["select_note"])
    ws.merge_cells(f"D{_ROW_SEL_START}:H{_ROW_SEL_START}")

    sel_s, sel_e = f"C{_ROW_SEL_START}", f"C{_ROW_SEL_END}"
    c.text(ws, f"B{_ROW_DATES}", T["dates"])
    c.formula(ws, f"C{_ROW_DATES}",
              f'=IF(AND({sel_s}="",{sel_e}=""),IF({SETUP["start"]}="","",{SETUP["start"]}),{sel_s})',
              s.FMT_DATE_LONG)
    c.formula(ws, f"D{_ROW_DATES}",
              f'=IF(AND({sel_s}="",{sel_e}=""),IF({SETUP["end"]}="","",{SETUP["end"]}),{sel_e})',
              s.FMT_DATE_LONG)
    c.text(ws, f"B{_ROW_SHOWING}", T["showing"], s.body_bold)
    c.formula(ws, f"C{_ROW_SHOWING}", f'=IF({END}="","",{END})', s.FMT_MONTH, bold=True)

    ready = f'OR({START}="",{END}="")'
    c.text(ws, f"B{_ROW_DAYS}", T["days_gone"])
    c.formula(ws, f"C{_ROW_DAYS}",
              f'=IF({ready},"",MAX(0,MIN({today},{END})-{START}+1))', s.FMT_DAY)
    c.formula(ws, f"D{_ROW_DAYS}", f'=IF({ready},"","/ "&({END}-{START}+1))')
    c.text(ws, f"B{_ROW_GONE}", T["month_gone"])
    c.formula(ws, f"C{_ROW_GONE}",
              f'=IF({ready},"",IF({END}<{START},"",C{_ROW_DAYS}/({END}-{START}+1)))', s.FMT_PCT)

    # ---- Planned and spent -------------------------------------------------
    c.heading(ws, f"B{_ROW_TABLE_HEAD}", T["table_heading"])
    for col, key in zip("BCDEFG", ("col_group", "col_planned", "col_spent", "col_remaining",
                                   "col_used", "col_expected")):
        cell = c.text(ws, f"{col}{_ROW_TABLE_COLS}", T[key], s.body_bold)
        cell.fill = s.total_fill
        cell.alignment = s.wrap
    ws.row_dimensions[_ROW_TABLE_COLS].height = 30

    for i, g in enumerate(GROUPS):
        r = _ROW_FIRST + i
        c.text(ws, f"B{r}", g["name"])
        c.formula(ws, f"C{r}", f"={BUDGET['group_total_abs'][g['key']]}", s.FMT_RAND)
        c.formula(ws, f"D{r}", f"=IF({ready},0,{_spent(f'B{r}', START, END)})", s.FMT_RAND)
        c.formula(ws, f"E{r}", f"=C{r}-D{r}", s.FMT_RAND)
        c.formula(ws, f"F{r}", f'=IF(C{r}=0,"",D{r}/C{r})', s.FMT_PCT)
        c.formula(ws, f"G{r}", f"=MAX(C{r},D{r})", s.FMT_RAND)
        REF["spent"][g["key"]] = f"{SHEET}!$D${r}"
        REF["remaining"][g["key"]] = f"{SHEET}!$E${r}"

    first, last = _ROW_FIRST, _ROW_TOTAL - 1
    used = f"F{first}:F{last}"
    ws.conditional_formatting.add(
        used, FormulaRule(formula=[f"AND(ISNUMBER(F{first}),F{first}>1)"], fill=s.cf_alert, stopIfTrue=True))
    ws.conditional_formatting.add(
        used, FormulaRule(formula=[f"AND(ISNUMBER(F{first}),ISNUMBER($C${_ROW_GONE}),F{first}>$C${_ROW_GONE})"],
                          fill=s.cf_warn))

    r = _ROW_TOTAL
    c.text(ws, f"B{r}", T["total"], s.body_bold)
    for col in "CDEG":
        c.formula(ws, f"{col}{r}", f"=SUM({col}{first}:{col}{last})", s.FMT_RAND, bold=True)
    c.formula(ws, f"F{r}", f'=IF(C{r}=0,"",D{r}/C{r})', s.FMT_PCT, bold=True)
    for col in "BCDEFG":
        ws[f"{col}{r}"].border = s.total_border
    c.text(ws, f"B{_ROW_TRANSFERS}", T["transfers"], s.note)
    c.formula(ws, f"D{_ROW_TRANSFERS}", f'=IF({ready},0,{_spent(chr(34) + TRANSFER + chr(34), START, END)})',
              s.FMT_RAND).font = s.note
    c.note(ws, f"B{_ROW_USED_NOTE}", T["used_note"])
    ws.merge_cells(f"B{_ROW_USED_NOTE}:H{_ROW_USED_NOTE}")

    # ---- End of the month --------------------------------------------------
    c.heading(ws, f"B{_ROW_END_HEAD}", T["end_heading"])
    c.text(ws, f"B{_ROW_INCOME}", T["income"])
    c.formula(ws, f"C{_ROW_INCOME}", f"={SETUP['total_income']}", s.FMT_RAND)
    c.text(ws, f"B{_ROW_PLAN_LEFT}", T["planned_left"])
    c.formula(ws, f"C{_ROW_PLAN_LEFT}", f"={BUDGET['left']}", s.FMT_RAND)
    c.text(ws, f"B{_ROW_PROJ_LEFT}", T["projected_left"], s.body_bold)
    c.formula(ws, f"C{_ROW_PROJ_LEFT}", f"=C{_ROW_INCOME}-G{_ROW_TOTAL}", s.FMT_RAND, bold=True)
    c.note(ws, f"D{_ROW_PROJ_LEFT}", T["projected_note"])
    ws.merge_cells(f"D{_ROW_PROJ_LEFT}:H{_ROW_PROJ_LEFT}")
    ws.conditional_formatting.add(
        f"C{_ROW_PROJ_LEFT}", FormulaRule(formula=[f"$C${_ROW_PROJ_LEFT}<0"], fill=s.cf_alert))

    # ---- Closed months -----------------------------------------------------
    c.heading(ws, f"B{_ROW_CLOSED_HEAD}", T["closed_heading"])
    c.note(ws, f"B{_ROW_CLOSED_NOTE}", T["closed_note"])
    ws.merge_cells(f"B{_ROW_CLOSED_NOTE}:H{_ROW_CLOSED_NOTE}")
    ws.row_dimensions[_ROW_CLOSED_NOTE].height = 30
    heads = {"B": "col_c_start", "C": "col_c_end", "D": "col_c_name", "E": "col_c_spent",
             "F": "col_c_left", "G": "col_c_notes"}
    for col, key in heads.items():
        cell = c.text(ws, f"{col}{_ROW_CLOSED_COLS}", T[key], s.body_bold)
        cell.fill = s.total_fill
        cell.alignment = s.wrap
    ws.row_dimensions[_ROW_CLOSED_COLS].height = 30
    for i in range(N_CLOSED):
        r = CLOSED_FIRST + i
        e = closed[i] if i < len(closed) else {}
        c.input_cell(ws, f"B{r}", e.get("start"), s.FMT_DATE_LONG)
        c.input_cell(ws, f"C{r}", e.get("end"), s.FMT_DATE_LONG)
        c.formula(ws, f"D{r}", f'=IF(C{r}="","",C{r})', s.FMT_MONTH)
        c.formula(
            ws, f"E{r}",
            f'=IF(OR(B{r}="",C{r}=""),"",'
            f'SUMIFS({log.rng("amount")},{log.rng("date")},">="&B{r},{log.rng("date")},"<="&C{r})'
            f'-{_spent(chr(34) + TRANSFER + chr(34), f"B{r}", f"C{r}")})',
            s.FMT_RAND,
        )
        c.input_cell(ws, f"F{r}", e.get("left"), s.FMT_RAND)
        c.input_cell(ws, f"G{r}", e.get("note"))
        ws.merge_cells(f"G{r}:H{r}")

    s.protect(ws)
