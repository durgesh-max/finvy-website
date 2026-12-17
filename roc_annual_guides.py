"""FY 2025–26 financial statements, annual returns and MCA additional-fee relief."""
from build_lib import page, write_page

ROC = "company-annual-filing-india-2026-aoc-4-mgt-7-due-date-fee-waiver-circular-05-2026-ccfs-status-check"
AOC = "aoc-4-filing-deadline-30-october-2026-late-fee-india"
MGT = "mgt-7-mgt-7a-annual-return-29-november-2026-india"

TITLES = {
    ROC: "ROC filing due dates FY 2025–26 | AOC-4 and MGT-7 fee relief",
    AOC: "AOC-4 due date FY 2025–26 | 31 December fee relief and OPCs",
    MGT: "MGT-7 and MGT-7A last date | 31 January 2027 fee relief",
}
LABELS = {
    ROC: "ROC filing dates and status checks",
    AOC: "AOC-4 and the December cutoff",
    MGT: "MGT-7, MGT-7A and the January cutoff",
}
OTHER = {
    "close-company": ("close-company-in-india-strike-off-stk-2-procedure-restore-foreign-subsidiary-2026", "Closing a company"),
    "compounding-of-offences": ("compounding-of-offences-companies-act-2013-section-441-regional-director-nclt-gnl-1-procedure-vs-adjudication-section-454-2026", "Compounding under the Companies Act"),
    "deadline-desk": ("deadline-desk-20-november-2026-to-31-january-2027-income-tax-gst-roc-nri-foreign-companies", "Year-end deadlines"),
    "dir-3-kyc-deactivated": ("dir-3-kyc-deactivated-mca-filings-blocked-urgent-india", "Director KYC and filing access"),
    "corporate-laws-amendment": ("corporate-laws-amendment-bill-2026-csr-changes-net-profit-10-crore-unspent-90-days-small-company-20-crore-jpc-report-status", "Corporate law proposals"),
    "cra-4-cost": ("cra-4-cost-audit-report-filing-fy-2025-26-mca-circular-06-2026-no-additional-fee-till-31-december-2026", "CRA-4 and cost audit"),
    "foreign-owned-indian-sub": ("foreign-owned-indian-subsidiary-annual-compliance-calendar-fy-2026-27", "Foreign-owned subsidiaries"),
    "form-adt-1": ("form-adt-1-auditor-appointment-15-days-first-auditor-rotation-adt-3-india-2026", "Auditor appointment and ADT-1"),
    "form-dpt-3": ("form-dpt-3-return-of-deposits-india-2026", "DPT-3 and deposits"),
    "how-to-verify-indian": ("how-to-verify-indian-company-is-genuine-mca-gst-iec-check-foreign-buyers-2026", "Company record checks"),
    "llp-annual-filing": ("llp-annual-filing-form-11-form-8-due-date-fees-late-fee-first-year-status-2026", "LLP annual filings"),
    "private-limited-company-annual": ("private-limited-company-annual-compliance-checklist-india-2026-aoc-4-mgt-7-dir-3-kyc-adt-1-dpt-3-msme-1-board-meetings-agm", "Private company checklist"),
    "producer-company": ("producer-company-fpo-compliance-india-2026-chapter-xxia-378a-10-producers-first-agm-90-days-internal-audit-annual-filing", "Producer companies"),
    "roc-compliance-private": ("roc-compliance-private-limited-company-llp-2026-27-calendar-due-dates-forms-late-fees", "Other ROC filings"),
    "dormant-company": ("dormant-company-india-section-455-msc-1-msc-3-foreign-subsidiary-vs-strike-off-2026", "Dormant companies"),
    "pas-6-half": ("pas-6-half-year-september-2026-due-29-november", "PAS-6 reconciliation"),
}
RELATED = {
    ROC: [
        "compounding-of-offences", "corporate-laws-amendment", "cra-4-cost", "foreign-owned-indian-sub",
        "form-adt-1", "form-dpt-3", "how-to-verify-indian", "llp-annual-filing",
        "private-limited-company-annual", "producer-company", "roc-compliance-private",
    ],
    AOC: [
        "close-company", "compounding-of-offences", "deadline-desk", "dir-3-kyc-deactivated",
    ],
    MGT: [
        "close-company", "deadline-desk", "dormant-company", "pas-6-half",
    ],
}


