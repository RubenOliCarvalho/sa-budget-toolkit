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
        "During the month, log spending on the Log tab. The Month tab shows what's left in each group.",
        "At the end of the month, record what was actually left under Closed months (Month tab), "
        "then enter the new month's dates on Setup.",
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

# Values used inside formulas and dropdowns. Translate together with the
# dropdown lists: formulas compare against these exact strings.
FREQ_MONTHLY = "Monthly"
FREQ_YEARLY = "Yearly"
FREQ_ONCE = "Once-off"
FREQUENCIES = [FREQ_MONTHLY, FREQ_YEARLY, FREQ_ONCE]

SETUP = {
    "sheet_name": "Setup",
    "title": "Setup",
    "subtitle": "Fill this in first. Blue cells are yours to type in.",
    "pay_heading": "Your pay",
    "payday": "Payday (day of the month)",
    "payday_note": "The usual day your salary lands, for example 25.",
    "net_salary": "Net salary",
    "net_salary_note": "What lands in your bank account, after PAYE, UIF and other deductions.",
    "other_income_heading": "Other income this month (optional)",
    "other_income_note": "For example: money left over from last month, maintenance received, side income.",
    "other_income_placeholder": "",
    "total_income": "Total income this month",
    "month_heading": "This budget month",
    "month_start": "Starts on",
    "month_start_note": "Usually your payday. If pay came early (often in December), use that date.",
    "month_end": "Ends on",
    "month_end_note": "The day before your next payday.",
    "month_name": "Budget month",
    "month_name_note": "Named after the month the pay is for (from the end date).",
    "month_days": "Days in this budget month",
    "accounts_heading": "Your accounts",
    "accounts_note": (
        "Where your money sits: bank accounts, savings pockets, an emergency fund. "
        "Account 1 is where your salary lands."
    ),
    "account_label": "Account {n}",
    "account_main_label": "Account 1 (salary)",
    "default_accounts": ["Main account", "Savings pocket", "Emergency fund", "", "", ""],
    "settings_heading": "Settings",
    "buffer_warn": "Warn when money left is below",
    "buffer_warn_note": "As a % of income. A small buffer stops the first surprise from breaking the plan.",
}

BUDGET = {
    "sheet_name": "Budget",
    "title": "Budget",
    "subtitle": "Decide on payday where each rand of this pay goes.",
    "month_label": "Budget month",
    "dates_label": "From / to",
    "summary_heading": "Summary",
    "income": "Income this month",
    "planned": "Planned spending and saving",
    "left": "Money left after the plan",
    "left_pct": "Money left, as % of income",
    "check": "Check",
    "check_no_income": "Enter your net pay on Setup.",
    "check_over": "Over-planned: reduce some lines.",
    "check_low": "Low buffer: try to keep a little more unplanned.",
    "check_ok": "OK",
    "split_heading": "Where the money goes",
    "split_group": "Group",
    "split_amount": "Per month",
    "split_pct": "% of income",
    "split_guide": "Rule of thumb",
    "split_total": "Total planned",
    "transfers_heading": "Transfers the day after payday",
    "transfers_account": "Move to",
    "transfers_amount": "Amount",
    "transfers_stays": "Stays in",
    "transfers_main_fallback": "Account 1",
    "lines_heading": "Your plan",
    "lines_note": (
        "Type amounts in the blue cells. Rename any line. Leave unused lines blank. "
        "Don't insert rows: use the spare rows in each group."
    ),
    "col_line": "Line",
    "col_amount": "Amount",
    "col_freq": "How often",
    "col_monthly": "Per month",
    "col_save_in": "Save in",
    "col_notes": "Notes",
    "group_total": "Total {name}",
    "freq_help": (
        "Monthly: paid every month. Yearly: the workbook sets aside a twelfth each month. "
        "Once-off: counted in full this month only."
    ),
}

