"""Section 119(2)(b) under the 1961 Act. Keep the request and post-order manuals distinct."""
from build_lib import page, write_page
from itr_corrections import AFTER_ORDER, CIRCULAR, LATE, NRI, OTHER, PORTAL, REQUEST, REV, UPDATE

SLUG = OTHER["condonation-of-delay"][0]
TITLE = "ITR condonation under section 119(2)(b) | Refunds and ITR-V"
DESC = "Only ITR-V visible? Check the request for a time-barred return, the five-year refund claim limit and filing under section 139(9A) after approval."
GRIEVANCE = PORTAL + "help/how-to-raise-grievances-UM"
TRANSITION = PORTAL + "help/all-topics/e-filing-services/%20income%20tax%20returns-faq"
STEPS = [
    ("Identify the year and claim", "Record the assessment year, applicable due date, return status and amount claimed. For an NRI, match dates of residence and Indian income to the correct year."),
    ("Document the delay", "Prepare a dated account of what prevented timely filing and the hardship caused. Preserve relevant acknowledgements, correspondence and evidence. Keep personal documents off public forums."),
    ("Reconcile the figures", "Match Form 26AS, AIS, tax certificates and challans to the tax calculation. For a loss, retain the computation and evidence of the amount available for carry-forward."),
]
FAQS = [
    ("Can I use the ITR-V option if I never filed a return?", "No. The ITR-V option concerns verification of an existing return. For a missing return, first check the ordinary filing window and then whether a time-barred filing request is available."),
    ("How long do I have to request a delayed refund for AY 2021-22?", "Under the general five-year rule in Circular 11/2024, the application deadline is 31 March 2027. Check whether any special rule applies."),
    ("Does an approved condonation request mean the refund will be paid?", "No. Check the order, complete the required filing and verification, and follow the processing outcome. The claim is still subject to examination."),
    ("Can an updated return recover excess TDS?", "An updated return cannot create or increase a refund. Check for an existing return, an available revision or a delayed refund claim as appropriate."),
]
RELATED = [
    (NRI, "Missed returns and NRI tax deductions"),
    (LATE, "Belated return deadline"),
    (REV, "Revising an existing ITR"),
    (UPDATE, "Updated returns and restrictions"),
    ("itr-refund-delayed-2026-why-and-what-to-do", "Refund status and bank checks"),
    ("rectification-under-section-154-income-tax-now-section-287-time-limit-online-request-format-2026", "Rectification of apparent mistakes"),
    ("income-tax-appeal-cit-appeals-form-35-form-99-time-limit-30-days-fee-20-percent-pre-deposit-2026", "Appeal procedures"),
    ("missed-itr-due-date-21-november-2026-audit-case-what-you-lose-loss-carry-forward-10-iea-80ac", "Missed deadlines and losses"),
    ("how-to-respond-to-income-tax-notice-india", "Tax notice response dates"),
]


