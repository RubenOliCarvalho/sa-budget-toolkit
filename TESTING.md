# Testing

The workbooks are generated, so most testing is automatic. The same test suite
recalculates both workbooks and checks them against independent Python models.
It can run on four engines:

| Engine | Where it runs | Command |
|---|---|---|
| `formulas` (Python) | Everywhere, default | `python -m pytest` |
| LibreOffice | GitHub Actions (every push); locally if installed | `RECALC_ENGINE=libreoffice python -m pytest` |
| Microsoft Excel | Windows with Excel | `RECALC_ENGINE=excel python -m pytest` |
| Excel, South African separators | Windows with Excel | `RECALC_ENGINE=excel-za python -m pytest` |

On Windows PowerShell, set the variable first: `$env:RECALC_ENGINE = "excel-za"`.
The `excel-za` run switches Excel to a decimal comma and a space for thousands,
then puts the user's settings back.

Google Sheets can't be automated without a Google account, so it is checked by
hand before each release, using the checklist below.

## Manual checklist (about 10 minutes)

Use `sa-budget-toolkit-example.xlsx` from the latest build. Expected values
are for the example; small rounding differences (a cent) are fine.

### Google Sheets on the web

1. Go to sheets.google.com, then **File → Import → Upload** the example file
   and choose **Replace spreadsheet** (or open it from Google Drive and choose
   **Open with Google Sheets**).
2. **File → Settings → Locale: United Kingdom** (South Africa isn't offered). Reload the page.
3. Check that no cell shows `#ERROR!`, `#REF!`, `#N/A`, `#VALUE!` or `#DIV/0!`
   on any tab.
4. **Budget:** money left after the plan **R 1,728.00** (6.8%); Check says
   **OK**. Transfers: Savings pocket R 500, Emergency fund R 1,000,
   Groceries pocket R 3,650; Stays in Main account R 20,200.
5. **Setup:** Carried over from last month **R 350.00**.
6. **Month:** Living costs spent so far **R 3,024.00**; projected money left
   **R 1,728.00**.
7. **Debts:** Debt-free in **October 2029**; interest and fees about
   **R 17,124.08**. Change Method to **Snowball**: the order changes and the
   note under Method changes. Set it back to Avalanche.
8. **Savings:** essential costs **R 21,722.00**; **56** months to the target.
9. **Electricity:** price per unit (90 days) about **R 3.46**; units a day
   about **6.2**; estimated cost about **R 651**; runs out around
   **1 Feb 2027**.
10. Dropdowns work: a "Save in" cell on Budget lists the account names from
    Setup; a Group cell on Log lists the 8 groups and the transfer option.
11. Known limit: Google Sheets doesn't import sheet protection, so formula
    cells can be typed over. Check that "Start here" and the website say so.
12. Type `1234.5` in an empty Amount cell on Budget: it shows **R 1,234.50**.
    Clear it again.

### Google Sheets on Android (optional)

The workbook is designed for desktop use; the phone app is not a supported target. Check only that it opens without errors.

1. Open the converted spreadsheet in the Google Sheets app.
2. Repeat steps 3, 4, 10 and 11 above.
3. Add a row on **Log** (date, what, group, amount): Month → Spent so far
   for that group goes up.
4. Note anything that is hard to read or tap on a phone screen.

### Excel with South African settings (optional, by hand)

The `excel-za` engine covers calculation. By hand, check display and typing:
amounts show as `R 1 728,00`, and typing `1234,5` into a blue Amount cell works.

### LibreOffice (optional, by hand)

The LibreOffice engine covers calculation. By hand, open the example in
LibreOffice Calc and check that dropdowns, colours and protection behave as
in Excel.

## Results

Record each release's results in the release notes: date, app and version,
device, and anything that failed.
