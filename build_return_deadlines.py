"""Year-end filing guides. Keep return types and the FAST-DS window separate."""
from build_lib import page, write_page

CAL = "december-2026-compliance-calendar-india-tax-gst-mca-advance-tax-15-december-belated-itr-gstr-9-31-december-aoc-4-epfo-vishwas"
DESK = "deadline-desk-20-november-2026-to-31-january-2027-income-tax-gst-roc-nri-foreign-companies"
NRI = "nri-year-end-tax-checklist-before-31-december-2026-refund-belated-itr-fast-ds-residency"
AIS = "ais-mismatch-itr-what-to-do-feedback-revised-return-31-december-2026-e-campaign-nri"
FA = "do-i-need-to-report-foreign-assets-itr-schedule-fa-who-must-file-penalty-2026"
RENT = "rental-income-not-declared-in-itr-what-to-do-2026-ais-tenant-tds-notice-itr-u-updated-return-revised-return-penalty-under-reporting"
TITLES = {
    CAL: "December 2026 compliance calendar | ITR, GST, AOC-4 and EPFO",
    DESK: "31 December 2026 deadlines | FAST-DS, ITR and ROC filings",
    NRI: "NRI year-end tax checklist | TDS refunds and ITR deadlines",
    AIS: "AIS mismatch | When to give feedback or revise an ITR",
    FA: "Schedule FA for AY 2026–27 | Foreign accounts and corrections",
    RENT: "Missed rental income in an ITR | AIS, TDS and corrections",
}
FAST = "fast-ds-vs-revised-return-vs-updated-return-itr-u"
PAY = "fast-ds-payment-due-date-interest-calculator-itns-289-form-3-form-4"
ROC = "company-annual-filing-india-2026-aoc-4-mgt-7-due-date-fee-waiver-circular-05-2026-ccfs-status-check"
GST = "gstr-9-gstr-9c-fy-2025-26-mandatory-optional-tables-notification-05-2026-due-31-december-2026"
ODI = "form-odi-apr-annual-performance-report-india-2026"
ADV = "advance-tax-q3-december-15-shortfall-234c-interest-urgent-india"
EPF = "epfo-vishwas-2026-pf-damages-settlement-reduced-rates-last-date-28-december-2026"
BANK = "nri-nre-nro-conversion-returning-india-2026"
REV = "revised-itr-section-139-5-deadline-31-december-2026-india"
LATE = "belated-itr-31-december-2026-section-139-4-india"
LABELS = {
    **TITLES, FAST: "FAST-DS and ordinary ITR corrections", PAY: "Payment, Form 3 and Form 4",
    ROC: "Company annual filing checklist", GST: "GSTR-9 and GSTR-9C tables", ODI: "Overseas investment reporting",
    ADV: "December advance tax shortfall", EPF: "EPFO VISHWAS application checks", BANK: "Banking after a return to India",
    REV: "Revising an existing return", LATE: "Filing a belated return",
}
PORTAL = "https://www.incometax.gov.in/iec/foportal/"
HELP = PORTAL + "help/all-topics/e-filing-services/"
FINANCE = "https://www.incometaxindia.gov.in/documents/d/guest/finance-act-2026-pdf-1"
TAX_SOURCES = [
    (HELP + "%20income%20tax%20returns-faq", "Income Tax Department transition FAQs 6–9 on AY 2026–27"),
    (FINANCE + "#page=31", "Finance Act 2026, amended section 139(5)"),
    (FINANCE + "#page=34", "Section 234-I and its fee bands"),
    (PORTAL + "itr-v-faqs", "ITR verification and the filing date"),
]
FAST_SOURCE = (PORTAL + "newdownloads/form1/of%20fast-ds-faq", "FAST-DS FAQs, eligibility, question 5 and the forms timetable")
AIS_SOURCE = (PORTAL + "ais-faq", "Annual Information Statement FAQs, including question 10 on feedback")
ITR_SOURCE = (HELP + "file-itr-2-online/itr-2-UM", "ITR-2 manual, including house property and foreign assets")
ANNUAL = [
    ("https://tutorial.gst.gov.in/userguide/returns/FAQs_gstr9.htm", "GST portal annual return FAQs"),
    ("https://www.mca.gov.in/bin/ebook/dms/getdocument?doc=Njk5ODUwMzkx&amp;docCategory=Circulars&amp;type=open", "MCA General Circular 05/2026, paragraphs 2–4"),
]
WINDOWS = (
    "<p><strong>No return filed.</strong> For FY 2025–26 (AY 2026–27), the ordinary belated return under section 139(4) is due by 31 December 2026 or before completion of assessment, whichever comes first. A late filing fee and interest may apply.</p>"
    "<p><strong>Original or belated return already filed.</strong> If it contains a mistake or omission, section 139(5) allows an eligible revision by 31 March 2027 or before completion of assessment, whichever comes first. The Income-tax Act, 1961 continues to govern this assessment year.</p>"
    "<p><strong>Revision fee from 1 January 2027.</strong> Under section 234-I the fee is ₹1,000 for total income up to and including ₹5 lakh and ₹5,000 above ₹5 lakh. This fee is separate from any tax, interest or late filing fee.</p>"
)
AFTER = (
    "<p><strong>Form 1 submitted on time.</strong> Keep the acknowledgement. Record the issue and receipt dates of Form 2, check the payment terms and retain the challan. Track Form 3 separately and save the Form 4 certificate when issued.</p>"
    f'<p><strong>No timely declaration.</strong> The published deadline for a new Form 1 is 31 December 2026. An ITR revision cannot reopen FAST-DS. Review each affected year, the source of funds and any proceedings before choosing an ordinary correction route. See the <a href="{FAST}.html">foreign asset decision guide</a>.</p>'
)
UPDATED = (
    "<p>After the ordinary filing window, check whether section 139(8A) permits an updated return (ITR-U). It cannot create or increase a refund or reduce liability from an earlier return. Review exclusions, proceedings and additional tax before relying on it. A notice has its own response deadline.</p>"
)
VERIFY = ("Check verification", "Keep the acknowledgement and confirm verification. The normal e-verification or ITR-V period is 30 days from filing. Late verification can change the filing date.")
REV_Q = ("Can I revise a belated return in January 2027?", "For AY 2026–27, yes if the section 139(4) return was validly filed, there is an error or omission and assessment is still open. Section 234-I applies. The outer date is 31 March 2027.")
FIRST_Q = ("Can I file my first belated return in March 2027?", "The March date covers eligible revisions. The ordinary AY 2026–27 belated filing window ends on 31 December 2026 or earlier completion of assessment.")
FAST_Q = ("Does the revised ITR window extend FAST-DS?", "No. The published last date for a new FAST-DS Form 1 is 31 December 2026. Follow-up forms for timely declarations run on a separate timetable.")


