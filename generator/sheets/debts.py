"""The 'Debts' tab: debt list, payoff method, lump sums and a month-by-month projection.

Projection logic (per month, per debt in payoff order):
  owed   = balance before * (1 + rate/12) + fee        (0 once paid off)
  room   = MAX(0, owed - payment)                      (what the payment doesn't cover)
  pool   = available - SUM(MIN(owed, payment))         (extra + lump sum + freed payments)
  paid   = MIN(owed, payment) + MIN(room, MAX(0, pool - rooms of earlier debts))
  balance after = owed - paid
'available' = all monthly payments + extra payment + lump sums that month, so the
payment of a debt that is paid off rolls over to the next one.
"""

from openpyxl.formatting.rule import FormulaRule
from openpyxl.utils import get_column_letter as col_letter

from .. import styles as s
from ..text_en import DEBTS as T, METHOD_AVALANCHE, METHOD_OWN, METHOD_SNOWBALL, METHODS
from . import common as c
from .budget import REF as BUDGET

SHEET = T["sheet_name"]
N_DEBTS = 8
N_LUMPS = 6
N_MONTHS = 240

_ROW_SET_HEAD = 5
_ROW_METHOD = 6
_ROW_METHOD_NOW = 7
_ROW_EXTRA = 8
_ROW_AS_AT = 9
_ROW_WHY_HEAD = 11
_ROW_WHY_FIRST = 12
_ROW_LIST_HEAD = _ROW_WHY_FIRST + len(T["why"]) + 1     # 17
_ROW_LIST_NOTE = _ROW_LIST_HEAD + 1
_ROW_LIST_COLS = _ROW_LIST_NOTE + 1
DEBT_FIRST = _ROW_LIST_COLS + 1                         # 20
DEBT_LAST = DEBT_FIRST + N_DEBTS - 1
_ROW_LIST_TOTAL = DEBT_LAST + 1
_ROW_SUM_HEAD = _ROW_LIST_TOTAL + 2
_ROW_DEBT_FREE = _ROW_SUM_HEAD + 1
_ROW_COST = _ROW_DEBT_FREE + 1
_ROW_PAYING = _ROW_COST + 1
_ROW_IN_BUDGET = _ROW_PAYING + 1
_ROW_LUMP_HEAD = _ROW_IN_BUDGET + 2
_ROW_LUMP_NOTE = _ROW_LUMP_HEAD + 1
_ROW_LUMP_COLS = _ROW_LUMP_NOTE + 1
LUMP_FIRST = _ROW_LUMP_COLS + 1
LUMP_LAST = LUMP_FIRST + N_LUMPS - 1
_ROW_PROJ_HEAD = LUMP_LAST + 2
_ROW_PROJ_NOTE = _ROW_PROJ_HEAD + 1
# slot parameters
_ROW_SLOT = _ROW_PROJ_NOTE + 2
_ROW_P_NAME = _ROW_SLOT + 1
_ROW_P_BAL = _ROW_P_NAME + 1
_ROW_P_RATE = _ROW_P_BAL + 1
_ROW_P_PAY = _ROW_P_RATE + 1
_ROW_P_FEE = _ROW_P_PAY + 1
_ROW_P_MONTHS = _ROW_P_FEE + 1
_ROW_P_PAYOFF = _ROW_P_MONTHS + 1
_ROW_P_COST = _ROW_P_PAYOFF + 1
_ROW_BLOCKS = _ROW_P_COST + 2
_ROW_P_COLS = _ROW_BLOCKS + 1
ROW_M0 = _ROW_P_COLS + 1          # month 0: balances at start
ROW_M1 = ROW_M0 + 1
ROW_MLAST = ROW_M0 + N_MONTHS

# Debt list columns
C_NAME, C_BAL, C_RATE, C_PAY, C_FEE, C_OWN, C_PAYOFF, C_MONTHS, C_COST, C_RANK, C_KEY = "BCDEFGHIJKL"