def guide(slug, *, description, keywords, heading, lead, intro, task, steps, sections, faqs):
    checklist = "".join(f"<li><strong>{name}.</strong> {text}</li>" for name, text in steps)
    reading = [(k, v) for k, v in LABELS.items() if k != slug] + [OTHER[key] for key in RELATED[slug]]
    html = page(
        slug=slug, title=TITLES[slug], description=description, keywords=keywords,
        hero_kicker="/ Company annual filings &middot; Updated 17 December 2026",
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


MCA = "https://www.mca.gov.in/"
CIRCULAR = MCA + "bin/dms/getdocument?mds=5vSiNq59rdjIZwZqMbEIgQ%253D%253D&amp;type=open#page=1"
ACT = MCA + "content/dam/mca/pdf/CompaniesAct2013.pdf"
KIT = MCA + "content/dam/mca/mca-forms-instruction-kit/Instruction%20Kit_"
CCFS = MCA + "bin/ebook/dms/getdocument?doc=Njc4OTczNjcw&amp;docCategory=Circulars&amp;type=open"
FEES = MCA + "bin/ebook/dms/getdocument?doc=NjM4NTY0NzE1&amp;docCategory=Circulars&amp;type=open"
PAY = (MCA + "content/mca/global/en/help-faq/faqs/payment2/payment.html", "MCA payment status and SRN guidance")
RETURN = (MCA + "Ministry/pdf/CompaniesMgmtAdminAmndtRules_11032021.pdf#page=23", "Rule 11 and the choice between MGT-7 and MGT-7A")
ACCOUNTS = (KIT + "AOC-4.pdf#page=3", "AOC-4 instructions and attachments")


def sources(*extra):
    links = [
        (CIRCULAR, "MCA General Circular 05/2026, paragraphs 2–4 on additional fees and AGMs"),
        (ACT + "#page=70", "Companies Act 2013, sections 92 and 96 on annual returns and meetings"),
        (ACT + "#page=95", "Section 137 on financial statements"),
        (FEES, "MCA General Circular 01/2026, opening paragraph on ordinary late fees"),
        (MCA + "content/mca/global/en/acts-rules/ebooks/circulars.html", "Current MCA circulars"),
        *extra,
    ]
    lookup = (
        '<p>If a document link does not open, look up General Circular 05/2026 dated 24 October 2026 '
        'in the MCA circulars register. For the statutory periods, search for the Companies Act, 2013 '
        'on <a href="https://indiacode.gov.in/">India Code</a> and select section 92, 96 or 137.</p>'
    )
    return "/ Official sources", "Check the rules and forms", lookup + "<ul>" + "".join(
        f'<li><a href="{url}">{label}</a></li>' for url, label in links
    ) + "</ul>"


WINDOWS = (
    f'<p>For FY 2025–26, <a href="{CIRCULAR}">MCA General Circular 05/2026</a> gives two periods of relief from additional fees.</p>'
    f'<ul><li><strong>Through 31 December 2026.</strong> The covered <a href="{AOC}.html">financial statements</a> are AOC-4, '
    "AOC-4 (CFS), AOC-4 (XBRL), AOC-4 NBFC (Ind AS) and AOC-4 CFS NBFC (Ind AS).</li>"
    f'<li><strong>Through 31 January 2027.</strong> The covered <a href="{MGT}.html">annual returns</a> are MGT-7 and MGT-7A.</li></ul>'
    "<p>Normal filing fees remain payable. Paragraph 3 leaves the statutory time for the annual general meeting (AGM) unchanged.</p>"
)
LATE = (
    "<p>For an overdue form filed outside its relief period, paragraph 4 restores the ordinary fee rules. "
    "The standard additional fee for delayed financial statements and annual returns is ₹100 per day of delay per form. "
    "Use the original statutory due date when checking the delay. Starting the count at the end of the relief period can understate the amount.</p>"
    "<p>Check the company’s actual dates, any specific order and the MCA fee calculation. A statutory penalty for a default is a separate question.</p>"
)
DATES = (
    "<p>For a company required to hold an AGM, the usual periods are 30 days after the AGM for adopted financial statements "
    "under section 137 and 60 days for the annual return under section 92(4).</p>"
    "<ul><li><strong>AGM on 15 September 2026.</strong> The ordinary dates are 15 October and 14 November 2026.</li>"
    "<li><strong>AGM on 30 September 2026.</strong> The ordinary dates are 30 October and 29 November 2026.</li></ul>"
    "<p>If a required AGM was missed, check the date by which it should have been held and the statement of reasons "
    "required with the filings. Waiting until a later meeting can leave a default unresolved.</p>"
)
OPC = (
    "<p>A One Person Company (OPC) is outside the ordinary AGM requirement under section 96. "
    "Under section 137(1), its member-adopted financial statements are due within 180 days of the financial year closing. "
    "For a 31 March 2026 close, that gives 27 September 2026 before the circular’s additional-fee relief. "
    "An OPC uses MGT-7A for its separate annual return.</p>"
)
STATUS = (
    "<p>For each form, retain the signed copy, service request number (SRN), challan and payment confirmation. "
    "Check the payment and filing status separately. A saved draft, bank debit or generated SRN alone cannot confirm completion.</p>"
    "<p>If a form comes back for resubmission, read the remarks and response date against that SRN. Preserve the corrected copy and acknowledgement. "
    "For a portal error, record the time and error message, raise a service request and retain the reference. Do not assume a support ticket extends a deadline.</p>"
)
AGM_Q = ("Does the circular give us more time to hold the AGM?",
         "No. Paragraph 3 of MCA General Circular 05/2026 preserves the statutory AGM timeline. Check any separate order for the company.")
FEE_Q = ("Do normal filing fees still apply?",
         "Yes. The circular removes the additional fee for covered FY 2025–26 filings made within the applicable period. The normal filing fee remains payable.")
SRN_Q = ("Is an SRN enough to show that filing is complete?",
         "An SRN identifies the request. Check the payment, filing status and any resubmission remarks before marking the form complete.")


def build_roc():
    guide(
        ROC, description="ROC filing due dates for FY 2025–26. Check AOC-4 by 31 December, MGT-7 or MGT-7A by 31 January, normal fees and how to verify an SRN.",
        keywords="ROC filing due date FY 2025-26, MCA annual filing, CCFS 2027, AOC-4, MGT-7",
        heading="ROC filing dates <em>Which relief runs into January?</em>",
        lead="For FY 2025–26, the additional-fee relief for the specified AOC-4 forms ends on 31 December 2026. MGT-7 and MGT-7A have a separate cutoff of 31 January 2027. Normal filing fees still apply.",
        intro=("/ Example", "Both forms are pending on 5 January 2027",
               "<p>Assume a company held its AGM on 30 September 2026 and adopted its accounts that day. If it files both forms on 5 January, "
               "its AOC-4 is outside the December relief period. Its annual return is still within the January period. Check the two fee calculations separately.</p>"),
        task="How to check a company’s pending annual filings",
        steps=[("Identify the filing year", "Match the company identification number, financial year-end, AGM record and adopted accounts. Separate any earlier-year backlog."),
               ("Check both forms", "Record the applicable financial statement variant and annual return form. Keep the ordinary due date and final relief date in separate columns."),
               ("Verify each submission", "Match each SRN to its form, year, payment and latest MCA status. Review any pending signature or resubmission before closing the checklist.")],
        sections=[("/ Filing windows", "Which forms qualify?", WINDOWS),
                  ("/ Statutory dates", "Why the AGM date matters", DATES + OPC),
                  ("/ Fees", "What happens after the cutoff?", LATE),
                  ("/ Older filings", "Is there a CCFS 2027 scheme?",
                   f'<p><a href="{CCFS}">Circular 04/2026</a> extended the Companies Compliance Facilitation Scheme 2026 through 15 September 2026. '
                   "Circular 05/2026 covers specific FY 2025–26 forms. It does not reopen that scheme. "
                   "As of 17 December 2026, the MCA circulars checked did not announce a CCFS 2027 window. Check the latest circulars before relying on future relief.</p>"),
                  ("/ Status check", "What if the portal shows a payment but the filing is pending?", STATUS),
                  sources(ACCOUNTS, RETURN, PAY, (CCFS, "MCA Circular 04/2026 on the 2026 scheme"))],
        faqs=[("Is there one last date for ROC filing?", "No. For FY 2025–26, the specified AOC-4 forms have relief through 31 December 2026. MGT-7 and MGT-7A have relief through 31 January 2027."),
              FEE_Q, AGM_Q, SRN_Q],
    )


def build_aoc():
    guide(
        AOC, description="Check the 30-day AOC-4 rule, the 180-day OPC rule, unadopted accounts and which FY 2025–26 filings have additional-fee relief to 31 December 2026.",
        keywords="AOC-4 due date 2026, section 137, OPC financial statements, 31 December",
        heading="AOC-4 for FY 2025–26 <em>Which date applies?</em>",
        lead="For accounts adopted at a 30 September 2026 AGM, the ordinary AOC-4 due date is 30 October. The circular allows covered forms through 31 December 2026 without the additional fee. Normal fees apply.",
        intro=("/ Section 137", "Start with the financial statements",
               "<p>For a company holding an AGM, the ordinary filing period for adopted accounts is 30 days from that meeting. "
               "MCA Circular 05/2026 covers AOC-4, AOC-4 (CFS), AOC-4 (XBRL), AOC-4 NBFC (Ind AS) and AOC-4 CFS NBFC (Ind AS) for FY 2025–26.</p>" + OPC),
        task="What to gather for the AOC-4 filing",
        steps=[("Confirm the meeting record", "Check the financial year, signed minutes, adoption date and any adjournment. For an OPC, locate the member’s adoption record."),
               ("Match documents to the form", "Reconcile the signed statements, notes, auditor’s report and board report. Check whether consolidated accounts, XBRL or an NBFC variant is required."),
               ("Check the receipt", "Save the signed filing, attachments, SRN and payment record. Check for portal errors and pending resubmission.")],
        sections=[("/ Accounts not adopted", "What if approval was deferred?",
                   "<p>Where the accounts were not adopted at the AGM, section 137(1) calls for the unadopted statements and required documents within 30 days of the AGM. "
                   "The Registrar holds them provisionally. If the adjourned AGM adopts the statements, file the adopted version within 30 days of that meeting.</p>"
                   "<p>If a required AGM was never held, section 137(2) generally counts 30 days from the last date by which it should have been held. Include the facts and reasons for the missed meeting.</p>"),
                  ("/ After 31 December", "What should a January filing cost?", LATE +
                   f'<p>The January relief period applies separately to <a href="{MGT}.html">MGT-7 and MGT-7A</a>. Check the annual return even if the accounts filing is overdue.</p>'),
                  sources(ACCOUNTS, PAY)],
        faqs=[("Can an OPC count 30 days from 30 September?", "An OPC uses the 180-day financial statement rule measured from the year-end. For 31 March 2026 that gives 27 September 2026 before fee relief."),
              FEE_Q, AGM_Q, SRN_Q],
    )


def build_mgt():
    guide(
        MGT, description="MGT-7 and MGT-7A for FY 2025–26. Check the 60-day rule, which return to use, the 31 January 2027 relief date and how to confirm filing.",
        keywords="MGT 7 last date 2026, MGT-7A, annual return, section 92, ROC filing January 2027",
        heading="MGT-7 and MGT-7A <em>What changes on 31 January?</em>",
        lead="FY 2025–26 annual returns in MGT-7 or MGT-7A qualify for additional-fee relief through 31 January 2027. A company with a 30 September AGM ordinarily had a 29 November 2026 filing date.",
        intro=("/ Form selection", "Which company uses MGT-7A?",
               "<p>Under rule 11, One Person Companies and qualifying small companies use the abridged annual return, MGT-7A. Other companies use MGT-7. "
               "Check the statutory small-company definition and exclusions for the financial year. Private limited status alone cannot decide the form.</p>"
               f'<p>An OPC does not use an ordinary AGM timetable. Its <a href="{AOC}.html">180-day financial statement rule</a> concerns the accounts filing only.</p>'),
        task="How to check the annual return before submission",
        steps=[("Confirm eligibility", "Check the company type, year-end, applicable form, signatories and any certification requirement."),
               ("Reconcile the registers", "Compare capital, member and transfer records, directors and meeting details with the signed accounts and statutory registers. Resolve discrepancies before signing."),
               ("Review the final status", "Check the signed version and payment receipt against the SRN. Save any resubmission remarks and the acknowledgement after correction.")],
        sections=[("/ Section 92(4)", "How does the 60-day calculation work?", DATES),
                  ("/ January and February", "What if the annual return is still pending on 1 February 2027?", LATE +
                   "<p>For a 30 September 2026 AGM, the ordinary annual return deadline was 29 November 2026. A filing on 1 February 2027 falls outside the circular’s January period.</p>"),
                  ("/ Portal", "How can I tell whether the filing went through?", STATUS),
                  sources(RETURN, (KIT + "MGT-7.pdf#page=3", "MGT-7 instruction kit"), PAY)],
        faqs=[("Does a late AOC-4 move the annual return date?", "No. For a company required to hold an AGM, check the meeting date or the date the meeting should have taken place. The AOC-4 upload date does not start the 60 days."),
              FEE_Q, AGM_Q, SRN_Q],
    )


if __name__ == "__main__":
    build_roc()
    build_aoc()
    build_mgt()
