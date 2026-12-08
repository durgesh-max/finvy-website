# -*- coding: utf-8 -*-
"""Batch ZZZZR (8 Dec 2026): Monthly bookkeeping checklist (month-end close) for US small businesses and Indian-owned US companies.
Priority sweep ac411 (8 Dec) leftover 'monthly bookkeeping checklist template' / 'monthly accounting checklist'; site has a QuickBooks
cleanup page and a US bookkeeping overview, but no month-end close checklist (user priority: US accounting and bookkeeping).
Sourced: IRS Topic 757 and Notice 931 (2026) - monthly schedule depositor if lookback-period taxes were USD 50,000 or less; monthly
depositors deposit by the 15th of the following month; USD 100,000 next-day rule; new employers are monthly depositors (Gusto; ADP).
IRS recordkeeping pages - generally keep records 3 years; employment tax records at least 4 years (IRS; US Chamber). Form 1099-NEC
threshold USD 2,000 for payments made after 31 December 2025 (OBBB s70433; RSM, Crowe) and Form 5472 USD 25,000 penalty - already
verified on site. Form 941 quarterly. No software ranked, no fees."""
import advisory_lib as A
from advisory_lib import ul, table, call_box, sources
from build_lib import page, write_page

A.UPDATED = "Last updated: 8 December 2026."
SLUG = "monthly-bookkeeping-checklist-us-small-business-2026-month-end-close-template-bank-reconciliation-accruals-payroll-tax-deposit-15th-sales-tax-1099-indian-owned-llc"

P = {
    "clean": "quickbooks-cleanup-and-catch-up-bookkeeping-for-us-businesses-2026-checklist-reconciliation-uncategorized-undeposited-funds-opening-balance-equity-before-form-1120-5472.html",
    "usbk": "us-bookkeeping-accounting-tax-compliance-for-indian-founders-2026-us-llc-c-corp-form-1120-5472-delaware-franchise-tax-quickbooks-month-end.html",
    "smllc": "single-member-llc-tax-filing-requirements-2026-us-owner-schedule-c-vs-foreign-owner-form-5472-pro-forma-1120-due-dates-form-7004-1099-nec-2000-boi-exempt.html",
    "amz": "accounting-for-amazon-fba-sellers-us-2026-bookkeeping-settlement-reports-cogs-inventory-sales-tax-marketplace-facilitator-1099-k-20000-indian-owned-llc-form-5472.html",
    "pay": "how-to-set-up-us-payroll-from-india.html",
    "contr": "us-company-paying-indian-contractor-w-8ben-no-1099-gst-lut-pe-risk-2026.html",
    "acct": "do-i-need-an-accountant-for-my-us-llc-2026-indian-non-resident-owner-form-5472-pro-forma-1120-25000-penalty-form-1065-bookkeeping-when-diy-works.html",
    "5472": "file-form-5472-foreign-owned-us-llc.html",
}
def L(k, t):
    return f'<a href="{P[k]}">{t}</a>'

C = ("WhatsApp +91 78018 87130 or email info@bharatquantumprospera.com with the entity (US LLC, C-corp or Indian company), the accounting software, "
     "the last month that was closed, number of bank and card accounts, and whether you run payroll or collect sales tax. Or book a call directly.")
