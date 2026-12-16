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


def test_conditional_formats_have_a_visible_fill(tmp_path):
    """Excel takes a conditional fill's colour from bgColor; without it the highlight is invisible."""
    from generator.sample_data import EXAMPLE
    path = save(build_workbook(EXAMPLE), tmp_path / "example.xlsx")
    found = 0
    for ws in load_workbook(path).worksheets:
        for cf in ws.conditional_formatting:
            for rule in cf.rules:
                fill = rule.dxf.fill
                assert fill is not None and fill.bgColor.rgb not in (None, "00000000"), (ws.title, cf.sqref)
                found += 1
    assert found >= 6


def test_dropdowns_are_valid_for_google_sheets(tmp_path):
    """Range dropdowns must be stored without a leading '=' (Google Sheets drops them otherwise),
    and every dropdown must point at a real range or a quoted list."""
    path = save(build_workbook(), tmp_path / "blank.xlsx")
    wb = load_workbook(path)
    lists = 0
    for ws in wb.worksheets:
        for dv in ws.data_validations.dataValidation:
            if dv.type != "list":
                continue
            lists += 1
            f = dv.formula1
            assert not f.startswith("="), (ws.title, f)
            if not f.startswith('"'):
                sheet, rng = f.split("!")
                assert sheet in wb.sheetnames, (ws.title, f)
    assert lists >= 5
