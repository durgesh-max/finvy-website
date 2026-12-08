# -*- coding: utf-8 -*-
"""Batch ZB9 (9 Dec 2026): UK director's loan account - can a director lend money to their company, and can a director borrow from it.
Lending: no Corporation Tax on money a director lends; interest is a business expense for the company and personal income for the director;
the company pays interest less 20% basic-rate income tax and reports / pays it quarterly on form CT61 (GOV.UK). No statutory time limit on
how long a director's loan to the company can stay outstanding - the loan terms govern. Borrowing: repay within 9 months of the accounting
period end or the company pays s455 Corporation Tax on the outstanding amount - GOV.UK guidance still shows 33.75% (32.5% before 6 April
2022), while several firms report 35.75% for loans made on or after 6 April 2026 because the rate follows the dividend upper rate raised in
the November 2025 Budget (attributed both ways); reported on CT600A; relief reclaimable 9 months and 1 day after the end of the period in
which the loan is repaid, written off or released, within 4 years (CT600A within 2 years, otherwise form L2P); 30-day / arrangement rules
(GBP 5,000 and GBP 15,000); over GBP 10,000 owed at any time = benefit in kind and Class 1 NIC, official rate 3.75% for 2026/27 (ACCA, ICAS;
reviewed quarterly); written off = Class 1 NIC through payroll and income tax through Self Assessment. Companies Act 2006 s197: member
approval for loans to directors, s207 exception where loans to a director and connected persons total no more than GBP 10,000
(legislation.gov.uk explanatory notes and s207 text).
Priority sweep ac423 (9 Dec): 'can a director lend money to his company', 'can directors borrow money from their company', 'how long can a
director loan money to his company uk', 'can a director loan money to his company uk' - 7 markets, coverage 0.40-0.50; site had no UK page.
Sourced: GOV.UK Director's loans (you owe your company money; you lend your company money); Hillier Hopkins, Accotax, Sleek, ANNA, TaxInsider
(35.75% from 6 April 2026); ACCA In Practice and ICAS (official rate 3.75% for 2026/27); legislation.gov.uk Companies Act 2006 s197, s207 and
explanatory notes. No fees quoted."""
import advisory_lib as A
from advisory_lib import ul, table, call_box, sources
from build_lib import page, write_page

A.UPDATED = "Last updated: 9 December 2026."
SLUG = "uk-directors-loan-account-2026-can-a-director-lend-money-to-or-borrow-from-their-company-s455-tax-9-months-10000-benefit-in-kind-30-day-rule-ct61-interest"

P = {
    "ukinc": "uk-incorporation-indian-founder.html",
    "annual": "uk-ltd-annual-accounts-corporation-tax-companies-house-compliance-for-indian-founders-2026-ct600-deadlines-19-25-percent-late-filing-penalties.html",
    "dirtax": "uk-limited-company-non-resident-director-tax-2026-director-living-in-india-fees-salary-paye-section-690-direction-india-uk-dtaa-article-17-dividends.html",
    "div": "uk-dividends-to-indian-resident-shareholders-2026-no-uk-withholding-tax-non-resident-tax-credit-change-taxed-in-india-schedule-fa-odi-repatriation.html",
    "foreign": "can-a-foreigner-open-a-company-in-the-uk-2026-non-resident-director-shareholder-identity-verification-registered-office-corporation-tax-3-months-visa-bank-account.html",
    "cs01": "uk-confirmation-statement-cs01-for-indian-owned-companies-2026-what-it-is-14-day-deadline-lawful-purpose-statement-registered-email-late-filing-risk.html",
}
def L(k, t):
    return f'<a href="{P[k]}">{t}</a>'

C = ("WhatsApp +91 78018 87130 or email info@bharatquantumprospera.com with the company's accounting year end, the current director's loan "
     "balance (owed to or by the director), when each amount was drawn or lent, and where the director lives for tax. Or book a call directly.")
