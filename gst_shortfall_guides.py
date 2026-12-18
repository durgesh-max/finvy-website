"""Build the linked GST annual return, demand notice and dispute guides."""
from build_lib import page, write_page
from gst_annual_guides import ACT, PORTAL, TABLES, CHECKS, FINAL

HUB = "gst-notices-and-litigation-hub-india-2026-drc-01c-asmt-10-audit-summons-74a-drc-07-128a-appeal-apl-01-gstat-stage-by-stage-guide"

P = {
    "resp": "gst-notice-response-india-asmt-drc-gstr.html",
    "drc01c": "gst-drc-01c-drc-01b-notice-reply-itc-mismatch-gstr-2b-3b-liability-mismatch-gstr-1-3b-rule-88c-88d-2026.html",
    "upi": "gst-notice-for-upi-transactions-small-traders-bank-receipts-registration-threshold-exempt-goods-how-to-reply-2026.html",
    "audit": "gst-audit-by-department-section-65-adt-01-notice-documents-timeline-adt-02-findings-2026.html",
    "summons": "gst-summons-section-70-inspection-search-section-67-drc-07-gstr-3a-what-to-do-2026.html",
    "74a": "gst-section-74a-show-cause-notice-fy-2024-25-onwards-42-months-order-12-months-penalty-10-percent-fraud-15-25-50-percent-pay-within-60-days.html",
    "int": "gst-interest-on-late-payment-section-50-18-percent-net-cash-liability-wrong-itc-rule-88b-2026.html",
    "drc07": "gst-demand-order-drc-07-what-to-do-time-barred-unsigned-order-rectification-section-161-payment-drc-03a-appeal-2026.html",
    "refund": "gst-refund-rejected-what-to-do-rfd-08-show-cause-notice-reply-rfd-09-rule-92-3-rfd-06-rejection-order-pmt-03-recredit-appeal-2026.html",
    "128a": "gst-section-128a-waiver-scheme-2026-status-spl-07-rejection-appeal-high-court-rulings-interest-penalty-fy-2017-18-to-2019-20.html",
    "apl01": "gst-appeal-apl-01-section-107-time-limit-pre-deposit-format-appellate-authority-2026.html",
    "gstat": "gst-appellate-tribunal-gstat-2026-appeal-time-limit-three-months-30-june-2026-backlog-pre-deposit-10-percent-benches-e-courts-portal.html",
    "aar": "gst-advance-ruling-aar-how-to-apply-ara-01-questions-section-97-90-days-binding-appeal-aaar-2026.html",
    "vd": "discovered-gstr-9-shortfall-voluntary-disclosure-urgent-india.html",
    "scn": "gst-show-cause-notice-standards-circular-258-04-2026-what-a-valid-scn-must-contain-drc-01a-quantified-demand-evidence-how-to-reply.html",
    "hsn": "penalty-for-wrong-hsn-code-gst-india-2026-section-125-25000-4-or-6-digits-5-crore-e-way-bill-500-circular-64-wrong-rate-demand.html",
    "tool": "income-tax-gst-notice-reply-draft-letter-generator-free-tool-format-word.html",
}
SHORTFALL = P["vd"][:-5]
NOTICE = P["74a"][:-5]
TITLES = {
    SHORTFALL: "GST shortfall in GSTR-9 | DRC-03 and the penalty exception",
    NOTICE: "GST Section 74A | Notice dates, penalties and the 60-day rule",
    HUB: "GST notices | ASMT-10, show cause notices, orders and appeals",
}
DRC = "https://tutorial.gst.gov.in/userguide/assessment/FAQs_drc.htm"
SCRUTINY = "https://taxinformation.cbic.gov.in/view-pdf/1000402/ENG/Instructions"
EXCEPTION = (
    "/ Check first", "When can a penalty still apply?",
    f'<p>Under <a href="{ACT}#page=70">CGST section 74A(11)</a>, the ordinary early-payment relief has an exception. If self-assessed tax or an amount collected as tax remains unpaid beyond 30 days from its payment due date, the penalty under section 74A(5)(i) applies. It is the higher of ₹10,000 and 10% of the tax due under the CGST Act.</p>'
    '<p>For example, suppose ₹60,000 of self-assessed central tax remains unpaid 45 days after it was due. Ten per cent is ₹6,000, so the central penalty in this example is ₹10,000. Check interest and any separate state tax consequences independently. The 30 days run from the original payment due date, even if the annual reconciliation happens months later.</p>'
)
STAGES = (
    "/ Identify the document", "Is ASMT-10 a section 74A demand notice?",
    f'<p><strong>ASMT-10</strong> asks for an explanation of a return discrepancy under section 61. Record the reply date and match the items to the returns. <a href="{SCRUTINY}">Rule 99, reproduced by CBIC</a>, provides for a response in ASMT-11. An audit request under <a href="{ACT}#page=62">section 65</a> also has its own scope and timetable.</p>'
    f'<p><strong>A section 74A(1) show cause notice</strong> proposes a demand. Read the full notice and annexures. Save its issue date, evidence of service, reply deadline and hearing date separately. A scrutiny or audit letter alone does not start the 60-day payment period under <a href="{ACT}#page=69">section 74A(8)(ii)</a>.</p>'
)
ORDINARY = (
    "/ FY 2024-25 onwards", "Which date matters for a non-fraud shortfall?",
    f'<p><strong>Before service of the show cause notice.</strong> Under <a href="{ACT}#page=69">section 74A(8)(i)</a>, where the conditions are met, payment of the tax and applicable section 50 interest, followed by written intimation to the proper officer, protects the amount covered from a notice. Check subsection (11) first.</p>'
    '<p><strong>After issue.</strong> Section 74A(8)(ii) allows relief from penalty and closure of the proceedings covered by the notice if the required tax and interest are paid within 60 days of issue, subject to subsection (11). An earlier response deadline still matters. A partial payment does not establish closure of the whole dispute.</p>'
    f'<p><strong>Earlier years.</strong> For periods through FY 2023-24, check <a href="{ACT}#page=66">sections 73 and 74</a> instead. Section 73(8) uses 30 days from issue of the show cause notice. Section 73(11) also contains an exception for unpaid self-assessed tax or amounts collected as tax.</p>'
)
PROOF = (
    "/ Evidence", "What does a DRC-03 acknowledgement prove?",
    f'<p>Keep the filed DRC-03, its reference number, the ledger debit and the calculation by period and tax head. Match each payment to the issue it covers. The <a href="{DRC}">GST portal’s assessment FAQs</a> explain the officer’s DRC-04 acknowledgement for voluntary payment before a notice. Under section 74A(10), a short payment can still lead to a notice for the balance.</p>'
    '<p>If a notice or order already exists, check the case record for the payment, reply and formal outcome. Keep proof of filing the annual return separately.</p>'
)
FAQ_EXCEPTION = ("Does payment before a GST notice always remove the penalty?",
                 "No. Section 74A(11) preserves the penalty for self-assessed tax or amounts collected as tax left unpaid beyond 30 days from the payment due date. Fraud cases have separate rules.")