PAGES = [dict(
    slug=SLUG,
    title="Monthly Bookkeeping Checklist for US Small Businesses (2026): Month-End Close Template",
    em="ten steps that turn a bank feed into books you can file from.",
    kicker="/ US small businesses, Indian founders with US LLCs and C-corps &middot; US accounting and bookkeeping &middot; Updated 2026-12-08",
    lead=("<strong>A monthly bookkeeping checklist is the month-end close: record every transaction, reconcile every bank, card and loan account to its statement, clear uncategorized items, review receivables and payables, post accruals and adjustments, then review the profit and loss and balance sheet before locking the month. "
          "Tax steps sit inside it. Under IRS rules a monthly schedule depositor - generally an employer that reported USD 50,000 or less of employment taxes in the lookback period, which includes new employers - deposits each month's payroll taxes by the 15th of the next month; sales tax returns fall due on each state's schedule; and contractor details collected monthly make the year-end Form 1099-NEC (USD 2,000 threshold for payments made after 31 December 2025) simple. "
          "For an Indian-owned US LLC, recording owner contributions and drawings every month is what makes the annual Form 5472 accurate. CA Durgesh Chavda's team runs monthly bookkeeping and month-end close for US businesses and Indian founders with US companies.</strong>"),
    sections=[
        ("/ The month-end close checklist", "Work through it in this order each month.",
         table(["Step", "What to do", "Why it matters"], [
             ["1. Record", "Import or enter all sales, expenses, transfers and bills", "Nothing missing before you reconcile"],
             ["2. Reconcile", "Match every bank, card and loan account to its statement", "Proves the cash balance is right"],
             ["3. Clear", "Categorise uncategorized and suspense items", "Avoids year-end guesswork"],
             ["4. Receivables", "Review unpaid invoices and follow up", "Cash flow and bad-debt view"],
             ["5. Payables", "Enter and schedule bills, check vendor statements", "Expenses in the right month"],
             ["6. Payroll", "Reconcile payroll to the ledger; deposit employment taxes on schedule", "Deposit deadlines carry penalties"],
             ["7. Sales tax", "Reconcile collected tax to the liability and file per each state", "Collected tax is not revenue"],
             ["8. Accruals", "Post accruals, prepaid amortisation, depreciation, inventory adjustments", "Accurate profit for the month"],
             ["9. Owner and related party", "Record owner contributions, drawings and intercompany items", "Feeds Form 5472 for foreign owners"],
             ["10. Review and lock", "Review P&amp;L and balance sheet, compare to last month, lock the period", "Stops later edits to closed months"]])
         + ul("<strong>Behind by several months?</strong> start with " + L("clean", "QuickBooks cleanup and catch-up bookkeeping") + ", then close monthly.",
              "<strong>Selling on Amazon?</strong> add settlement reconciliation and inventory - see " + L("amz", "accounting for Amazon FBA sellers") + ".",
              "<strong>Whole-year picture:</strong> see " + L("usbk", "US bookkeeping and tax compliance for Indian founders") + ".")),
        ("/ Tax dates that sit inside the monthly close", "What to watch, and what to keep.",
         ul("<strong>Payroll tax deposits:</strong> monthly schedule depositors deposit by the 15th of the next month; larger employers deposit semiweekly, and USD 100,000 accumulated on any day is due the next banking day (IRS). Form 941 is filed each quarter - see " + L("pay", "setting up US payroll from India") + ".",
            "<strong>Sales tax:</strong> each state assigns a filing frequency - monthly, quarterly or annual - so keep a calendar per state.",
            "<strong>Contractors:</strong> collect Form W-9 from US contractors as you onboard them and Form W-8BEN from Indian contractors - see " + L("contr", "paying an Indian contractor") + ".",
            "<strong>Estimated tax:</strong> owners and corporations with US tax due pay quarterly estimates; a monthly profit view makes them reliable.",
            "<strong>Annual returns:</strong> clean monthly books feed the year-end return - see " + L("smllc", "single-member LLC tax filing requirements") + " and " + L("5472", "how to file Form 5472") + ".",
            "<strong>Records:</strong> the IRS generally suggests keeping records for 3 years and employment tax records for at least 4 years; some situations need longer. Doing it yourself? see " + L("acct", "do I need an accountant for my US LLC") + ".")
         + call_box("Monthly bookkeeping and close", ["Bank, card and loan reconciliations",
                                                     "Receivables, payables and accruals",
                                                     "Payroll and sales tax reconciliation",
                                                     "Owner and related-party tracking",
                                                     "Monthly P&amp;L and balance sheet review"],
                    "Entity, software, last month closed.")
         + sources("IRS Topic 757, Forms 941 and 944 deposit requirements; IRS Notice 931 (2026); IRS recordkeeping and employment tax recordkeeping pages; One, Big, Beautiful Bill section 70433 summaries (RSM, Crowe); site guides on QuickBooks cleanup, single-member LLC filings and Form 5472.")),
    ],
    faqs=[("What is on a monthly bookkeeping checklist?", "Record all transactions, reconcile every bank, card and loan account, clear uncategorized items, review receivables and payables, reconcile payroll and sales tax, post accruals, record owner and related-party items, then review the reports and lock the month."),
          ("When are monthly payroll tax deposits due?", "Under IRS rules a monthly schedule depositor deposits a month's employment taxes by the 15th of the following month. New employers usually start as monthly depositors; larger employers deposit semiweekly."),
          ("How long does a month-end close take?", "It depends on the number of accounts and transactions; a small business with current, reconciled books closes much faster than one catching up several months."),
          ("Should I reconcile monthly even if I file once a year?", "Yes. Monthly reconciliation catches missing transactions, bank errors and fraud early, and makes the annual return and any Form 5472 straightforward."),
          ("How long should US business records be kept?", "The IRS generally suggests 3 years, and at least 4 years for employment tax records; some situations, such as substantially underreported income, need longer."),
          ("What should I send to start?", "WhatsApp +91 78018 87130 or email info@bharatquantumprospera.com with the entity, software and last month closed. Or book a call directly.")],
    related=[(P["clean"], "QuickBooks cleanup and catch-up bookkeeping"),
             (P["usbk"], "US bookkeeping for Indian founders"),
             (P["smllc"], "Single-member LLC tax filing requirements"),
             (P["amz"], "Accounting for Amazon FBA sellers")],
    cta_h="Want your books closed every month?", cta_b=C,
    keywords="monthly bookkeeping checklist, monthly bookkeeping checklist template, month end close checklist, monthly accounting checklist, small business bookkeeping checklist, month end bookkeeping tasks, bank reconciliation monthly, payroll tax deposit 15th, us bookkeeping indian owned llc, outsourced monthly bookkeeping us",
    desc="Monthly bookkeeping checklist for US small businesses (2026): a 10-step month-end close - reconciliations, receivables, payables, payroll tax deposits by the 15th, sales tax, accruals, owner items for Form 5472 and record retention.",
    howto={"name": "How to close the books each month", "description": "Record, reconcile, adjust, review.", "steps": [
        {"name": "Record", "text": "Enter or import every sale, expense, bill and transfer for the month."},
        {"name": "Reconcile", "text": "Match each bank, card and loan account to its statement and clear uncategorized items."},
        {"name": "Adjust", "text": "Post accruals, depreciation, inventory, payroll and sales tax entries and owner items."},
        {"name": "Review", "text": "Review the P&L and balance sheet against last month, then lock the period."}]})]

for p in PAGES:
    html = page(slug=p["slug"], title=p["title"], description=p["desc"], keywords=p["keywords"], hero_kicker=p["kicker"],
                hero_title_html=f'{p["title"]}, <em>{p["em"]}</em>', hero_lead=p["lead"], sections=p["sections"], faqs=p["faqs"],
                related=[(h, "Related", t) for h, t in p["related"]], cta_headline=p["cta_h"], cta_body=p["cta_b"], howto=p["howto"])
    write_page(p["slug"], html)
print("Batch ZZZZR complete")