def render(slug, heading, desc, lead, sections, steps, faqs, sources, related):
    checklist = "<ol>" + "".join(f"<li><strong>{k}.</strong> {v}</li>" for k, v in steps) + "</ol>"
    refs = "<ul>" + "".join(f'<li><a href="{url}">{label}</a></li>' for url, label in TAX_SOURCES + sources) + "</ul>"
    sections += [("/ Checklist", "What to check next", checklist), ("/ Official sources", "Rules and guidance", refs)]
    html = page(
        slug=slug, title=TITLES[slug], description=desc, keywords=TITLES[slug],
        hero_kicker="/ India &middot; Updated 17 December 2026", hero_title_html=heading, hero_lead=lead,
        sections=sections, faqs=faqs, related=[(s + ".html", "Guide", LABELS[s]) for s in related],
        howto={"name": TITLES[slug], "description": desc, "steps": [{"name": k, "text": v} for k, v in steps]},
        educational=True, cta_headline="", cta_body="",
    )
    html = html.replace('href="insights.html" class="back"', 'href="all-guides.html" class="back"')
    html = html.replace("Prepared with AI assistance for general information.",
                        "Prepared with AI assistance in research and drafting. General information only.")
    write_page(slug, html, newline="\n")


def calendar():
    render(
        CAL, "December 2026 <em>compliance calendar</em>",
        "Check December GST, EPFO, FAST-DS and AOC-4 dates. Distinguish the belated ITR deadline from the January revision fee and March 2027 limit.",
        "31 December is the ordinary last day for a belated AY 2026–27 ITR, subject to earlier assessment. If you already filed, an eligible revision may still be possible in 2027. Companies and GST registrants have separate December obligations.",
        [
            ("/ December", "Which dates apply to you?",
             f'<p><strong>15 December.</strong> The usual third advance tax target was 75% cumulatively. If the estimate changed or the payment was short, <a href="{ADV}.html">reconcile the shortfall</a> and check interest. The ordinary final instalment falls on 15 March 2027.</p>'
             "<p><strong>20 December.</strong> Regular monthly GSTR-3B filers should check the November return and payment.</p>"
             "<p><strong>25 December.</strong> Under quarterly returns with monthly payment (QRMP), check the November PMT-06 deposit where payable. This is a payment check for the second month of the quarter.</p>"
             f'<p><strong>EPFO VISHWAS extended.</strong> Eligible <a href="{EPF}.html">EPFO VISHWAS</a> applications for past damages disputes, originally due by 28 December, can now be made until 28 June 2027. Check outstanding interest before applying.</p>'),
            ("/ 31 December", "Separate annual filings from additional-fee relief.",
             f'<p><strong>GST.</strong> For FY 2025–26, check whether GSTR-9 and the GSTR-9C reconciliation statement apply. The standard annual deadline is 31 December 2026. Reconcile the books and filed returns before submission. See the <a href="{GST}.html">table checklist</a>.</p>'
             '<p><strong>Old annual returns.</strong> The GSTR-9 for FY 2022–23 was ordinarily due on 31 December 2023. Section 44(2) of the CGST Act stops filing three years after the due date, so 31 December 2026 is ordinarily the last day. The portal may first ask for that year’s pending GSTR-1 and GSTR-3B. See <a href="gst-returns-barred-after-three-years-from-due-date-section-39-11-finance-act-2023-gstr-1-gstr-3b-gstr-9-gstn-advisory-2025-what-to-do.html">returns barred after three years</a>.</p>'
             f'<p><strong>Company filings.</strong> MCA’s FY 2025–26 relief for the specified AOC-4 forms runs through 31 December. MGT-7 and MGT-7A have a separate 31 January 2027 window. Ordinary filing fees remain. See the <a href="{DESK}.html">company and investor deadlines</a>.</p>'
             f'<p><strong>Foreign assets.</strong> The deadline for a new FAST-DS Form 1 is 31 December. Keep separate records for the <a href="{PAY}.html">payment and subsequent forms</a>.</p>'),
            ("/ Income tax", "Which return can still be filed?", WINDOWS),
        ],
        [("Separate years", "Record the tax period for each filing. The December advance tax instalment and the belated return concern different years."),
         ("Confirm the filing type", "Check the GST filing frequency, annual return requirements and company form before using a date."), VERIFY],
        [REV_Q, FAST_Q, ("Does the AOC-4 relief extend the AGM date?", "No. MCA’s circular leaves the statutory annual general meeting timeline unchanged.")],
        ANNUAL + [FAST_SOURCE, ("https://tutorial.gst.gov.in/userguide/returns/GSTR3B.htm", "Monthly GSTR-3B deadlines"),
                  ("https://tutorial.gst.gov.in/downloads/news/faq_on_qrmp_iff.pdf#page=2", "QRMP payment FAQs"),
                  ("https://www.pib.gov.in/PressReleseDetailm.aspx?PRID=2306438&amp;lang=1&amp;reg=3", "EPFO VISHWAS announcement"),
                  ("https://www.incometaxindia.gov.in/documents/d/guest/income_tax_act_2025_as_amended_by_fa_act_2026-pdf#page=511", "Income-tax Act 2025, section 408")],
        [DESK, NRI, AIS, GST, ROC, ADV],
    )


