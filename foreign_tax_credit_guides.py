"""Separate the Form 67 year and evidence checks from the portal walkthrough."""
from build_lib import page, write_page

YEAR = "form-67-foreign-tax-credit-india-2026"
FILE = "how-to-file-form-67-ftc-claim-india-step-by-step"
REV = "revised-itr-section-139-5-deadline-31-december-2026-india"
TITLES = {
    YEAR: "Form 67 due date for AY 2026-27 | When to use Form 44",
    FILE: "How to file Form 67 online | Attachments and ITR checks",
}
DESCRIPTIONS = {
    YEAR: "Check the 31 March 2027 Form 67 deadline, what to do after filing the ITR and when Form 44 applies to foreign tax credit in India.",
    FILE: "Follow the Form 67 portal steps, attach foreign tax proof and match the credit to ITR-2 Schedules FSI and TR. Includes a dividend example.",
}
RULE = "https://wmstatic-prd.incometaxindia.gov.in/documents/20117/42998/Rule-128_2026-01-13_11-37-01_1c629b_en.pdf/145a3343-3b83-7223-7064-8fd9194f161c?download=true&amp;t=1775731788761&amp;version=6.0"
OLD = ('<p><a href="' + RULE + '">Income-tax Rules, 1962, rule 128</a>, especially sub-rules (5), (8) and (9). '
       '<a href="https://egazette.gov.in/WriteReadData/2022/238191.pdf#page=2">CBDT Notification 100/2022</a> amended the deadline. If the rule link does not open, look up “Foreign Tax Credit” under rule 128 of the Income-tax Rules, 1962 on the Income Tax Department website. The Gazette reference for the deadline is G.S.R. 636(E) of 18 August 2022.</p>')
MANUAL = ('<p><a href="https://www.incometax.gov.in/iec/foportal/newformpage/forms/from67-UM">Form 67 portal manual</a>, steps 4 to 10, including attachment step 7.4.b. '
          '<a href="https://www.incometax.gov.in/iec/foportal/help/all-topics/e-filing-services/file-itr-2-online/itr-2-UM">ITR-2 manual</a>, Schedules FSI and TR.</p>')
NEW = ('<p><a href="https://www.incometaxindia.gov.in/documents/81799/11848482/En-Notified-IT-Rules-2026-20-03-2026.pdf/a332bf2a-da14-8b94-dde2-5a2ea1428318?t=1773990110473#page=54">Income-tax Rules, 2026, rule 76(10)–(17)</a> and '
       '<a href="https://www.incometaxindia.gov.in/documents/d/guest/form-44-45-faqs">Department FAQs on Forms 44 and 45</a>, especially Form 44 questions 4 and 9. The <a href="https://egazette.gov.in/WriteReadData/2026/271092.pdf">Gazette edition of the 2026 Rules</a> also contains rule 76. Search for “Form No. 44” in the English text.</p>')
LAW = ('<p><a href="https://egazette.gov.in/WriteReadData/2026/271439.pdf">Finance Act, 2026</a>. Search the Act for section 139(5) and section 234-I for the revised return rules.</p>')
DATES = ("/ Filing periods", "Which 2026-27 does the portal mean?",
         "<p><strong>Income from 1 April 2025 to 31 March 2026.</strong> This is financial year 2025-26 and assessment year (AY) 2026-27. A resident claiming Indian credit for eligible foreign tax uses Form 67 under rule 128 of the 1962 Rules.</p>"
         "<p><strong>Income from 1 April 2026 to 31 March 2027.</strong> This is tax year 2026-27 under the 2025 Act. Form 44 applies under rule 76 of the 2026 Rules. The date you log in does not determine the form.</p>")
AFTER = ("/ Return already filed", "I forgot Form 67. Do I need to revise the ITR?",
         "<p><strong>Income and credit already reported.</strong> Check the submitted return and the portal’s list of filed forms. If only Form 67 is missing and the rule 128(9) window is open, file the statement and supporting evidence. A missing statement alone does not establish that the return figures need changing.</p>"
         "<p><strong>Income or credit omitted or incorrect.</strong> Filing Form 67 does not amend the return. For an eligible original or belated return for AY 2026-27, check section 139(5) before the assessment year ends on 31 March 2027 or the assessment is completed, whichever comes first. Check the section 234-I fee for a revision after December.</p>"
         "<p><strong>Credit already denied or a demand received.</strong> Compare the processing intimation with the filed return, tax evidence and Form 67 acknowledgement. Record the response deadline separately. A later upload does not guarantee reprocessing. The appropriate remedy depends on the order and dates.</p>"
         f'<p><a href="{REV}.html">Check the separate revised return conditions and fee</a>.</p>')
DEADLINE = ("/ Deadline", "Can Form 67 follow the ITR?",
            "<p>Yes. For AY 2026-27, if the return was furnished within the time allowed under section 139(1) or 139(4), rule 128(9) permits Form 67 and the supporting certificate or statement through <strong>31 March 2027</strong>. That date does not extend the time for a first return.</p>"
            "<p>For an eligible updated return under section 139(8A), furnish the form and evidence for income included in that return <strong>on or before the date the updated return is filed</strong>. Check eligibility independently. The timing rule alone gives no right to file an updated return.</p>")
