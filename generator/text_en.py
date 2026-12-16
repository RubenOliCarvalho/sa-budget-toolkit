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

SITE_URL = "https://rubenolicarvalho.github.io/sa-budget-toolkit/"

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
        "Lists this tax year's South African figures and limits, with their sources.",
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
        "List your debts on Debts to see when each one ends, and set your emergency fund "
        "and yearly costs on Savings.",
        "On prepaid electricity? Log meter readings and top-ups on Electricity.",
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
    "sheets_text": (
        "Using Google Sheets? It doesn't keep the protection, so formulas can be typed over. "
        "Type only in the blue cells. Set File > Settings > Locale to United Kingdom."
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

METHOD_AVALANCHE = "Avalanche"
METHOD_SNOWBALL = "Snowball"
METHOD_OWN = "Own order"
METHODS = [METHOD_AVALANCHE, METHOD_SNOWBALL, METHOD_OWN]

DEBTS = {
    "sheet_name": "Debts",
    "title": "Debts",
    "subtitle": "When each debt ends, and how much sooner with extra payments.",
    "settings_heading": "Your payoff plan",
    "method": "Method",
    "method_now": {
        METHOD_AVALANCHE: "Avalanche: extra money goes to the highest interest rate first. "
                          "This costs the least interest overall.",
        METHOD_SNOWBALL: "Snowball: extra money goes to the smallest balance first. "
                         "Debts close sooner, which keeps you going, but it costs more interest.",
        METHOD_OWN: "Own order: extra money follows the numbers in the 'Own order' column (1 first).",
    },
    "extra": "Extra payment each month",
    "extra_note": "On top of the payments below. Add it to the Debt group in your Budget too.",
    "as_at": "Balances as at",
    "as_at_note": "The date of the balances below. The projection starts the month after.",
    "why_heading": "How the methods work",
    "why": [
        "Every month, every debt gets its payment. Money left over (your extra payment, any lump sum, "
        "and the payments of debts already paid off) goes to one debt at a time, in the order of the method.",
        "Avalanche is the default because it saves the most money: the most expensive debt is cleared first. "
        "Interest-free loans from family end up last on their own.",
        "Snowball suits you if quick wins keep you motivated. Own order lets you choose, "
        "for example to clear a debt with a high monthly fee first.",
        "Can't make the payments? Speak to an NCR-registered debt counsellor (www.ncr.org.za). "
        "This sheet is a calculator, not debt counselling.",
    ],
    "list_heading": "Your debts",
    "col_name": "Debt",
    "col_balance": "Balance now",
    "col_rate": "Interest rate (yearly)",
    "col_payment": "Monthly payment",
    "col_fee": "Monthly fee",
    "col_own": "Own order",
    "col_payoff": "Paid off in",
    "col_months": "Months",
    "col_cost": "Interest and fees",
    "col_rank": "Order",
    "col_key": "(sort key)",
    "list_note": (
        "Monthly payment: the instalment you pay, including the service fee. "
        "Monthly fee: the service fee the lender adds to the balance each month."
    ),
    "total": "Total",
    "not_paid": "Not within 20 years",
    "summary_heading": "Summary",
    "debt_free": "Debt-free in",
    "total_cost": "Total interest and fees from now",
    "paying": "Paying towards debt each month",
    "in_budget": "Debt group in your Budget",
    "budget_check_ok": "Matches your Budget.",
    "budget_check_diff": "Differs from your Budget: update one of them.",
    "lumps_heading": "Lump sums (bonus, tax refund, payout)",
    "lumps_note": "Each goes to the next debt in your order, in the month you enter.",
    "col_lump_month": "Month",
    "col_lump_amount": "Amount",
    "col_lump_what": "What",
    "proj_heading": "Month-by-month projection",
    "proj_note": "Worked out for you. Debts are shown in payoff order.",
    "slot": "Payoff order",
    "p_name": "Debt",
    "p_balance": "Balance at start",
    "p_rate": "Interest rate",
    "p_payment": "Monthly payment",
    "p_fee": "Monthly fee",
    "p_months": "Months with a balance",
    "p_payoff": "Paid off in",
    "p_cost": "Interest and fees",
    "b_due": "Owed before payment",
    "b_room": "More than the payment",
    "b_paid": "Paid",
    "b_balance": "Balance after payment",
    "col_month": "Month",
    "col_lump": "Lump sum",
    "col_available": "Available for debt",
}

SAVINGS = {
    "sheet_name": "Savings",
    "title": "Savings",
    "subtitle": "An emergency fund first, then money set aside for costs you know are coming.",
    "ef_heading": "Emergency fund",
    "ef_note": (
        "Build this before investing, apart from anything your employer matches. "
        "It turns a crisis into an inconvenience."
    ),
    "col_group": "Group",
    "col_monthly": "Per month (Budget)",
    "col_essential": "Essential?",
    "col_counted": "Counted",
    "yes": "Yes",
    "no": "No",
    "essential_total": "Essential costs per month",
    "months_target": "Months of costs to aim for",
    "months_target_note": "Three is a common start; six if your income is less certain.",
    "target": "Target",
    "balance": "In the emergency fund now",
    "covered": "Months covered now",
    "progress": "Progress",
    "saving": "Saving each month (Budget line)",
    "to_go": "Months to reach the target",
    "reached": "Reached",
    "no_saving": "Add an amount to the Emergency fund line in your Budget.",
    "reach_by": "Around",
    "sf_heading": "Sinking funds",
    "sf_note": (
        "Costs that don't come every month: Christmas, school uniforms, a car service, "
        "a new phone, insurance excess. Save a little each month so they aren't emergencies."
    ),
    "col_what": "What",
    "col_target": "Target",
    "col_due": "Needed by",
    "col_saved": "Saved so far",
    "col_months": "Months left",
    "col_per_month": "Save per month",
    "sf_total": "Save per month in total",
    "sf_total_note": "Make sure your Budget covers this, as Yearly lines or one line in Savings.",
}

ELECTRICITY = {
    "sheet_name": "Electricity",
    "title": "Prepaid electricity",
    "subtitle": "Your real price per unit and daily use, worked out from your own receipts and meter readings.",
    "how_heading": "How to use it",
    "how": [
        "Read the units left on your meter (ideally daily, same time) and add a row with the date, time and reading.",
        "When you buy electricity, add a row with what you paid and the units on the receipt. "
        "If you also read the meter on that row, read it after loading the units.",
        "Keep rows in date order. Missed days are fine: use is spread over the gap.",
        "The price comes from your receipts, so it covers municipal, Eskom and sub-meter tariffs, "
        "block tariffs and price increases (municipal: 1 July; Eskom: 1 April).",
    ],
    "summary_heading": "Summary",
    "price_latest": "Price per unit, last top-up",
    "price_recent": "Price per unit, last 90 days",
    "use_recent": "Units a day, last 30 days",
    "use_all": "Units a day, all readings",
    "estimate": "Estimated cost per month",
    "estimate_note": "Units a day (last 30 days) x 30.4 days x price (last 90 days).",
    "budget": "Electricity line in your Budget",
    "budget_diff": "Budget minus estimate",
    "budget_note_over": "Your budget is higher than your use: you could lower it.",
    "budget_note_under": "Your use costs more than you budgeted.",
    "left_heading": "Units left",
    "last_reading": "Last reading",
    "units_left": "Units left (with top-ups since)",
    "days_left": "Days of units left",
    "run_out": "Runs out around",
    "log_heading": "Readings and top-ups",
    "col_date": "Date",
    "col_time": "Time",
    "col_reading": "Units on meter",
    "col_paid": "Top-up paid",
    "col_bought": "Units bought",
    "col_notes": "Notes",
    "col_used": "Units used",
    "col_days": "Days",
    "col_per_day": "Units a day",
    "col_price": "Price per unit",
    "col_helpers": "Working (leave alone)",
    "h_when": "When",
    "h_cum": "Units bought so far",
    "h_last_reading": "Last reading",
    "h_last_when": "Last reading at",
    "h_last_cum": "Bought at last reading",
    "h_last_price": "Last price",
}

REFERENCE = {
    "sheet_name": "Reference",
    "title": "Reference: South African figures",
    "subtitle": "For information. Update after each Budget speech (February) and when the repo rate changes.",
    "tax_year": "Tax year",
    "checked_on": "Figures checked on",
    "figures_heading": "Tax and savings limits",
    "col_figure": "Figure",
    "col_value": "Value",
    "col_period": "Tax year",
    "col_source": "Source",
    "col_status": "Checked against",
    "col_note": "Note",
    "status_official": "Official source",
    "status_secondary": "Secondary sources: check",
    "nca_heading": "Maximum interest rates (National Credit Act)",
    "nca_note": (
        "The legal maximum depends on the type of credit and the repo rate when you took it. "
        "Compare with the rates on your Debts tab."
    ),
    "repo": "Repo rate",
    "repo_as_at": "As at",
    "col_credit": "Type of credit",
    "col_margin": "Repo rate plus",
    "col_max": "Maximum per year",
    "per_month": "per month",
    "nca_more": (
        "In duplum rule: interest and fees on a debt in arrears can't add up to more than the unpaid balance. "
        "Debt review is done by NCR-registered debt counsellors (www.ncr.org.za); this workbook is not debt counselling."
    ),
    "calendar_heading": "When costs go up",
    "col_when": "When",
    "col_what": "What changes",
    "calendar": [
        ("January", "Medical aid increases; school fees, uniforms and stationery."),
        ("February/March", "Budget speech; new tax tables; new tax year from 1 March."),
        ("April", "Eskom direct electricity tariffs."),
        ("July", "Municipal tariffs: electricity, water, rates."),
        ("July to October", "Tax assessments: a refund is a lump sum for debt or the emergency fund."),
        ("Policy anniversary", "Insurance premiums often rise 5-10% a year automatically."),
        ("Lease renewal", "Rent usually rises 6-10%."),
        ("November/December", "Bonuses and 13th cheques; early December payday, long gap to January."),
    ],
}