def desk():
    render(
        DESK, "What changes after <em>31 December 2026?</em>",
        "Compare FAST-DS follow-up, belated and revised ITRs, GSTR-9, overseas investment reporting and the January 2027 MGT-7 date.",
        "A new FAST-DS Form 1 and an ordinary belated ITR have December cutoffs. A timely declaration can still require payment and follow-up in 2027. An eligible ITR revision and a company annual return have their own deadlines.",
        [
            ("/ Individuals", "What if I find a mistake in January?", WINDOWS +
             "<p>For example, a taxpayer who filed a valid belated return in December and discovers omitted interest in January can check revision eligibility. At total income of ₹5 lakh the revision fee is ₹1,000. A taxpayer who filed nothing in December cannot use that fee to start a belated return in January.</p>"),
            ("/ Foreign assets", "What happens to a pending FAST-DS filing?", AFTER +
             f'<p>The department’s timetable measures the Form 3 period from the end of the Form 2 issue month. If the dates differ, keep evidence of both issue and receipt and review the <a href="{PAY}.html">payment and Form 3 guide</a> promptly.</p>'),
            ("/ Business filings", "Which dates extend into 2027?",
             f'<p><strong>31 December 2026.</strong> Check <a href="{GST}.html">GSTR-9 and GSTR-9C</a> where required. Separately, MCA Circular 05/2026 covers FY 2025–26 AOC-4, its consolidated and XBRL versions and the specified NBFC Ind AS forms through this date.</p>'
             '<p><strong>Old annual returns.</strong> The GSTR-9 for FY 2022–23 was ordinarily due on 31 December 2023. Section 44(2) of the CGST Act stops filing three years after the due date, so 31 December 2026 is ordinarily the last day. The portal may first ask for that year’s pending GSTR-1 and GSTR-3B. See <a href="gst-returns-barred-after-three-years-from-due-date-section-39-11-finance-act-2023-gstr-1-gstr-3b-gstr-9-gstn-advisory-2025-what-to-do.html">returns barred after three years</a>.</p>'
             f'<p><strong>31 January 2027.</strong> The relief for FY 2025–26 <a href="{ROC}.html">MGT-7 and MGT-7A</a> ends on this date. The circular removes additional fees within the applicable window. It leaves normal fees and AGM obligations intact. Later filings attract the applicable fees under the rules.</p>'
             f'<p><strong>Overseas direct investment.</strong> Check the foreign entity’s accounting year and the reporting exceptions. For a reporting obligation covering a year ending 31 December 2025, the <a href="{ODI}.html">annual performance report</a> is due by 31 December 2026. A year ending 31 December 2026 points to 31 December 2027.</p>'),
        ],
        [("Locate the last submission", "Check the portal status and save the actual acknowledgement or company service request number."),
         ("Record the trigger", "Keep the assessment status, Form 2 dates or foreign accounting year beside the deadline."), VERIFY],
        [FIRST_Q, FAST_Q, ("Can I wait until January for both AOC-4 and MGT-7?", "The January additional-fee relief covers MGT-7 and MGT-7A. The specified AOC-4 forms have a 31 December 2026 cutoff under Circular 05/2026.")],
        ANNUAL + [FAST_SOURCE, ("https://rbi.org.in/Scripts/BS_FemaNotifications.aspx?Id=12380", "RBI Overseas Investment Regulations, regulation 10(4)")],
        [CAL, NRI, FAST, PAY, ROC, ODI],
    )