def build():
    task = "What to gather for a late refund or loss claim"
    checklist = "".join(f"<li><strong>{name}.</strong> {body}</li>" for name, body in STEPS)
    sections = [
        ("/ Start with the status", "Which option applies to my return?",
         f'<p>Check the assessment year (AY), acknowledgement, verification and processing status. The <a href="{REQUEST}">Income Tax Department service request manual</a> describes three different services.</p>'
         '<ul><li><strong>Return uploaded but verification missed.</strong> See section 3.2. Under Services → Condonation Request, the ITR-V option relates to a return already uploaded. Select the relevant record and explain the delay.</li>'
         '<li><strong>No return filed and the ordinary window has closed.</strong> See section 3.3. For a qualifying delayed claim, look under Services → Condonation Request for the option to allow a time-barred ITR filing. Availability can vary by year and status.</li>'
         '<li><strong>Refund issued but payment failed.</strong> See section 3.1. Check Services → Refund Reissue and the bank account validation status. A pending assessment or unprocessed return is a different issue.</li></ul>'
         f'<p>For AY 2026-27, first check the <a href="{LATE}.html">belated return deadline</a>. A valid original or belated return with an omission may still qualify for <a href="{REV}.html">revision</a>. Section 139(8A) prevents an updated return from creating or increasing a refund. See the <a href="{TRANSITION}">Department’s return FAQs</a>.</p>'),
        ("/ Missing option", "Why can I see only ITR-V?",
         '<p>The screen alone does not establish the reason. Check that the selected year is correct and whether there is an existing upload. If there is no filed return, do not select delayed verification just to continue.</p>'
         f'<p>Record the date, exact message and missing option. Keep a private screenshot with sensitive details masked. Report a portal problem through <a href="{GRIEVANCE}">Grievances → Submit Grievance</a> and save the reference. Confirm the available filing channel promptly with the relevant income tax authority. A support ticket does not establish that a valid application has been filed or that a deadline has moved.</p>'),
        ("/ Five-year limit", "Can I still claim an older TDS refund?",
         f'<p>For refund or loss applications under the Income-tax Act, 1961 made from 1 October 2024, <a href="{CIRCULAR}#page=2">CBDT Circular 11/2024, paragraphs 3–5</a>, generally counts five years from the end of the relevant assessment year. The authority examines reasonable cause for the delay and genuine hardship.</p>'
         '<p><strong>Example.</strong> An NRI finds excess tax deducted from NRO interest for FY 2020-21. The corresponding AY 2021-22 ended on 31 March 2022. Adding five years gives 31 March 2027 for the application. Finding the deduction in January 2027 does not restart the period.</p>'
         '<p>For a refund arising from a court order, paragraph 5 allows exclusion of the period in court if the application meets its special deadline. Compare six months from the end of the month of the order with the end of that financial year and use the later date. Check the order and dates individually.</p>'
         f'<p><a href="{CIRCULAR}#page=3">Paragraph 6</a> also addresses supplementary claims after assessment. Check who is assessable on the income and whether excess TDS, tax collected at source, advance tax or self-assessment tax generated the refund. Paragraph 6(ii) excludes interest on belated refund claims covered by this circular.</p>'),
        ("/ Evidence", task, f"<ol>{checklist}</ol>"),
        ("/ Application", "What happens before a decision?",
         f'<p>Where the time-barred filing service is available, follow <a href="{REQUEST}">section 3.3 of the request manual</a>. Check the claim category, assessment year, amount, return type and reason. Follow the current prompts for the return copy and evidence. Complete the request verification and retain the transaction ID.</p>'
         f'<p>Under <a href="{CIRCULAR}">Circular 11/2024, paragraphs 2–4</a>, the decision depends on the claim amount for each assessment year.</p>'
         '<ul><li><strong>Up to ₹1 crore.</strong> Principal Commissioner or Commissioner of Income Tax.</li>'
         '<li><strong>Above ₹1 crore and up to ₹3 crore.</strong> Chief Commissioner of Income Tax.</li>'
         '<li><strong>Above ₹3 crore.</strong> Principal Chief Commissioner of Income Tax.</li></ul>'
         '<p>Delayed ITR-V verification has a separate delegation to the Commissioner at CPC Bengaluru. The circular aims for disposal of refund and loss applications within six months from the end of the month of receipt, where possible. The authority may request further evidence.</p>'),
        ("/ Approval received", "How do I file under section 139(9A)?",
         f'<p>Read the approval order for its scope, assessment year, conditions and time allowed. The <a href="{AFTER_ORDER}">post-approval filing manual, sections 3 and 4</a>, describes a separate return filing.</p>'
         '<ol><li>Use the applicable offline utility for the approved year. Enter the order’s unique number or Document Identification Number (DIN) and the order date in the filing information.</li>'
         '<li>Generate the return file in JSON format. In the e-Filing portal, select the relevant assessment year under Income Tax Returns and the section 139(9A) filing type for an approved delay.</li>'
         '<li>Upload and verify the return. Save the filing acknowledgement separately from the earlier request ID. Follow up on processing and any notice.</li></ol>'
         '<p>These steps concern an order permitting a late return. If the decision relates only to verification, follow the instructions for the existing return.</p>'),
    ]
    article = page(
        slug=SLUG, title=TITLE, description=DESC, keywords="condonation of delay under section 119(2)(b), delayed ITR-V, time-barred return, section 139(9A), NRI refund",
        hero_kicker="/ Income tax returns &middot; Updated 18 December 2026",
        hero_title_html="ITR condonation of delay <em>Which request do I need?</em>",
        hero_lead="If you uploaded a return but missed verification, look for the ITR-V request. If you never filed, check whether you can still file normally. Once the ordinary window closes, section 119(2)(b) may allow a delayed refund or loss claim in a case of genuine hardship. Approval is discretionary.",
        sections=sections, faqs=FAQS, related=[(s + ".html", "Related", label) for s,label in RELATED],
        educational=True, cta_headline="", cta_body="",
        howto={"name":task, "description":DESC, "steps":[{"name":a, "text":b} for a,b in STEPS]},
    )
    article = article.replace('href="insights.html" class="back"', 'href="all-guides.html" class="back"')
    article = article.replace("Prepared with AI assistance for general information.",
                              "Prepared with AI assistance in research and drafting. General information only.")
    write_page(SLUG, article, newline="\n")


if __name__ == "__main__":
    build()
