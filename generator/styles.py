"""Colours, fonts and number formats shared by every tab.

Keep the palette small: the workbook must look the same in Excel,
Google Sheets and LibreOffice.
"""

from openpyxl.styles import Alignment, Border, Font, PatternFill, Side

# Colours (hex RGB, no '#')
INK = "1F2933"          # body text
MUTED = "616E7C"        # notes and help text
ACCENT = "0B6E4F"       # headings and tab colour
INPUT_INK = "1D4ED8"    # blue text = a cell you type in
INPUT_FILL = "EEF4FF"   # pale blue fill for input cells
FORMULA_FILL = "FFFFFF"
WARN_FILL = "FFF4E5"    # pale amber for notices and the disclaimer
RULE = "CBD2D9"         # thin borders

FONT_NAME = "Calibri"   # available in Excel; Sheets and LibreOffice substitute cleanly

# Number formats (locale-neutral in .xlsx; displayed with the user's separators)
FMT_RAND = '"R "#,##0.00'
FMT_PCT = "0.0%"
FMT_DATE = "yyyy-mm-dd"

# Fonts
title = Font(name=FONT_NAME, size=18, bold=True, color=ACCENT)
subtitle = Font(name=FONT_NAME, size=11, italic=True, color=MUTED)
heading = Font(name=FONT_NAME, size=13, bold=True, color=ACCENT)
body = Font(name=FONT_NAME, size=11, color=INK)
body_bold = Font(name=FONT_NAME, size=11, bold=True, color=INK)
note = Font(name=FONT_NAME, size=10, italic=True, color=MUTED)
input_font = Font(name=FONT_NAME, size=11, color=INPUT_INK)

# Fills
input_fill = PatternFill("solid", fgColor=INPUT_FILL)
formula_fill = PatternFill("solid", fgColor=FORMULA_FILL)
warn_fill = PatternFill("solid", fgColor=WARN_FILL)

# Borders
_thin = Side(style="thin", color=RULE)
box = Border(left=_thin, right=_thin, top=_thin, bottom=_thin)

# Alignment
wrap = Alignment(wrap_text=True, vertical="top")
wrap_center = Alignment(wrap_text=True, vertical="center")


def protect(ws) -> None:
    """Protect a sheet without a password (decision 11.6).

    Stops formulas being typed over by accident. Input cells must be
    unlocked with unlock(cell). Anyone can unprotect from the menu.
    """
    sp = ws.protection
    sp.sheet = True
    sp.selectLockedCells = False
    sp.selectUnlockedCells = False
    sp.formatColumns = False   # False = allowed: users may widen columns
    sp.formatRows = False
    sp.formatCells = True
    sp.insertRows = True       # True = blocked: inserting rows breaks totals
    sp.deleteRows = True
    sp.sort = True
    sp.autoFilter = True


def unlock(cell) -> None:
    """Mark a cell as an input: blue text, pale fill, unlocked."""
    from openpyxl.styles import Protection
    cell.font = input_font
    cell.fill = input_fill
    cell.border = box
    cell.protection = Protection(locked=False)

FMT_DATE_LONG = "d mmm yyyy"
FMT_MONTH = "mmmm yyyy"
FMT_DAY = "0"

group_fill = PatternFill("solid", fgColor="E6F2EE")   # pale green band for group headings
total_fill = PatternFill("solid", fgColor="F5F7FA")   # light grey for totals
alert_fill = PatternFill("solid", fgColor="FDE2E1")   # pale red for warnings
_rule_top = Side(style="thin", color=INK)
total_border = Border(top=_rule_top)


def cf_fill(hex_rgb):
    """Fill for conditional formatting. Excel reads a conditional fill's colour
    from the background colour, so set both start and end colours."""
    return PatternFill(fill_type="solid", start_color=hex_rgb, end_color=hex_rgb)


cf_alert = cf_fill("FDE2E1")
cf_warn = cf_fill(WARN_FILL)
