# -*- coding: utf-8 -*-
"""Batch QI (30 Nov 2026): CMA report / CMA data and project report for bank loans in India - CMA (Credit Monitoring Arrangement) data
is a standardised package of past and projected financials that banks use to appraise working capital and term loans (format attributed
in practice to the Indian Banks' Association / RBI-era credit norms - attribution varies in sources); typical sections: existing credit
limits, operating statement, analysis of balance sheet, comparative statement of current assets and current liabilities, maximum
permissible bank finance (MPBF) computation (Tandon method I / II or turnover / Nayak method as the bank requires), fund flow statement and
ratio analysis (current ratio, DSCR, interest coverage, debt-equity, TOL/TNW); horizon usually two to three years of actuals plus current
year estimate and projections for the loan period; working capital proposals focus on MPBF and current ratio, term loans on DSCR and
projected cash flows; a project report / detailed project report (DPR) for new units covers promoters, project cost, means of finance,
technical feasibility, projected profitability, DSCR and break-even; MSME loan documents generally include KYC, Udyam registration, GST
returns, ITRs and audited financials for recent years, bank statements, CMA / project report, collateral papers; lender formats differ -
use the bank's template; projections must be realistic and consistent with GST / ITR data; CA certification with UDIN where the bank
asks (site UDIN page).
Demand: sweep ac325 (30 Nov 2026), all 7 markets: 'cma report for bank loan' (0.50), 'cma report for bank loan format / pdf / excel /
online / in hindi' (0.40), 'cma data for bank loan format' (0.40), 'project report for loan approval / application' (0.50), 'ca certified
dpr for bank loan' (0.40), 'msme loan documents required / list' (0.50). No CMA / project report / loan documentation page on the site.
Direct CA service demand. User steer 26 Nov 2026.
Facts (verified by web search 30 Nov 2026 - ClearTax on credit monitoring arrangement, Taxguru articles on CMA reports, Patron
Accounting, Sharda Associates (CA firm notes on CMA sections and MPBF), CalcGuru template, SlideShare explainers). No prices or fees
(the 'charges' searches are not answered with amounts); no bank portal paths. advisory_lib.contact() is not used."""
import advisory_lib as A
from advisory_lib import ul, table, call_box, sources
from build_lib import page, write_page

A.UPDATED = "Last updated: 30 November 2026."
SLUG = "cma-report-for-bank-loan-india-cma-data-format-mpbf-dscr-project-report-dpr-msme-loan-documents-list-ca-certified-2026"

C = ("WhatsApp +91 78018 87130 or email info@bharatquantumprospera.com with the loan type and amount you plan to request (working capital, "
     "term loan, MSME scheme), the bank's format if given, financial statements and ITRs for recent years, GST returns, current "
     "year figures to date, existing loans, and the project details for a new unit. Or book a call directly.")
