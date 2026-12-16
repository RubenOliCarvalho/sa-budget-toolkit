"""Debts and Savings: recalculated workbook results against independent Python models."""

import math
from datetime import date

import pytest

from generator.sample_data import EXAMPLE
from generator.sheets import debts, savings

from .conftest import SNOWBALL, cell, is_error
from .debt_model import simulate

EXCEL_EPOCH = date(1899, 12, 30)


def month_index(d, as_at):
    return (d.year - as_at.year) * 12 + d.month - as_at.month


def lumps_by_month(plan):
    out = {}
    for lump in plan.get("lumps", []):
        t = month_index(lump["month"], plan["as_at"])
        out[t] = out.get(t, 0) + lump["amount"]
    return out


def serial_to_month(serial):
    d = date.fromordinal(EXCEL_EPOCH.toordinal() + int(serial))
    return d.year, d.month


def check_plan(values, plan):
    expected = simulate(plan["list"], plan["method"], plan.get("extra", 0), lumps_by_month(plan))
    names = [d["name"] for d in plan["list"]]
    as_at = plan["as_at"]
    for i, name in enumerate(names):
        rank = cell(values, debts.REF["rank"][i])
        assert rank == expected.order.index(name) + 1, name
        months = expected.months[name]
        assert cell(values, debts.REF["months"][i]) == months, name
        y, m = serial_to_month(cell(values, debts.REF["payoff"][i]))
        total = as_at.year * 12 + as_at.month - 1 + months + 1
        assert (y, m) == (total // 12, total % 12 + 1), name
        assert math.isclose(cell(values, debts.REF["cost"][i]), expected.cost[name], abs_tol=0.01), name
    last = max(expected.months.values())
    total = as_at.year * 12 + as_at.month - 1 + last + 1
    assert serial_to_month(cell(values, debts.REF["debt_free"])) == (total // 12, total % 12 + 1)
    assert math.isclose(cell(values, debts.REF["total_cost"]), sum(expected.cost.values()), abs_tol=0.01)
    return expected


def test_example_avalanche_matches_model(example):
    expected = check_plan(example, EXAMPLE["debts"])
    assert expected.order == ["Personal loan", "Store card", "Loan from family"]


def test_snowball_with_extra_and_lumps_matches_model(snowball):
    expected = check_plan(snowball, SNOWBALL["debts"])
    assert expected.order[0] == "Loan from family"   # smallest balance first


def test_extra_payment_pays_off_sooner(example, snowball):
    assert cell(snowball, debts.REF["debt_free"]) < cell(example, debts.REF["debt_free"])


def test_debt_payments_match_budget(example):
    assert cell(example, debts.REF["paying"]) == 1930


def test_never_paid_off_is_flagged():
    r = simulate([{"name": "Loan", "balance": 10000, "rate": 0.24, "payment": 150, "fee": 69}])
    assert r.months["Loan"] == 240 and r.cost["Loan"] is None


def test_example_emergency_fund(example):
    sv = EXAMPLE["savings"]
    essential = cell(example, savings.REF["essential"])
    assert essential > 0
    assert math.isclose(cell(example, savings.REF["target"]), essential * sv["months_target"])
    assert math.isclose(cell(example, savings.REF["covered"]), sv["ef_balance"] / essential)
    monthly = EXAMPLE["lines"]["emergency"]["amount"]
    assert cell(example, savings.REF["to_go"]) == math.ceil((essential * 3 - sv["ef_balance"]) / monthly)


def test_example_sinking_funds(example):
    start = EXAMPLE["setup"]["start"]
    for i, f in enumerate(EXAMPLE["savings"]["funds"]):
        months = max(1, month_index(f["due"], start))
        assert cell(example, savings.REF["months_left"][i]) == months
        assert math.isclose(cell(example, savings.REF["per_month"][i]), (f["target"] - f["saved"]) / months)


@pytest.mark.parametrize("name", ["example", "blank", "snowball"])
def test_no_errors(name, request):
    values = request.getfixturevalue(name)
    assert not {k: v for k, v in values.items() if is_error(v)}


def test_blank_debts_and_savings_are_empty(blank):
    assert cell(blank, debts.REF["debt_free"]) == ""
    assert cell(blank, debts.REF["payoff"][0]) == ""
    assert cell(blank, savings.REF["covered"]) == ""
    assert cell(blank, savings.REF["sf_total"]) == 0
