"""Build the workbooks into dist/.

Usage (from the repo root):
    .venv\\Scripts\\python -m generator.build
"""

from __future__ import annotations

import sys
from pathlib import Path

from openpyxl import Workbook

from . import VERSION
from .sample_data import EXAMPLE
from .sheets import (budget, debts, electricity, month, reference, savings, setup,
                     spending_log, start_here)

ROOT = Path(__file__).resolve().parent.parent
DIST = ROOT / "dist"

# Tabs in workbook order. Each module exposes build(wb, data).
SHEETS = [start_here, setup, budget, month, spending_log, debts, savings, electricity, reference]

BLANK = "sa-budget-toolkit-blank.xlsx"
EXAMPLE_FILE = "sa-budget-toolkit-example.xlsx"


def build_workbook(data: dict | None = None) -> Workbook:
    wb = Workbook()
    wb.remove(wb.active)  # start with no sheets; each module adds its own
    for module in SHEETS:
        module.build(wb, data)
    wb.active = 0
    props = wb.properties
    props.title = "SA Budget Toolkit"
    props.creator = "SA Budget Toolkit"
    props.lastModifiedBy = "SA Budget Toolkit"
    props.version = VERSION
    return wb


def save(wb: Workbook, path: Path) -> Path:
    path.parent.mkdir(parents=True, exist_ok=True)
    try:
        wb.save(path)
    except PermissionError:
        sys.exit(f"Cannot write {path.name}: close it in Excel and try again.")
    return path


def main() -> None:
    for name, data in ((BLANK, None), (EXAMPLE_FILE, EXAMPLE)):
        out = save(build_workbook(data), DIST / name)
        print(f"Built {out.relative_to(ROOT)} (v{VERSION}, {out.stat().st_size:,} bytes)")


if __name__ == "__main__":
    main()
