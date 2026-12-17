"""Attribute the filing-date correction separately from older article bylines."""

CORRECTED = {
    "budget-2027-india-startup-founder-preparation",
    "ca-for-nri-in-india-nri-tax-consultant-online-pune-mumbai-delhi-bangalore-chennai-ahmedabad-hyderabad-2026",
    "diwali-2026-festive-season-year-end-tax-planning-india",
    "india-tax-compliance-calendar-fy-2026-27-complete",
    "india-tax-nri-cross-border-news-december-2026",
    "india-tax-nri-cross-border-news-november-2026",
    "india-tax-nri-cross-border-news-october-2026",
    "itr-due-date-21-november-2026-audit-cases-cbdt-circular-07-2026",
    "missed-itr-due-date-21-november-2026-audit-case-what-you-lose-loss-carry-forward-10-iea-80ac",
    "november-2026-compliance-calendar-india-tax-gst-mca",
    "nri-capital-gains-tax-on-indian-shares-ltcg-12-5-stcg-20-tds-refund-2026",
    "nri-nro-interest-tds-refund-calculator-treaty-rate-by-country-2026",
    "nri-oci-pan-card-2026-apply-from-abroad-form-93-95-inoperative-pan-fix-refund",
    "nri-rental-income-tds-refund-calculator-31-2-percent-vs-actual-tax-2026",
    "nri-taxation-india-complete-guide",
    "nri-visiting-india-december-2026-baggage-rules-gold-cash-gifts-property-tax-checklist",
    "parents-joint-holder-nri-child-foreign-account-schedule-fa-india",
    "wise-payoneer-paypal-revolut-balance-schedule-fa-freelancer-fast-ds",
}

NOTE = (
    '<p class="card-body" data-update="ay-2026-27">'
    'Bharat Quantum Prospera &middot; Filing dates updated 17 December 2026 with AI assistance. '
    '<a href="deadline-desk-20-november-2026-to-31-january-2027-income-tax-gst-roc-nri-foreign-companies.html">'
    'Check the belated and revised ITR deadlines</a>.</p>'
)


def add_date_note(slug, html):
    if slug not in CORRECTED or 'data-update="ay-2026-27"' in html:
        return html
    marker = '<p class="lead">'
    return html.replace(marker, NOTE + marker, 1)
