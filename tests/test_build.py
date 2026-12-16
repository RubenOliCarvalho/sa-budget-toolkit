"""Smoke tests: the workbook builds, saves and reopens."""

from openpyxl import load_workbook

from generator import VERSION
from generator.build import build_workbook, save
from generator.text_en import DISCLAIMER, START_HERE


def test_blank_workbook_builds_and_reopens(tmp_path):
    path = save(build_workbook(), tmp_path / "blank.xlsx")
    wb = load_workbook(path)
    assert wb.sheetnames[0] == START_HERE["sheet_name"]


def test_start_here_has_disclaimer_and_version(tmp_path):
    path = save(build_workbook(), tmp_path / "blank.xlsx")
    ws = load_workbook(path)[START_HERE["sheet_name"]]
    values = {c.value for row in ws.iter_rows() for c in row if c.value}
    assert DISCLAIMER in values
    assert VERSION in values


def test_file_is_small(tmp_path):
    path = save(build_workbook(), tmp_path / "blank.xlsx")
    assert path.stat().st_size < 1_000_000


def test_every_sheet_is_protected_without_password(tmp_path):
    path = save(build_workbook(), tmp_path / "blank.xlsx")
    for ws in load_workbook(path).worksheets:
        assert ws.protection.sheet, ws.title
        assert not ws.protection.password, ws.title
