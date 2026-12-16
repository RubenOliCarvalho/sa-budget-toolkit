"""Fictional example person for the example workbook.

Entirely made up: a salaried person renting a flat in a metro, on a hospital
plan, using minibus taxis, with one personal loan, one store card and
prepaid electricity, who supports family. Never put real data here.
"""

from datetime import date

MAIN, SAVINGS, EMERGENCY, GROCERIES = "Main account", "Savings pocket", "Emergency fund", "Groceries pocket"

EXAMPLE = {
    "setup": {
        "payday": 25,
        "net_salary": 25000,
        "other_income": [("Left over from last month", 350)],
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
