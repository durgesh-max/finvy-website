"""Filing evidence, post-declaration steps and separate return questions."""
from build_lib import page, write_page
from fastds_corrections import FAQ, SUPP, PAY, RETURNS, FTC, PORTAL, FORM3, OFFICIAL

SLUG = "fast-ds-2026-filing-help-chartered-accountant"
TITLE = "FAST-DS filing checklist | Form 1 deadline and payment dates"
DESC = "Check the FAST-DS Form 1 deadline, calculate payment dates from Form 2, reconcile ITNS 289 challans and keep proof of Form 3 verification and Form 4."
ACT = "https://www.incometaxindia.gov.in/documents/d/guest/finance-act-2026-pdf-1#page=74"
TASK = "What records should I keep after filing Form 1?"
STEPS = [
    ("Check the declaration", "Save the submitted Form 1, schedules, acknowledgement and verification status. A draft alone cannot establish that a declaration was filed."),
    ("Match each item", "For each account or investment, keep the acquisition date, source of funds, residence history and relevant statements. Match these with the filed returns and the figures in the declaration."),
    ("Track the order", "Record the Form 2 issue date and the date you received it. Save the order and delivery evidence together. Compare the amount with the filed schedules and note any discrepancy."),
]
FAQS = [
    ("Is 31 December 2026 the payment deadline for every FAST-DS declaration?", "No. It is the Form 1 deadline. The initial payment period runs for two months from the end of the month in which the Form 2 order is received."),
    ("What if Form 2 arrives in January 2027?", "For an order issued and received in January 2027, the initial payment deadline is 31 March 2027. If the issue and receipt months differ, check the earlier potential deadline before relying on a later date."),
    ("Can I submit one Form 3 per challan?", "No. Form 3 can be submitted only once per PAN. Match all relevant receipts and any interest to the amount due before filing and verifying it."),
    ("Does a challan complete the process?", "A challan records payment. Keep the e-verified Form 3 acknowledgement and check for Form 4, the Department’s order certifying the declaration and payment."),
]
RELATED = [
    (FAQ, "Form 1 status and corrections"),
    (SUPP, "Supplementary FAQs and Form 2 discrepancies"),
    (PAY, "Payment dates and interest calculator"),
    (RETURNS, "Foreign asset reporting and ordinary return options"),
    ("fast-ds-2026-eligibility-checker", "Eligibility questions"),
    ("fast-ds-2026-calculator-foreign-asset-disclosure-cost", "Scheme amount calculator"),
    ("fast-ds-2026-foreign-asset-disclosure-scheme-31-december-deadline", "Scheme background"),
    (FTC, "Foreign tax credit and the scheme"),
    ("foreign-life-insurance-policy-returning-nri-schedule-fa-fast-ds-tax-on-maturity", "Overseas insurance policies"),
    ("dubai-uae-property-not-disclosed-india-income-tax-nudge-fast-ds-2026", "Dubai property records"),
    ("deadline-desk-20-november-2026-to-31-january-2027-income-tax-gst-roc-nri-foreign-companies", "Filing calendar"),
    ("durgesh", "CA Durgesh Chavda, founder of Bharat Quantum Prospera"),
]


