# -*- coding: utf-8 -*-
"""Batch ZZZZZ (8 Dec 2026): Chart of accounts for an LLC - the five major components, a common numbering layout, a sample chart for a
service or SaaS LLC, single-member owner equity vs multi-member capital accounts, and the extra accounts a foreign-owned (Indian-owned)
LLC needs for related-party transactions reported on Form 5472.
Priority sweep ac416 (8 Dec) found 'sample chart of accounts for llc' (coverage 0.25), 'what are the major components of chart of accounts'
(0.25), 'chart of accounts for llc' (0.33) and 'chart of accounts for llc partnership' (0.50) in all 7 markets; site mentions a chart of
accounts on only 3 pages (user priority: US accounting and bookkeeping).
Sourced: AccountingCoach, Small Business Trends, Bench, Corporate Finance Institute and Wikipedia - common numbering (assets 1000s,
liabilities 2000s, equity 3000s, revenue 4000s, expenses 5000s and up; some use 100-599 three-digit blocks; conventions vary); owner
contribution and draw accounts in the equity block (Small Business Trends, AccountingCoach samples). Per-member capital accounts for a
multi-member LLC presented as practice, tied to Form 1065 Schedule K-1 capital account reporting (site K-1 page). Form 5472 related-party
transactions already verified on site. No fees."""
import advisory_lib as A
from advisory_lib import ul, table, call_box, sources
from build_lib import page, write_page

A.UPDATED = "Last updated: 8 December 2026."
SLUG = "chart-of-accounts-for-llc-2026-sample-numbering-major-components-single-member-vs-multi-member-capital-accounts-foreign-owned-llc-form-5472-related-party-quickbooks"

P = {
    "month": "monthly-bookkeeping-checklist-us-small-business-2026-month-end-close-template-bank-reconciliation-accruals-payroll-tax-deposit-15th-sales-tax-1099-indian-owned-llc.html",
    "qbo": "quickbooks-cleanup-and-catch-up-bookkeeping-for-us-businesses-2026-checklist-reconciliation-uncategorized-undeposited-funds-opening-balance-equity-before-form-1120-5472.html",
    "us": "us-bookkeeping-accounting-tax-compliance-for-indian-founders-2026-us-llc-c-corp-form-1120-5472-delaware-franchise-tax-quickbooks-month-end.html",
    "smllc": "single-member-llc-tax-filing-requirements-2026-us-owner-schedule-c-vs-foreign-owner-form-5472-pro-forma-1120-due-dates-form-7004-1099-nec-2000-boi-exempt.html",
    "k1": "us-llc-indian-member-k1-pass-through-tax-ca.html",
    "5472": "file-form-5472-foreign-owned-us-llc.html",
    "fba": "accounting-for-amazon-fba-sellers-us-2026-bookkeeping-settlement-reports-cogs-inventory-sales-tax-marketplace-facilitator-1099-k-20000-indian-owned-llc-form-5472.html",
    "need": "do-i-need-an-accountant-for-my-us-llc-2026-indian-non-resident-owner-form-5472-pro-forma-1120-25000-penalty-form-1065-bookkeeping-when-diy-works.html",
}
def L(k, t):
    return f'<a href="{P[k]}">{t}</a>'

C = ("WhatsApp +91 78018 87130 or email info@bharatquantumprospera.com with the LLC's state, owners (single or multi-member, Indian or US), "
     "what it sells, the accounting software in use and how many months of books are pending. Or book a call directly.")