FAQ_TIME = ("Can I wait 60 days to reply to a GST notice?",
            "Follow the reply deadline in the notice. The 60 days in section 74A(8)(ii) count from issue for qualifying payments and do not extend the response deadline.")


def publish(slug, description, heading, lead, sections, task, steps, faqs, links):
    checklist = "".join(f"<li><strong>{name}.</strong> {text}</li>" for name, text in steps)
    related = [(other + ".html", "Related", title) for other, title in TITLES.items() if other != slug]
    related.extend((P[key], "Related", title) for key, title in links)
    html = page(
        slug=slug, title=TITLES[slug], description=description,
        keywords="GSTR-9 shortfall, DRC-03, GST ASMT-10, CGST section 74A(11), GST notice reply deadline",
        hero_kicker="/ GST &middot; Updated 18 December 2026",
        hero_title_html=heading, hero_lead=lead,
        sections=[*sections, ("/ Records", task, f"<ol>{checklist}</ol>")],
        faqs=faqs, related=related, cta_headline="", cta_body="", educational=True,
        howto={"name": task, "description": description,
               "steps": [{"name": name, "text": text} for name, text in steps]},
    )
    html = html.replace('href="insights.html" class="back"', 'href="all-guides.html" class="back"')
    html = html.replace("Prepared with AI assistance for general information.",
                        "Prepared with AI assistance in research and drafting. General information only.")
    write_page(slug, html, newline="\n")


