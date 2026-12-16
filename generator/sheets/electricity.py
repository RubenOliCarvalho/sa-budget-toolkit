"""The 'Electricity' tab: prepaid meter readings and top-ups.

No tariff model: the price per unit comes from the user's own receipts.
Working columns carry the last reading forward row by row, so every row can
work out units used since the previous reading (adding back top-ups loaded
in between) without array formulas.
"""

from .. import styles as s
from ..text_en import ELECTRICITY as T
from . import common as c
from .budget import REF as BUDGET, SHEET as BUDGET_SHEET

SHEET = T["sheet_name"]
N_ROWS = 400
DAYS_PER_MONTH = 30.4
RECENT_USE_DAYS = 30
RECENT_PRICE_DAYS = 90

_ROW_HOW_HEAD = 5
_ROW_HOW_FIRST = 6
_ROW_SUM_HEAD = _ROW_HOW_FIRST + len(T["how"]) + 1      # 11
_ROW_PRICE_LATEST = _ROW_SUM_HEAD + 1
_ROW_PRICE_RECENT = _ROW_PRICE_LATEST + 1
_ROW_USE_RECENT = _ROW_PRICE_RECENT + 1
_ROW_USE_ALL = _ROW_USE_RECENT + 1
_ROW_ESTIMATE = _ROW_USE_ALL + 1
_ROW_BUDGET = _ROW_ESTIMATE + 1
_ROW_DIFF = _ROW_BUDGET + 1
_ROW_LEFT_HEAD = _ROW_DIFF + 2
_ROW_LAST = _ROW_LEFT_HEAD + 1
_ROW_UNITS_LEFT = _ROW_LAST + 1
_ROW_DAYS_LEFT = _ROW_UNITS_LEFT + 1
_ROW_RUN_OUT = _ROW_DAYS_LEFT + 1
_ROW_LOG_HEAD = _ROW_RUN_OUT + 2
_ROW_GROUP = _ROW_LOG_HEAD + 1
_ROW_COLS = _ROW_GROUP + 1
FIRST = _ROW_COLS + 1
LAST = FIRST + N_ROWS - 1

# inputs
DATE, TIME, READING, PAID, BOUGHT, NOTES = "BCDEFG"
# results per row
USED, DAYS, PER_DAY, PRICE = "HIJK"
# working columns
WHEN, CUM, L_READ, L_WHEN, L_CUM, L_PRICE = "LMNOPQ"

V = "F"   # summary value column

REF = {
    "price_latest": f"{SHEET}!${V}${_ROW_PRICE_LATEST}",
    "price_recent": f"{SHEET}!${V}${_ROW_PRICE_RECENT}",
    "use_recent": f"{SHEET}!${V}${_ROW_USE_RECENT}",
    "use_all": f"{SHEET}!${V}${_ROW_USE_ALL}",
    "estimate": f"{SHEET}!${V}${_ROW_ESTIMATE}",
    "budget": f"{SHEET}!${V}${_ROW_BUDGET}",
    "diff": f"{SHEET}!${V}${_ROW_DIFF}",
    "last_when": f"{SHEET}!${V}${_ROW_LAST}",
    "last_reading": f"{SHEET}!$G${_ROW_LAST}",
    "units_left": f"{SHEET}!${V}${_ROW_UNITS_LEFT}",
    "days_left": f"{SHEET}!${V}${_ROW_DAYS_LEFT}",
    "run_out": f"{SHEET}!${V}${_ROW_RUN_OUT}",
    "used": [], "days": [], "per_day": [], "price": [],
}
for _i in range(N_ROWS):
    for _key, _col in (("used", USED), ("days", DAYS), ("per_day", PER_DAY), ("price", PRICE)):
        REF[_key].append(f"{SHEET}!${_col}${FIRST + _i}")


