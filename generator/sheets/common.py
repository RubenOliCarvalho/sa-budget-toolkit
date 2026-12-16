"""Small layout helpers shared by the tab modules."""

from openpyxl.styles import Protection
from openpyxl.worksheet.datavalidation import DataValidation

from .. import styles as s


def new_sheet(wb, name, title, subtitle, widths):
    """Create a sheet with a title block. widths: {column letter: width}."""
    ws = wb.create_sheet(name)
    ws.sheet_view.showGridLines = False
    for col, width in widths.items():
        ws.column_dimensions[col].width = width
    ws.cell(row=2, column=2, value=title).font = s.title
    ws.cell(row=3, column=2, value=subtitle).font = s.subtitle
    return ws


def text(ws, ref, value, font=None, wrap=False):
    c = ws[ref]
    c.value = value
    c.font = font or s.body
    if wrap:
        c.alignment = s.wrap
    return c


def heading(ws, ref, value):
    return text(ws, ref, value, s.heading)


def note(ws, ref, value):
    c = text(ws, ref, value, s.note)
    c.alignment = s.wrap
    return c


def input_cell(ws, ref, value=None, fmt=None):
    """A cell the user types in: blue text, pale fill, unlocked."""
    c = ws[ref]
    if value is not None and value != "":
        c.value = value
    s.unlock(c)
    if fmt:
        c.number_format = fmt
    return c


def formula(ws, ref, value, fmt=None, bold=False):
    c = ws[ref]
    c.value = value
    c.font = s.body_bold if bold else s.body
    c.protection = Protection(locked=True)
    if fmt:
        c.number_format = fmt
    return c


def list_validation(ws, cells, source, prompt=None):
    """Dropdown. source is a range like 'Setup!$C$22:$C$27' or a list of strings."""
    if isinstance(source, list):
        formula1 = '"' + ",".join(source) + '"'
    else:
        formula1 = source          # no leading "=": Google Sheets rejects it
    dv = DataValidation(type="list", formula1=formula1, allow_blank=True)
    dv.showErrorMessage = True
    if prompt:
        dv.prompt = prompt
        dv.showInputMessage = True
    ws.add_data_validation(dv)
    for part in cells.split():
        dv.add(part)
    return dv


def number_validation(ws, cells, kind="decimal", minimum=0, maximum=None):
    if maximum is None:
        dv = DataValidation(type=kind, operator="greaterThanOrEqual", formula1=str(minimum))
    else:
        dv = DataValidation(type=kind, operator="between", formula1=str(minimum), formula2=str(maximum))
    dv.allow_blank = True
    dv.showErrorMessage = True
    ws.add_data_validation(dv)
    for part in cells.split():   # space-separated ranges allowed
        dv.add(part)
    return dv
