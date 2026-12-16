"""Recalculate a workbook in Microsoft Excel (Windows, via COM) and dump every cell value as JSON.

Usage: python tools/recalc_excel.py WORKBOOK.xlsx OUT.json [--en-za]

--en-za switches Excel to South African separators (decimal comma, space for
thousands) for the run, then restores the user's settings.
Needs Excel and pywin32. Errors are written as "#ERROR <code>".
"""

import json
import sys
from pathlib import Path

import pywintypes
import win32com.client

XL_ERRORS = {-2146826281: "#DIV/0!", -2146826246: "#N/A", -2146826259: "#NAME?", -2146826288: "#NULL!",
             -2146826252: "#NUM!", -2146826265: "#REF!", -2146826273: "#VALUE!"}


def col_name(n):
    s = ""
    while n:
        n, r = divmod(n - 1, 26)
        s = chr(65 + r) + s
    return s


def dump(path, en_za=False):
    xl = win32com.client.DispatchEx("Excel.Application")
    xl.Visible = False
    xl.DisplayAlerts = False
    saved = (xl.UseSystemSeparators, xl.DecimalSeparator, xl.ThousandsSeparator)
    out = {}
    try:
        if en_za:
            xl.UseSystemSeparators = False
            xl.DecimalSeparator = ","
            xl.ThousandsSeparator = " "
        wb = xl.Workbooks.Open(str(Path(path).resolve()), UpdateLinks=0, ReadOnly=True)
        xl.CalculateFull()
        for ws in wb.Worksheets:
            used = ws.UsedRange
            r0, c0 = used.Row, used.Column
            values = used.Value2
            if not isinstance(values, tuple):
                values = ((values,),)
            for i, row in enumerate(values):
                for j, v in enumerate(row):
                    if v is None:
                        continue
                    ref = f"{col_name(c0 + j)}{r0 + i}"
                    if isinstance(v, int) and v in XL_ERRORS:
                        v = "#ERROR " + XL_ERRORS[v]
                    out[f"{ws.Name.upper()}!{ref}"] = v
            # Value2 can't tell an error from a number reliably: ask Excel for error cells.
            try:
                errs = ws.UsedRange.SpecialCells(-4123, 16)   # formulas that return errors
                for area in errs.Areas:
                    for cell in area.Cells:
                        out[f"{ws.Name.upper()}!{cell.Address.replace('$', '')}"] = "#ERROR " + str(cell.Text)
            except pywintypes.com_error:
                pass                                          # no error cells
        wb.Close(SaveChanges=False)
    finally:
        xl.UseSystemSeparators, xl.DecimalSeparator, xl.ThousandsSeparator = saved
        xl.Quit()
    return out


if __name__ == "__main__":
    data = dump(sys.argv[1], en_za="--en-za" in sys.argv)
    Path(sys.argv[2]).write_text(json.dumps(data), encoding="utf-8")
    print(f"{len(data)} cells")
