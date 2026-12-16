"""Budget and Month: recalculated workbook results against an independent model.

The expected numbers come from an independent Python model of the same rules,
built straight from the sample data (not from the workbook).
"""

import math
from datetime import timedelta

from generator.sample_data import EXAMPLE
from generator.sheets import budget, month, setup
from generator.text_en import BUDGET as T, FREQ_YEARLY, GROUPS, TRANSFER

from .conftest import cell


# ---- independent model -------------------------------------------------------

def model(data):
    setup = data["setup"]
    day_before = setup["start"] - timedelta(days=1)
    carry = sum(m["left"] for m in data.get("closed_months", []) if m["end"] == day_before)
    income = setup["net_salary"] + carry + sum(a for _, a in setup.get("other_income", []))
    defaults = {key: freq for g in GROUPS for key, _, freq, _ in g["lines"]}
    lines = []  # (group, monthly, save_in)
    for g in GROUPS:
        for key, _, _, _ in g["lines"]:
            v = data["lines"].get(key, {})
            if "amount" in v:
                freq = v.get("freq", defaults[key])
                lines.append((g["key"], v["amount"] / 12 if freq == FREQ_YEARLY else v["amount"], v.get("save_in")))
        for v in data.get("extra", {}).get(g["key"], []):
            freq = v.get("freq")
            lines.append((g["key"], v["amount"] / 12 if freq == FREQ_YEARLY else v["amount"], v.get("save_in")))
    planned = sum(m for _, m, _ in lines)
    by_group = {g["key"]: sum(m for k, m, _ in lines if k == g["key"]) for g in GROUPS}
    accounts = setup["accounts"]
    transfers = {a: sum(m for _, m, s in lines if s == a) for a in accounts[1:] if a}
    start, end = setup["start"], setup["end"]
    in_month = [e for e in data.get("log", []) if start <= e["date"] <= end]
    spent = {g["key"]: sum(e["amount"] for e in in_month if e["group"] == g["name"]) for g in GROUPS}
    return {
        "carry": carry,
        "spent": spent,
        "logged_transfers": sum(e["amount"] for e in in_month if e["group"] == TRANSFER),
        "projected": income - sum(max(by_group[k], spent[k]) for k in by_group),
        "income": income,
        "planned": planned,
        "left": income - planned,
        "by_group": by_group,
        "transfers": transfers,
        "stays": income - sum(transfers.values()),
    }


# ---- example workbook --------------------------------------------------------

def test_example_summary_matches_model(example):
    m = model(EXAMPLE)
    assert math.isclose(cell(example, budget.REF["income"]), m["income"])
    assert math.isclose(cell(example, budget.REF["planned"]), m["planned"])
    assert math.isclose(cell(example, budget.REF["left"]), m["left"])
    assert math.isclose(cell(example, budget.REF["left_pct"]), m["left"] / m["income"])
    assert cell(example, budget.REF["check"]) == T["check_ok"]


def test_example_split_matches_model(example):
    m = model(EXAMPLE)
    for key, amount in m["by_group"].items():
        assert math.isclose(cell(example, budget.REF["split_pct"][key]), amount / m["income"]), key


def test_example_transfers_match_model(example):
    m = model(EXAMPLE)
    found = {}
    for name_ref, amount_ref in budget.REF["transfer"]:
        name = cell(example, name_ref)
        if name:
            found[name] = cell(example, amount_ref)
    assert found.keys() == m["transfers"].keys()
    for name, amount in m["transfers"].items():
        assert math.isclose(found[name], amount), name
    assert math.isclose(cell(example, budget.REF["stays"]), m["stays"])


def test_example_has_sensible_buffer_and_housing(example):
    m = model(EXAMPLE)
    assert 0.02 <= m["left"] / m["income"] <= 0.10
    assert cell(example, budget.REF["split_pct"]["housing"]) <= budget.HOUSING_GUIDE_PCT


def test_example_carries_last_month(example):
    m = model(EXAMPLE)
    assert m["carry"] == 350
    assert math.isclose(cell(example, setup.REF["carry"]), m["carry"])


def test_example_month_matches_model(example):
    m = model(EXAMPLE)
    for key, amount in m["spent"].items():
        assert math.isclose(cell(example, month.REF["spent"][key]), amount), key
    assert math.isclose(cell(example, month.REF["transfers"]), m["logged_transfers"])
    assert math.isclose(cell(example, month.REF["projected_left"]), m["projected"])


def test_example_closed_month_spent_excludes_transfers(example):
    # The two closed months have no log entries; the current month is not closed.
    assert cell(example, month.REF["closed_spent"][0]) == 0
    assert cell(example, month.REF["closed_spent"][2]) == ""


# ---- blank workbook -----------------------------------------------------------

def test_blank_shows_sensible_blanks(blank):
    assert cell(blank, budget.REF["planned"]) == 0
    assert cell(blank, budget.REF["left_pct"]) == ""
    assert cell(blank, budget.REF["check"]) == T["check_no_income"]
    assert cell(blank, setup.REF["carry"]) == 0
    assert cell(blank, month.REF["total_spent"]) == 0
    assert cell(blank, month.REF["projected_left"]) == 0
