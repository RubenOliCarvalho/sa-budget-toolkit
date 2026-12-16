"""Fictional example person for the example workbook.

Entirely made up: a salaried person renting a flat in a metro, on a hospital
plan, using minibus taxis, with one personal loan, one store card and
prepaid electricity, who supports family. Never put real data here.
"""

from datetime import date

from .text_en import TRANSFER

MAIN, SAVINGS, EMERGENCY, GROCERIES = "Main account", "Savings pocket", "Emergency fund", "Groceries pocket"

EXAMPLE = {
    "setup": {
        "payday": 25,
        "net_salary": 25000,
        # December pay came early, so the January budget month starts on 23 Dec.
        "start": date(2026, 12, 23),
        "end": date(2027, 1, 24),
        "accounts": [MAIN, SAVINGS, EMERGENCY, GROCERIES, "", ""],
        "buffer_warn": 0.02,
    },
    "lines": {
        "rent": {"amount": 7400, "save_in": MAIN, "note": "Debit order on the 1st."},
        "home_ins": {"amount": 120, "save_in": MAIN},
        "electricity": {"amount": 700, "save_in": MAIN},
        "water": {"note": "Included in the rent."},
        "internet": {"amount": 449, "save_in": MAIN},
        "phone": {"amount": 299, "save_in": MAIN},
        "medical_aid": {"amount": 1650, "save_in": MAIN},
        "day_to_day": {"amount": 2400, "save_in": SAVINGS},
        "funeral": {"amount": 180, "save_in": MAIN, "label": "Funeral cover (own policy)"},
        "fares": {"amount": 1300, "save_in": MAIN},
        "ehailing": {"amount": 250, "save_in": MAIN},
        "family_support": {"amount": 1500, "save_in": MAIN, "note": "Sent to parents on payday."},
        "groceries": {"amount": 3200, "save_in": GROCERIES},
        "household": {"amount": 450, "save_in": GROCERIES},
        "eating_out": {"amount": 400, "save_in": MAIN},
        "clothing": {"amount": 300, "save_in": MAIN},
        "subscriptions": {"amount": 199, "save_in": MAIN},
        "bank_fees": {"amount": 75, "save_in": MAIN},
        "gifts": {"amount": 3600, "save_in": SAVINGS},
        "personal": {"amount": 600, "save_in": MAIN},
        "personal_loan": {"amount": 1480, "save_in": MAIN},
        "store_card": {"amount": 450, "save_in": MAIN},
        "emergency": {"amount": 1000, "save_in": EMERGENCY},
        "tfsa": {"amount": 500, "save_in": MAIN, "note": "Debit order to the TFSA provider."},
        "stokvel": {"amount": 400, "save_in": MAIN, "note": "Grocery stokvel, pays out in December."},
    },
    "extra": {
        "health": [
            {"label": "Funeral cover (parents)", "amount": 220, "freq": "Monthly", "save_in": MAIN},
        ],
    },
}


def _d(y, m, day):
    return date(y, m, day)


HOUSING, UTIL, HEALTH, TRANSPORT = "Housing", "Utilities and phone", "Health and insurance", "Transport"
FAMILY, LIVING, DEBT, SAVE = "Family and children", "Living costs", "Debt", "Savings"