def nri():
    render(
        NRI, "NRI year-end checklist. <em>Have you already filed?</em>",
        "Match Indian TDS to rent, bank interest and sale records. Check your refund route, the revised ITR fee and the separate FAST-DS cutoff.",
        "Start with the AY 2026–27 acknowledgement. A first belated filing and a correction to a filed return have different deadlines. If tax was deducted in India, compare the credit and final liability before assuming a refund is due.",
        [
            ("/ Refunds", "Which records explain the tax deducted?",
             "<ul><li><strong>Bank interest.</strong> Match each account’s interest certificate and tax deducted at source (TDS) to Form 26AS and AIS. Check gross interest before comparing the net bank credit.</li>"
             f'<li><strong>Rent.</strong> Match the lease, tenant’s TDS certificate and monthly ledger. See <a href="{RENT}.html">missing rental income</a> if the return used only net deposits.</li>'
             "<li><strong>Property sale.</strong> Compare each owner’s share, sale deed, payment dates and tax certificates. Keep acquisition and improvement records for the capital gain calculation.</li></ul>"
             "<p>If the deductor reported the wrong PAN, year or amount, request correction and keep the correspondence. Track your own filing deadline separately.</p>"),
            ("/ Filing status", "Where does the refund claim belong?", WINDOWS + UPDATED),
            ("/ Residence", "Which year matters after moving back?",
             f'<p>Build a travel calendar for FY 2025–26 and retain earlier travel history. Decide the status for that year before reviewing <a href="{FA}.html">Schedule FA</a>. Account changes after a move follow <a href="{BANK}.html">separate banking rules</a>.</p>' + AFTER),
        ],
        [("Reconcile TDS", "Compare the return’s credit entries with Form 26AS, AIS and the certificates for each income source."),
         ("Record missing information", "Mark which discrepancies need a deductor correction and which change the return."), VERIFY],
        [REV_Q, FAST_Q, ("Can I use ITR-U to increase an NRI refund?", "No. An updated return cannot create or increase a refund. Check the existing filing and assessment status first.")],
        [FAST_SOURCE, AIS_SOURCE, ITR_SOURCE, (HELP + "file-itr-2-online", "ITR-2 filing guidance and tax credit records")],
        [LATE, REV, FA, RENT, BANK, FAST],
    )