def build(wb, data=None):
    rows = (data or {}).get("electricity", [])
    ws = c.new_sheet(
        wb, SHEET, T["title"], T["subtitle"],
        {"A": 3, "B": 13, "C": 8, "D": 12, "E": 13, "F": 13, "G": 24,
         "H": 11, "I": 8, "J": 11, "K": 12, "L": 15, "M": 11, "N": 11, "O": 15, "P": 11, "Q": 11},
    )
    ws.sheet_properties.tabColor = s.ACCENT

    c.heading(ws, f"B{_ROW_HOW_HEAD}", T["how_heading"])
    for i, line in enumerate(T["how"]):
        r = _ROW_HOW_FIRST + i
        c.note(ws, f"B{r}", "•  " + line)
        ws.merge_cells(f"B{r}:K{r}")
        ws.row_dimensions[r].height = 28

    # ---- Row-by-row log ----------------------------------------------------
    c.heading(ws, f"B{_ROW_LOG_HEAD}", T["log_heading"])
    c.text(ws, f"{WHEN}{_ROW_GROUP}", T["col_helpers"], s.note)
    heads = [(DATE, "col_date"), (TIME, "col_time"), (READING, "col_reading"), (PAID, "col_paid"),
             (BOUGHT, "col_bought"), (NOTES, "col_notes"), (USED, "col_used"), (DAYS, "col_days"),
             (PER_DAY, "col_per_day"), (PRICE, "col_price"), (WHEN, "h_when"), (CUM, "h_cum"),
             (L_READ, "h_last_reading"), (L_WHEN, "h_last_when"), (L_CUM, "h_last_cum"),
             (L_PRICE, "h_last_price")]
    for col, key in heads:
        cell = c.text(ws, f"{col}{_ROW_COLS}", T[key], s.note if key.startswith("h_") else s.body_bold)
        cell.fill = s.total_fill
        cell.alignment = s.wrap
        cell.border = s.box
    ws.row_dimensions[_ROW_COLS].height = 30
    ws.freeze_panes = f"B{FIRST}"

    for i in range(N_ROWS):
        r, p = FIRST + i, FIRST + i - 1
        e = rows[i] if i < len(rows) else {}
        c.input_cell(ws, f"{DATE}{r}", e.get("date"), s.FMT_DATE)
        c.input_cell(ws, f"{TIME}{r}", e.get("time"), "hh:mm")
        c.input_cell(ws, f"{READING}{r}", e.get("reading"), "0.0")
        c.input_cell(ws, f"{PAID}{r}", e.get("paid"), s.FMT_RAND)
        c.input_cell(ws, f"{BOUGHT}{r}", e.get("bought"), "0.0")
        c.input_cell(ws, f"{NOTES}{r}", e.get("note"))

        has_reading = f'{READING}{r}<>""'
        has_topup = f"AND(N({PAID}{r})>0,N({BOUGHT}{r})>0)"
        w = lambda col, f, fmt=None: c.formula(ws, f"{col}{r}", f, fmt).__setattr__("font", s.note)
        w(WHEN, f'=IF({DATE}{r}="","",{DATE}{r}+N({TIME}{r}))', "yyyy-mm-dd hh:mm")
        if i == 0:
            w(CUM, f"=N({BOUGHT}{r})", "0.0")
            w(L_READ, f'=IF({has_reading},{READING}{r},"")', "0.0")
            w(L_WHEN, f'=IF({has_reading},{WHEN}{r},"")', "yyyy-mm-dd hh:mm")
            w(L_CUM, f'=IF({has_reading},{CUM}{r},"")', "0.0")
            w(L_PRICE, f'=IF({has_topup},{PAID}{r}/{BOUGHT}{r},"")', "0.00")
            c.formula(ws, f"{USED}{r}", '=""')
        else:
            w(CUM, f"=N({CUM}{p})+N({BOUGHT}{r})", "0.0")
            w(L_READ, f"=IF({has_reading},{READING}{r},{L_READ}{p})", "0.0")
            w(L_WHEN, f"=IF({has_reading},{WHEN}{r},{L_WHEN}{p})", "yyyy-mm-dd hh:mm")
            w(L_CUM, f"=IF({has_reading},{CUM}{r},{L_CUM}{p})", "0.0")
            w(L_PRICE, f"=IF({has_topup},{PAID}{r}/{BOUGHT}{r},{L_PRICE}{p})", "0.00")
            c.formula(ws, f"{USED}{r}",
                      f'=IF(OR({READING}{r}="",{L_READ}{p}="",{DATE}{r}=""),"",'
                      f"{L_READ}{p}+({CUM}{r}-{L_CUM}{p})-{READING}{r})", "0.0")
        c.formula(ws, f"{DAYS}{r}", f'=IF({USED}{r}="","",{WHEN}{r}-{L_WHEN}{p if i else r})', "0.00")
        c.formula(ws, f"{PER_DAY}{r}", f'=IF(OR({USED}{r}="",N({DAYS}{r})<=0),"",{USED}{r}/{DAYS}{r})', "0.0")
        c.formula(ws, f"{PRICE}{r}", f'=IF({has_topup},{PAID}{r}/{BOUGHT}{r},"")', '"R "0.00')

    c.number_validation(ws, f"{READING}{FIRST}:{BOUGHT}{LAST}")

    # ---- Summary -----------------------------------------------------------
    rng = lambda col: f"${col}${FIRST}:${col}${LAST}"
    latest = f"MAX({rng(WHEN)})"

    def since(col, days):
        return f'SUMIFS({rng(col)},{rng(WHEN)},">="&({latest}-{days}))'

    def row(r, key, f, fmt, bold=False):
        c.text(ws, f"B{r}", T[key], s.body_bold if bold else s.body)
        return c.formula(ws, f"{V}{r}", f, fmt, bold=bold)

    c.heading(ws, f"B{_ROW_SUM_HEAD}", T["summary_heading"])
    row(_ROW_PRICE_LATEST, "price_latest", f"={L_PRICE}{LAST}", '"R "0.00')
    row(_ROW_PRICE_RECENT, "price_recent",
        f'=IF({since(BOUGHT, RECENT_PRICE_DAYS)}=0,"",'
        f'SUMIFS({rng(PAID)},{rng(WHEN)},">="&({latest}-{RECENT_PRICE_DAYS}),{rng(BOUGHT)},">0")'
        f'/SUMIFS({rng(BOUGHT)},{rng(WHEN)},">="&({latest}-{RECENT_PRICE_DAYS}),{rng(PAID)},">0"))', '"R "0.00')
    row(_ROW_USE_RECENT, "use_recent",
        f'=IF(N({since(DAYS, RECENT_USE_DAYS)})<=0,"",{since(USED, RECENT_USE_DAYS)}/{since(DAYS, RECENT_USE_DAYS)})',
        "0.0")
    row(_ROW_USE_ALL, "use_all", f'=IF(SUM({rng(DAYS)})<=0,"",SUM({rng(USED)})/SUM({rng(DAYS)}))', "0.0")
    use, price = f"{V}{_ROW_USE_RECENT}", f"{V}{_ROW_PRICE_RECENT}"
    row(_ROW_ESTIMATE, "estimate",
        f'=IF(OR({use}="",{price}=""),"",{use}*{DAYS_PER_MONTH}*{price})', s.FMT_RAND, bold=True)
    c.note(ws, f"G{_ROW_ESTIMATE}", T["estimate_note"])
    ws.merge_cells(f"G{_ROW_ESTIMATE}:K{_ROW_ESTIMATE}")
    line_row = BUDGET["line_row"]["electricity"]
    row(_ROW_BUDGET, "budget", f"=N({BUDGET_SHEET}!$E${line_row})", s.FMT_RAND)
    est = f"{V}{_ROW_ESTIMATE}"
    row(_ROW_DIFF, "budget_diff", f'=IF({est}="","",{V}{_ROW_BUDGET}-{est})', s.FMT_RAND)
    nb = c.formula(ws, f"G{_ROW_DIFF}",
                   f'=IF({V}{_ROW_DIFF}="","",IF({V}{_ROW_DIFF}>=0,"{T["budget_note_over"]}","{T["budget_note_under"]}"))')
    nb.font = s.note
    ws.merge_cells(f"G{_ROW_DIFF}:K{_ROW_DIFF}")

    c.heading(ws, f"B{_ROW_LEFT_HEAD}", T["left_heading"])
    row(_ROW_LAST, "last_reading", f'=IF({L_WHEN}{LAST}="","",{L_WHEN}{LAST})', "d mmm yyyy hh:mm")
    c.formula(ws, f"G{_ROW_LAST}", f"={L_READ}{LAST}", "0.0")
    units = f"{V}{_ROW_UNITS_LEFT}"
    row(_ROW_UNITS_LEFT, "units_left",
        f'=IF({L_READ}{LAST}="","",{L_READ}{LAST}+({CUM}{LAST}-{L_CUM}{LAST}))', "0.0")
    row(_ROW_DAYS_LEFT, "days_left", f'=IF(OR({units}="",N({use})<=0),"",{units}/{use})', "0.0")
    row(_ROW_RUN_OUT, "run_out",
        f'=IF({V}{_ROW_DAYS_LEFT}="","",{L_WHEN}{LAST}+{V}{_ROW_DAYS_LEFT})', s.FMT_DATE_LONG, bold=True)

    s.protect(ws)
