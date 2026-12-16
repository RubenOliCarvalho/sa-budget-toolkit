"""Electricity and Reference: recalculated workbook results against independent checks."""

import math
from datetime import datetime

from generator.sample_data import EXAMPLE
from generator.sheets import electricity as el, reference
from generator.sheets.reference import load_figures

from .conftest import cell

EXCEL_EPOCH = datetime(1899, 12, 30)


def serial(dt):
    return (dt - EXCEL_EPOCH).total_seconds() / 86400


def electricity_model(rows):
    """Units used and days between consecutive readings, with top-ups in between added back."""
    out = []                       # (row index, used, days)
    last = None                    # (reading, when)
    bought_since = 0.0
    for i, e in enumerate(rows):
        when = datetime.combine(e["date"], e.get("time") or datetime.min.time())
        bought_since += e.get("bought", 0) or 0
        if e.get("reading") is not None:
            if last:
                used = last[0] + bought_since - e["reading"]
                out.append((i, used, (when - last[1]).total_seconds() / 86400))
            last = (e["reading"], when)
            bought_since = 0.0
    return out, last, bought_since


def test_units_used_and_days_per_reading(example):
    rows = EXAMPLE["electricity"]
    expected, _, _ = electricity_model(rows)
    for i, used, days in expected:
        assert math.isclose(cell(example, el.REF["used"][i]), used, abs_tol=1e-6), i
        assert math.isclose(cell(example, el.REF["days"][i]), days, abs_tol=1e-6), i
        assert math.isclose(cell(example, el.REF["per_day"][i]), used / days, abs_tol=1e-6), i
    # rows without a reading, and the first reading, have no result
    assert cell(example, el.REF["used"][0]) == ""
    assert cell(example, el.REF["used"][5]) == ""      # top-up only


def test_topup_between_readings_and_gap(example):
    # 27 Dec 32.3, top-up of 101.2, 28 Dec 127.1  ->  6.4 units in a day
    assert math.isclose(cell(example, el.REF["used"][6]), 6.4, abs_tol=1e-6)
    # 29 Dec 121.2 to 3 Jan 90.7: 30.5 units over 5 days
    assert math.isclose(cell(example, el.REF["days"][8]), 5)
    assert math.isclose(cell(example, el.REF["per_day"][8]), 6.1, abs_tol=1e-6)
    # top-up loaded before the reading on 5 Jan: 84.5 + 86.7 - 165.4 = 5.8
    assert math.isclose(cell(example, el.REF["used"][10]), 5.8, abs_tol=1e-6)


def test_price_per_unit_from_receipts(example):
    tops = [e for e in EXAMPLE["electricity"] if e.get("paid")]
    assert math.isclose(cell(example, el.REF["price_latest"]), tops[-1]["paid"] / tops[-1]["bought"])
    avg = sum(t["paid"] for t in tops) / sum(t["bought"] for t in tops)
    assert math.isclose(cell(example, el.REF["price_recent"]), avg)


def test_summary_estimate_and_run_out(example):
    rows = EXAMPLE["electricity"]
    expected, last, bought_since = electricity_model(rows)
    per_day = sum(u for _, u, _ in expected) / sum(d for _, _, d in expected)
    assert math.isclose(cell(example, el.REF["use_all"]), per_day)
    assert math.isclose(cell(example, el.REF["use_recent"]), per_day)   # all readings are within 30 days
    price = cell(example, el.REF["price_recent"])
    assert math.isclose(cell(example, el.REF["estimate"]), per_day * el.DAYS_PER_MONTH * price)
    budget = EXAMPLE["lines"]["electricity"]["amount"]
    assert math.isclose(cell(example, el.REF["diff"]), budget - per_day * el.DAYS_PER_MONTH * price)
    assert cell(example, el.REF["diff"]) > 0          # the example budget is higher than use
    units = last[0] + bought_since
    assert math.isclose(cell(example, el.REF["units_left"]), units)
    assert math.isclose(cell(example, el.REF["days_left"]), units / per_day)
    assert math.isclose(cell(example, el.REF["run_out"]), serial(last[1]) + units / per_day)


def test_blank_electricity_is_empty(blank):
    for key in ("price_latest", "price_recent", "use_recent", "use_all", "estimate", "diff",
                "last_when", "units_left", "days_left", "run_out"):
        assert cell(blank, el.REF[key]) in ("", None), key


def test_reference_figures_come_from_yaml(example):
    fig = load_figures()
    for f in fig["figures"]:
        assert math.isclose(cell(example, reference.REF["figure"][f["key"]]), f["value"]), f["key"]
    repo = fig["repo_rate"]["value"]
    for cap, ref in zip(fig["nca_caps"]["per_year"], reference.REF["nca_max"]):
        assert math.isclose(cell(example, ref), repo + cap["margin"]), cap["label"]


def test_reference_figures_have_sources():
    fig = load_figures()
    for f in fig["figures"]:
        assert f["source"] and f["period"] and f["status"] in ("official", "secondary"), f["key"]
