"""The 'Budget' tab: the plan for this budget month.

Top: summary, where the money goes, transfers after payday.
Below: one block per group, default lines plus spare rows, each with a total.
"""

from openpyxl.formatting.rule import FormulaRule

from .. import styles as s
from ..text_en import BUDGET as T, FREQ_YEARLY, FREQUENCIES, GROUPS, SPARE_ROWS_PER_GROUP
from . import common as c
from .setup import N_ACCOUNTS, REF as SETUP

SHEET = T["sheet_name"]
HOUSING_GUIDE_PCT = 0.30

# Fixed rows at the top
_ROW_MONTH = 5
_ROW_DATES = 6
_ROW_SUM_HEAD = 8
_ROW_INCOME = 9
_ROW_PLANNED = 10
_ROW_LEFT = 11
_ROW_LEFT_PCT = 12
_ROW_CHECK = 13
_ROW_SPLIT_HEAD = 15
_ROW_SPLIT_COLS = 16
_ROW_SPLIT_FIRST = 17
_ROW_SPLIT_TOTAL = _ROW_SPLIT_FIRST + len(GROUPS)           # 25
_ROW_TR_HEAD = _ROW_SPLIT_TOTAL + 2                         # 27
_ROW_TR_COLS = _ROW_TR_HEAD + 1                             # 28
_ROW_TR_FIRST = _ROW_TR_COLS + 1                            # 29 (accounts 2..6)
_ROW_TR_STAYS = _ROW_TR_FIRST + N_ACCOUNTS - 1              # 34
_ROW_LINES_HEAD = _ROW_TR_STAYS + 2                         # 36
_ROW_LINES_NOTE = _ROW_LINES_HEAD + 1
_ROW_FREQ_NOTE = _ROW_LINES_NOTE + 1
_ROW_LINES_COLS = _ROW_FREQ_NOTE + 1
_ROW_FIRST_GROUP = _ROW_LINES_COLS + 1

# Line columns
COL_LINE, COL_AMOUNT, COL_FREQ, COL_MONTHLY, COL_SAVE_IN, COL_NOTES = "B", "C", "D", "E", "F", "G"

REF = {
    "income": f"{SHEET}!$C${_ROW_INCOME}",
    "planned": f"{SHEET}!$C${_ROW_PLANNED}",
    "left": f"{SHEET}!$C${_ROW_LEFT}",
    "left_pct": f"{SHEET}!$C${_ROW_LEFT_PCT}",
    "check": f"{SHEET}!$C${_ROW_CHECK}",
    # filled in by build(): group key -> total cell, line key -> row, etc.
    "group_total": {},
    "group_total_abs": {},
    "split_pct": {},
    "line_row": {},
    "transfer": [],          # [(name cell, amount cell)] for accounts 2..6
    "stays": f"{SHEET}!$C${_ROW_TR_STAYS}",
    "lines_first": None,
    "lines_last": None,
}


def _write_line(ws, r, label, freq, note, values=None):
    v = values or {}
    c.input_cell(ws, f"{COL_LINE}{r}", v.get("label", label))
    c.input_cell(ws, f"{COL_AMOUNT}{r}", v.get("amount"), s.FMT_RAND)
    c.input_cell(ws, f"{COL_FREQ}{r}", v.get("freq", freq))
    c.formula(
        ws, f"{COL_MONTHLY}{r}",
        f'=IF({COL_AMOUNT}{r}="","",IF({COL_FREQ}{r}="{FREQ_YEARLY}",{COL_AMOUNT}{r}/12,{COL_AMOUNT}{r}))',
        s.FMT_RAND,
    )
    c.input_cell(ws, f"{COL_SAVE_IN}{r}", v.get("save_in"))
    c.input_cell(ws, f"{COL_NOTES}{r}", v.get("note", note))


