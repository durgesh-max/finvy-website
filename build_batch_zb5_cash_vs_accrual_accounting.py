# -*- coding: utf-8 -*-
"""Batch ZB5 (8 Dec 2026): cash vs accrual accounting explained for US businesses (and Indian-owned US LLCs / C-corporations) - cash
method records income when received and expenses when paid; accrual records income when earned and expenses when incurred; IRC 448:
C corporations (and partnerships with a C corporation partner) must use accrual unless they meet the 448(c) gross receipts test -
average annual gross receipts for the 3 prior tax years at or below USD 32 million for tax years beginning in 2026 (Rev. Proc. 2025-32
section 4.30 as reported by tax-practice sources; FS-2026-14 summary); tax shelters cannot use cash; changing method needs Form 3115;
GAAP financial statements are accrual; Indian companies keep books on accrual basis (Companies Act 2013 section 128), so Indian group
reporting of a US subsidiary needs accrual figures. No fees.
Priority sweep ac420 (8 Dec) found 'cash vs accrual accounting explained' and 'why use accrual accounting instead of cash' (0.50) in all
7 markets; no dedicated page (GAAP vs tax basis page does not cover the cash method or 448). User priority: US accounting and bookkeeping."""
import advisory_lib as A
from advisory_lib import ul, table, call_box, sources
from build_lib import page, write_page

A.UPDATED = "Last updated: 8 December 2026."
SLUG = "cash-vs-accrual-accounting-explained-2026-difference-examples-why-use-accrual-irc-448-gross-receipts-test-32-million-form-3115-us-llc-c-corp-indian-owned"

P = {
    "gaap": "gaap-vs-tax-basis-accounting-2026-difference-special-purpose-framework-depreciation-accruals-schedule-m-1-m-3-which-indian-owned-us-company-should-use.html",
    "month": "monthly-bookkeeping-checklist-us-small-business-2026-month-end-close-template-bank-reconciliation-accruals-payroll-tax-deposit-15th-sales-tax-1099-indian-owned-llc.html",
    "qbo": "outsourced-quickbooks-bookkeeping-services-usa-2026-what-a-qbo-bookkeeper-does-monthly-close-accountant-user-access-1099-nec-2000-how-to-choose-indian-owned-llc.html",
    "hub": "us-bookkeeping-accounting-tax-compliance-for-indian-founders-2026-us-llc-c-corp-form-1120-5472-delaware-franchise-tax-quickbooks-month-end.html",
    "coa": "chart-of-accounts-for-llc-2026-sample-numbering-major-components-single-member-vs-multi-member-capital-accounts-foreign-owned-llc-form-5472-related-party-quickbooks.html",
    "clean": "quickbooks-cleanup-and-catch-up-bookkeeping-for-us-businesses-2026-checklist-reconciliation-uncategorized-undeposited-funds-opening-balance-equity-before-form-1120-5472.html",
}
def L(k, t):
    return f'<a href="{P[k]}">{t}</a>'

C = ("WhatsApp +91 78018 87130 or email info@bharatquantumprospera.com with your entity type, the method used on your last tax return, "
     "rough annual gross receipts for the last three years, and whether investors, lenders or an Indian parent need financial statements. Or book a call directly.")