def ais():
    render(
        AIS, "AIS mismatch. <em>Is the entry wrong or the return?</em>",
        "Compare AIS with Form 26AS, bank and broker records. Learn when feedback is appropriate and when an AY 2026–27 ITR revision may be needed.",
        "If the Annual Information Statement (AIS) contains a duplicate or incorrect entry, check the reporting source and give feedback. If your return omitted taxable income, review a correction to the return itself. Both actions may be needed.",
        [
            ("/ Compare", "Start with the transaction behind the number.",
             "<p><strong>Interest.</strong> Compare the bank’s gross interest certificate with AIS. A deposit after tax deduction is usually smaller. Check the tax credit against Form 26AS separately.</p>"
             "<p><strong>Securities.</strong> A sale amount can be gross proceeds. Match the broker’s trade confirmations, purchase cost and sale date before deciding whether the gain in the return is wrong.</p>"
             "<p><strong>Foreign accounts.</strong> A balance, a transfer and income are different entries. Identify the owner, country, reporting period and currency. Check the tax year and residence before changing Schedule FA.</p>"),
            ("/ Feedback", "What if the reporting institution made a mistake?",
             "<p>Open the specific entry in AIS. Select feedback that matches the evidence, give the corrected details where relevant and retain the acknowledgement. Compare the reported and modified amounts afterwards. Contact the institution about source errors, including incorrect TDS reporting.</p>"
             "<p>Keep an e-campaign message or formal notice separately. Check the communication on the portal, its assessment year and its response date. AIS feedback alone does not answer a notice or amend an ITR.</p>"),
            ("/ Return correction", "What if AIS is correct but the ITR is wrong?", WINDOWS + UPDATED),
        ],
        [("Save the entry", "Record the source, year, date, amount and transaction type before giving feedback."),
         ("Match the return", "Compare the relevant schedule in the filed ITR with the underlying records and keep a note of the difference."), VERIFY],
        [("Do I revise the ITR for every AIS mismatch?", "No. Establish whether the filed return contains an error. If only the source data is wrong, use the feedback and source correction process."),
         ("Does AIS feedback extend the ITR deadline?", "No. Keep the return deadline and any communication deadline separate while feedback is pending."), REV_Q],
        [AIS_SOURCE, ITR_SOURCE, (HELP + "file-itr-2-online", "ITR-2 filing and Form 26AS checks")],
        [FA, RENT, NRI, REV, FAST, DESK],
    )