PROOF = ("/ Documents", "What belongs in Attachments?",
         "<p>Rule 128(8) calls for a certificate or statement identifying the income and the foreign tax paid or deducted. Obtain it from the foreign tax authority or the person who withheld the tax, or prepare a signed statement supported by evidence.</p>"
         "<ul><li><strong>Tax withheld.</strong> Attach proof of deduction. Check the payer, income type, gross amount, tax and date against the underlying statement.</li>"
         "<li><strong>Tax paid directly.</strong> For a self-signed statement, include the online payment acknowledgement, bank counterfoil or challan.</li>"
         "<li><strong>Multiple files.</strong> The portal manual directs users to combine the evidence in a ZIP file. Check the current upload limits on screen.</li></ul>"
         "<p>Keep the calculation, original currency amounts, exchange-rate record and an exact copy of what was uploaded. A bank entry showing the net receipt alone may leave the tax amount unclear.</p>")
LIMIT = ("/ Dividend example", "How much foreign tax can count?",
         "<p>Assume a resident reports a gross dividend of ₹40,000. The payer withheld ₹6,000, leaving ₹34,000. Assume the applicable treaty limits the eligible foreign tax to ₹4,000 and the Indian tax on the same dividend is ₹5,000.</p>"
         "<p>First exclude ₹2,000 above the assumed treaty limit. Compare the remaining ₹4,000 with ₹5,000 of Indian tax. The illustrative credit is <strong>₹4,000</strong>. The treaty amount here is hypothetical. Check the country, income article and relief provision for the actual year.</p>"
         "<p>Under rule 128(5), calculate separately for each source in each country or territory. Convert foreign tax using the telegraphic transfer buying rate on the last day of the month before the month of payment or deduction. For tax withheld on 12 February 2026, the reference date is 31 January 2026. Check income conversion separately.</p>")
YEAR_STEPS = [
    ("Identify the Indian period", "Match each income item to the period in which it was offered or assessed to tax in India. Split a January to December statement where it crosses 31 March."),
    ("Read the filed return", "Check residential status, the income included, the foreign credit claimed and the provision under which the return was filed."),
    ("Match the evidence", "Compare the country, income source, tax and credit with the certificate and the filed form acknowledgement. Check any separate notice deadline."),
]
FILE_STEPS = [
    ("Select the assessment year", "Sign in to the e-filing portal. Open e-File → Income Tax Forms → File Income Tax Forms. Under the Income Tax Act 1961 tab, find Form 67. For FY 2025-26 choose AY 2026-27."),
    ("Complete the statement", "Enter foreign income and credit details in Part A. Answer the foreign tax questions in Part B. Save Verification, open Attachments and upload the evidence of payment or deduction."),
    ("Confirm submission", "Preview the entries, correct any difference and e-verify. Save the acknowledgement number. Under View Filed Forms, check the 1961 Act tab and confirm the assessment year."),
]
FAQS = {
    YEAR: [
        ("What is the Form 67 due date for AY 2026-27?", "31 March 2027 for a return furnished within section 139(1) or 139(4). An updated return has a separate filing rule."),
        ("Does Form 44 replace Form 67 for income earned in February 2026?", "For income offered in FY 2025-26, use Form 67 for AY 2026-27. Form 44 applies under the new rules from tax year 2026-27."),
        ("Can I file Form 67 after submitting my ITR?", "Yes, while the applicable rule 128(9) window is open. Check separately whether the filed income and credit figures are correct."),
        ("Is the ₹1 lakh verification threshold based on the credit claimed?", "For a non-company filing Form 44, the threshold measures foreign tax paid outside India for the tax year. Companies require accountant verification regardless of amount."),
    ],
    FILE: [
        ("Where is Form 67 on the portal?", "Open File Income Tax Forms under e-File and Income Tax Forms. Search the 1961 Act tab and choose the relevant assessment year."),
        ("Do I upload proof or just retain it?", "Attach proof of foreign tax paid or withheld in the Attachments tab. Keep a copy with the acknowledgement and working papers."),
        ("Can I use the net dividend as the gross income?", "Reconcile the gross dividend, tax withheld and amount received separately. The net receipt alone leaves out the withheld tax."),
        ("What if I selected the wrong assessment year?", "Check the acknowledgement and filed form against the year of the Indian return. Review the correct year’s deadline and portal options before attempting a correction."),
    ],
}
RELATED = [
    (REV, "Revised return deadline and fee"),
    ("itr-u-updated-return-48-months-section-139-8a-india", "Updated return eligibility"),
    ("foreign-income-tax-india-2026-taxable-for-residents-rnor-nri-schedule-fsi-fa-foreign-tax-credit", "Foreign income and Indian residence"),
    ("rsu-taxation-india-us-stocks-vesting-perquisite-capital-gains-schedule-fa-2026", "US stock awards"),
    ("working-remotely-from-india-for-foreign-company-tax-2026-employee-salary-no-tds-advance-tax-form-44-foreign-tax-credit-contractor-44ada-gst-lut", "Remote work from India"),
    ("capital-gains-tax-on-overseas-property-indian-resident-sell-foreign-house-flat-section-54-foreign-tax-credit-2026", "Overseas property gains"),
    ("nri-senior-citizen-tax-india-2026-exemption-limit-80ttb-advance-tax-15h-pension-retire-to-india", "Senior citizens returning to India"),
    ("us-green-card-holder-india-tax-complete-2026", "US green card holders in India"),
    ("nri-dtaa-claim-practical-trc-form-10f", "Treaty documents"),
]


