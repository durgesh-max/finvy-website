"""Shared educational layout and cross-links for certificate evidence guides."""
from build_lib import page, write_page
from build_batch_qj_net_worth_certificate import SLUG as NET, UDIN

VERIFY = "how-to-verify-ca-membership-number-udin-verification-icai-certificate-of-practice-india-2026"
INCOME = "income-certificate-by-ca-for-visa-india-format-itr-based-income-proof-self-employed-sponsor-parents-student-visa-udin-icai-2026"
TURNOVER = "turnover-certificate-by-ca-for-gem-tender-provisional-balance-sheet-signed-by-ca-udin-compilation-gst-reconciliation-india-2026"
SOLVENCY = "solvency-certificate-india-2026-bank-vs-tehsildar-for-tender-contractor-documents-validity-format-vs-net-worth-certificate-by-ca"
NFC = "https://www.nfc.gov.in/tenders/2025/c-1390-2025.pdf#page=6"

TITLES = {
    VERIFY: "CA Membership Verification 2026: Check ICAI Number, COP and UDIN",
    INCOME: "Income Certificate for a Visa | ITRs, Sponsors and CA Evidence",
    TURNOVER: "GeM Turnover Certificate | Bid Format, UDIN and Provisional Accounts",
    SOLVENCY: "Solvency Certificate Validity | Bank and Tahsildar Requirements",
}
LABELS = {
    VERIFY: "ICAI membership and UDIN verification",
    INCOME: "Income records for visa applicants and sponsors",
    TURNOVER: "GeM turnover certificates and provisional accounts",
    SOLVENCY: "Solvency certificates for tenders",
    NET: "Individual net worth and available funds",
}
CMA = ("cma-report-for-bank-loan-india-cma-data-format-mpbf-dscr-project-report-dpr-msme-loan-documents-list-ca-certified-2026", "CMA reports for bank loans")
STOCK = ("stock-audit-for-bank-loan-india-drawing-power-calculation-stock-statement-cash-credit-ineligible-stock-debtors-ageing-npa-90-days-2026", "Stock audits and drawing power")


def guide(slug, *, description, keywords, heading, lead, intro, task, steps, sections, faqs, other):
    checklist = "".join(f"<li><strong>{name}.</strong> {text}</li>" for name, text in steps)
    reading = [(k, v) for k, v in LABELS.items() if k != slug] + other
    html = page(
        slug=slug, title=TITLES[slug], description=description, keywords=keywords,
        hero_kicker="/ Documents and verification &middot; Updated 17 December 2026",
        hero_title_html=heading, hero_lead=lead,
        sections=[intro, ("/ Checklist", task, f"<ol>{checklist}</ol>"), *sections],
        faqs=faqs, related=[(path + ".html", "Related", label) for path, label in reading],
        cta_headline="", cta_body="", educational=True,
        howto={"name": task, "description": description,
               "steps": [{"name": name, "text": text} for name, text in steps]},
    )
    html = html.replace('href="insights.html" class="back"', 'href="all-guides.html" class="back"')
    html = html.replace("Prepared with AI assistance for general information.", "Prepared with AI assistance in research and drafting. General information only.")
    write_page(slug, html, newline="\n")