def build(wb, data=None):
    data = data or {}
    line_values = data.get("lines", {})
    extra = data.get("extra", {})

    ws = c.new_sheet(
        wb, SHEET, T["title"], T["subtitle"],
        {"A": 3, "B": 38, "C": 15, "D": 13, "E": 15, "F": 20, "G": 48},
    )
    ws.sheet_properties.tabColor = s.ACCENT

    # Month
    c.text(ws, f"B{_ROW_MONTH}", T["month_label"], s.body_bold)
    c.formula(ws, f"C{_ROW_MONTH}", f'=IF({SETUP["month_name"]}="","",{SETUP["month_name"]})',
              s.FMT_MONTH, bold=True)
    c.text(ws, f"B{_ROW_DATES}", T["dates_label"])
    c.formula(ws, f"C{_ROW_DATES}", f'=IF({SETUP["start"]}="","",{SETUP["start"]})', s.FMT_DATE_LONG)
    c.formula(ws, f"D{_ROW_DATES}", f'=IF({SETUP["end"]}="","",{SETUP["end"]})', s.FMT_DATE_LONG)

    # ---- Lines first, so we know the total cells -------------------------
    c.heading(ws, f"B{_ROW_LINES_HEAD}", T["lines_heading"])
    c.note(ws, f"B{_ROW_LINES_NOTE}", T["lines_note"])
    c.note(ws, f"B{_ROW_FREQ_NOTE}", T["freq_help"])
    for ref in (f"B{_ROW_LINES_NOTE}", f"B{_ROW_FREQ_NOTE}"):
        ws.merge_cells(f"{ref}:G{ref[1:]}")
        ws.row_dimensions[int(ref[1:])].height = 30
    for col, key in zip("BCDEFG", ("col_line", "col_amount", "col_freq", "col_monthly", "col_save_in", "col_notes")):
        cell = c.text(ws, f"{col}{_ROW_LINES_COLS}", T[key], s.body_bold)
        cell.border = s.box
        cell.fill = s.total_fill

    r = _ROW_FIRST_GROUP
    first_line = None
    for group in GROUPS:
        # group heading band
        for col in "BCDEFG":
            ws[f"{col}{r}"].fill = s.group_fill
        c.text(ws, f"B{r}", group["name"], s.body_bold)
        r += 1
        start = r
        for key, label, freq, note in group["lines"]:
            _write_line(ws, r, label, freq, note, line_values.get(key))
            REF["line_row"][key] = r
            r += 1
        spares = extra.get(group["key"], [])
        for i in range(SPARE_ROWS_PER_GROUP):
            _write_line(ws, r, None, None, None, spares[i] if i < len(spares) else None)
            r += 1
        end = r - 1
        first_line = first_line or start
        # total row
        c.text(ws, f"B{r}", T["group_total"].format(name=group["name"].lower()), s.body_bold)
        c.formula(ws, f"E{r}", f"=SUM(E{start}:E{end})", s.FMT_RAND, bold=True)
        for col in "BCDEFG":
            ws[f"{col}{r}"].fill = s.total_fill
            ws[f"{col}{r}"].border = s.total_border
        REF["group_total"][group["key"]] = f"E{r}"
        REF["group_total_abs"][group["key"]] = f"{SHEET}!$E${r}"
        r += 2
    last_line = r - 3
    REF["lines_first"], REF["lines_last"] = first_line, last_line

    amount_rng = f"{COL_AMOUNT}{first_line}:{COL_AMOUNT}{last_line}"
    freq_rng = f"{COL_FREQ}{first_line}:{COL_FREQ}{last_line}"
    save_rng = f"{COL_SAVE_IN}{first_line}:{COL_SAVE_IN}{last_line}"
    c.number_validation(ws, amount_rng)
    c.list_validation(ws, freq_rng, FREQUENCIES)
    c.list_validation(ws, save_rng, SETUP["accounts_range"])

    # ---- Summary -----------------------------------------------------------
    c.heading(ws, f"B{_ROW_SUM_HEAD}", T["summary_heading"])
    totals = ",".join(REF["group_total"][g["key"]] for g in GROUPS)
    rows = [
        (_ROW_INCOME, T["income"], f"={SETUP['total_income']}", s.FMT_RAND),
        (_ROW_PLANNED, T["planned"], f"=SUM({totals})", s.FMT_RAND),
        (_ROW_LEFT, T["left"], f"=C{_ROW_INCOME}-C{_ROW_PLANNED}", s.FMT_RAND),
        (_ROW_LEFT_PCT, T["left_pct"], f'=IF(C{_ROW_INCOME}=0,"",C{_ROW_LEFT}/C{_ROW_INCOME})', s.FMT_PCT),
    ]
    for row, label, f, fmt in rows:
        c.text(ws, f"B{row}", label, s.body_bold if row == _ROW_LEFT else s.body)
        c.formula(ws, f"C{row}", f, fmt, bold=row == _ROW_LEFT)
    c.text(ws, f"B{_ROW_CHECK}", T["check"])
    c.formula(
        ws, f"C{_ROW_CHECK}",
        f'=IF(C{_ROW_INCOME}=0,"{T["check_no_income"]}",'
        f'IF(C{_ROW_LEFT}<0,"{T["check_over"]}",'
        f'IF(C{_ROW_LEFT_PCT}<{SETUP["buffer_warn"]},"{T["check_low"]}","{T["check_ok"]}")))',
        bold=True,
    )
    ws.conditional_formatting.add(
        f"C{_ROW_CHECK}",
        FormulaRule(formula=[f'$C${_ROW_CHECK}<>"{T["check_ok"]}"'], fill=s.alert_fill),
    )

    # ---- Where the money goes ---------------------------------------------
    c.heading(ws, f"B{_ROW_SPLIT_HEAD}", T["split_heading"])
    for col, key in zip("BCDE", ("split_group", "split_amount", "split_pct", "split_guide")):
        c.text(ws, f"{col}{_ROW_SPLIT_COLS}", T[key], s.body_bold).fill = s.total_fill
    for i, group in enumerate(GROUPS):
        row = _ROW_SPLIT_FIRST + i
        c.text(ws, f"B{row}", group["name"])
        c.formula(ws, f"C{row}", f"={REF['group_total'][group['key']]}", s.FMT_RAND)
        c.formula(ws, f"D{row}", f'=IF($C${_ROW_INCOME}=0,"",C{row}/$C${_ROW_INCOME})', s.FMT_PCT)
        REF["split_pct"][group["key"]] = f"{SHEET}!$D${row}"
        if group["guide"]:
            c.text(ws, f"E{row}", group["guide"], s.note)  # no wrap: overflows into F:G
        if group["key"] == "housing":
            ws.conditional_formatting.add(
                f"D{row}",
                FormulaRule(formula=[f'AND(ISNUMBER(D{row}),D{row}>{HOUSING_GUIDE_PCT})'], fill=s.warn_fill),
            )
    tr = _ROW_SPLIT_TOTAL
    c.text(ws, f"B{tr}", T["split_total"], s.body_bold)
    c.formula(ws, f"C{tr}", f"=SUM(C{_ROW_SPLIT_FIRST}:C{tr - 1})", s.FMT_RAND, bold=True)
    c.formula(ws, f"D{tr}", f'=IF($C${_ROW_INCOME}=0,"",C{tr}/$C${_ROW_INCOME})', s.FMT_PCT, bold=True)
    for col in "BCD":
        ws[f"{col}{tr}"].border = s.total_border

    # ---- Transfers after payday --------------------------------------------
    c.heading(ws, f"B{_ROW_TR_HEAD}", T["transfers_heading"])
    c.text(ws, f"B{_ROW_TR_COLS}", T["transfers_account"], s.body_bold).fill = s.total_fill
    c.text(ws, f"C{_ROW_TR_COLS}", T["transfers_amount"], s.body_bold).fill = s.total_fill
    monthly_rng = f"$E${first_line}:$E${last_line}"
    save_abs = f"${COL_SAVE_IN}${first_line}:${COL_SAVE_IN}${last_line}"
    REF["transfer"] = []
    for i in range(1, N_ACCOUNTS):
        row = _ROW_TR_FIRST + i - 1
        acc = SETUP["accounts"][i]
        c.formula(ws, f"B{row}", f'=IF({acc}="","",{acc})')
        c.formula(ws, f"C{row}", f'=IF(B{row}="","",SUMIFS({monthly_rng},{save_abs},B{row}))', s.FMT_RAND)
        REF["transfer"].append((f"{SHEET}!$B${row}", f"{SHEET}!$C${row}"))
    main = SETUP["accounts"][0]
    c.formula(
        ws, f"B{_ROW_TR_STAYS}",
        f'="{T["transfers_stays"]}: "&IF({main}="","{T["transfers_main_fallback"]}",{main})', bold=True,
    )
    c.formula(
        ws, f"C{_ROW_TR_STAYS}",
        f"=C{_ROW_INCOME}-SUM(C{_ROW_TR_FIRST}:C{_ROW_TR_STAYS - 1})", s.FMT_RAND, bold=True,
    )
    for col in "BC":
        ws[f"{col}{_ROW_TR_STAYS}"].border = s.total_border

    ws.page_setup.orientation = "landscape"
    ws.page_setup.fitToWidth = 1
    ws.page_setup.fitToHeight = 0
    ws.sheet_properties.pageSetUpPr.fitToPage = True
    ws.print_title_rows = f"{_ROW_LINES_COLS}:{_ROW_LINES_COLS}"

    s.protect(ws)
