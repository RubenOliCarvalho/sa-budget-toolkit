"""The 'Start here' tab: what the workbook does, how to start, colour key."""

from openpyxl.workbook import Workbook

from .. import VERSION, styles as s
from ..text_en import DISCLAIMER, PRIVACY, RENT_PLANNER_URL, SITE_URL, START_HERE as T


def build(wb: Workbook, data: dict | None = None) -> None:
    ws = wb.create_sheet(T["sheet_name"])
    ws.sheet_properties.tabColor = s.ACCENT
    ws.sheet_view.showGridLines = False
    ws.column_dimensions["A"].width = 3
    ws.column_dimensions["B"].width = 26
    ws.column_dimensions["C"].width = 70

    row = 2

    def put(text, font=s.body, col=2, merge=True):
        nonlocal row
        cell = ws.cell(row=row, column=col, value=text)
        cell.font = font
        cell.alignment = s.wrap
        if merge and col == 2:
            ws.merge_cells(start_row=row, start_column=2, end_row=row, end_column=3)
        row += 1
        return cell

    def gap():
        nonlocal row
        row += 1

    put(T["title"], s.title)
    put(T["subtitle"], s.subtitle)
    gap()

    put(T["what_heading"], s.heading)
    for line in T["what"]:
        put("•  " + line)
    gap()

    put(T["steps_heading"], s.heading)
    for i, step in enumerate(T["steps"], start=1):
        ws.cell(row=row, column=2, value=f"{i}.").font = s.body_bold
        ws.cell(row=row, column=2).alignment = s.wrap
        c = ws.cell(row=row, column=3, value=step)
        c.font = s.body
        c.alignment = s.wrap
        row += 1
    gap()

    put(T["key_heading"], s.heading)
    sample = ws.cell(row=row, column=2, value=T["key_input_sample"])
    sample.font, sample.fill, sample.border = s.input_font, s.input_fill, s.box
    ws.cell(row=row, column=3, value=T["key_input_text"]).font = s.body
    row += 1
    sample = ws.cell(row=row, column=2, value=T["key_formula_sample"])
    sample.font, sample.border = s.body, s.box
    ws.cell(row=row, column=3, value=T["key_formula_text"]).font = s.body
    row += 2

    put(T["rows_heading"], s.heading)
    put(T["rows_text"])
    put(T["sheets_text"], s.note)
    gap()

    put(T["privacy_heading"], s.heading)
    put(PRIVACY)
    gap()

    put(T["disclaimer_heading"], s.heading)
    c = put(DISCLAIMER, s.body_bold)
    c.fill = s.warn_fill
    gap()

    put(T["about_heading"], s.heading)
    for label, value in (
        (T["version_label"], VERSION),
        (T["site_label"], SITE_URL or T["site_pending"]),
        (T["licence_label"], T["licence_text"]),
    ):
        ws.cell(row=row, column=2, value=label).font = s.body_bold
        cell = ws.cell(row=row, column=3, value=value)
        cell.font = s.body
        if str(value).startswith("http"):
            cell.hyperlink = value
        row += 1
    ws.cell(row=row, column=2, value=T["rent_planner_label"]).font = s.body_bold
    link = ws.cell(row=row, column=3, value=T["rent_planner_text"] + RENT_PLANNER_URL)
    link.hyperlink = RENT_PLANNER_URL
    link.font = s.body
    link.alignment = s.wrap

    s.protect(ws)

    # Print setup: fit to one page wide, portrait.
    ws.page_setup.orientation = "portrait"
    ws.page_setup.fitToWidth = 1
    ws.page_setup.fitToHeight = 0
    ws.sheet_properties.pageSetUpPr.fitToPage = True
