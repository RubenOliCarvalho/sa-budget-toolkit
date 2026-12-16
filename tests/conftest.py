"""Shared fixtures: build and recalculate each workbook once per test session.

The recalculation engine is chosen with the RECALC_ENGINE environment variable:
  formulas     (default) the Python `formulas` package; a minute or two per file
  libreoffice  LibreOffice headless; set LO_PYTHON to a Python that can import uno
  excel        Microsoft Excel via COM (Windows only)
  excel-za     Excel with South African separators (decimal comma, space)
The same tests run against every engine.
"""

import copy
import json
import os
import subprocess
import sys
from pathlib import Path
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


ROOT = Path(__file__).resolve().parent.parent
ENGINE = os.environ.get("RECALC_ENGINE", "formulas")


def _external(path, engine):
    out = path.with_suffix(".json")
    if engine == "libreoffice":
        default_lo = "C:/Program Files/LibreOffice/program/python.exe" if os.name == "nt" else "/usr/bin/python3"
        cmd = [os.environ.get("LO_PYTHON", default_lo), str(ROOT / "tools" / "recalc_libreoffice.py")]
    else:
        cmd = [sys.executable, str(ROOT / "tools" / "recalc_excel.py")]
    cmd += [str(path), str(out)] + (["--en-za"] if engine == "excel-za" else [])
    subprocess.run(cmd, check=True, timeout=900)
    raw = json.loads(out.read_text(encoding="utf-8"))
    values = {}
    for key, v in raw.items():
        sheet, ref = key.rsplit("!", 1)
        if isinstance(v, (int, float)) and not isinstance(v, bool):
            v = float(v)
        values[(sheet.upper(), ref.upper())] = v
    return values


def recalc(tmp_path_factory, data, name):
    path = save(build_workbook(data), tmp_path_factory.mktemp("wb") / name)
    if ENGINE != "formulas":
        return _external(path, ENGINE)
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
    """Value of one cell; None for a cell with nothing in it."""
    sheet, addr = ref.split("!")
    return values.get((sheet.upper(), addr.replace("$", "").upper()))


def is_error(v):
    return isinstance(v, str) and v.startswith("#")