PAGES = [dict(
    slug=SLUG,
    title="CMA Report for Bank Loan in India (2026): CMA Data Format, MPBF and DSCR, Project Report (DPR) and the MSME Loan Documents List",
    em="numbers the bank can trust - consistent with your GST and ITR.",
    kicker="/ MSMEs, traders, manufacturers and startups seeking bank finance &middot; Loan documentation &middot; Updated 2026-11-30",
    lead=("<strong>Banks appraise working capital and term loans on CMA data - a standard package of past and projected financials with an operating statement, balance sheet analysis, current assets and liabilities, the maximum permissible bank finance (MPBF), a fund flow statement and ratios such as current ratio and DSCR. "
          "New units add a project report (DPR) with project cost, means of finance and projected profitability. "
          "The projections must be realistic and match your GST returns and ITRs - mismatches are the most common reason proposals stall.</strong>"),
    sections=[
        ("/ What a CMA report contains", "The standard sections.",
         table(["Section", "What it shows"], [
             ["Existing and proposed credit limits", "Current facilities and the limits requested"],
             ["Operating statement", "Sales, costs and profit - actuals, current estimate and projections"],
             ["Analysis of balance sheet", "Assets, liabilities and net worth over the same years"],
             ["Current assets and liabilities", "Inventory, receivables, creditors - holding levels"],
             ["MPBF computation", "Maximum permissible bank finance by the method the bank uses"],
             ["Fund flow and ratios", "Sources and uses of funds; current ratio, DSCR, interest cover, debt-equity, TOL/TNW"]])
         + ul("<strong>Working capital vs term loan:</strong> working capital proposals turn on MPBF and the current ratio; term loans turn on DSCR and projected cash flows.",
              "<strong>Use the bank's format:</strong> lenders differ in templates and MPBF method - confirm before preparing.")),
        ("/ Project report and loan documents", "For new units and MSME loans.",
         ul("<strong>Project report (DPR):</strong> promoters and experience, project cost, means of finance, technical and market feasibility, projected profitability, DSCR and break-even.",
            "<strong>Typical MSME loan documents:</strong> KYC of the business and promoters, Udyam registration, GST returns, ITRs and audited financials for recent years, bank statements, CMA or project report, collateral papers.",
            "<strong>Consistency checks:</strong> sales in projections should reconcile with GST returns; profits and capital with ITRs and audited accounts.",
            "<strong>Provisional statements:</strong> current-year provisional financials may be asked for - keep them supported by books.",
            "<strong>CA certification:</strong> where the bank asks for certified data, the certificate carries a UDIN - see the UDIN page.",
            "<strong>Government schemes:</strong> collateral-free and subsidised MSME schemes have their own eligibility and documentation.")
         + call_box("Bank loan documentation", ["CMA data preparation",
                                                "Project report / DPR",
                                                "MPBF and ratio review",
                                                "Provisional financials and certification",
                                                "Loan document checklist"],
                    "Loan type, bank format, financials, GST, existing loans, project details.")
         + sources("Bank credit appraisal practice; ClearTax on credit monitoring arrangement; Taxguru, Patron Accounting, Sharda Associates and CalcGuru notes on CMA data; site UDIN verification, MSME, Udyam registration, audit applicability and books of accounts pages.")),
    ],
    faqs=[("What is a CMA report for a bank loan?", "Credit Monitoring Arrangement data - a standard package of past and projected financials banks use to appraise working capital and term loans, with an operating statement, balance sheet analysis, current assets and liabilities, MPBF, fund flow and ratios."),
          ("What is MPBF in CMA data?", "Maximum permissible bank finance - the part of working capital the bank will fund, computed by the method the bank uses after the borrower's own contribution."),
          ("How many years of projections are needed in a CMA report?", "Usually two to three years of actuals, the current year estimate and projections for the loan period - follow the bank's template."),
          ("What is the difference between a CMA report and a project report?", "A CMA report analyses an existing business's financials for limits; a project report (DPR) sets out a new project's cost, means of finance, feasibility and projected profitability."),
          ("What documents are required for an MSME loan?", "Generally KYC, Udyam registration, GST returns, ITRs and audited financials for recent years, bank statements, CMA data or a project report, and collateral papers. Banks may ask for more."),
          ("What should I send to start?", "WhatsApp +91 78018 87130 or email info@bharatquantumprospera.com with loan type, bank format, financials, GST returns, existing loans and project details. Or book a call directly.")],
    related=[("how-to-verify-ca-membership-number-udin-verification-icai-certificate-of-practice-india-2026.html", "UDIN and CA certificate verification"),
             ("udyam-msme-registration-benefits-india-2026.html", "Udyam MSME registration"),
             ("books-of-accounts-for-sole-proprietorship-india-section-44aa-limits-2-5-lakh-25-lakh-specified-profession-rule-6f-retention-penalty-271a-2026.html", "Books of accounts"),
             ("audit-applicability-india-company-llp-partnership-proprietorship-trust-statutory-tax-audit-limits-2026.html", "Audit applicability")],
    cta_h="Applying for a bank loan?", cta_b=C,
    keywords="cma report for bank loan, cma data for bank loan format, cma report format, mpbf calculation, dscr bank loan, project report for loan approval, ca certified dpr for bank loan, msme loan documents required, msme loan documents list, provisional balance sheet for bank loan",
    desc="CMA report for bank loan in India: CMA data sections (operating statement, balance sheet analysis, current assets and liabilities, MPBF, fund flow, ratios like DSCR), project report / DPR for new units, MSME loan documents list, consistency with GST and ITR, CA certification with UDIN.",
    howto={"name": "How to prepare loan documents for a bank", "description": "Format, data, project, documents.", "steps": [
        {"name": "Get the bank's format", "text": "Confirm the CMA template and MPBF method the bank uses."},
        {"name": "Prepare CMA data", "text": "Actuals, current estimate and projections reconciled with GST and ITR."},
        {"name": "Add the project report", "text": "For new units: cost, means of finance, feasibility, DSCR and break-even."},
        {"name": "Assemble documents", "text": "KYC, Udyam, GST returns, ITRs, financials, bank statements, collateral papers."}]})]

for p in PAGES:
    html = page(slug=p["slug"], title=p["title"], description=p["desc"], keywords=p["keywords"], hero_kicker=p["kicker"],
                hero_title_html=f'{p["title"]}, <em>{p["em"]}</em>', hero_lead=p["lead"], sections=p["sections"], faqs=p["faqs"],
                related=[(h, "Related", t) for h, t in p["related"]], cta_headline=p["cta_h"], cta_body=p["cta_b"], howto=p["howto"])
    write_page(p["slug"], html)
print("Batch QI complete")
