"""All user-facing text, in English.

Keep every label, note and instruction here so the workbook can be
translated later. Avoid amounts in text: amounts go stale.
"""

APP_NAME = "SA Budget Toolkit"

DISCLAIMER = (
    "A planning tool, not financial advice. "
    "Check figures with SARS, your bank and your providers."
)

PRIVACY = (
    "Works offline. No macros, no external links. "
    "Your numbers never leave your device."
)

SITE_URL = ""  # set once the GitHub Pages address is decided

# Companion app: works out PAYE from gross pay and how much rent is affordable.
RENT_PLANNER_URL = "https://rubenolicarvalho.github.io/rent-planner/"

START_HERE = {
    "sheet_name": "Start here",
    "title": APP_NAME,
    "subtitle": "Plan where each rand of your next pay goes, on payday.",
    "what_heading": "What this workbook does",
    "what": [
        "Plans your pay from payday to payday, not by calendar month.",
        "Shows the money left after the plan, as an amount and a % of income.",
        "Tells you what to transfer to each account the day after payday.",
        "Tracks spending against the plan, and shows your debt-free date.",
        "Works out the real price of your prepaid electricity from your receipts.",
    ],
    "steps_heading": "How to start (about 15 minutes)",
    "steps": [
        "Make a copy of this file and keep the original as a spare.",
        "Go to Setup. Enter your payday, your net pay (what lands in the bank) "
        "and the names of your accounts.",
        "Enter the start and end dates of this budget month "
        "(for example, from this payday to the day before the next).",
        "Go to Budget. Work down the default lines: type an amount, or leave it blank.",
        "Rename any line that doesn't fit you. Use the spare rows; don't insert rows.",
        "For yearly costs, choose 'Yearly': the workbook sets aside a monthly amount.",
        "Choose the account each amount is saved in ('Save in').",
        "Check the money left after the plan. Aim for a buffer of a few percent.",
        "The day after payday, make the transfers listed under the plan.",
        "During the month, log spending on the Month tab and watch what's remaining.",
    ],
    "key_heading": "Colour key",
    "key_input_sample": "Blue text, pale fill",
    "key_input_text": "A cell you type in.",
    "key_formula_sample": "Black text",
    "key_formula_text": "Worked out for you. Leave it alone.",
    "rows_heading": "Golden rule",
    "rows_text": (
        "Don't insert or delete rows. Every section has spare rows that are "
        "already counted in the totals. Rename or clear a line instead."
    ),
    "privacy_heading": "Privacy",
    "disclaimer_heading": "Disclaimer",
    "about_heading": "About",
    "version_label": "Version",
    "site_label": "Website",
    "site_pending": "Coming soon",
    "rent_planner_label": "Rent planner",
    "rent_planner_text": "Work out PAYE from your gross pay, and how much rent you can afford: ",
    "licence_label": "Licence",
    "licence_text": "CC BY 4.0: free to use, share and adapt, with credit.",
}