# Budget groups and their default lines: (key, label, frequency, note).
# Keys are stable identifiers used by sample data and tests; labels can change.
GROUPS = [
    {"key": "housing", "name": "Housing", "guide": "Under about 30% of take-home pay", "lines": [
        ("rent", "Rent or bond", FREQ_MONTHLY, ""),
        ("levies", "Levies", FREQ_MONTHLY, "Sectional title or estate."),
        ("rates", "Rates and taxes", FREQ_MONTHLY, "Owners only."),
        ("home_ins", "Home contents or building insurance", FREQ_MONTHLY, ""),
    ]},
    {"key": "utilities", "name": "Utilities and phone", "guide": "", "lines": [
        ("electricity", "Prepaid electricity", FREQ_MONTHLY, "Check against the Electricity tab."),
        ("water", "Water and refuse", FREQ_MONTHLY, "Skip if included in rent or levy."),
        ("internet", "Internet (fibre or LTE)", FREQ_MONTHLY, ""),
        ("phone", "Phone contract or airtime", FREQ_MONTHLY, ""),
        ("data", "Data bundles", FREQ_MONTHLY, ""),
    ]},
    {"key": "health", "name": "Health and insurance", "guide": "", "lines": [
        ("medical_aid", "Medical aid or hospital plan", FREQ_MONTHLY, ""),
        ("gap_cover", "Gap cover", FREQ_MONTHLY, ""),
        ("chronic_meds", "Chronic medication", FREQ_MONTHLY, ""),
        ("day_to_day", "Doctor, dentist, optometrist", FREQ_YEARLY, "When the savings account runs out."),
        ("life_cover", "Life cover", FREQ_MONTHLY, ""),
        ("disability", "Disability or income protection", FREQ_MONTHLY, ""),
        ("funeral", "Funeral cover", FREQ_MONTHLY, "Add a line per policy."),
        ("car_ins", "Car insurance", FREQ_MONTHLY, ""),
    ]},
    {"key": "transport", "name": "Transport", "guide": "", "lines": [
        ("fuel", "Fuel", FREQ_MONTHLY, ""),
        ("fares", "Taxi, bus or train fares", FREQ_MONTHLY, ""),
        ("ehailing", "E-hailing", FREQ_MONTHLY, ""),
        ("car_service", "Car service and tyres", FREQ_YEARLY, ""),
        ("licence", "Licence renewal", FREQ_YEARLY, ""),
    ]},
    {"key": "family", "name": "Family and children", "guide": "", "lines": [
        ("school_fees", "School fees", FREQ_MONTHLY, ""),
        ("uniforms", "School uniforms and stationery", FREQ_YEARLY, "Usually January."),
        ("aftercare", "Aftercare and school transport", FREQ_MONTHLY, ""),
        ("family_support", "Family support", FREQ_MONTHLY, "Money sent to parents or relatives."),
        ("domestic", "Domestic worker", FREQ_MONTHLY, "Register for UIF if over 24 hours a month."),
    ]},
    {"key": "living", "name": "Living costs", "guide": "", "lines": [
        ("groceries", "Groceries", FREQ_MONTHLY, ""),
        ("household", "Toiletries and household", FREQ_MONTHLY, ""),
        ("eating_out", "Eating out and takeaways", FREQ_MONTHLY, ""),
        ("clothing", "Clothing", FREQ_MONTHLY, ""),
        ("subscriptions", "Subscriptions", FREQ_MONTHLY, "Streaming, cloud, apps."),
        ("bank_fees", "Bank fees", FREQ_MONTHLY, "Monthly account fees."),
        ("gifts", "Christmas and birthdays", FREQ_YEARLY, ""),
        ("personal", "Personal spending money", FREQ_MONTHLY, ""),
    ]},
    {"key": "debt", "name": "Debt", "guide": "", "lines": [
        ("personal_loan", "Personal loan", FREQ_MONTHLY, "Include the monthly service fee."),
        ("credit_card", "Credit card", FREQ_MONTHLY, "The repayment only, not the card spending."),
        ("store_card", "Store card", FREQ_MONTHLY, ""),
        ("vehicle_finance", "Vehicle finance", FREQ_MONTHLY, ""),
        ("family_loan", "Loan from family", FREQ_MONTHLY, ""),
    ]},
    {"key": "savings", "name": "Savings", "guide": "", "lines": [
        ("emergency", "Emergency fund", FREQ_MONTHLY, "Before investing."),
        ("ra", "Retirement annuity", FREQ_MONTHLY, "Part of this comes back as a tax refund."),
        ("tfsa", "Tax-free savings account", FREQ_MONTHLY, "Mind the yearly and lifetime limits."),
        ("stokvel", "Stokvel", FREQ_MONTHLY, ""),
        ("other_savings", "Other savings", FREQ_MONTHLY, ""),
    ]},
]

SPARE_ROWS_PER_GROUP = 10

TRANSFER = "Transfer between my accounts"

LOG = {
    "sheet_name": "Log",
    "title": "Spending log",
    "subtitle": "One row per purchase or payment. Add new ones in the next empty row.",
    "help": [
        "Log money when it leaves your control: spent, paid to a debt, or put into savings.",
        "Moving money between your own accounts or pockets is not spending: choose '" + TRANSFER + "'. "
        "Setting money aside for a yearly cost is a transfer too; log the cost when you pay it.",
        "Credit card: log what you buy under its group. A repayment that clears this month's card "
        "spending is a transfer; only the part that pays off older debt goes under Debt.",
        "Refunds: enter a minus amount in the same group.",
    ],
    "col_date": "Date",
    "col_what": "What",
    "col_group": "Group",
    "col_amount": "Amount",
    "col_from": "Paid from",
    "col_notes": "Notes",
}

MONTH = {
    "sheet_name": "Month",
    "title": "Month",
    "subtitle": "How this budget month is going, compared with the plan.",
    "select_heading": "Month to show",
    "select_start": "Starts on",
    "select_end": "Ends on",
    "select_note": "Leave both blank to show this budget month (from Setup).",
    "showing": "Showing",
    "dates": "From / to",
    "days_gone": "Days gone",
    "month_gone": "Share of the month gone",
    "table_heading": "Planned and spent",
    "col_group": "Group",
    "col_planned": "Planned",
    "col_spent": "Spent so far",
    "col_remaining": "Remaining",
    "col_used": "% used",
    "col_expected": "Expected by month end",
    "total": "Total",
    "transfers": "Transfers logged (not spending)",
    "used_note": "Amber: used faster than the month is going. Red: over the plan.",
    "end_heading": "End of the month",
    "income": "Income this month (from Setup)",
    "planned_left": "Money left in the plan",
    "projected_left": "Projected money left at month end",
    "projected_note": "Assumes every group still spends at least its plan.",
    "closed_heading": "Closed months",
    "closed_note": (
        "At the end of each budget month, check your balances and write down what was actually left. "
        "Setup carries it into the month that starts the next day."
    ),
    "col_c_start": "Starts on",
    "col_c_end": "Ends on",
    "col_c_name": "Month",
    "col_c_spent": "Spent (from log)",
    "col_c_left": "Money actually left",
    "col_c_notes": "Notes",
}

SETUP["carry"] = "Carried over from last month"
SETUP["carry_note"] = "Worked out from Closed months on the Month tab."