def build():
    checklist = "".join(f"<li><strong>{name}.</strong> {text}</li>" for name, text in STEPS)
    sections = [
        ("/ Start here", "Did you submit and verify Form 1?",
         f'<p><strong>Already filed.</strong> Check your acknowledgement and status on the e-Filing portal. A timely, electronically verified December declaration has a Form 2 communication deadline of 31 January 2027. The order can arrive earlier. See the <a href="{PORTAL}">Income Tax Department’s Form 1 FAQs</a>.</p>'
         f'<p><strong>Still a draft or no declaration.</strong> The published window ends on 31 December 2026. If the cutoff has passed, payment or Form 3 cannot replace a missing Form 1. Check the <a href="{RETURNS}.html">ordinary return and notice options</a> for each year. A return correction does not provide the scheme’s protections.</p>'
         f'<p><strong>Rejected or missing an item.</strong> Check whether the filing window is still open and whether Form 2 has already accepted the declaration. See the <a href="{FAQ}.html">different rules for pending, rejected and accepted declarations</a>.</p>'),
        ("/ Records", TASK, f"<ol>{checklist}</ol>"),
        ("/ Payment", "How do I calculate the due date from Form 2?",
         f'<p>Under <a href="{ACT}">Finance Act 2026, section 135(1)–(4)</a>, count two months from the end of the month in which you received the order. A further period of up to two months carries simple interest of 1% for each month or part of a month on the unpaid amount.</p>'
         '<ul><li><strong>Form 2 issued and received in December 2026.</strong> The initial deadline is 28 February 2027. The extended period ends on 30 April 2027.</li>'
         '<li><strong>Form 2 issued and received in January 2027.</strong> The initial deadline is 31 March 2027. The extended period ends on 31 May 2027.</li></ul>'
         f'<p><strong>Different months?</strong> Section 135(2) uses receipt for the initial period. The portal table uses issue for the Form 3 limit. Keep both dates and seek clarification from the Department before the earlier potential deadline. Check <a href="{OFFICIAL}#page=7">CBDT FAQs 41–44</a> and the <a href="{FORM3}">Form 3 manual</a>.</p>'
         f'<p><a href="{PAY}.html">Check the payment timetable and estimate interest</a>. If you find a calculation discrepancy, review the <a href="{SUPP}.html">Form 2 grievance procedure</a> promptly. A grievance does not extend the payment period.</p>'),
        ("/ Payment evidence", "What if I have more than one ITNS 289 challan?",
         '<p>Keep the bank BSR code, deposit date, serial number and amount for each payment. For example, if Form 2 shows ₹1 lakh and two timely ITNS 289 payments are ₹60,000 and ₹40,000, the receipts match the order if no interest is due. Check the actual payment dates before assuming that interest is zero.</p>'
         f'<p>Match the Part C challan total to the Form 2 amount plus any Part B interest. After full payment, submit and e-verify Form 3 promptly within the permitted period. The <a href="{FORM3}">portal manual</a> allows only one submission per PAN and no revision or withdrawal. Save the acknowledgement.</p>'),
        ("/ Confirmation", "When should Form 4 appear?",
         f'<p>Where the payment intimation matches the order, <a href="{ACT}">section 135(5)</a> provides for communication within one month from the end of the month the Department receives the intimation. For example, a matching intimation received in March 2027 gives a 30 April 2027 communication deadline.</p>'
         '<p>Keep all four forms and the receipts together. If Form 4 is missing, compare the portal status with the verified Form 3 acknowledgement before raising a query. Review any outstanding return or notice separately.</p>'),
    ]
    doc = page(slug=SLUG, title=TITLE, description=DESC,
        keywords="FAST-DS Form 1 deadline, Form 2 payment date, ITNS 289, Form 3 verification, Form 4",
        hero_kicker="/ FAST-DS 2026 &middot; Updated 18 December 2026",
        hero_title_html="FAST-DS filing checklist <em>When is payment due?</em>",
        hero_lead="31 December 2026 is the deadline for the Form 1 declaration. The Form 2 order sets the payment timetable. After full payment, including any interest, submit and e-verify Form 3 once. Keep the Form 4 order with your receipts.",
        sections=sections, faqs=FAQS, related=[(slug+".html", "Related", label) for slug, label in RELATED],
        educational=True, cta_headline="", cta_body="",
        howto={"name": TASK, "description": DESC, "steps": [{"name": name, "text": text} for name, text in STEPS]})
    doc = doc.replace('href="insights.html" class="back"', 'href="all-guides.html" class="back"')
    doc = doc.replace("Prepared with AI assistance for general information.", "Prepared with AI assistance in research and drafting. General information only.")
    write_page(SLUG, doc, newline="\n")


if __name__ == "__main__":
    build()
