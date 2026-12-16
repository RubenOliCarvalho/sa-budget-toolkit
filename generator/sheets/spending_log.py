"""The 'Log' tab: one row per purchase or payment. Inputs only, no formulas."""

from openpyxl.worksheet.datavalidation import DataValidation

from .. import styles as s
from ..text_en import GROUPS, LOG as T, TRANSFER
from . import common as c
from .setup import REF as SETUP

SHEET = T["sheet_name"]
N_ROWS = 600

_ROW_HELP = 5
_ROW_COLS = _ROW_HELP + len(T["help"]) + 1
FIRST = _ROW_COLS + 1
LAST = FIRST + N_ROWS - 1

COLS = {"date": "B", "what": "C", "group": "D", "amount": "E", "from": "F", "notes": "G"}
GROUP_CHOICES = [g["name"] for g in GROUPS] + [TRANSFER]


def rng(col):
    """Absolute range of one log column, for use in other sheets' formulas."""
    letter = COLS[col]
    return f"{SHEET}!${letter}${FIRST}:${letter}${LAST}"


def build(wb, data=None):
    entries = (data or {}).get("log", [])
    ws = c.new_sheet(
        wb, SHEET, T["title"], T["subtitle"],
        {"A": 3, "B": 13, "C": 30, "D": 28, "E": 14, "F": 20, "G": 36},
    )
    ws.sheet_properties.tabColor = s.ACCENT

    for i, line in enumerate(T["help"]):
        r = _ROW_HELP + i
        c.note(ws, f"B{r}", "•  " + line)
        ws.merge_cells(f"B{r}:G{r}")
        ws.row_dimensions[r].height = 28

    for key, col in COLS.items():
        cell = c.text(ws, f"{col}{_ROW_COLS}", T["col_" + key], s.body_bold)
        cell.fill = s.total_fill
        cell.border = s.box
    ws.freeze_panes = f"B{FIRST}"

    fmts = {"date": s.FMT_DATE, "amount": s.FMT_RAND}
    for i in range(N_ROWS):
        r = FIRST + i
        e = entries[i] if i < len(entries) else {}
        for key, col in COLS.items():
            c.input_cell(ws, f"{col}{r}", e.get(key), fmts.get(key))

    col = COLS
    dv = DataValidation(type="date", operator="greaterThan", formula1="36526", allow_blank=True)  # after 2000-01-01
    dv.showErrorMessage = True
    ws.add_data_validation(dv)
    dv.add(f"{col['date']}{FIRST}:{col['date']}{LAST}")
    c.list_validation(ws, f"{col['group']}{FIRST}:{col['group']}{LAST}", GROUP_CHOICES)
    c.list_validation(ws, f"{col['from']}{FIRST}:{col['from']}{LAST}", SETUP["accounts_range"])

    s.protect(ws)