def build(slug):
    if slug == YEAR:
        title = "Form 67 or Form 44? <em>Check the income year first</em>"
        lead = ("For AY 2026-27, Form 67 and its supporting evidence are due by 31 March 2027 if the return was filed within section 139(1) or 139(4). "
                "For income in the new tax year starting 1 April 2026, check Form 44.")
        task, steps = "How to match foreign tax to a return", YEAR_STEPS
        sections = [DATES, AFTER, DEADLINE,
            ("/ New rules", "When is Form 44 due and who verifies it?",
             "<p>For tax year 2026-27, the ordinary twelve-month period ends on <strong>31 March 2028</strong> where the return was furnished within section 263(1) or 263(4). For income included in an updated return under section 263(6)(a), furnish the relevant statement and evidence by the filing date of that return.</p>"
             "<p>Rule 76(16) requires accountant verification for every company filing Form 44. For other taxpayers the test is foreign tax paid outside India of <strong>₹1,00,000 or more</strong> for the tax year. A non-company with ₹1,10,000 of foreign tax paid and ₹80,000 of credit claimed crosses the threshold.</p>"
             "<p>Form 45 concerns settlement of disputed foreign tax under rule 76(6) and (15). A missing Form 67 for an earlier year is a different issue.</p>"),
            ("/ Two income dates", "One foreign statement can span two Indian periods",
             "<p>Suppose a 2026 broker statement shows dividends dated 10 February and 10 May. If each is taxable in India when received, February falls in FY 2025-26 and May in tax year 2026-27. Split the income and related withholding before checking the two forms.</p>"
             f'<p><a href="{FILE}.html">See which evidence to attach and how to file Form 67</a>.</p>')]
        sources = OLD + NEW + LAW
        links = [(FILE, "Form 67 portal steps and proof")] + RELATED
    elif slug == FILE:
        title = "How to file Form 67 <em>Proof, credit and ITR checks</em>"
        lead = ("For AY 2026-27 use the 1961 Act tab. Attach proof of the foreign tax paid or withheld, e-verify and save the acknowledgement. "
                f'If the ITR is already filed, <a href="{YEAR}.html">check the deadline and the figures in the return</a>.')
        task, steps = "How to file Form 67 on the e-filing portal", FILE_STEPS
        sections = [PROOF, LIMIT,
            ("/ Return checks", "How do I match Form 67 to ITR-2?",
             "<p>Trace the income to the relevant head in the return. Check the foreign-source details in Schedule FSI and the country totals in Schedule TR. Compare each credit claimed with the evidence and the calculation in Form 67. Review Schedule FA separately if foreign asset reporting applies.</p>"
             "<p>If the credit allowed in an intimation differs, compare the assessment year, source, amount, tax paid and acknowledgement date before deciding how to respond. Preserve the intimation and response deadline.</p>"), DEADLINE]
        sources = MANUAL + OLD
        links = [(YEAR, "Form 67 deadlines and Form 44 transition")] + RELATED[:4]
    else:
        raise ValueError(slug)
    checklist = ("/ Checklist", task, "<ol>" + "".join(
        f"<li><strong>{a}.</strong> {b}</li>" for a,b in steps) + "</ol>")
    sections.insert(0 if slug == FILE else 2, checklist)
    sections.append(("/ Sources", "Official rules and guidance", sources))
    html = page(slug=slug, title=TITLES[slug], description=DESCRIPTIONS[slug],
                keywords="Form 67, foreign tax credit, Form 44, rule 128, AY 2026-27, Schedule FSI, Schedule TR",
                hero_kicker="/ Foreign tax credit &middot; Updated 17 December 2026",
                hero_title_html=title, hero_lead=lead, sections=sections, faqs=FAQS[slug],
                related=[(s+".html","Guide",label) for s,label in links],
                educational=True, cta_headline="", cta_body="",
                howto={"name":task, "description":DESCRIPTIONS[slug],
                       "steps":[{"name":a, "text":b} for a,b in steps]})
    html = html.replace('href="insights.html" class="back"', 'href="all-guides.html" class="back"')
    html = html.replace("Prepared with AI assistance for general information.",
                        "Prepared with AI assistance in research and drafting. General information only.")
    write_page(slug, html, newline="\n")


if __name__ == "__main__":
    for entry in TITLES:
        build(entry)
