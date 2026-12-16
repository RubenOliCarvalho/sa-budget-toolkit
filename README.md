# SA Budget Toolkit

A free Excel budget workbook for salaried South Africans. Plan each rand of
your pay on payday, see the money left after the plan, and track your debts,
savings and prepaid electricity.

- Works in Microsoft Excel, LibreOffice and Google Sheets. Designed for use on a computer.
- No macros, no external links. Works offline.
- Your numbers never leave your device.

> **A planning tool, not financial advice.** Check figures with SARS, your bank
> and your providers.

**Status:** in development, heading for v0.1.0. Not ready for use yet.

## Download

Website: https://rubenolicarvalho.github.io/sa-budget-toolkit/

The workbooks are attached to each [GitHub release](https://github.com/RubenOliCarvalho/sa-budget-toolkit/releases).

## Building the workbook

The workbooks are generated from Python code, so every change is reviewable.

```sh
py -m venv .venv
.venv\Scripts\python -m pip install -r requirements.txt
.venv\Scripts\python -m generator.build
```

The output goes to `dist/`. Close the workbook in Excel before rebuilding:
an open file is locked.

Run the tests with:

```sh
.venv\Scripts\python -m pytest
```

The tests recalculate both workbooks and check the results against independent
Python models. They can run in LibreOffice and Microsoft Excel too, and there is
a manual checklist for Google Sheets: see [TESTING.md](TESTING.md).

## Project layout

```
generator/        Python code that builds the workbooks
  build.py        entry point
  styles.py       colours, fonts, number formats
  text_en.py      all user-facing text (English)
  sheets/         one module per tab
  sample_data.py  fictional example person
reference/        SA tax figures and limits, with sources
tests/            build and formula tests
tools/            recalculate a workbook in Excel or LibreOffice
docs/             website (GitHub Pages; images made by tools/screenshots.py)
dist/             build output (git-ignored)
```

## Licence

- Generator code: [MIT](LICENSE)
- Workbooks, website and documentation: [CC BY 4.0](LICENSE-CONTENT.md)
