# -*- coding: utf-8 -*-
"""Batch ZA1 (8 Dec 2026): GAAP vs income tax basis accounting - what each framework is, the main differences (recognition, depreciation,
accruals, presentation), who needs GAAP (lenders, investors, an Ind AS parent), how book and tax are reconciled on Schedule M-1 / M-3,
and what an Indian-owned US LLC or C corporation should choose.
Priority sweep ac416 (8 Dec) found 'difference between gaap and tax basis accounting' (coverage 0.33), 'income tax basis accounting vs
gaap' (0.40) and 'income tax basis vs gaap' (0.50) in all 7 markets; no dedicated page on site (user priority: US accounting).
Sourced: Deloitte (special purpose framework) and AccountingTools - tax basis is a special purpose framework under AU-C 800 and SSARS
No. 21, which replaced the older OCBOA term; Baker Tilly, BDO, RSM and SVA - tax-basis statements follow tax recognition rules, use
different captions, depreciation is a common difference, and the choice depends on lender requirements, growth plans and stakeholders.
IRS Instructions for Schedule M-3 (Form 1120) - Schedule M-3 required where total assets are USD 10 million or more; filers with USD 10
million to under USD 50 million may complete Schedule M-1 in place of Parts II and III; Schedule M-1 reconciles income per books with
income per return. No fees."""
import advisory_lib as A
from advisory_lib import ul, table, call_box, sources
from build_lib import page, write_page

A.UPDATED = "Last updated: 8 December 2026."
SLUG = "gaap-vs-tax-basis-accounting-2026-difference-special-purpose-framework-depreciation-accruals-schedule-m-1-m-3-which-indian-owned-us-company-should-use"

P = {
    "ind": "us-gaap-vs-ind-as-key-differences-for-indian-subsidiaries-of-us-companies-2026-lifo-rnd-impairment-reversal-leases-reporting-packs-conversion.html",
    "coa": "chart-of-accounts-for-llc-2026-sample-numbering-major-components-single-member-vs-multi-member-capital-accounts-foreign-owned-llc-form-5472-related-party-quickbooks.html",
    "month": "monthly-bookkeeping-checklist-us-small-business-2026-month-end-close-template-bank-reconciliation-accruals-payroll-tax-deposit-15th-sales-tax-1099-indian-owned-llc.html",
    "us": "us-bookkeeping-accounting-tax-compliance-for-indian-founders-2026-us-llc-c-corp-form-1120-5472-delaware-franchise-tax-quickbooks-month-end.html",
    "qbo": "quickbooks-cleanup-and-catch-up-bookkeeping-for-us-businesses-2026-checklist-reconciliation-uncategorized-undeposited-funds-opening-balance-equity-before-form-1120-5472.html",
    "need": "do-i-need-an-accountant-for-my-us-llc-2026-indian-non-resident-owner-form-5472-pro-forma-1120-25000-penalty-form-1065-bookkeeping-when-diy-works.html",
    "5472": "file-form-5472-foreign-owned-us-llc.html",
}
def L(k, t):
    return f'<a href="{P[k]}">{t}</a>'

C = ("WhatsApp +91 78018 87130 or email info@bharatquantumprospera.com with the entity type, who reads your financial statements (bank, investors, "
     "Indian parent), the accounting software and the basis you use today. Or book a call directly.")