PAGES = [dict(
    slug=SLUG,
    title="Chart of Accounts for an LLC (2026): Sample Numbering, Major Components and Accounts Foreign Owners Need",
    em="set it up once, and every return, reconciliation and Form 5472 gets easier.",
    kicker="/ US LLC owners, Indian founders with US LLCs &middot; US accounting and bookkeeping &middot; Updated 2026-12-08",
    lead=("<strong>A chart of accounts is the list of every account an LLC records transactions in, grouped into five major components: assets, liabilities, equity, revenue and expenses. "
          "A common layout numbers assets in the 1000s, liabilities in the 2000s, equity in the 3000s, revenue in the 4000s and expenses from the 5000s, though conventions vary and some businesses use three-digit blocks. "
          "What changes for an LLC is mostly the equity section: a single-member LLC usually keeps an owner contributions account and an owner draws account, while a multi-member LLC taxed as a partnership keeps capital and draw accounts for each member so the capital accounts on the Schedule K-1s can be prepared. "
          "A foreign-owned LLC also needs separate accounts for every transaction with its owner and related parties - contributions, distributions, loans and payments - because those are reported on Form 5472. CA Durgesh Chavda's team sets up and maintains the chart of accounts, monthly books and year-end returns for Indian-owned US LLCs.</strong>"),
    sections=[
        ("/ The five components and a sample LLC chart", "A starting layout for a service, SaaS or e-commerce LLC.",
         table(["Range", "Component", "Sample accounts"], [
             ["1000-1999", "Assets", "Operating bank, payment processor clearing (Stripe, PayPal), accounts receivable, prepaid expenses, inventory, equipment"],
             ["2000-2999", "Liabilities", "Accounts payable, credit cards, sales tax payable, payroll liabilities, loan from owner or related party"],
             ["3000-3999", "Equity", "Owner or member contributions, owner or member draws (distributions), retained earnings"],
             ["4000-4999", "Revenue", "Service or subscription revenue, product sales, refunds and discounts (contra revenue)"],
             ["5000-5999", "Cost of sales", "Hosting, contractor delivery costs, cost of goods sold, merchant and marketplace fees"],
             ["6000 and up", "Operating and other expenses", "Software, marketing, professional fees, registered agent, bank charges, interest, other income and expense"]])
         + ul("<strong>Keep it short:</strong> add accounts only when you will report on them; use classes, tags or locations in QuickBooks or Xero for detail instead of dozens of accounts.",
              "<strong>Match the tax return:</strong> map each account to the lines of Form 1120, Form 1065 or Schedule C so year-end is a mapping exercise, not a rebuild.",
              "<strong>Inventory sellers</strong> need COGS and settlement clearing accounts - see " + L("fba", "accounting for Amazon FBA sellers") + ".")),
        ("/ What changes for single-member, multi-member and foreign-owned LLCs", "Equity and related-party accounts.",
         ul("<strong>Single-member LLC:</strong> one owner contributions account and one owner draws account; a US owner's activity flows to Schedule C - see " + L("smllc", "single-member LLC tax filing requirements") + ".",
            "<strong>Multi-member LLC (partnership):</strong> a capital account and a draw account for each member, so each member's capital can be reported on the Schedule K-1 - see " + L("k1", "US LLC with Indian members (K-1)") + ".",
            "<strong>Foreign-owned single-member LLC:</strong> separate accounts for contributions, distributions, loans to or from the owner, and payments to related companies, because these are reportable transactions on Form 5472 - see " + L("5472", "how to file Form 5472") + ".",
            "<strong>LLC taxed as a C corporation:</strong> equity becomes paid-in capital and retained earnings, and owner payments are salary, dividends or loans - not draws.",
            "<strong>Keeping it clean every month:</strong> see " + L("month", "monthly bookkeeping checklist") + ", " + L("qbo", "QuickBooks clean-up and catch-up") + " and " + L("us", "US bookkeeping and tax for Indian founders") + ".",
            "<strong>Doing it yourself?</strong> see " + L("need", "do I need an accountant for my US LLC") + ".")
         + call_box("LLC chart of accounts and bookkeeping", ["Chart of accounts set-up in QuickBooks or Xero",
                                                             "Member capital and draw accounts",
                                                             "Related-party accounts for Form 5472",
                                                             "Monthly reconciliation and close",
                                                             "Form 1120, 1065 and 5472 at year-end"],
                    "State, owners, software, backlog.")
         + sources("AccountingCoach, chart of accounts explanation and sample; Small Business Trends, sample chart of accounts and typical numbering; Bench, chart of accounts guide; Corporate Finance Institute and Wikipedia, chart of accounts (numbering conventions vary); IRS Form 1065 Schedule K-1 and Form 5472 instructions as summarised in site guides.")),
    ],
    faqs=[("What is a chart of accounts for an LLC?", "The list of all accounts the LLC records transactions in, grouped into assets, liabilities, equity, revenue and expenses, usually numbered so reports and tax returns line up."),
          ("What are the major components of a chart of accounts?", "Assets, liabilities, equity, revenue and expenses. Many charts split expenses into cost of sales and operating expenses, with other income and expense at the end."),
          ("How should LLC accounts be numbered?", "A common layout is assets 1000s, liabilities 2000s, equity 3000s, revenue 4000s and expenses 5000s and up. Conventions vary - consistency matters more than the exact numbers."),
          ("How is a multi-member LLC chart different?", "It keeps a capital account and a draw account for each member, so each member's capital can be tracked and reported on the Schedule K-1."),
          ("What extra accounts does a foreign-owned LLC need?", "Separate accounts for contributions, distributions, loans and other payments with the foreign owner and related parties, because these are reported on Form 5472."),
          ("What should I send to start?", "WhatsApp +91 78018 87130 or email info@bharatquantumprospera.com with the LLC's owners, software and pending months. Or book a call directly.")],
    related=[(P["month"], "Monthly bookkeeping checklist"),
             (P["qbo"], "QuickBooks clean-up and catch-up"),
             (P["5472"], "How to file Form 5472"),
             (P["k1"], "US LLC with Indian members (K-1)")],
    cta_h="Setting up the books for a US LLC?", cta_b=C,
    keywords="chart of accounts for llc, sample chart of accounts for llc, llc chart of accounts template, major components of chart of accounts, chart of accounts numbering, chart of accounts for llc partnership, multi member llc capital accounts, owner draw account llc, chart of accounts for foreign owned llc, form 5472 related party accounts, quickbooks chart of accounts llc, chart of accounts saas llc",
    desc="Chart of accounts for an LLC (2026): the five major components, a sample numbering layout (1000s to 6000s), single-member owner equity vs multi-member capital accounts for K-1s, and the related-party accounts a foreign-owned LLC needs for Form 5472.",
    howto={"name": "How to set up a chart of accounts for an LLC", "description": "Structure, equity, related parties, map.", "steps": [
        {"name": "Structure", "text": "Create the five components with a consistent numbering range and only the accounts you will report on."},
        {"name": "Equity", "text": "Add owner contributions and draws for a single-member LLC, or capital and draw accounts for each member of a multi-member LLC."},
        {"name": "Related parties", "text": "For a foreign-owned LLC, add separate accounts for contributions, distributions, loans and payments with the owner and related parties."},
        {"name": "Map", "text": "Map each account to the tax return lines (Form 1120, 1065 or Schedule C) and review the chart at year-end."}]})]

for p in PAGES:
    html = page(slug=p["slug"], title=p["title"], description=p["desc"], keywords=p["keywords"], hero_kicker=p["kicker"],
                hero_title_html=f'{p["title"]}, <em>{p["em"]}</em>', hero_lead=p["lead"], sections=p["sections"], faqs=p["faqs"],
                related=[(h, "Related", t) for h, t in p["related"]], cta_headline=p["cta_h"], cta_body=p["cta_b"], howto=p["howto"])
    write_page(p["slug"], html)
print("Batch ZZZZZ complete")
