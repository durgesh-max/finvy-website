# -*- coding: utf-8 -*-
"""Batch ZA2 (8 Dec 2026): Due diligence report format for a private limited company - section-wise structure of a financial, tax and
legal due diligence report (executive summary and red flags, scope and limitations, business and structure, quality of earnings, net
debt and debt-like items, working capital, tax, secretarial / legal, HR, deal recommendations), what lenders and investors look for,
and how buyers use it in the SPA.
Priority sweep ac416 (8 Dec) found 'due diligence report format for private limited company' (coverage 0.57), 'due diligence report
format for bank pdf' (0.50) and 'due diligence report format under companies act 2013' (0.50) in all 7 markets; site has DD checklist,
types, QoE, sell-side and transaction pages but no report-format page (user priority: due diligence).
Sourced: Treelife (India FDD outputs - quality of earnings normalising EBITDA, net debt and debt-like items such as unpaid statutory
dues, gratuity, leave encashment, customer advances and disputed tax demands, normalised working capital peg, tax exposure review,
red-flag summary; GSTR-3B vs GSTR-2B ITC mismatch risk); DealRoom (QoE as the largest workstream, NWC target from trailing average,
deliverables - adjusted EBITDA bridge, NWC target, debt and cash schedule, risk register); PKC India (earnings quality, hidden
liabilities, tax issues as usual red flags); BDO India and Grant Thornton Bharat (scope). No prescribed statutory format - ICAI / Companies
Act 2013 do not lay down a DD report format (stated as such). No fees."""
import advisory_lib as A
from advisory_lib import ul, table, call_box, sources
from build_lib import page, write_page

A.UPDATED = "Last updated: 8 December 2026."
SLUG = "due-diligence-report-format-for-private-limited-company-2026-section-wise-structure-financial-tax-legal-red-flags-quality-of-earnings-net-debt-for-bank-investor-buyer"

P = {
    "types": "types-of-due-diligence-india-financial-tax-legal-hr-commercial-forensic-esg-2026.html",
    "check": "due-diligence-checklist-for-buying-a-business-india-2026-small-business-private-company-financial-tax-gst-legal-hr-share-vs-business-purchase.html",
    "qoe": "quality-of-earnings-report-2026-what-it-looks-like-example-structure-adjusted-ebitda-proof-of-cash-net-working-capital-sba-3-million-rule-indian-target.html",
    "tdd": "transaction-due-diligence-india-for-global-buyers.html",
    "sell": "sell-side-due-diligence-india-selling-indian-company-to-foreign-buyer-2026.html",
    "angel": "angel-investing-due-diligence-india-2026-checklist-before-investing-in-a-startup-cap-table-mca-filings-ip-assignment-financials-pas-3-fc-gpr-red-flags.html",
    "tech": "technical-due-diligence-for-startups-2026-what-investors-check-architecture-code-security-open-source-tech-debt-key-person-risk-how-it-fits-financial-tax-legal-dd-india.html",
    "vdd": "vendor-due-diligence.html",
}
def L(k, t):
    return f'<a href="{P[k]}">{t}</a>'

C = ("WhatsApp +91 78018 87130 or email info@bharatquantumprospera.com with the target company's name, who the report is for (buyer, investor or "
     "lender), the deal type and the timeline. Or book a call directly.")