PAGES = [dict(
    slug=SLUG,
    title="GAAP vs Tax Basis Accounting (2026): The Difference, Who Needs GAAP and How Book Income Is Reconciled to Tax",
    em="one set of books can serve both - if you know which readers need which numbers.",
    kicker="/ US LLCs and C-corps, Indian-owned US subsidiaries &middot; US accounting and bookkeeping &middot; Updated 2026-12-08",
    lead=("<strong>GAAP (US generally accepted accounting principles) is the accrual-based framework most banks, investors and auditors expect; income tax basis accounting prepares the financial statements using the same rules as the tax return. "
          "Tax basis is a special purpose framework under the US auditing and review standards (AU-C 800 and SSARS No. 21), the label that replaced the older OCBOA term. The practical differences are in recognition and timing - depreciation is a common one - and in presentation, since tax-basis statements follow tax rules and captions rather than GAAP. "
          "Which to use depends on who reads the numbers: lender covenants, investors, a planned fund-raise or sale, or an Indian parent that consolidates under Ind AS. Whatever the basis, a corporation reconciles book income to taxable income on Schedule M-1, or Schedule M-3 once total assets reach USD 10 million. "
          "CA Durgesh Chavda's team keeps the books, prepares GAAP or tax-basis statements and the Ind AS reporting pack, and files the US returns for Indian-owned US companies.</strong>"),
    sections=[
        ("/ GAAP vs income tax basis at a glance", "Where the two frameworks usually differ.",
         table(["Area", "GAAP", "Income tax basis"], [
             ["Framework", "US GAAP (FASB Codification)", "Special purpose framework (AU-C 800, SSARS No. 21) - formerly called OCBOA"],
             ["Recognition", "Accrual accounting - revenue when earned, expenses when incurred", "Follows the method used on the tax return"],
             ["Depreciation", "Over useful life", "Tax depreciation, which can be faster"],
             ["Estimates and reserves", "Allowances, accruals and impairments as GAAP requires", "Generally only what tax rules allow"],
             ["Income taxes", "Current and deferred tax accounting", "Usually no deferred tax"],
             ["Presentation", "Revenues, expenses, net income, full disclosures", "Tax-based captions and disclosures of the basis used"]])
         + ul("<strong>Reconciling the two:</strong> a corporation reconciles income per books to income per return on Schedule M-1; with total assets of USD 10 million or more it files Schedule M-3 (from USD 10 million to under USD 50 million, Schedule M-1 can replace Parts II and III).",
              "<strong>Same ledger, two views:</strong> most small companies keep one set of books and post year-end adjustments for the other basis rather than running two ledgers.",
              "<strong>Get the base right first:</strong> a clean chart of accounts and monthly close make either basis easier - see " + L("coa", "chart of accounts for an LLC") + " and " + L("month", "monthly bookkeeping checklist") + ".")),
        ("/ Which should an Indian-owned US company use?", "Match the basis to the reader.",
         ul("<strong>Bank loan or line of credit:</strong> read the covenants - some lenders accept tax-basis statements, others ask for GAAP reviewed or audited statements.",
            "<strong>Investors, fund-raise or sale:</strong> investors and buyers commonly expect GAAP, so moving early avoids a conversion under deadline.",
            "<strong>Indian parent company:</strong> the US subsidiary usually reports to the parent under Ind AS through a reporting pack - see " + L("ind", "US GAAP vs Ind AS for Indian subsidiaries of US companies") + ".",
            "<strong>Owner-managed LLC with no outside readers:</strong> tax basis is often enough, but keep accrual records if a lender or investor may appear later.",
            "<strong>Foreign-owned single-member LLC:</strong> related-party transactions still need to be recorded for Form 5472 whatever the basis - see " + L("5472", "how to file Form 5472") + ".",
            "<strong>Fixing books first:</strong> see " + L("qbo", "QuickBooks clean-up and catch-up") + ", " + L("us", "US bookkeeping and tax for Indian founders") + " and " + L("need", "do I need an accountant for my US LLC") + ".")
         + call_box("GAAP, tax basis and US reporting", ["Choose the basis for your readers",
                                                        "GAAP or tax-basis financial statements",
                                                        "Schedule M-1 / M-3 book-tax reconciliation",
                                                        "Ind AS reporting pack for the Indian parent",
                                                        "Form 1120, 1065 and 5472"],
                    "Entity, readers, software, current basis.")
         + sources("Deloitte, special purpose framework; AccountingTools, special purpose framework definition; Baker Tilly and SVA, GAAP vs tax basis reporting; BDO, income tax basis of accounting vs GAAP; RSM, what you need to know about the income tax basis of accounting; IRS Instructions for Schedule M-3 (Form 1120).")),
    ],
    faqs=[("What is the difference between GAAP and tax basis accounting?", "GAAP is the accrual-based framework set by the FASB; income tax basis prepares financial statements using the same rules as the tax return. They differ mainly in timing of income and expenses, depreciation, estimates, deferred tax and presentation."),
          ("Is tax basis accounting allowed for financial statements?", "Yes. It is a special purpose framework under the US auditing and review standards (AU-C 800 and SSARS No. 21), formerly called OCBOA. Whether it is acceptable depends on who will use the statements."),
          ("When do I need GAAP financial statements?", "Usually when a lender's covenants, investors, a buyer, an auditor or a parent company require them. Read the loan agreement or investment documents to check."),
          ("How is book income reconciled to taxable income?", "Corporations use Schedule M-1 on Form 1120. Those with total assets of USD 10 million or more file Schedule M-3, with a Schedule M-1 option for Parts II and III below USD 50 million."),
          ("Can I keep one set of books for both?", "Yes. Most small companies keep one ledger and post year-end adjustments for the other basis rather than running two sets of books."),
          ("What should I send to start?", "WhatsApp +91 78018 87130 or email info@bharatquantumprospera.com with the entity type, who reads your statements and the basis you use today. Or book a call directly.")],
    related=[(P["ind"], "US GAAP vs Ind AS"),
             (P["coa"], "Chart of accounts for an LLC"),
             (P["month"], "Monthly bookkeeping checklist"),
             (P["us"], "US bookkeeping and tax for Indian founders")],
    cta_h="GAAP or tax basis for your US company?", cta_b=C,
    keywords="gaap vs tax basis accounting, difference between gaap and tax basis accounting, income tax basis vs gaap, income tax basis of accounting, special purpose framework tax basis, ocboa tax basis, tax basis financial statements, gaap financial statements for bank loan, schedule m-1 book tax reconciliation, schedule m-3 10 million, book vs tax differences depreciation, indian owned us company gaap",
    desc="GAAP vs tax basis accounting (2026): the differences (recognition, depreciation, estimates, deferred tax, presentation), tax basis as a special purpose framework (AU-C 800, SSARS 21), who needs GAAP, Schedule M-1 / M-3 book-tax reconciliation and what Indian-owned US companies should use.",
    howto={"name": "How to choose between GAAP and tax basis accounting", "description": "Readers, records, adjust, reconcile.", "steps": [
        {"name": "Readers", "text": "List who will use the financial statements - lender, investors, buyer, auditor or an Indian parent - and what each requires."},
        {"name": "Records", "text": "Keep accrual-ready books with a clean chart of accounts and monthly close, whichever basis you report on."},
        {"name": "Adjust", "text": "Post year-end adjustments (depreciation, accruals, deferred tax) to produce the GAAP or tax-basis statements."},
        {"name": "Reconcile", "text": "Reconcile book income to taxable income on Schedule M-1 or M-3 and keep the workpapers."}]})]

for p in PAGES:
    html = page(slug=p["slug"], title=p["title"], description=p["desc"], keywords=p["keywords"], hero_kicker=p["kicker"],
                hero_title_html=f'{p["title"]}, <em>{p["em"]}</em>', hero_lead=p["lead"], sections=p["sections"], faqs=p["faqs"],
                related=[(h, "Related", t) for h, t in p["related"]], cta_headline=p["cta_h"], cta_body=p["cta_b"], howto=p["howto"])
    write_page(p["slug"], html)
print("Batch ZA1 complete")