def shortfall():
    publish(
        SHORTFALL, "Found a GSTR-9 mismatch? Check the returns, the DRC-03 payment record and the 30-day exception for unpaid self-assessed GST or tax collected.",
        "Found a GST shortfall <em>while preparing GSTR-9?</em>",
        "Start with the invoice and the return for that month. A mismatch may reflect timing, a duplicate or unpaid tax. If tax is outstanding, check what was declared or collected and when it was due. Paying through DRC-03 before a notice does not guarantee penalty relief.",
        [
            ("/ Annual return", "Do the books show more tax than GSTR-3B?",
             f'<p>For each GSTIN, compare the sales register with GSTR-1, amendments, credit notes, GSTR-3B and ledger debits. If a March invoice appears again in April, trace the actual return and payment before counting it twice. Use the <a href="{CHECKS}.html">reconciliation checklist</a> and check <a href="{TABLES}.html">which annual forms apply</a>.</p>'
             f'<p>The <a href="{PORTAL}">GST portal’s GSTR-9 FAQs</a> explain the DRC-03 payment route for additional liability declared in the annual return. A filed GSTR-9 cannot be revised. If the difference emerges afterwards, preserve the filed copy and identify the correction or payment route for that period. Check the <a href="{FINAL}.html">annual filing records</a> separately.</p>'
             f'<p>Separate late tax from a credit reversal. For interest under <a href="{ACT}#page=53">section 50(3)</a>, check whether input tax credit was both wrongly claimed and used. Record the relevant ledger balances and dates.</p>'),
            EXCEPTION, STAGES, ORDINARY, PROOF,
        ],
        "How to reconcile a GST shortfall",
        [("Identify the entry", "Record the GSTIN, invoice, financial year, tax head and the first return that included the entry."),
         ("Trace the money", "Compare the tax collected, declared and paid. Separate the principal from any interest or penalty and flag disputed items for review."),
         ("Check the case record", "Save payment references and acknowledgements. Track any separate reply deadline, hearing or unpaid balance.")],
        [FAQ_EXCEPTION, ("Can I revise GSTR-9 after filing?", "No. Keep the filed return and reconcile the difference separately. A DRC-03 payment does not amend the filed return."),
         ("Is a difference between books and GSTR-3B always unpaid tax?", "No. Check later amendments, timing, credit notes and ledger entries before concluding that an amount is outstanding."),
         ("What if the department alleges fraud?", "Section 74A(9) has separate conditions for fraud, wilful misstatement or suppression of facts to evade tax. Review the allegation and evidence with a qualified adviser before relying on any payment concession.")],
        [("audit", "Departmental audit records"), ("int", "GST interest under section 50")],
    )


def notice():
    publish(
        NOTICE, "Check the financial year, notice issue date, reply deadline and section 74A(11) before relying on the 60-day GST payment window.",
        "GST section 74A. <em>Which deadline applies?</em>",
        "For FY 2024-25 onwards, record the notice issue date, the date you received it and the reply deadline. The 60-day payment window runs from issue of the show cause notice. It does not extend the reply deadline. First check the exception for unpaid self-assessed tax or tax collected.",
        [
            EXCEPTION, ORDINARY,
            ("/ Allegation", "What changes if fraud is alleged?",
             f'<p>Read the grounds and supporting documents. A mismatch alone does not explain why the officer alleges fraud, wilful misstatement or suppression of facts to evade tax. Obtain case-specific advice before accepting the characterisation.</p>'
             f'<p>Under <a href="{ACT}#page=69">sections 74A(5)(ii) and (9)</a>, the standard fraud penalty equals the tax due. Each reduced route requires the relevant tax, applicable interest and the specified penalty. The percentages below apply to the tax.</p>'
             '<ul><li><strong>15%</strong> before service of the notice, with written intimation to the proper officer.</li>'
             '<li><strong>25%</strong> within 60 days of issue of the notice.</li>'
             '<li><strong>50%</strong> within 60 days of communication of the order.</li></ul>'
             '<p>Check the scope of any closure. Explanation 1 to section 74A excludes section 132 proceedings.</p>'),
            ("/ Officer’s time limits", "How do the 42 months and 12 months work?",
             f'<p>For unpaid tax, short payment or wrongly claimed or used credit, <a href="{ACT}#page=68">section 74A(2)</a> generally allows 42 months for issue of the notice from the annual return due date for that financial year. For an erroneous refund, count from the refund date. Check any applicable extensions or exclusions.</p>'
             '<p>Under section 74A(7), the ordinary order period is 12 months from issue of the notice. A competent senior authority may extend it by up to six months before expiry, with reasons recorded in writing. Check for the extension record before relying on a date.</p>'),
            PROOF,
        ],
        "How to check a section 74A notice",
        [("Read the full notice", "Identify each tax period, allegation and figure. Keep the annexures and evidence of service."),
         ("Make a dated record", "Enter the tax due date, actual payments, notice issue date, service date, reply deadline and hearing date in separate rows."),
         ("Reconcile each amount", "Match returns, ledgers and earlier payment references. Mark disputed items separately and retain the reply acknowledgement and subsequent orders.")],
        [("Which financial years does section 74A cover?", "Section 74A(12) applies from FY 2024-25. Check the financial year of the underlying discrepancy even if the notice arrived later."),
         FAQ_TIME, FAQ_EXCEPTION,
         ("What if a DRC-03 payment falls short?", "Under section 74A(10), the officer can issue a notice for the remaining shortfall. Check which period and tax head the earlier payment covered.")],
        [("scn", "Show cause notice contents"), ("drc07", "Demand order and DRC-07"),
         ("apl01", "First appeal"), ("gstat", "GST Appellate Tribunal"),
         ("128a", "Section 128A for earlier years"), ("resp", "GST notice records")],
    )


