"""Educational US payer guides and linked references."""
from build_lib import page, write_page

IRIS = "irs-fire-system-retired-iris-for-1099-e-filing-2027-new-iris-tcc-from-1-january-2027-foreign-filer-tcc-indian-owned-us-company-1099-nec-deadline"
CONTRACTOR = "us-company-paying-indian-contractor-w-8ben-no-1099-gst-lut-pe-risk-2026"
LLC = "do-llcs-get-a-1099-2026-llc-partnership-single-member-s-corp-c-corp-1099-nec-1099-misc-rules-attorney-medical-exception-w-9-2000-threshold-iris"

TITLES = {
    IRIS: "IRS FIRE to IRIS | Form 1099-NEC Deadline and TCC for 2027",
    CONTRACTOR: "US Payments to Indian Contractors | W-8BEN, W-9 and 1099",
    LLC: "Do LLCs Get a 1099? W-9 Checks for 2026 Payments",
}
LABELS = {
    IRIS: "Filing Form 1099 through IRIS in 2027",
    CONTRACTOR: "US payments to contractors in India",
    LLC: "Do LLCs get a 1099?",
}
RELATED = {
    IRIS: [
        ("accounting-for-amazon-fba-sellers-us-2026-bookkeeping-settlement-reports-cogs-inventory-sales-tax-marketplace-facilitator-1099-k-20000-indian-owned-llc-form-5472", "Amazon FBA settlement records"),
        ("monthly-bookkeeping-checklist-us-small-business-2026-month-end-close-template-bank-reconciliation-accruals-payroll-tax-deposit-15th-sales-tax-1099-indian-owned-llc", "Monthly bookkeeping checklist"),
        ("outsourced-tax-preparation-accounting-for-us-cpa-firms-india", "Accounting workflow for US CPA firms"),
        ("single-member-llc-tax-filing-requirements-2026-us-owner-schedule-c-vs-foreign-owner-form-5472-pro-forma-1120-due-dates-form-7004-1099-nec-2000-boi-exempt", "Single-member LLC filing requirements"),
        ("us-bookkeeping-accounting-tax-compliance-for-indian-founders-2026-us-llc-c-corp-form-1120-5472-delaware-franchise-tax-quickbooks-month-end", "US bookkeeping for Indian founders"),
        ("us-tax-season-2027-deadlines-cpa-firms-outsourcing-plan", "US tax season calendar"),
    ],
    CONTRACTOR: [
        ("employer-of-record-india-hire-from-abroad", "Employer of record in India"),
        ("fema-services-export-edf-relief-freelancers-10-lakh-rbi-amendment-2-november-2026", "FEMA service export records"),
        ("foreign-company-india-advisor-market-research-entity-due-diligence-m-and-a-joint-venture-2026", "India market entry"),
        ("foreign-company-remote-employee-india-pe-risk-eor-contractor-subsidiary-2026", "Remote work and permanent establishment"),
        ("freelancer-consultant-tax-india-2026-complete", "Freelancer income in India"),
        ("gcc-global-capability-centre-india-setup-us-company-safe-harbour-2026", "India capability centres"),
        ("gst-on-export-of-services-lut-without-lut-invoice-format-refund-freelancer-startup-2026", "GST and export of services"),
        ("how-to-fill-form-w-8ben-e-for-indian-company-or-llp-2026-chapter-3-status-chapter-4-fatca-active-nffe-50-percent-test-india-us-treaty-claim-us-clients", "W-8BEN-E for Indian entities"),
        ("how-to-receive-payment-from-foreign-clients-in-india-purpose-code-fira-firc-gst-2026", "Remittance records"),
        ("permanent-establishment-india-meaning-types-risk-tax-foreign-company-2026", "Permanent establishment in India"),
        ("permanent-establishment-risk-checker-india-foreign-company-2026", "Permanent establishment questions"),
        ("salary-from-foreign-employer-while-living-in-india-tax-2026-remote-employee-advance-tax-no-tds-foreign-tax-credit-rsu-schedule-fa", "Foreign employer salary in India"),
        ("us-incorporation", "US company formation"),
        ("w8-vs-w9-difference-which-form-indian-freelancer-nri-indian-company-us-llc-gives-us-client-2026-w-8ben-w-8ben-e-24-percent-backup-withholding", "W-8 or W-9"),
        ("what-is-form-w-8ben", "Form W-8BEN"),
        ("wise-payoneer-paypal-revolut-balance-schedule-fa-freelancer-fast-ds", "Payment platform balances"),
    ],
    LLC: [
        ("monthly-bookkeeping-checklist-us-small-business-2026-month-end-close-template-bank-reconciliation-accruals-payroll-tax-deposit-15th-sales-tax-1099-indian-owned-llc", "Monthly bookkeeping checklist"),
        ("outsourced-quickbooks-bookkeeping-services-usa-2026-what-a-qbo-bookkeeper-does-monthly-close-accountant-user-access-1099-nec-2000-how-to-choose-indian-owned-llc", "QuickBooks reconciliation"),
        ("single-member-llc-tax-filing-requirements-2026-us-owner-schedule-c-vs-foreign-owner-form-5472-pro-forma-1120-due-dates-form-7004-1099-nec-2000-boi-exempt", "Single-member LLC filing requirements"),
        ("w8-vs-w9-difference-which-form-indian-freelancer-nri-indian-company-us-llc-gives-us-client-2026-w-8ben-w-8ben-e-24-percent-backup-withholding", "W-8 or W-9"),
    ],
}


def guide(slug, *, description, keywords, heading, lead, intro, task, steps, sections, faqs):
    checklist = "".join(f"<li><strong>{name}.</strong> {text}</li>" for name, text in steps)
    reading = [(k, v) for k, v in LABELS.items() if k != slug] + RELATED[slug]
    html = page(
        slug=slug, title=TITLES[slug], description=description, keywords=keywords,
        hero_kicker="/ US information returns &middot; Updated 17 December 2026",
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