PAGES = [dict(
    slug=SLUG,
    title="Due Diligence Report Format for a Private Limited Company (2026): Section-Wise Structure, Red Flags and What Readers Look For",
    em="the findings matter less than how clearly the report turns them into price, conditions and protections.",
    kicker="/ Buyers, investors, lenders and promoters &middot; Due diligence &middot; Updated 2026-12-08",
    lead=("<strong>A due diligence report on a private limited company usually opens with an executive summary and a red-flag list, then sets out the scope and limitations, the business and group structure, quality of earnings (normalised EBITDA), net debt and debt-like items, working capital, tax exposures, secretarial and legal compliance, HR and statutory dues, and closes with recommendations for the deal documents. "
          "There is no statutory format - the Companies Act 2013 and ICAI do not prescribe one - so the structure follows what the reader needs: a buyer wants price adjustments and indemnities, an investor wants cap table and governance comfort, and a lender wants cash flow, security and compliance. "
          "Typical Indian red flags include weak earnings quality, hidden liabilities such as unpaid statutory dues, gratuity and disputed tax demands, and GST input tax credit claimed in GSTR-3B that does not match GSTR-2B. "
          "CA Durgesh Chavda's team prepares financial, tax and secretarial due diligence reports on Indian private companies for foreign and Indian buyers, investors and lenders.</strong>"),
    sections=[
        ("/ Section-wise structure of a due diligence report", "A format that works for most private company deals.",
         table(["Section", "What it contains", "Why the reader needs it"], [
             ["1. Executive summary and red flags", "Key findings ranked by impact, deal breakers, quantified exposures", "Most readers decide from this page"],
             ["2. Scope, sources and limitations", "Period covered, documents reviewed, management access, what was not tested", "Defines what the report can be relied on for"],
             ["3. Business and group structure", "Shareholding, subsidiaries, related parties, key contracts", "Who really owns and controls the business"],
             ["4. Quality of earnings", "Reported vs normalised EBITDA, one-off and non-recurring items, revenue recognition", "Basis for valuation - see " + L("qoe", "quality of earnings report")],
             ["5. Net debt and debt-like items", "Borrowings, unpaid statutory dues, gratuity, leave encashment, customer advances, disputed demands", "Enterprise value to equity value bridge"],
             ["6. Working capital", "Normalised working capital, trends, ageing of receivables and payables", "Sets the working capital peg"],
             ["7. Tax", "Income tax, TDS, GST (including GSTR-3B vs GSTR-2B), transfer pricing, open assessments", "Indemnities and specific escrows"],
             ["8. Secretarial and legal", "MCA filings, share allotments, FEMA filings for foreign investment, licences, litigation", "Clean title to shares and conditions precedent"],
             ["9. HR and statutory dues", "PF, ESI, gratuity, key employee contracts, ESOPs", "Hidden liabilities and retention"],
             ["10. Recommendations", "Price adjustments, conditions precedent, indemnities, warranties, post-closing actions", "Feeds the share purchase agreement"]])
         + ul("<strong>Quantify where possible:</strong> a finding with an estimated amount and a suggested treatment (price, escrow, indemnity) is far more useful than a list of observations.",
              "<strong>Rank, do not just list:</strong> separate deal breakers from items to fix before or after closing.",
              "<strong>Match the scope to the deal</strong> - see " + L("types", "types of due diligence") + " and " + L("check", "due diligence checklist for buying a business") + ".")),
        ("/ How buyers, investors and lenders read the report", "Same company, different questions.",
         ul("<strong>Foreign or Indian buyer:</strong> focuses on normalised EBITDA, net debt, working capital and tax exposures that move the price - see " + L("tdd", "transaction due diligence for global buyers") + ".",
            "<strong>Investor:</strong> focuses on cap table, past allotments and FEMA filings, governance and the use of funds - see " + L("angel", "angel investing due diligence") + " and " + L("tech", "technical due diligence for startups") + ".",
            "<strong>Lender or bank:</strong> focuses on cash flow, existing charges and security, statutory compliance and the borrower's records.",
            "<strong>Seller:</strong> a vendor or sell-side report finds issues before the buyer does - see " + L("sell", "sell-side due diligence") + " and " + L("vdd", "vendor due diligence") + ".",
            "<strong>Common red flags to test for:</strong> revenue booked ahead of delivery, related-party transactions off market, unpaid PF or TDS, unreconciled GST credit, unfiled FEMA returns for foreign investment and allotments without proper MCA filings.")
         + call_box("Due diligence reports on Indian private companies", ["Financial due diligence and quality of earnings",
                                                                       "Tax and GST due diligence",
                                                                       "Secretarial and FEMA review",
                                                                       "Red-flag report for lenders and investors",
                                                                       "SPA inputs: price, indemnities, conditions"],
                    "Target, reader, deal type, timeline.")
         + sources("Treelife, financial due diligence services in India (outputs and red flags); DealRoom, how to conduct financial due diligence; PKC India, financial due diligence in India - what it covers; BDO India and Grant Thornton Bharat, due diligence services; site guides on quality of earnings, types of due diligence and transaction due diligence. No statutory report format is prescribed under the Companies Act 2013.")),
    ],
    faqs=[("What is the format of a due diligence report?", "Typically an executive summary with red flags, scope and limitations, business and group structure, quality of earnings, net debt and debt-like items, working capital, tax, secretarial and legal, HR and statutory dues, and recommendations for the deal documents."),
          ("Is there a prescribed due diligence report format under the Companies Act 2013?", "No. Neither the Companies Act 2013 nor ICAI prescribes a format; the structure is agreed in the engagement and follows what the buyer, investor or lender needs."),
          ("What does a bank look for in a due diligence report?", "Cash flow and repayment capacity, existing borrowings and charges, security, statutory compliance and the reliability of the borrower's records."),
          ("What are common red flags in Indian private companies?", "Weak earnings quality, hidden liabilities such as unpaid statutory dues and gratuity, disputed tax demands, GST credit that does not match GSTR-2B, and missing MCA or FEMA filings."),
          ("How long is a due diligence report?", "It depends on scope and size. The executive summary should be short enough to read in minutes, with detailed sections and annexures behind it."),
          ("What should I send to start?", "WhatsApp +91 78018 87130 or email info@bharatquantumprospera.com with the target, the reader of the report, the deal type and the timeline. Or book a call directly.")],
    related=[(P["qoe"], "Quality of earnings report"),
             (P["types"], "Types of due diligence"),
             (P["check"], "Due diligence checklist for buying a business"),
             (P["tdd"], "Transaction due diligence for global buyers")],
    cta_h="Need a due diligence report on an Indian company?", cta_b=C,
    keywords="due diligence report format, due diligence report format for private limited company, due diligence report format for bank, due diligence report format under companies act 2013, financial due diligence report structure, due diligence report sample india, red flags due diligence report, quality of earnings net debt working capital report, tax due diligence report format, legal due diligence report format, due diligence report for investors",
    desc="Due diligence report format for a private limited company (2026): section-wise structure - executive summary and red flags, scope, structure, quality of earnings, net debt, working capital, tax, secretarial, HR, recommendations - what buyers, investors and banks look for, and common Indian red flags.",
    howto={"name": "How to structure a due diligence report", "description": "Scope, analyse, quantify, recommend.", "steps": [
        {"name": "Scope", "text": "Agree the reader, period, areas (financial, tax, legal, HR) and limitations before work starts."},
        {"name": "Analyse", "text": "Work through structure, quality of earnings, net debt, working capital, tax and secretarial records."},
        {"name": "Quantify", "text": "Estimate the amount of each exposure and rank findings from deal breakers to post-closing fixes."},
        {"name": "Recommend", "text": "Turn findings into price adjustments, conditions precedent, indemnities and warranties for the deal documents."}]})]

for p in PAGES:
    html = page(slug=p["slug"], title=p["title"], description=p["desc"], keywords=p["keywords"], hero_kicker=p["kicker"],
                hero_title_html=f'{p["title"]}, <em>{p["em"]}</em>', hero_lead=p["lead"], sections=p["sections"], faqs=p["faqs"],
                related=[(h, "Related", t) for h, t in p["related"]], cta_headline=p["cta_h"], cta_body=p["cta_b"], howto=p["howto"])
    write_page(p["slug"], html)
print("Batch ZA2 complete")
