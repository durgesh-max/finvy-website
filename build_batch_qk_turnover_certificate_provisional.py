# -*- coding: utf-8 -*-
"""Batch QK (30 Nov 2026): CA turnover certificate and provisional financial statements in India - turnover certificate: issued by a
practising CA with UDIN, based on audited financial statements, or on books cross-checked with GST returns (GSTR-1 / GSTR-3B) for
periods not yet audited; tenders and GeM bids often accept either certified audited balance sheets or a CA certificate showing turnover
for the stated years (GeM bid documents seen); unaudited closed years are labelled provisional and accepted only if the tender allows;
many tenders prescribe their own format; which turnover - revenue from operations for the financial year, reconciled with GST and ITR,
with differences (exports, exempt supplies, other income) explained; provisional balance sheet and profit and loss - unaudited
statements from actual books for an elapsed period, compiled by a CA under the compilation standard (SRS 4410 as cited by practitioners)
and issued with UDIN, carrying no audit opinion; banks ask for them for renewals and new limits; mismatch with later audited figures
damages credibility - keep cut-offs and estimates documented; ICAI Guidance Note on Reports or Certificates for Special Purposes (Revised
2016) governs certificates; UDIN can be verified on the ICAI portal (exact start date differs across sources - not quoted).
Demand: sweep ac325 (30 Nov 2026), all 7 markets: 'turnover certificate pdf', 'turnover certificate for gem' (0.33), 'provisional
balance sheet', 'provisional balance sheet format', 'provisional balance sheet can be signed by ca' (0.40), 'udin for provisional balance
sheet' (0.25). Site has the CMA report and net worth certificate pages but no turnover certificate / provisional statements page.
Direct CA service. User steer 26 Nov 2026.
Facts (verified by web search 30 Nov 2026 - GeM bid documents (UIDAI 2025, GIC Re 2026, FTII), EEPC tender document, TaxTMI, SetIndiaBiz,
Patron Accounting pages on turnover certificates for tenders and provisional financials certificates, PDICAI RFP listings). No fees;
no portal menu paths. advisory_lib.contact() is not used."""
import advisory_lib as A
from advisory_lib import ul, table, call_box, sources
from build_lib import page, write_page

A.UPDATED = "Last updated: 30 November 2026."
SLUG = "turnover-certificate-by-ca-for-gem-tender-provisional-balance-sheet-signed-by-ca-udin-compilation-gst-reconciliation-india-2026"

C = ("WhatsApp +91 78018 87130 or email info@bharatquantumprospera.com with the tender or bank requirement (format and years needed), "
     "audited financial statements, GST returns for the period, ITRs, and books to date for any provisional period. Or book a call directly.")