# Projection columns: B month, C lump, D available, then 4 blocks of N_DEBTS
_FIRST_BLOCK_COL = 5


def _block_col(block, slot):
    """block 0 owed, 1 room, 2 paid, 3 balance; slot 0..N_DEBTS-1."""
    return col_letter(_FIRST_BLOCK_COL + block * N_DEBTS + slot)


REF = {
    "method": f"{SHEET}!$C${_ROW_METHOD}",
    "debt_free": f"{SHEET}!$C${_ROW_DEBT_FREE}",
    "total_cost": f"{SHEET}!$C${_ROW_COST}",
    "paying": f"{SHEET}!$C${_ROW_PAYING}",
    "payoff": [f"{SHEET}!${C_PAYOFF}${DEBT_FIRST + i}" for i in range(N_DEBTS)],
    "months": [f"{SHEET}!${C_MONTHS}${DEBT_FIRST + i}" for i in range(N_DEBTS)],
    "cost": [f"{SHEET}!${C_COST}${DEBT_FIRST + i}" for i in range(N_DEBTS)],
    "rank": [f"{SHEET}!${C_RANK}${DEBT_FIRST + i}" for i in range(N_DEBTS)],
}


def build(wb, data=None):
    d = (data or {}).get("debts", {})
    debts = d.get("list", [])
    lumps = d.get("lumps", [])

    widths = {"A": 3, "B": 30, "C": 15, "D": 15}
    for i in range(_FIRST_BLOCK_COL, _FIRST_BLOCK_COL + 4 * N_DEBTS):
        widths[col_letter(i)] = 14
    widths.update({"G": 12, "H": 14, "I": 9, "J": 15, "K": 8, "L": 10})
    ws = c.new_sheet(wb, SHEET, T["title"], T["subtitle"], widths)
    ws.sheet_properties.tabColor = s.ACCENT

    # ---- Settings ----------------------------------------------------------
    c.heading(ws, f"B{_ROW_SET_HEAD}", T["settings_heading"])
    c.text(ws, f"B{_ROW_METHOD}", T["method"], s.body_bold)
    c.input_cell(ws, f"C{_ROW_METHOD}", d.get("method", METHOD_AVALANCHE))
    c.list_validation(ws, f"C{_ROW_METHOD}", METHODS)
    m = f"$C${_ROW_METHOD}"
    now = T["method_now"]
    note = c.formula(
        ws, f"C{_ROW_METHOD_NOW}",
        f'=IF({m}="{METHOD_SNOWBALL}","{now[METHOD_SNOWBALL]}",'
        f'IF({m}="{METHOD_OWN}","{now[METHOD_OWN]}","{now[METHOD_AVALANCHE]}"))',
    )
    note.font = s.body_bold
    note.alignment = s.wrap
    note.fill = s.warn_fill
    ws.merge_cells(f"C{_ROW_METHOD_NOW}:K{_ROW_METHOD_NOW}")
    ws.row_dimensions[_ROW_METHOD_NOW].height = 30

    c.text(ws, f"B{_ROW_EXTRA}", T["extra"])
    c.input_cell(ws, f"C{_ROW_EXTRA}", d.get("extra"), s.FMT_RAND)
    c.note(ws, f"D{_ROW_EXTRA}", T["extra_note"])
    c.text(ws, f"B{_ROW_AS_AT}", T["as_at"])
    c.input_cell(ws, f"C{_ROW_AS_AT}", d.get("as_at"), s.FMT_DATE_LONG)
    c.note(ws, f"D{_ROW_AS_AT}", T["as_at_note"])
    c.number_validation(ws, f"C{_ROW_EXTRA}")
    for r in (_ROW_EXTRA, _ROW_AS_AT):
        ws.merge_cells(f"D{r}:K{r}")

    c.heading(ws, f"B{_ROW_WHY_HEAD}", T["why_heading"])
    for i, line in enumerate(T["why"]):
        r = _ROW_WHY_FIRST + i
        c.note(ws, f"B{r}", "•  " + line)
        ws.merge_cells(f"B{r}:K{r}")
        ws.row_dimensions[r].height = 30

    # ---- Debt list ---------------------------------------------------------
    c.heading(ws, f"B{_ROW_LIST_HEAD}", T["list_heading"])
    c.note(ws, f"B{_ROW_LIST_NOTE}", T["list_note"])
    ws.merge_cells(f"B{_ROW_LIST_NOTE}:K{_ROW_LIST_NOTE}")
    ws.row_dimensions[_ROW_LIST_NOTE].height = 30
    heads = [(C_NAME, "col_name"), (C_BAL, "col_balance"), (C_RATE, "col_rate"), (C_PAY, "col_payment"),
             (C_FEE, "col_fee"), (C_OWN, "col_own"), (C_PAYOFF, "col_payoff"), (C_MONTHS, "col_months"),
             (C_COST, "col_cost"), (C_RANK, "col_rank"), (C_KEY, "col_key")]
    for col, key in heads:
        cell = c.text(ws, f"{col}{_ROW_LIST_COLS}", T[key], s.note if key == "col_key" else s.body_bold)
        cell.fill = s.total_fill
        cell.alignment = s.wrap
    ws.row_dimensions[_ROW_LIST_COLS].height = 30

    keys = f"${C_KEY}${DEBT_FIRST}:${C_KEY}${DEBT_LAST}"
    payoff_row = f"${_block_col(0, 0)}${_ROW_P_PAYOFF}:${_block_col(0, N_DEBTS - 1)}${_ROW_P_PAYOFF}"
    months_row = f"${_block_col(0, 0)}${_ROW_P_MONTHS}:${_block_col(0, N_DEBTS - 1)}${_ROW_P_MONTHS}"
    cost_row = f"${_block_col(0, 0)}${_ROW_P_COST}:${_block_col(0, N_DEBTS - 1)}${_ROW_P_COST}"
    for i in range(N_DEBTS):
        r = DEBT_FIRST + i
        e = debts[i] if i < len(debts) else {}
        c.input_cell(ws, f"{C_NAME}{r}", e.get("name"))
        c.input_cell(ws, f"{C_BAL}{r}", e.get("balance"), s.FMT_RAND)
        c.input_cell(ws, f"{C_RATE}{r}", e.get("rate"), "0.00%")
        c.input_cell(ws, f"{C_PAY}{r}", e.get("payment"), s.FMT_RAND)
        c.input_cell(ws, f"{C_FEE}{r}", e.get("fee"), s.FMT_RAND)
        c.input_cell(ws, f"{C_OWN}{r}", e.get("own_order"), "0")
        # sort key: always ascending; blank when the row is not an active debt
        c.formula(
            ws, f"{C_KEY}{r}",
            f'=IF(OR({C_NAME}{r}="",N({C_BAL}{r})<=0),"",'
            f'IF({m}="{METHOD_SNOWBALL}",{C_BAL}{r},'
            f'IF({m}="{METHOD_OWN}",IF({C_OWN}{r}="",1000+{i + 1},{C_OWN}{r}),-N({C_RATE}{r}))))',
        ).font = s.note
        above = f"${C_KEY}${_ROW_LIST_COLS}:{C_KEY}{r - 1}"
        c.formula(
            ws, f"{C_RANK}{r}",
            f'=IF({C_KEY}{r}="","",COUNTIFS({keys},"<"&{C_KEY}{r})+COUNTIF({above},{C_KEY}{r})+1)',
            "0",
        )
        c.formula(ws, f"{C_PAYOFF}{r}", f'=IF({C_RANK}{r}="","",INDEX({payoff_row},1,{C_RANK}{r}))',
                  s.FMT_MONTH)
        c.formula(ws, f"{C_MONTHS}{r}", f'=IF({C_RANK}{r}="","",INDEX({months_row},1,{C_RANK}{r}))', "0")
        c.formula(ws, f"{C_COST}{r}", f'=IF({C_RANK}{r}="","",INDEX({cost_row},1,{C_RANK}{r}))', s.FMT_RAND)
    c.number_validation(ws, f"{C_BAL}{DEBT_FIRST}:{C_FEE}{DEBT_LAST}")
    c.number_validation(ws, f"{C_OWN}{DEBT_FIRST}:{C_OWN}{DEBT_LAST}", "whole", 1, 99)

    r = _ROW_LIST_TOTAL
    c.text(ws, f"B{r}", T["total"], s.body_bold)
    for col in (C_BAL, C_PAY, C_COST):
        c.formula(ws, f"{col}{r}", f"=SUM({col}{DEBT_FIRST}:{col}{DEBT_LAST})", s.FMT_RAND, bold=True)
    for col in "BCDEFGHIJK":
        ws[f"{col}{r}"].border = s.total_border

    # ---- Summary -----------------------------------------------------------
    first_slot, last_slot = _block_col(0, 0), _block_col(0, N_DEBTS - 1)
    n_active = f'COUNT({C_RANK}{DEBT_FIRST}:{C_RANK}{DEBT_LAST})'
    c.heading(ws, f"B{_ROW_SUM_HEAD}", T["summary_heading"])
    c.text(ws, f"B{_ROW_DEBT_FREE}", T["debt_free"], s.body_bold)
    c.formula(
        ws, f"C{_ROW_DEBT_FREE}",
        f'=IF({n_active}=0,"",IF(MAX({first_slot}{_ROW_P_MONTHS}:{last_slot}{_ROW_P_MONTHS})>={N_MONTHS},'
        f'"{T["not_paid"]}",EDATE($B${ROW_M0},MAX({first_slot}{_ROW_P_MONTHS}:{last_slot}{_ROW_P_MONTHS})+1)))',
        s.FMT_MONTH, bold=True,
    )
    c.text(ws, f"B{_ROW_COST}", T["total_cost"])
    c.formula(ws, f"C{_ROW_COST}",
              f'=IF(COUNTIF({C_COST}{DEBT_FIRST}:{C_COST}{DEBT_LAST},"{T["not_paid"]}")>0,"",'
              f'SUM({C_COST}{DEBT_FIRST}:{C_COST}{DEBT_LAST}))', s.FMT_RAND)
    c.text(ws, f"B{_ROW_PAYING}", T["paying"])
    pay_active = f"SUMIFS({C_PAY}{DEBT_FIRST}:{C_PAY}{DEBT_LAST},{C_RANK}{DEBT_FIRST}:{C_RANK}{DEBT_LAST},\">0\")"
    c.formula(ws, f"C{_ROW_PAYING}", f"={pay_active}+N(C{_ROW_EXTRA})", s.FMT_RAND)
    c.text(ws, f"B{_ROW_IN_BUDGET}", T["in_budget"])
    c.formula(ws, f"C{_ROW_IN_BUDGET}", f"={BUDGET['group_total_abs']['debt']}", s.FMT_RAND)
    chk = c.formula(
        ws, f"D{_ROW_IN_BUDGET}",
        f'=IF(ABS(C{_ROW_IN_BUDGET}-C{_ROW_PAYING})<0.01,"{T["budget_check_ok"]}","{T["budget_check_diff"]}")',
    )
    chk.font = s.note
    ws.conditional_formatting.add(
        f"D{_ROW_IN_BUDGET}",
        FormulaRule(formula=[f"ABS($C${_ROW_IN_BUDGET}-$C${_ROW_PAYING})>=0.01"], fill=s.warn_fill))

    # ---- Lump sums ---------------------------------------------------------
    c.heading(ws, f"B{_ROW_LUMP_HEAD}", T["lumps_heading"])
    c.note(ws, f"B{_ROW_LUMP_NOTE}", T["lumps_note"])
    for col, key in (("B", "col_lump_what"), ("C", "col_lump_month"), ("D", "col_lump_amount")):
        c.text(ws, f"{col}{_ROW_LUMP_COLS}", T[key], s.body_bold).fill = s.total_fill
    for i in range(N_LUMPS):
        r = LUMP_FIRST + i
        e = lumps[i] if i < len(lumps) else {}
        c.input_cell(ws, f"B{r}", e.get("what"))
        c.input_cell(ws, f"C{r}", e.get("month"), s.FMT_MONTH)
        c.input_cell(ws, f"D{r}", e.get("amount"), s.FMT_RAND)
    c.number_validation(ws, f"D{LUMP_FIRST}:D{LUMP_LAST}")
    lump_month = f"$C${LUMP_FIRST}:$C${LUMP_LAST}"
    lump_amt = f"$D${LUMP_FIRST}:$D${LUMP_LAST}"

    # ---- Projection: slot parameters --------------------------------------
    c.heading(ws, f"B{_ROW_PROJ_HEAD}", T["proj_heading"])
    c.note(ws, f"B{_ROW_PROJ_NOTE}", T["proj_note"])
    ranks = f"${C_RANK}${DEBT_FIRST}:${C_RANK}${DEBT_LAST}"

    def lookup(col):
        return f"INDEX(${col}${DEBT_FIRST}:${col}${DEBT_LAST},MATCH({{slot}},{ranks},0))"

    labels = [(_ROW_SLOT, "slot"), (_ROW_P_NAME, "p_name"), (_ROW_P_BAL, "p_balance"),
              (_ROW_P_RATE, "p_rate"), (_ROW_P_PAY, "p_payment"), (_ROW_P_FEE, "p_fee"),
              (_ROW_P_MONTHS, "p_months"), (_ROW_P_PAYOFF, "p_payoff"), (_ROW_P_COST, "p_cost")]
    for r, key in labels:
        c.text(ws, f"B{r}", T[key], s.body_bold if r == _ROW_SLOT else s.body)

    bal_first_row, bal_last_row = ROW_M1, ROW_MLAST
    for p in range(N_DEBTS):
        col = _block_col(0, p)
        bcol = _block_col(3, p)
        pcol = _block_col(2, p)
        slot = p + 1
        c.formula(ws, f"{col}{_ROW_SLOT}", slot, "0", bold=True)
        c.formula(ws, f"{col}{_ROW_P_NAME}", f'=IFERROR({lookup(C_NAME).format(slot=slot)},"")')
        for r, src, fmt in ((_ROW_P_BAL, C_BAL, s.FMT_RAND), (_ROW_P_RATE, C_RATE, "0.00%"),
                            (_ROW_P_PAY, C_PAY, s.FMT_RAND), (_ROW_P_FEE, C_FEE, s.FMT_RAND)):
            c.formula(ws, f"{col}{r}", f"=IFERROR(N({lookup(src).format(slot=slot)}),0)", fmt)
        active = f'{col}${_ROW_P_NAME}<>""'
        c.formula(ws, f"{col}{_ROW_P_MONTHS}",
                  f'=IF({active},COUNTIF({bcol}{bal_first_row}:{bcol}{bal_last_row},">0"),"")', "0")
        c.formula(ws, f"{col}{_ROW_P_PAYOFF}",
                  f'=IF({active},IF({col}{_ROW_P_MONTHS}>={N_MONTHS},"{T["not_paid"]}",'
                  f'EDATE($B${ROW_M0},{col}{_ROW_P_MONTHS}+1)),"")', s.FMT_MONTH)
        c.formula(ws, f"{col}{_ROW_P_COST}",
                  f'=IF({active},IF({col}{_ROW_P_MONTHS}>={N_MONTHS},"{T["not_paid"]}",'
                  f'SUM({pcol}{bal_first_row}:{pcol}{bal_last_row})-{col}{_ROW_P_BAL}),"")', s.FMT_RAND)

    # ---- Projection: month rows --------------------------------------------
    blocks = ("b_due", "b_room", "b_paid", "b_balance")
    for b, key in enumerate(blocks):
        cell = c.text(ws, f"{_block_col(b, 0)}{_ROW_BLOCKS}", T[key], s.body_bold)
        for p in range(N_DEBTS):
            ws[f"{_block_col(b, p)}{_ROW_BLOCKS}"].fill = s.group_fill
            h = c.formula(ws, f"{_block_col(b, p)}{_ROW_P_COLS}",
                          f'=IF({_block_col(0, p)}${_ROW_P_NAME}="","-",{_block_col(0, p)}${_ROW_P_NAME})')
            h.font = s.body_bold
            h.fill = s.total_fill
            h.alignment = s.wrap
    for col, key in (("B", "col_month"), ("C", "col_lump"), ("D", "col_available")):
        cell = c.text(ws, f"{col}{_ROW_P_COLS}", T[key], s.body_bold)
        cell.fill = s.total_fill
        cell.alignment = s.wrap
    ws.row_dimensions[_ROW_P_COLS].height = 30

    as_at = f"$C${_ROW_AS_AT}"
    c.formula(ws, f"B{ROW_M0}",
              f'=DATE(YEAR(IF({as_at}="",TODAY(),{as_at})),MONTH(IF({as_at}="",TODAY(),{as_at})),1)',
              s.FMT_MONTH)
    for p in range(N_DEBTS):
        c.formula(ws, f"{_block_col(3, p)}{ROW_M0}", f"={_block_col(0, p)}${_ROW_P_BAL}", s.FMT_RAND)

    budget_total = f"(SUM(${first_slot}${_ROW_P_PAY}:${last_slot}${_ROW_P_PAY})+N($C${_ROW_EXTRA}))"
    due_rng = "{a}{r}:{b}{r}"
    for t in range(1, N_MONTHS + 1):
        r = ROW_M0 + t
        c.formula(ws, f"B{r}", f"=EDATE($B${ROW_M0},{t})", s.FMT_MONTH)
        c.formula(ws, f"C{r}",
                  f'=SUMIFS({lump_amt},{lump_month},">="&B{r},{lump_month},"<"&EDATE(B{r},1))', s.FMT_RAND)
        c.formula(ws, f"D{r}", f"={budget_total}+C{r}", s.FMT_RAND)
        dues = due_rng.format(a=_block_col(0, 0), b=_block_col(0, N_DEBTS - 1), r=r)
        rooms = due_rng.format(a=_block_col(1, 0), b=_block_col(1, N_DEBTS - 1), r=r)
        pool = f"(D{r}-(SUM({dues})-SUM({rooms})))"
        for p in range(N_DEBTS):
            due, room, paid, bal = (_block_col(b, p) for b in range(4))
            par = _block_col(0, p)
            rate, pay, fee = f"{par}${_ROW_P_RATE}", f"{par}${_ROW_P_PAY}", f"{par}${_ROW_P_FEE}"
            c.formula(ws, f"{due}{r}",
                      f"=IF({bal}{r - 1}<=0,0,{bal}{r - 1}*(1+{rate}/12)+{fee})", s.FMT_RAND)
            c.formula(ws, f"{room}{r}", f"=MAX(0,{due}{r}-{pay})", s.FMT_RAND)
            earlier = "0" if p == 0 else f"SUM({_block_col(1, 0)}{r}:{_block_col(1, p - 1)}{r})"
            c.formula(ws, f"{paid}{r}",
                      f"=MIN({due}{r},{pay})+MIN({room}{r},MAX(0,{pool}-{earlier}))", s.FMT_RAND)
            c.formula(ws, f"{bal}{r}", f"=IF({due}{r}-{paid}{r}<0.005,0,{due}{r}-{paid}{r})", s.FMT_RAND)

    s.protect(ws)
