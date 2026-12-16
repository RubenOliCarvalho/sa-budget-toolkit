# Changelog

All notable changes to this project are recorded here.
The format follows [Keep a Changelog](https://keepachangelog.com/en/1.1.0/),
and the project uses [semantic versioning](https://semver.org/).

## [Unreleased]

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
