"""Shared fixtures: build and recalculate each workbook once per test session.

Recalculation uses the `formulas` engine and takes a minute or two per file.
"""

import copy
from datetime import date

import formulas
import pytest

from generator.build import build_workbook, save
from generator.sample_data import EXAMPLE


def _convert(x):
    if type(x).__name__ == "Token":          # empty cell
        return None
    if isinstance(x, formulas.functions.XlError):
        return "#ERROR " + str(x)
    if isinstance(x, str):
        return str(x)
    if isinstance(x, (int, float)):
        return float(x)
    return repr(x)


def recalc(tmp_path_factory, data, name):
    path = save(build_workbook(data), tmp_path_factory.mktemp("wb") / name)
    solution = formulas.ExcelModel().loads(str(path)).finish().calculate()
    values = {}
    for key, ranges in solution.items():
        if ":" in key or "!" not in key:
            continue
        sheet, cell = key.rsplit("!", 1)
        sheet = sheet.split("]", 1)[1].strip("'")
        values[(sheet.upper(), cell.upper())] = _convert(ranges.value[0, 0])
    return values


# Example with the other method and extra payments, to exercise more of the debt plan.
SNOWBALL = copy.deepcopy(EXAMPLE)
SNOWBALL["debts"].update({"method": "Snowball", "extra": 500})
SNOWBALL["debts"]["lumps"].append({"what": "Bonus", "month": date(2027, 11, 1), "amount": 4000})


@pytest.fixture(scope="session")
def example(tmp_path_factory):
    return recalc(tmp_path_factory, EXAMPLE, "example.xlsx")


@pytest.fixture(scope="session")
def blank(tmp_path_factory):
    return recalc(tmp_path_factory, None, "blank.xlsx")


@pytest.fixture(scope="session")
def snowball(tmp_path_factory):
    return recalc(tmp_path_factory, SNOWBALL, "snowball.xlsx")


def cell(values, ref):
    sheet, addr = ref.split("!")
    return values[(sheet.upper(), addr.replace("$", "").upper())]


def is_error(v):
    return isinstance(v, str) and v.startswith("#")
