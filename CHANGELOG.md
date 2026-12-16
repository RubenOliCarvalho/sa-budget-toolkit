# Changelog

All notable changes to this project are recorded here.
The format follows [Keep a Changelog](https://keepachangelog.com/en/1.1.0/),
and the project uses [semantic versioning](https://semver.org/).

## [Unreleased]

## [0.1.0] - 2026-12-16

First release.

### Added
- Project skeleton: generator package, licences, README, CI workflow.
- Generator writes `dist/sa-budget-toolkit-blank.xlsx` with a "Start here" tab.
- "Start here" links to the companion rent planner.
- Sheets are protected without a password, so formulas are not typed over by accident.
- Setup tab: payday, net salary, other income, budget month dates, 6 named accounts, buffer warning level.
- Budget tab: 8 groups of renamable South African default lines with 10 spare rows each;
  monthly, yearly or once-off amounts; "Save in" account per line.
- Budget summary: money left after the plan (amount and %), a check with warnings,
  where the money goes by group, and the transfers to make the day after payday.
- Example workbook for a fictional person (`sa-budget-toolkit-example.xlsx`).
- Formula tests that recalculate both workbooks and compare with an independent Python model.
- Log tab: one row per purchase or payment (date, what, group, amount, paid from), with a
  "Transfer between my accounts" choice that is not counted as spending.
- Month tab: planned, spent, remaining and % used per group for any budget month,
  with warnings when a group is used faster than the month is going or goes over plan,
  and the projected money left at month end.
- Closed months: record what was actually left; Setup carries it into the next month's income.
- Debts tab: up to 8 debts with rate, payment and monthly fee; avalanche (default), snowball or
  own order, with a note explaining the method in use; extra monthly payment and lump sums;
  a 20-year month-by-month projection with payoff month and interest and fees per debt,
  the debt-free month, and a check against the Debt group in the Budget.
- Savings tab: emergency fund target in months of essential costs, months covered, progress and
  expected date; sinking funds with the amount to save per month.
- Tests check the debt plan against an independent Python simulation (avalanche and snowball,
  with extra payments and lump sums).
- Electricity tab: meter readings and top-ups; units used and units a day between readings
  (top-ups added back, gaps spread over the days); price per unit from receipts; monthly cost
  estimate against the Budget line; units left, days left and run-out date.
- Reference tab: 2026/27 figures (UIF, medical tax credit, retirement and tax-free savings limits,
  two-pot minimum) with tax year, source and check status; NCA maximum interest rates from the
  repo rate; a calendar of yearly increases. Figures live in `reference/sa_figures_2026_27.yaml`.
- The test suite can recalculate the workbooks in LibreOffice (headless) and in Microsoft Excel,
  including Excel with South African separators. GitHub Actions now also runs the tests in LibreOffice.
- `TESTING.md`: how to run each engine, and a manual checklist for Google Sheets (web and Android).
- Website in `docs/` (GitHub Pages): what the workbook does, a screenshot tour, why use it,
  how to start, Google Sheets steps, questions, and bug reports through GitHub Issues.
  No cookies or analytics.
- `tools/screenshots.py` takes the website's screenshots from the example workbook in Excel.
- GitHub issue forms for bugs and ideas, and a release workflow that builds the workbooks and
  attaches them to a GitHub release when a version tag is pushed.
- "Start here" links to the website.

### Fixed
- Conditional highlights (low buffer, housing over 30%, month pace, debts check) were invisible
  in Excel because the fill colour was stored in the wrong field.
- Dropdowns that list account names ("Save in" on Budget, "Paid from" on Log) didn't work in
  Google Sheets: the range was stored with a leading "=".
- Google Sheets instructions now say to use the United Kingdom locale, and that Sheets doesn't
  keep the sheet protection.

[Unreleased]: https://github.com/RubenOliCarvalho/sa-budget-toolkit/compare/v0.1.0...HEAD
[0.1.0]: https://github.com/RubenOliCarvalho/sa-budget-toolkit/releases/tag/v0.1.0