_LOG = [
    (_d(2026, 12, 23), "Rent", HOUSING, 7400, MAIN),
    (_d(2026, 12, 23), "Home contents insurance", HOUSING, 120, MAIN),
    (_d(2026, 12, 23), "To groceries pocket", TRANSFER, 3650, MAIN),
    (_d(2026, 12, 23), "To savings pocket (yearly costs)", TRANSFER, 500, MAIN),
    (_d(2026, 12, 23), "Emergency fund", SAVE, 1000, MAIN),
    (_d(2026, 12, 23), "Sent to parents", FAMILY, 1500, MAIN),
    (_d(2026, 12, 24), "Supermarket, Christmas shop", LIVING, 1450, GROCERIES),
    (_d(2026, 12, 27), "Prepaid electricity", UTIL, 350, MAIN),
    (_d(2026, 12, 28), "Taxi fares, week 1", TRANSPORT, 300, MAIN),
    (_d(2026, 12, 30), "Phone contract", UTIL, 299, MAIN),
    (_d(2027, 1, 1), "Personal loan", DEBT, 1480, MAIN),
    (_d(2027, 1, 1), "Store card", DEBT, 450, MAIN),
    (_d(2027, 1, 1), "Hospital plan", HEALTH, 1650, MAIN),
    (_d(2027, 1, 1), "Funeral cover (own policy)", HEALTH, 180, MAIN),
    (_d(2027, 1, 1), "Funeral cover (parents)", HEALTH, 220, MAIN),
    (_d(2027, 1, 1), "Fibre", UTIL, 449, MAIN),
    (_d(2027, 1, 2), "Stokvel", SAVE, 400, MAIN),
    (_d(2027, 1, 2), "Tax-free savings", SAVE, 500, MAIN),
    (_d(2027, 1, 3), "Takeaways", LIVING, 180, MAIN),
    (_d(2027, 1, 4), "Taxi fares, week 2", TRANSPORT, 300, MAIN),
    (_d(2027, 1, 5), "Clothing sale", LIVING, 650, MAIN),
    (_d(2027, 1, 6), "Supermarket top-up", LIVING, 620, GROCERIES),
    (_d(2027, 1, 7), "Streaming", LIVING, 199, MAIN),
    (_d(2027, 1, 7), "Bank fees", LIVING, 75, MAIN),
    (_d(2027, 1, 9), "E-hailing", TRANSPORT, 95, MAIN),
    (_d(2027, 1, 10), "Refund: shirt returned", LIVING, -150, MAIN),
]

EXAMPLE["log"] = [
    {"date": d, "what": what, "group": group, "amount": amount, "from": acc}
    for d, what, group, amount, acc in _LOG
]

EXAMPLE["closed_months"] = [
    {"start": _d(2026, 10, 25), "end": _d(2026, 11, 24), "left": 410},
    {"start": _d(2026, 11, 25), "end": _d(2026, 12, 22), "left": 350,
     "note": "Carried into January."},
]

EXAMPLE["debts"] = {
    "method": "Avalanche",
    "extra": 0,
    "as_at": _d(2026, 12, 23),
    "list": [
        {"name": "Personal loan", "balance": 38000, "rate": 0.225, "payment": 1480, "fee": 69},
        {"name": "Store card", "balance": 6500, "rate": 0.21, "payment": 450, "fee": 45},
        {"name": "Loan from family", "balance": 5000, "rate": 0, "payment": 0, "fee": 0},
    ],
    "lumps": [
        {"what": "Tax refund", "month": _d(2027, 9, 1), "amount": 2500},
    ],
}

EXAMPLE["savings"] = {
    "months_target": 3,
    "ef_balance": 9500,
    "funds": [
        {"what": "Christmas and birthdays", "target": 3600, "due": _d(2027, 12, 1), "saved": 300},
        {"what": "Optometrist and dentist", "target": 2400, "due": _d(2027, 10, 1), "saved": 200},
        {"what": "New phone", "target": 4000, "due": _d(2027, 9, 1), "saved": 0},
    ],
}

# Prepaid electricity: daily readings at 07:00, a top-up between readings,
# a top-up loaded before a reading, and a gap of several days (away over New Year).
from datetime import time as _time  # noqa: E402

_AM = _time(7, 0)
EXAMPLE["electricity"] = [
    {"date": _d(2026, 12, 23), "time": _AM, "reading": 58.4},
    {"date": _d(2026, 12, 24), "time": _AM, "reading": 52.3},
    {"date": _d(2026, 12, 25), "time": _AM, "reading": 44.9},
    {"date": _d(2026, 12, 26), "time": _AM, "reading": 38.3},
    {"date": _d(2026, 12, 27), "time": _AM, "reading": 32.3},
    {"date": _d(2026, 12, 27), "time": _time(18, 30), "paid": 350, "bought": 101.2, "note": "Top-up at the shop"},
    {"date": _d(2026, 12, 28), "time": _AM, "reading": 127.1},
    {"date": _d(2026, 12, 29), "time": _AM, "reading": 121.2},
    {"date": _d(2027, 1, 3), "time": _AM, "reading": 90.7, "note": "Away 30 Dec to 2 Jan"},
    {"date": _d(2027, 1, 4), "time": _AM, "reading": 84.5},
    {"date": _d(2027, 1, 5), "time": _AM, "reading": 165.4, "paid": 300, "bought": 86.7,
     "note": "Top-up loaded, then read"},
    {"date": _d(2027, 1, 6), "time": _AM, "reading": 159.6},
    {"date": _d(2027, 1, 7), "time": _AM, "reading": 153.4},
]
