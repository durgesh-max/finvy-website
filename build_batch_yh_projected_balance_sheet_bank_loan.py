# -*- coding: utf-8 -*-
"""Batch YH (6 Dec 2026): projected balance sheet for a bank loan - demand sweep ac349 (6 Dec) found 'projected balance sheet for bank loan'
(pdf / excel / format / sbi), '... for mudra loan', '... for term loan' in all 7 markets; site had a CMA / DPR page that mentions projections but
no dedicated projected balance sheet page.
Verified: PMMY categories Shishu up to INR 50,000, Kishor above 50,000 to 5 lakh, Tarun above 5 lakh to 10 lakh, Tarun Plus above 10 lakh to 20
lakh for borrowers who repaid a Tarun loan (BankBazaar; Paisabazaar; Indian Bank Tarun Plus page; Business Today) - one source (Bajaj Finserv)
describes a different Tarun Plus range - attributed; higher Mudra categories ask for a business plan / project report with projected income,
asset-liability statement and recent ITRs (Bajaj Finserv) - requirements vary by lender; SAE 3400 (ICAI) governs a CA's examination of prospective
financial information such as forecasts for lenders, gives moderate assurance and cannot vouch that results will be achieved (ICAI KB; WIRC;
ClearTax; TaxGuru); CMA ratios (current ratio, DSCR, TOL/TNW) per site CMA page. No fees."""
import advisory_lib as A
from advisory_lib import ul, table, call_box, sources
from build_lib import page, write_page

A.UPDATED = "Last updated: 6 December 2026."
SLUG = "projected-balance-sheet-for-bank-loan-mudra-term-loan-cc-limit-format-assumptions-dscr-current-ratio-ca-certified-sae-3400-2026"

P = {
    "cma": "cma-report-for-bank-loan-india-cma-data-format-mpbf-dscr-project-report-dpr-msme-loan-documents-list-ca-certified-2026.html",
    "stock": "stock-audit-for-bank-loan-india-drawing-power-calculation-stock-statement-cash-credit-ineligible-stock-debtors-ageing-npa-90-days-2026.html",
    "networth": "net-worth-certificate-by-ca-india-format-for-individual-visa-tender-bank-loan-udin-icai-guidance-note-valuation-basis-2026.html",
    "turnover": "turnover-certificate-by-ca-for-gem-tender-provisional-balance-sheet-signed-by-ca-udin-compilation-gst-reconciliation-india-2026.html",
}
def L(k, t):
    return f'<a href="{P[k]}">{t}</a>'

C = ("WhatsApp +91 78018 87130 or email info@bharatquantumprospera.com with the loan type (Mudra, term loan, cash credit), the amount band, the "
     "bank, your last two years' accounts and ITRs and what the money is for. Or book a call directly.")
