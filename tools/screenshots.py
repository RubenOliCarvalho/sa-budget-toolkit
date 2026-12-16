"""Take screenshots of the example workbook's tabs in Microsoft Excel, for the website.

Usage: python tools/screenshots.py
Writes docs/img/<tab>.webp. Needs Windows, Excel, pywin32 and Pillow.
The Month tab is shown as on 10 January 2027, part-way through the example month.
"""

import copy
import sys
import tempfile
import time
from datetime import date
from pathlib import Path

import win32com.client
from PIL import Image, ImageChops

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT))

from generator.build import build_workbook, save  # noqa: E402
from generator.sample_data import EXAMPLE  # noqa: E402

OUT = ROOT / "docs" / "img"
SCALE = 2          # render at twice the on-screen size, for sharp text
MAX_WIDTH = 1200   # pixels, after scaling
QUALITY = 82      # WebP quality: small files for mobile data

# (file name, sheet, range)
SHOTS = [
    ("budget-summary", "Budget", "A1:G35"),
    ("budget-lines", "Budget", "A36:G72"),
    ("month", "Month", "A1:H32"),
    ("log", "Log", "A1:G32"),
    ("debts", "Debts", "A1:K33"),
    ("savings", "Savings", "A1:G38"),
    ("electricity", "Electricity", "A1:K47"),
    ("setup", "Setup", "A1:D33"),
]


def trim(img, pad=28):
    """Crop away empty white space around the content."""
    bg = Image.new("RGB", img.size, (255, 255, 255))
    box = ImageChops.difference(img, bg).convert("L").point(lambda v: 255 if v > 12 else 0).getbbox()
    if not box:
        return img
    l, t, r, b = box
    return img.crop((max(0, l - pad), max(0, t - pad), min(img.width, r + pad), min(img.height, b + pad)))


def main():
    data = copy.deepcopy(EXAMPLE)
    data["today"] = date(2027, 1, 10)
    tmp = Path(tempfile.mkdtemp())
    path = save(build_workbook(data), tmp / "screens.xlsx")
    OUT.mkdir(parents=True, exist_ok=True)

    xl = win32com.client.DispatchEx("Excel.Application")
    xl.Visible = True          # CopyPicture needs a rendered window
    xl.DisplayAlerts = False
    try:
        wb = xl.Workbooks.Open(str(path))
        xl.CalculateFull()
        for name, sheet, rng in SHOTS:
            ws = wb.Worksheets(sheet)
            ws.Unprotect()   # throwaway copy: protection blocks the temporary chart
            ws.Activate()
            xl.ActiveWindow.DisplayGridlines = False
            r = ws.Range(rng)
            r.CopyPicture(Appearance=1, Format=-4147)        # as on screen, vector picture
            time.sleep(0.5)
            chart_obj = ws.ChartObjects().Add(0, 0, r.Width * SCALE, r.Height * SCALE)
            chart = chart_obj.Chart
            chart_obj.Activate()
            chart.ChartArea.Format.Line.Visible = False
            chart.Paste()
            shape = chart.Shapes(chart.Shapes.Count)
            shape.Width, shape.Height = r.Width * SCALE, r.Height * SCALE
            png = OUT / f"{name}.png"
            chart.Export(str(png), "PNG")
            chart_obj.Delete()
            img = trim(Image.open(png).convert("RGB"))
            if img.width > MAX_WIDTH:
                img = img.resize((MAX_WIDTH, round(img.height * MAX_WIDTH / img.width)), Image.LANCZOS)
            webp = png.with_suffix(".webp")
            img.save(webp, "WEBP", quality=QUALITY, method=6)
            png.unlink()
            print(f"{webp.relative_to(ROOT)}  {img.width}x{img.height}  {webp.stat().st_size // 1024} KB")
        wb.Close(SaveChanges=False)
    finally:
        xl.Quit()


if __name__ == "__main__":
    main()