def link(key, label):
    return f'<a href="{P[key]}">{label}</a>'


def hub():
    publish(
        HUB, "Identify a GST discrepancy, audit letter, show cause notice or order. Find the relevant records and separate payment, reply and appeal deadlines.",
        "Which GST document <em>did you receive?</em>",
        "Read the form number and the provision on the full document. Start with the GSTIN, financial year, reference number and date of service. A request for an explanation, a proposed demand and an order each require a different response.",
        [
            STAGES,
            ("/ Before a demand", "What records explain the difference?",
             '<ul><li><strong>Return mismatch.</strong> Compare invoices, amendments, GSTR-1, GSTR-3B and GSTR-2B for the relevant months. Check the specific response process for ' + link("drc01c", "DRC-01B or DRC-01C") + '.</li>'
             '<li><strong>Receipts or classification.</strong> Trace ' + link("upi", "UPI receipts") + ' to supporting entries. Review product descriptions and the ' + link("hsn", "HSN code") + ' against invoices.</li>'
             '<li><strong>Audit or summons.</strong> List the records sought in a ' + link("audit", "departmental audit") + '. Read any ' + link("summons", "summons") + ' for its attendance instructions.</li></ul>'
             '<p>If a reconciliation uncovers a shortfall, check the ' + link("vd", "DRC-03 records") + ' and ' + link("int", "section 50 interest calculation") + ' separately. For a prospective question, check the scope of an ' + link("aar", "advance ruling") + '.</p>'),
            ("/ Proposed demand", "Does a 60-day window apply?",
             f'<p>Read the {link("scn", "grounds and supporting evidence")}. For FY 2024-25 onwards, <a href="{ACT}#page=69">section 74A(8)</a> provides a 60-day payment route from issue in qualifying non-fraud cases. The reply date can be earlier. Subsection (9) addresses fraud, wilful misstatement or suppression to evade tax.</p>'
             f'<p>Under <a href="{ACT}#page=70">section 74A(11)</a>, the penalty can still apply to self-assessed tax or tax collected that remained unpaid beyond 30 days from its due date. Check the dates and facts before assuming that payment closes the proceeding.</p>'),
            ("/ Order or appeal", "Has the officer already decided the issue?",
             '<p>Save the signed order, date of communication and ' + link("drc07", "DRC-07 summary") + '. Compare the order with the notice, reply and payment history. Identify any separate ' + link("refund", "refund decision") + ' or ' + link("128a", "section 128A order") + '.</p>'
             '<p>Check the available remedy, filing period and deposit requirements promptly. Keep the records for a ' + link("apl01", "first appeal") + ' distinct from those for a later ' + link("gstat", "Tribunal appeal") + '. Seek individual advice before selecting a course of action.</p>'),
        ],
        "How to organise a GST notice file",
        [("Locate the document", "Download the complete document and annexures from the portal and record the date of service."),
         ("List each deadline", "Track the reply, hearing, payment and any appeal dates separately. Check whether an extension has actually been granted."),
         ("Index the evidence", "Match each allegation to records and explanations. Retain the filed reply, acknowledgements and orders.")],
        [("What is GST ASMT-10?", "It is a scrutiny notice seeking an explanation of discrepancies. Check the issue and the reply date, then review the ASMT-11 response requirements."),
         FAQ_TIME, FAQ_EXCEPTION,
         ("What should I keep after receiving a demand order?", "Retain the full order, DRC-07 summary where issued, proof of communication, earlier replies and payment records. Check the deadline for any available remedy.")],
        [("resp", "Notice response records"), ("tool", "Reply format for professional review")],
    )


def build(slug):
    {SHORTFALL: shortfall, NOTICE: notice, HUB: hub}[slug]()


if __name__ == "__main__":
    for slug in TITLES:
        build(slug)