PAGES = [dict(
    slug=SLUG,
    title="Projected Balance Sheet for a Bank Loan (2026): Mudra, Term Loan and Cash Credit - Format, Assumptions, DSCR and Current Ratio, and CA Certification",
    em="banks lend on believable numbers - projections that tie back to your GST returns and ITRs get approved faster.",
    kicker="/ MSMEs, traders, manufacturers, service businesses and startups applying for loans &middot; Bank finance &middot; Updated 2026-12-06",
    lead=("<strong>A projected balance sheet shows what the business expects to own and owe at the end of each of the next few years if the loan is given - usually alongside a projected profit and loss account and cash flow. "
          "Banks use it to test repayment capacity (DSCR for term loans), working capital need (current ratio and drawing power for cash credit) and leverage (TOL/TNW). "
          "Under the PM Mudra Yojana the categories run from Shishu (up to INR 50,000) and Kishor (up to INR 5 lakh) to Tarun (up to INR 10 lakh) and Tarun Plus (up to INR 20 lakh for borrowers who repaid a Tarun loan, per most sources); higher categories usually ask for a business plan with projected income and recent ITRs. "
          "A chartered accountant can prepare or examine the projections - an examination under ICAI's SAE 3400 gives moderate assurance on the assumptions, not a promise the numbers will be met.</strong>"),
    sections=[
        ("/ What a projected balance sheet contains", "Typical layout - follow the bank's own format if it gives one.",
         table(["Section", "What goes in"], [
             ["Capital and reserves", "Opening capital, fresh capital, retained profit from the projected P&amp;L"],
             ["Term loans", "The new loan and existing loans, reducing as per the repayment schedule"],
             ["Working capital borrowings", "Cash credit or overdraft limit used at year-end"],
             ["Current liabilities", "Creditors, statutory dues, provisions"],
             ["Fixed assets", "Existing assets plus assets bought from the loan, less depreciation"],
             ["Current assets", "Stock, debtors, cash - in line with holding periods the bank accepts"],
             ["Key ratios", "DSCR, current ratio, TOL/TNW, interest cover"]])
         + ul("<strong>Full CMA data and project report:</strong> see " + L("cma", "CMA report and DPR for bank loans") + ".",
              "<strong>Cash credit after sanction:</strong> see " + L("stock", "stock statements and drawing power") + ".",
              "<strong>Promoter net worth:</strong> see " + L("networth", "net worth certificate by a CA") + ".")),
        ("/ Making projections the bank believes", "Practical points.",
         ul("<strong>Start from actuals:</strong> the base year must match audited accounts, ITRs and GST returns.",
            "<strong>Explain growth:</strong> tie sales growth to orders, capacity or new outlets - not a flat percentage.",
            "<strong>Match the loan purpose:</strong> machinery bought, stock built or premises fitted out should appear in the right year.",
            "<strong>Check the ratios:</strong> weak DSCR or current ratio is the most common reason proposals come back.",
            "<strong>Keep assumptions in writing:</strong> a short note on prices, margins and holding periods helps the credit officer.",
            "<strong>Turnover proof:</strong> some banks also want a CA turnover certificate - see " + L("turnover", "turnover certificate by a CA") + ".")
         + call_box("loan projections", ["Projected balance sheet, P&amp;L and cash flow",
                                         "CMA data and project report",
                                         "Mudra, term loan and cash credit proposals",
                                         "Examination of projections under SAE 3400",
                                         "Net worth and turnover certificates"],
                    "Loan type, amount band, last two years' accounts.")
         + sources("Pradhan Mantri MUDRA Yojana category limits (BankBazaar; Paisabazaar; Indian Bank Tarun Plus; Business Today; Bajaj Finserv); ICAI SAE 3400 The Examination of Prospective Financial Information (ICAI knowledge base; WIRC material; ClearTax; TaxGuru); bank CMA formats.")),
    ],
    faqs=[("What is a projected balance sheet for a bank loan?", "A statement of what the business expects to own and owe at the end of each of the next few years if the loan is given, prepared with a projected P&amp;L and cash flow."),
          ("Is a projected balance sheet needed for a Mudra loan?", "For higher categories such as Tarun and Tarun Plus, banks usually ask for a business plan with projected income and recent ITRs; requirements vary by lender."),
          ("What are the Mudra loan categories?", "Shishu up to INR 50,000, Kishor up to INR 5 lakh, Tarun up to INR 10 lakh and Tarun Plus up to INR 20 lakh for borrowers who repaid a Tarun loan, per most sources."),
          ("Which ratios do banks check in projections?", "DSCR for term loans, current ratio and drawing power for working capital, and TOL/TNW for leverage."),
          ("Can a CA certify projections?", "A CA can examine projections under ICAI's SAE 3400, which gives moderate assurance on the assumptions but cannot promise the results will be achieved."),
          ("What should I send to start?", "WhatsApp +91 78018 87130 or email info@bharatquantumprospera.com with the loan type, amount band and last two years' accounts. Or book a call directly.")],
    related=[(P["cma"], "CMA report and DPR for bank loans"),
             (P["stock"], "Stock statements and drawing power"),
             (P["networth"], "Net worth certificate by a CA"),
             (P["turnover"], "Turnover certificate by a CA")],
    cta_h="Applying for a loan and need projections?", cta_b=C,
    keywords="projected balance sheet for bank loan, projected balance sheet format, projected balance sheet for mudra loan, projected balance sheet for term loan, projected balance sheet excel, projected financial statements for bank loan, dscr current ratio projections, ca certified projections sae 3400, mudra loan tarun plus 20 lakh, cash credit projections",
    desc="Projected balance sheet for a bank loan (2026): what it contains, how banks test DSCR, current ratio and TOL/TNW, Mudra categories (Shishu, Kishor, Tarun, Tarun Plus up to INR 20 lakh), and how a CA prepares or examines projections under ICAI SAE 3400.",
    howto={"name": "How to prepare a projected balance sheet for a bank loan", "description": "Base year, assumptions, statements, ratios, review.", "steps": [
        {"name": "Base year", "text": "Start from audited accounts that match ITRs and GST returns."},
        {"name": "Assumptions", "text": "Set sales, margins, holding periods and the loan schedule in writing."},
        {"name": "Statements", "text": "Build the projected P&L, balance sheet and cash flow for each year."},
        {"name": "Ratios", "text": "Check DSCR, current ratio and TOL/TNW against what the bank expects."},
        {"name": "Review", "text": "Have a CA prepare or examine the projections before submitting."}]})]

for p in PAGES:
    html = page(slug=p["slug"], title=p["title"], description=p["desc"], keywords=p["keywords"], hero_kicker=p["kicker"],
                hero_title_html=f'{p["title"]}, <em>{p["em"]}</em>', hero_lead=p["lead"], sections=p["sections"], faqs=p["faqs"],
                related=[(h, "Related", t) for h, t in p["related"]], cta_headline=p["cta_h"], cta_body=p["cta_b"], howto=p["howto"])
    write_page(p["slug"], html)
print("Batch YH complete")