def foreign():
    render(
        FA, "Schedule FA for AY 2026–27. <em>Which foreign assets belong?</em>",
        "Check residence, the 2025 calendar year, overseas accounts and share records. Separate an ITR revision from a FAST-DS declaration.",
        "For an individual who is resident and ordinarily resident in India, review foreign assets and accounts held at any point in calendar year 2025. The ITR-2 instructions exclude non-residents and residents who are not ordinarily resident from Schedule FA.",
        [
            ("/ Reporting periods", "Why two sets of statements may be needed",
             "<p><strong>1 January to 31 December 2025.</strong> Use the Schedule FA reporting period for AY 2026–27. An account closed in September 2025 may still belong in the schedule even with no closing balance.</p>"
             "<p><strong>1 April 2025 to 31 March 2026.</strong> Separately reconcile income for the Indian financial year. A dividend in February 2026 can belong to this income review even though it falls beyond the 2025 asset reporting period. Check the correct income schedule and foreign tax relief separately.</p>"),
            ("/ Documents", "Match each holding to the relevant table.",
             "<ul><li><strong>A1 and A2.</strong> Identify overseas depository and custodial accounts. Keep opening dates, account numbers, peak and closing values and the statements behind amounts credited.</li>"
             "<li><strong>A3.</strong> Identify equity or debt interests, including shares actually acquired through an employee plan. Retain allotment, purchase, sale and dividend statements. Check the underlying holding separately from its brokerage account.</li>"
             "<li><strong>Other tables.</strong> Review insurance, financial interests, property, other capital assets, signing authority and foreign trusts. Identify the precise role and ownership before reporting.</li></ul>"
             "<p>Missing information in AIS does not settle the filing requirement. Consider any separate disclosure or penalty exposure on the facts of the relevant year.</p>"),
            ("/ Missing disclosure", "If an account was left out", WINDOWS + AFTER +
             "<p>Check the correct return form for all income sources and retain the revised computation. For an older disclosure-only omission, do not assume an updated return is available. Review the affected years and any notices separately.</p>"),
        ],
        [("Establish residence", "Keep travel and residence records for the year under review."),
         ("Build the asset list", "Reconcile the calendar-year holdings to broker and bank statements, including closed accounts."), VERIFY],
        [("Can an account with no income still matter?", "Yes. A reportable account held during the reporting period may need disclosure even if it earned nothing."),
         ("Does an NRI returning this year have to fill Schedule FA?", "Determine residential status for the relevant year. The ITR-2 instructions exclude non-residents and residents who are not ordinarily resident."), FAST_Q],
        [ITR_SOURCE, (PORTAL + "sites/default/files/2026-04/Notification%20No.46_2026.pdf#page=27", "Notified AY 2026–27 ITR-2, Schedule FA tables"), FAST_SOURCE],
        [AIS, NRI, FAST, PAY, REV],
    )


def rent():
    render(
        RENT, "Missed rental income <em>in your ITR?</em>",
        "Reconcile tenant TDS, AIS and rent receipts. Check Schedule HP, AY 2026–27 correction dates and what to do if a notice has arrived.",
        "Compare gross rent with your lease, bank entries and the tenant’s TDS certificate. The net deposit can understate rent. Work out whether the income, tax credit or both were missing before deciding how to correct a filed return.",
        [
            ("/ Example", "Why the bank deposit can be lower",
             "<p>Suppose the rent ledger shows ₹50,000, the tenant’s certificate records ₹5,000 withheld and the bank shows ₹45,000. The two amounts reconcile to ₹50,000. These are illustrative records, not a prescribed withholding rate. Check the tax credit separately.</p>"
             "<p>For a jointly owned property, verify each person’s ownership share, the lease and the PAN on the certificate. Identify deposits, reimbursements and rent separately.</p>"),
            ("/ Schedule HP", "Rebuild the property calculation.",
             "<p>For a conventional let-out house, check the annual value rules, including expected rent and any vacancy adjustment. Municipal taxes borne and actually paid by the owner during the year can reduce gross annual value. The standard deduction is 30% of net annual value. Review eligible interest using the lender’s certificate.</p>"
             f'<p>If only the reported credit is incorrect, check the tenant’s TDS filing and <a href="{AIS}.html">AIS feedback</a> before changing income. Preserve the original and corrected certificates.</p>'),
            ("/ Filing route", "Which date applies to omitted rent?", WINDOWS + UPDATED),
            ("/ Notice", "What if the department has already written?",
             "<p>Identify the section, assessment year, property and response deadline. Compare the notice amount with the rent ledger, filed schedule and tax credit. Review the available response and filing routes for that stage of proceedings. A new return alone may leave the notice unanswered.</p>"),
        ],
        [("Reconcile the year", "Prepare a monthly ledger of gross rent, tax withheld, dates paid and deposits."),
         ("Check the difference", "Compare Schedule HP, ownership shares and the tax credit schedule with the ledger and certificates."), VERIFY],
        [("Can I report only the net amount credited?", "Start with the lease and gross rent records. Withholding is a separate tax credit and does not by itself reduce rent earned."), REV_Q,
         ("Can I file an updated return to recover excess tenant TDS?", "An updated return cannot create or increase a refund. Check the existing filing, the tax credit and any notice first.")],
        [ITR_SOURCE, AIS_SOURCE, ("https://www.incometaxindia.gov.in/en/let-out-house-property", "Income Tax Department guidance on let-out property")],
        [AIS, NRI, REV, LATE, DESK],
    )


if __name__ == "__main__":
    for build in (calendar, desk, nri, ais, foreign, rent):
        build()