PAGES = [dict(
    slug=SLUG,
    title="UK Director's Loan Account (2026): Can a Director Lend Money to, or Borrow From, Their Company?",
    em="yes to both - but borrowing triggers s455 tax if it is not repaid within 9 months of the year end.",
    kicker="/ Directors of UK limited companies, including those living abroad &middot; UK incorporation &middot; Updated 2026-12-09",
    lead=("<strong>Yes, a director can lend money to their own UK company, and there is no legal time limit on how long that loan can stay outstanding - the loan terms decide. The company pays no Corporation Tax on money it borrows from a director; any interest is a business expense for the company and taxable income for the director, and the company pays the interest net of 20% income tax and reports it quarterly on form CT61. "
          "A director can also borrow from the company, but if the loan is not repaid within 9 months of the end of the company's accounting period, the company pays s455 Corporation Tax on the amount still owed. GOV.UK guidance shows 33.75%; several firms report 35.75% for loans made on or after 6 April 2026, because the rate follows the dividend upper rate. The tax is refundable once the loan is repaid. "
          "Owing the company more than GBP 10,000 at any time also creates a benefit in kind, and loans to directors above GBP 10,000 generally need shareholder approval under the Companies Act 2006. "
          "CA Durgesh Chavda's team keeps director's loan accounts, CT600A and CT61 filings in order for UK companies run from India and elsewhere.</strong>"),
    sections=[
        ("/ Lending to the company vs borrowing from it", "The tax and company-law rules on each side.",
         table(["Point", "Director lends to the company", "Director borrows from the company"], [
             ["Allowed?", "Yes; no statutory time limit - set terms in a written loan agreement", "Yes, but loans over GBP 10,000 (with connected persons) generally need shareholder approval - Companies Act 2006 s197 / s207"],
             ["Corporation Tax", "None on money lent to the company", "s455 tax on the balance unpaid 9 months after the period end: 33.75% per GOV.UK guidance; 35.75% for loans made from 6 April 2026 per several firms"],
             ["Interest", "Business expense for the company; personal income for the director", "Interest-free or cheap loans above GBP 10,000 = benefit in kind at the official rate (3.75% for 2026/27, reviewed quarterly)"],
             ["Company reporting", "Pay interest less 20% income tax; report and pay quarterly on form CT61", "Show the balance on CT600A with the Company Tax Return; P11D and Class 1 NIC where it is a benefit"],
             ["Getting money back", "Company repays the director - not taxable as income", "s455 tax reclaimable 9 months and 1 day after the period end in which the loan is repaid, written off or released"],
             ["Written off?", "Director waives it - check the accounting and tax treatment first", "Class 1 NIC through payroll and income tax through Self Assessment"]])
         + ul("<strong>Repay-and-redraw rules:</strong> if a loan over GBP 5,000 is repaid and another GBP 5,000 or more is drawn within 30 days, or a loan over GBP 15,000 is repaid with a new loan already arranged, the s455 charge still applies (GOV.UK).",
              "<strong>Rate conflict:</strong> GOV.UK's director's loans guidance still shows 33.75%; firms including Hillier Hopkins, Accotax and Sleek report 35.75% for loans made on or after 6 April 2026. The date each loan was made decides the rate.",
              "<strong>Reclaim window:</strong> claim within 4 years - on CT600A within 2 years of the period end, otherwise on form L2P.")),
        ("/ Directors living outside the UK", "Common points for founders who run a UK company from India or elsewhere.",
         ul("<strong>Funding the company:</strong> a director's loan is a common way to fund a new UK company before revenue; keep a signed loan agreement and bank trail - see " + L("foreign", "opening a UK company from abroad") + ".",
            "<strong>Interest to a non-resident director:</strong> the 20% deduction and CT61 reporting apply to yearly interest; treaty relief may reduce UK tax - check before the first payment.",
            "<strong>Drawing money out:</strong> salary, dividends and loans are taxed differently - compare " + L("dirtax", "non-resident director pay") + " and " + L("div", "UK dividends to Indian-resident shareholders") + " before taking cash.",
            "<strong>Home-country rules:</strong> Indian residents should check overseas investment rules before lending to or borrowing from a foreign company they own - see " + L("ukinc", "UK incorporation for Indian founders") + ".",
            "<strong>Year-end:</strong> the director's loan balance appears in the accounts and CT600A - see " + L("annual", "UK Ltd annual compliance") + ".")
         + call_box("A UK director's loan account", ["Balance owed to or by the director and when each amount arose", "s455 exposure, repayment timing and the 30-day rule", "Benefit in kind, P11D and NIC", "Interest, CT61 and treaty relief for non-resident directors", "Shareholder approval under the Companies Act"],
                    "Last filed accounts and CT600, the loan account ledger, bank statements, any loan agreement and board or shareholder minutes.")
         + sources("GOV.UK - Director's loans (if you owe your company money; if you lend your company money): 9-month repayment window, s455 Corporation Tax at 33.75% (32.5% before 6 April 2022), CT600A, GBP 5,000 / GBP 15,000 repay-and-redraw rules, GBP 10,000 benefit in kind, reclaim 9 months and 1 day after the period end, 4-year limit, form L2P, write-off treatment, interest less 20% income tax and CT61; Hillier Hopkins, Accotax, Sleek, ANNA and TaxInsider on the 35.75% rate for loans made on or after 6 April 2026; ACCA In Practice and ICAS on the 3.75% official rate for 2026/27; legislation.gov.uk - Companies Act 2006 sections 197 and 207 and explanatory notes (member approval; GBP 10,000 small-loan exception).")),
    ],
    faqs=[
        ("Can a director lend money to their own UK company?", "Yes. The company pays no Corporation Tax on the money borrowed; interest, if charged, is a business expense for the company and taxable income for the director, paid net of 20% income tax and reported on form CT61."),
        ("How long can a director loan money to their company in the UK?", "There is no statutory time limit - the loan agreement sets the terms, and the company can repay whenever it has funds."),
        ("Can a director borrow money from their company?", "Yes, but if the loan is not repaid within 9 months of the end of the accounting period the company pays s455 tax on the balance, and loans above GBP 10,000 generally need shareholder approval."),
        ("What is the s455 tax rate in 2026?", "GOV.UK guidance shows 33.75%; several firms report 35.75% for loans made on or after 6 April 2026 because the rate follows the dividend upper rate. The tax is refundable after repayment."),
        ("Is a director's loan a benefit in kind?", "If the director owes the company more than GBP 10,000 at any time in the tax year and pays less than the official rate of interest (3.75% for 2026/27), it is a taxable benefit with Class 1 NIC."),
        ("How do I start?", C),
    ],
    related=[(P["annual"], "UK Ltd annual compliance"), (P["dirtax"], "Non-resident director tax"), (P["div"], "UK dividends to Indian shareholders"), (P["foreign"], "Can a foreigner open a UK company")],
    cta_h="Get your director's loan account in order",
    cta_b="CA Durgesh Chavda's team reviews the loan account, s455 exposure, CT600A and CT61 filings for UK companies run from abroad.",
    keywords="can a director lend money to his company uk, how long can a director loan money to his company uk, can directors borrow money from their company, directors loan account uk, s455 tax 2026, s455 35.75%, director loan 9 months, director loan benefit in kind 10000, ct61 interest director loan, ca durgesh chavda",
    desc="Can a UK director lend money to, or borrow from, their company? Yes - lending is tax-neutral (interest via CT61); borrowing triggers s455 tax if unpaid 9 months after year end (33.75% per GOV.UK, 35.75% from April 2026 per firms), GBP 10,000 rules.",
    howto={"name": "How to handle a UK director's loan", "description": "Record, approve, repay or report.", "steps": [
        {"name": "Record every movement", "text": "Keep a director's loan account showing each amount lent or drawn, with dates and a written agreement."},
        {"name": "Check approval and benefits", "text": "Get shareholder approval for loans to a director over GBP 10,000 and report any benefit in kind on P11D."},
        {"name": "Repay before the deadline", "text": "Repay an overdrawn balance within 9 months of the year end, without redrawing within 30 days."},
        {"name": "Report and reclaim", "text": "Report on CT600A, pay any s455 tax, and reclaim it 9 months and 1 day after the period in which the loan is repaid."}]},
)]

for p in PAGES:
    html = page(slug=p["slug"], title=p["title"], description=p["desc"], keywords=p["keywords"], hero_kicker=p["kicker"],
                hero_title_html=f'{p["title"]}, <em>{p["em"]}</em>', hero_lead=p["lead"], sections=p["sections"], faqs=p["faqs"],
                related=[(h, "Related", t) for h, t in p["related"]], cta_headline=p["cta_h"], cta_body=p["cta_b"], howto=p["howto"])
    write_page(p["slug"], html)
print("Batch ZB9 complete")