PAGES = [dict(
    slug=SLUG,
    title="Cash vs Accrual Accounting Explained (2026): Differences, Examples, Why Use Accrual and the IRS USD 32 Million Test",
    em="cash shows what came in and went out; accrual shows what you actually earned and owe.",
    kicker="/ US small businesses, startups and Indian-owned US companies &middot; US accounting and bookkeeping &middot; Updated 2026-12-08",
    lead=("<strong>Under the cash method, income is recorded when money is received and expenses when they are paid. Under the accrual method, income is recorded when it is earned and expenses when they are incurred, whether or not cash has moved - so receivables, payables, prepaid expenses and accrued liabilities appear on the balance sheet. "
          "For US federal tax, IRC section 448 requires C corporations (and partnerships with a C corporation partner) to use accrual unless they meet the small business gross receipts test: average annual gross receipts over the three prior tax years at or below USD 32 million for tax years beginning in 2026 (Rev. Proc. 2025-32, as reported by tax-practice sources); tax shelters cannot use the cash method. Changing method generally needs IRS Form 3115. "
          "Investors, lenders and GAAP financial statements expect accrual, and an Indian parent company keeps its own books on accrual, so a US subsidiary's figures must be accrual-based for group reporting. "
          "CA Durgesh Chavda's team sets up and maintains cash or accrual books for US businesses and Indian-owned US companies, and keeps the tax method and the financial statements reconciled.</strong>"),
    sections=[
        ("/ Cash vs accrual at a glance", "Same transactions, two pictures.",
         table(["Point", "Cash method", "Accrual method"], [
             ["Income recorded", "When the customer pays", "When the work is done or goods delivered (invoice raised)"],
             ["Expenses recorded", "When you pay the bill", "When the expense is incurred, even if unpaid"],
             ["December invoice paid in January", "Next year's income", "This year's income"],
             ["Annual software paid upfront", "Expense when paid", "Prepaid asset, expensed over the months it covers"],
             ["Balance sheet shows", "Mainly cash and owner equity", "Receivables, payables, prepaids, accruals, deferred revenue"],
             ["Who uses it", "Many small sole proprietors and LLCs that qualify", "C corporations above the 448(c) test, GAAP reporters, investor-backed companies"]])
         + ul("<strong>Why use accrual instead of cash:</strong> it matches revenue with the costs of earning it, shows what customers owe and what you owe, and is what investors, lenders, auditors and acquirers read - see " + L("gaap", "GAAP vs tax basis") + ".",
              "<strong>Why some stay on cash:</strong> it is simpler and taxes income only when collected, if the business is eligible.",
              "<strong>Book and tax can differ:</strong> many companies keep accrual books and reconcile to the tax method on the return (Schedule M-1 / M-3).")),
        ("/ US tax rules and practical steps", "Who must use accrual and how to switch.",
         ul("<strong>IRC 448:</strong> C corporations and partnerships with a C corporation partner must use accrual unless average annual gross receipts for the 3 prior years are at or below the inflation-adjusted limit - USD 32 million for tax years beginning in 2026 (reported from Rev. Proc. 2025-32 section 4.30).",
            "<strong>Tax shelters</strong> cannot use the cash method regardless of size.",
            "<strong>Changing method:</strong> file Form 3115 (Application for Change in Accounting Method); many small business changes are automatic changes.",
            "<strong>Indian-owned US companies:</strong> Indian companies keep books on accrual basis under the Companies Act 2013, so the US subsidiary's numbers feed consolidation on accrual - see " + L("hub", "US bookkeeping for Indian founders") + ".",
            "<strong>In QuickBooks:</strong> reports can be run on either basis, but accrual reporting is only reliable if invoices, bills, prepaids and accruals are actually entered - see " + L("month", "monthly bookkeeping checklist") + " and " + L("qbo", "outsourced QuickBooks bookkeeping") + ".")
         + call_box("Cash or accrual for your US business", ["Which method your entity may use for tax", "Setting up accrual books (AR, AP, prepaids, deferred revenue)", "Form 3115 if the tax method should change", "Book-to-tax reconciliation", "Reporting to an Indian parent or investors"],
                    "Last tax return, current QuickBooks file, 3 years of gross receipts, investor or lender reporting needs.")
         + sources("IRC section 448 (limitation on use of cash method; gross receipts test under section 448(c)); IRS Rev. Proc. 2025-32 section 4.30 as reported by tax-practice sources and a summary of IRS Fact Sheet FS-2026-14 (USD 32 million for tax years beginning in 2026); IRS Form 3115 and instructions (change in accounting method); Companies Act 2013 section 128 (books of account on accrual basis and double entry).")),
    ],
    faqs=[
        ("What is the difference between cash and accrual accounting?", "Cash records income when received and expenses when paid. Accrual records income when earned and expenses when incurred, regardless of when cash moves."),
        ("Why use accrual accounting instead of cash?", "It matches revenue with the costs of earning it, shows receivables and payables, and is what investors, lenders, auditors and GAAP statements require."),
        ("Who must use the accrual method for US tax?", "C corporations and partnerships with a C corporation partner whose average annual gross receipts over the 3 prior years exceed the 448(c) limit (reported as USD 32 million for 2026), and all tax shelters."),
        ("Can an LLC use the cash method?", "A single-member or partnership LLC without a C corporation partner can generally use cash if it is not a tax shelter and meets the other rules; many still keep accrual books for reporting."),
        ("How do I change from cash to accrual?", "Adjust the books for receivables, payables and accruals, and file Form 3115 with the IRS for the tax method change where required."),
        ("How do I start?", C),
    ],
    related=[(P["gaap"], "GAAP vs tax basis"), (P["month"], "Monthly bookkeeping checklist"), (P["qbo"], "Outsourced QuickBooks bookkeeping"), (P["coa"], "Chart of accounts for an LLC")],
    cta_h="The right accounting method from day one",
    cta_b="CA Durgesh Chavda's team sets up cash or accrual books and keeps the tax method and financial statements aligned.",
    keywords="cash vs accrual accounting explained, why use accrual accounting instead of cash, cash basis vs accrual basis, irc 448 gross receipts test 2026, 32 million gross receipts test, form 3115 change accounting method, accrual accounting for llc, ca durgesh chavda",
    desc="Cash vs accrual accounting explained 2026: differences with examples, why use accrual, IRC 448 gross receipts test (USD 32 million for 2026), Form 3115 method changes, and what Indian-owned US companies need.",
    howto={"name": "How to choose between cash and accrual accounting", "description": "Check eligibility, needs, set up, file.", "steps": [
        {"name": "Check tax eligibility", "text": "Confirm entity type and 3-year average gross receipts against the 448(c) limit; tax shelters cannot use cash."},
        {"name": "Check reporting needs", "text": "Investors, lenders, audits, GAAP and an Indian parent all need accrual figures."},
        {"name": "Set up the books", "text": "Record invoices, bills, prepaids, accruals and deferred revenue so accrual reports are reliable."},
        {"name": "File method changes", "text": "Use Form 3115 if the tax method changes, and reconcile book and tax income on the return."}]},
)]

for p in PAGES:
    html = page(slug=p["slug"], title=p["title"], description=p["desc"], keywords=p["keywords"], hero_kicker=p["kicker"],
                hero_title_html=f'{p["title"]}, <em>{p["em"]}</em>', hero_lead=p["lead"], sections=p["sections"], faqs=p["faqs"],
                related=[(h, "Related", t) for h, t in p["related"]], cta_headline=p["cta_h"], cta_body=p["cta_b"], howto=p["howto"])
    write_page(p["slug"], html)
print("Batch ZB5 complete")
