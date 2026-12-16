"""The 'Setup' tab: pay, other income, budget month dates, accounts, settings.

Other tabs refer to cells here through REF, so keep REF in step with the layout.
"""

from .. import styles as s
from ..text_en import SETUP as T
from . import common as c

SHEET = T["sheet_name"]
N_OTHER_INCOME = 4
N_ACCOUNTS = 6

# Layout (row numbers). Column B = labels, C = values, D = notes.
_ROW_PAY = 5
_ROW_PAYDAY = 6
_ROW_SALARY = 7
_ROW_CARRY = 8
_ROW_OTHER_HEAD = 10
_ROW_OTHER_FIRST = 11
_ROW_TOTAL = _ROW_OTHER_FIRST + N_OTHER_INCOME
_ROW_MONTH_HEAD = _ROW_TOTAL + 2
_ROW_START = _ROW_MONTH_HEAD + 1
_ROW_END = _ROW_START + 1
_ROW_NAME = _ROW_END + 1
_ROW_DAYS = _ROW_NAME + 1
_ROW_ACC_HEAD = _ROW_DAYS + 2
_ROW_ACC_FIRST = _ROW_ACC_HEAD + 1
_ROW_SET_HEAD = _ROW_ACC_FIRST + N_ACCOUNTS + 1
_ROW_BUFFER = _ROW_SET_HEAD + 1


def _abs(row, col="C"):
    return f"{SHEET}!${col}${row}"


REF = {
    "payday": _abs(_ROW_PAYDAY),
    "net_salary": _abs(_ROW_SALARY),
    "carry": _abs(_ROW_CARRY),
    "total_income": _abs(_ROW_TOTAL),
    "start": _abs(_ROW_START),
    "end": _abs(_ROW_END),
    "month_name": _abs(_ROW_NAME),
    "accounts": [_abs(_ROW_ACC_FIRST + i) for i in range(N_ACCOUNTS)],
    "accounts_range": f"{SHEET}!$C${_ROW_ACC_FIRST}:$C${_ROW_ACC_FIRST + N_ACCOUNTS - 1}",
    "buffer_warn": _abs(_ROW_BUFFER),
}


def build(wb, data=None):
    setup = (data or {}).get("setup", {})
    ws = c.new_sheet(wb, SHEET, T["title"], T["subtitle"], {"A": 3, "B": 30, "C": 22, "D": 70})
    ws.sheet_properties.tabColor = s.ACCENT

    # Pay
    c.heading(ws, f"B{_ROW_PAY}", T["pay_heading"])
    c.text(ws, f"B{_ROW_PAYDAY}", T["payday"])
    c.input_cell(ws, f"C{_ROW_PAYDAY}", setup.get("payday", 25), s.FMT_DAY)
    c.note(ws, f"D{_ROW_PAYDAY}", T["payday_note"])
    c.number_validation(ws, f"C{_ROW_PAYDAY}", "whole", 1, 31)

    c.text(ws, f"B{_ROW_SALARY}", T["net_salary"])
    c.input_cell(ws, f"C{_ROW_SALARY}", setup.get("net_salary"), s.FMT_RAND)
    c.note(ws, f"D{_ROW_SALARY}", T["net_salary_note"])

    from .month import REF as MONTH  # late import: Month refers back to Setup
    c.text(ws, f"B{_ROW_CARRY}", T["carry"])
    c.formula(
        ws, f"C{_ROW_CARRY}",
        f'=IF(C{_ROW_START}="",0,SUMIFS({MONTH["closed_left"]},{MONTH["closed_end"]},C{_ROW_START}-1))',
        s.FMT_RAND,
    )
    c.note(ws, f"D{_ROW_CARRY}", T["carry_note"])

    c.text(ws, f"B{_ROW_OTHER_HEAD}", T["other_income_heading"], s.body_bold)
    c.note(ws, f"D{_ROW_OTHER_HEAD}", T["other_income_note"])
    other = setup.get("other_income", [])
    for i in range(N_OTHER_INCOME):
        r = _ROW_OTHER_FIRST + i
        name, amount = other[i] if i < len(other) else (None, None)
        c.input_cell(ws, f"B{r}", name)
        c.input_cell(ws, f"C{r}", amount, s.FMT_RAND)
    amounts = f"C{_ROW_OTHER_FIRST}:C{_ROW_TOTAL - 1}"
    c.number_validation(ws, f"C{_ROW_SALARY} {amounts}")

    c.text(ws, f"B{_ROW_TOTAL}", T["total_income"], s.body_bold)
    tot = c.formula(ws, f"C{_ROW_TOTAL}", f"=SUM(C{_ROW_SALARY}:C{_ROW_CARRY},{amounts})", s.FMT_RAND, bold=True)
    tot.border = s.total_border
    ws[f"B{_ROW_TOTAL}"].border = s.total_border

    # Budget month
    c.heading(ws, f"B{_ROW_MONTH_HEAD}", T["month_heading"])
    c.text(ws, f"B{_ROW_START}", T["month_start"])
    c.input_cell(ws, f"C{_ROW_START}", setup.get("start"), s.FMT_DATE_LONG)
    c.note(ws, f"D{_ROW_START}", T["month_start_note"])
    c.text(ws, f"B{_ROW_END}", T["month_end"])
    c.input_cell(ws, f"C{_ROW_END}", setup.get("end"), s.FMT_DATE_LONG)
    c.note(ws, f"D{_ROW_END}", T["month_end_note"])
    c.text(ws, f"B{_ROW_NAME}", T["month_name"])
    c.formula(ws, f"C{_ROW_NAME}", f'=IF(C{_ROW_END}="","",C{_ROW_END})', s.FMT_MONTH, bold=True)
    c.note(ws, f"D{_ROW_NAME}", T["month_name_note"])
    c.text(ws, f"B{_ROW_DAYS}", T["month_days"])
    c.formula(
        ws, f"C{_ROW_DAYS}",
        f'=IF(OR(C{_ROW_START}="",C{_ROW_END}=""),"",C{_ROW_END}-C{_ROW_START}+1)', s.FMT_DAY,
    )

    # Accounts
    c.heading(ws, f"B{_ROW_ACC_HEAD}", T["accounts_heading"])
    c.note(ws, f"D{_ROW_ACC_HEAD}", T["accounts_note"])
    names = setup.get("accounts", T["default_accounts"])
    for i in range(N_ACCOUNTS):
        r = _ROW_ACC_FIRST + i
        label = T["account_main_label"] if i == 0 else T["account_label"].format(n=i + 1)
        c.text(ws, f"B{r}", label)
        c.input_cell(ws, f"C{r}", names[i] if i < len(names) else None)

    # Settings
    c.heading(ws, f"B{_ROW_SET_HEAD}", T["settings_heading"])
    c.text(ws, f"B{_ROW_BUFFER}", T["buffer_warn"])
    c.input_cell(ws, f"C{_ROW_BUFFER}", setup.get("buffer_warn", 0.02), s.FMT_PCT)
    c.note(ws, f"D{_ROW_BUFFER}", T["buffer_warn_note"])
    c.number_validation(ws, f"C{_ROW_BUFFER}", "decimal", 0, 1)

    s.protect(ws)