PAGES = [dict(
    slug=SLUG,
    title="Turnover Certificate by a CA for GeM and Tenders, and Provisional Balance Sheet (2026): UDIN, GST Reconciliation and What a CA Can Sign",
    em="certified figures that match your GST and ITR.",
    kicker="/ Bidders, GeM sellers, contractors and borrowers &middot; CA certificates &middot; Updated 2026-11-30",
    lead=("<strong>Tenders and GeM bids usually accept either certified audited balance sheets or a CA certificate stating turnover for the required years. "
          "A turnover certificate is issued by a practising CA with a UDIN, based on audited accounts or on books cross-checked with GST returns; closed but unaudited years are labelled provisional. "
          "Provisional balance sheets and profit and loss statements are compiled from actual books and certified with a UDIN - a compilation, not an audit.</strong>"),
    sections=[
        ("/ Turnover certificate", "For tenders, GeM and vendor registration.",
         table(["Point", "Position"], [
             ["Who issues", "Practising CA, with UDIN verifiable on the ICAI portal"],
             ["Basis", "Audited financial statements; or books cross-checked with GSTR-1 / GSTR-3B for unaudited periods"],
             ["Turnover figure", "Revenue from operations for each financial year, reconciled with GST and ITR"],
             ["Unaudited closed year", "Labelled provisional - accepted only if the tender allows"],
             ["Format", "Use the tender's or GeM bid's prescribed format where given"],
             ["Differences", "Exports, exempt supplies and other income explained in the reconciliation"]])
         + ul("<strong>Bid documents:</strong> GeM bids commonly ask for certified audited balance sheets or a CA certificate for the stated period - read the bid's eligibility clause.",
              "<strong>Standards:</strong> the ICAI Guidance Note on Reports or Certificates for Special Purposes governs certificate wording and responsibility.")),
        ("/ Provisional balance sheet and P&L", "What a CA can sign and how.",
         ul("<strong>What it is:</strong> unaudited balance sheet and profit and loss for an elapsed period, prepared from actual books.",
            "<strong>CA's role:</strong> compiles and certifies with a UDIN under the compilation standard - no audit opinion is given.",
            "<strong>When banks ask:</strong> limit renewals and new loans often need provisional figures for the current year - see the CMA report page.",
            "<strong>Consistency:</strong> provisional figures should reconcile with GST returns and be close to later audited figures - document cut-offs and estimates.",
            "<strong>Projected vs provisional:</strong> projections are forward-looking estimates; provisional statements cover a past period from books.",
            "<strong>Verify before submitting:</strong> check the UDIN, firm details and the period stated.")
         + call_box("Certificate help", ["Turnover certificate for tenders / GeM",
                                         "GST and ITR reconciliation",
                                         "Provisional financial statements",
                                         "Bank format certificates",
                                         "UDIN-backed issuance"],
                    "Tender / bank requirement, audited accounts, GST returns, ITRs, books.")
         + sources("ICAI Guidance Note on Reports or Certificates for Special Purposes (Revised 2016); ICAI UDIN system; GeM bid documents (UIDAI, GIC Re, FTII) and EEPC tender document; TaxTMI, SetIndiaBiz and Patron Accounting notes; site net worth certificate, CMA report and UDIN verification pages.")),
    ],
    faqs=[("Who can issue a turnover certificate?", "A practising chartered accountant, with a UDIN that can be verified on the ICAI portal."),
          ("Is a CA turnover certificate accepted on GeM?", "Many GeM bids accept either certified audited balance sheets or a CA certificate showing turnover for the stated years. Check the bid's eligibility clause and format."),
          ("Can a turnover certificate be based on GST returns?", "Yes, for periods not yet audited, the CA can certify turnover from books cross-checked with GSTR-1 and GSTR-3B, labelled provisional where required."),
          ("Can a CA sign a provisional balance sheet?", "Yes. A CA can compile and certify provisional financial statements from the books with a UDIN. It is a compilation, not an audit, and carries no audit opinion."),
          ("Is UDIN required on a provisional balance sheet?", "Yes. CA certificates and reports issued in lieu of certificates carry a UDIN."),
          ("What should I send to start?", "WhatsApp +91 78018 87130 or email info@bharatquantumprospera.com with the tender or bank requirement, audited accounts, GST returns, ITRs and books to date. Or book a call directly.")],
    related=[("net-worth-certificate-by-ca-india-format-for-individual-visa-tender-bank-loan-udin-icai-guidance-note-valuation-basis-2026.html", "Net worth certificate by a CA"),
             ("cma-report-for-bank-loan-india-cma-data-format-mpbf-dscr-project-report-dpr-msme-loan-documents-list-ca-certified-2026.html", "CMA report for bank loan"),
             ("how-to-verify-ca-membership-number-udin-verification-icai-certificate-of-practice-india-2026.html", "UDIN verification"),
             ("udyam-msme-registration-benefits-india-2026.html", "Udyam MSME registration")],
    cta_h="Need a turnover certificate or provisional financials?", cta_b=C,
    keywords="turnover certificate by ca, turnover certificate for gem, turnover certificate for tender, turnover certificate format, provisional balance sheet, provisional balance sheet can be signed by ca, udin for provisional balance sheet, provisional financial statements bank, gst turnover reconciliation certificate, ca certificate gem bid",
    desc="Turnover certificate by a CA for GeM and tenders: UDIN, based on audited accounts or books cross-checked with GSTR-1 / 3B, provisional years labelled; provisional balance sheet and P&L compiled from books and certified with UDIN - a compilation, not an audit.",
    howto={"name": "How to get a turnover certificate or provisional financials", "description": "Requirement, data, reconcile, certify.", "steps": [
        {"name": "Read the requirement", "text": "Tender / GeM / bank format and the years or period needed."},
        {"name": "Gather data", "text": "Audited accounts, GST returns, ITRs and books to date."},
        {"name": "Reconcile", "text": "Match turnover across books, GST and ITR; explain differences."},
        {"name": "Certify with UDIN", "text": "CA issues the certificate or compiled statements with a UDIN."}]})]

for p in PAGES:
    html = page(slug=p["slug"], title=p["title"], description=p["desc"], keywords=p["keywords"], hero_kicker=p["kicker"],
                hero_title_html=f'{p["title"]}, <em>{p["em"]}</em>', hero_lead=p["lead"], sections=p["sections"], faqs=p["faqs"],
                related=[(h, "Related", t) for h, t in p["related"]], cta_headline=p["cta_h"], cta_body=p["cta_b"], howto=p["howto"])
    write_page(p["slug"], html)
print("Batch QK complete")
