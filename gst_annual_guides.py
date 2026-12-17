"""FY 2025-26 applicability, reconciliation and filing checks for regular taxpayers."""
from build_lib import page, write_page

TABLES = "gstr-9-gstr-9c-fy-2025-26-mandatory-optional-tables-notification-05-2026-due-31-december-2026"
CHECKS = "gstr-9-pre-filing-audit-checklist-december-2026"
FINAL = "gstr-9-fy-2024-25-december-2026-last-mile-checklist"
TITLES = {
    TABLES: "GSTR-9 and 9C FY 2025-26: Applicability, Tables, Due 31 Dec 2026",
    CHECKS: "GSTR-9 Checklist for FY 2025-26 | Reconcile Sales, ITC and Books",
    FINAL: "GSTR-9 FY 2025-26 Due 31 December 2026 | Last-Mile Checklist - BQP",
}
NAV = {
    TABLES: "Turnover limits and optional tables",
    CHECKS: "Reconcile sales and input tax credit",
    FINAL: "Final checks and filing acknowledgements",
}
ACT = "https://mahagst.gov.in/public/uploads/mvatservices/1760513164CGST_Act.pdf"
NOTIFICATION = "https://ifsca.gov.in/CommonDirect/ViewFile?fileName=central_tax_05_gst_27102026_20261104_1153.pdf&amp;id=850da50e42b9c192894a42a7d2ca5719#page=63"
PORTAL = "https://tutorial.gst.gov.in/userguide/returns/FAQs_gstr9.htm"
MANUAL = "https://tutorial.gst.gov.in/userguide/returns/Manual_gstr9.htm"
CIRCULAR = "https://cbic-gst.gov.in/pdf/cir-cgst-246-03-2025.pdf#page=3"
GENERAL = "gstr-9-gstr-9c-annual-return-india-2026.html"
ITC = "gst-itc-last-date-30-november-2026-fy-2025-26-section-16-4-claim-before-cutoff.html"
SHORTFALL = "discovered-gstr-9-shortfall-voluntary-disclosure-urgent-india.html"

SCOPE = (
    "/ FY 2025-26", "Which GST returns apply at exactly ₹2 crore or ₹5 crore?",
    "<p>For regular taxpayers within the annual return rules, compare all-India aggregate turnover under the same PAN for 1 April 2025 to 31 March 2026 with these limits.</p>"
    "<ul><li><strong>Up to and including ₹2 crore.</strong> The annual return exemption applies.</li>"
    "<li><strong>Above ₹2 crore and up to ₹5 crore.</strong> File GSTR-9. At exactly ₹5 crore, GSTR-9C is not required under the turnover test.</li>"
    "<li><strong>Above ₹5 crore.</strong> File GSTR-9 and the self-certified GSTR-9C reconciliation statement for each applicable GSTIN.</li></ul>"
    f'<p>Check <a href="{ACT}#page=49">section 44</a> and registration type first. Composition taxpayers follow a separate process. The regular test excludes input service distributors, section 51 or 52 registrations, casual taxable persons and non-resident taxable persons. Check statutory exceptions for government bodies separately.</p>'
    '<p>See <a href="https://egazette.gov.in/WriteReadData/2025/266213.pdf#page=3">Notification 15/2025–Central Tax</a> for the exemption from FY 2024-25 onwards and '
    f'<a href="{CIRCULAR.split("#")[0]}#page=2">CBIC’s explanation of Rule 80</a> for the reconciliation threshold and usual 31 December deadline.</p>',
)
PAN = (
    "/ Multiple registrations", "What if neither state crosses ₹5 crore?",
    "<p>Suppose one business has ₹3.40 crore of qualifying turnover in Gujarat and ₹2.80 crore in Maharashtra under the same PAN. The combined ₹6.20 crore exceeds ₹5 crore. Assuming both are regular registrations in scope, each GSTIN needs GSTR-9 and GSTR-9C.</p>"
    "<p>Use ₹6.20 crore to decide applicability. Reconcile the Gujarat return to Gujarat’s records and the Maharashtra return to Maharashtra’s records. Do not enter the entire PAN total as sales in each return.</p>"
    f'<p><a href="{ACT}#page=10">CGST Act section 2(6)</a> includes taxable supplies, exempt supplies, exports and inter-state supplies under the same PAN across India. Count each supply once. Exclude inward supplies subject to reverse charge, GST and compensation cess. '
    '<a href="https://tutorial.gst.gov.in/downloads/gstr9cofflineutilitynew.pdf#page=35">GSTN’s GSTR-9C instructions</a> explain deriving turnover for each GSTIN from common financial statements.</p>',
)
CREDIT = (
    "/ Input tax credit", "Can December reconciliation recover a missed ITC claim?",
    '<p>For an ordinary FY 2025-26 invoice or debit note, the <a href="https://cbic-gst.gov.in/pdf/circular-237-31-2024-GST.pdf#page=1">section 16(4) limit</a> was 30 November 2026 or the date of furnishing the relevant annual return, whichever came first. Filing GSTR-9 in December does not reopen that period.</p>'
    "<p>Separate a first-time claim from credit already taken, a reversal and a later reclaim. Document the transaction and relevant dates before deciding whether any specific exception or reclaim rule applies.</p>",
)
COMPLETE = (
    "/ After 31 December", "What if GSTR-9 is filed on time but GSTR-9C is late?",
    f'<p>Where GSTR-9C is required, the annual return is complete only when both forms are filed. <a href="{CIRCULAR}">CBIC Circular 246/03/2025-GST, paragraph 3.3</a>, explains that one late fee runs until completion. There are no separate annual late fees for each form.</p>'
    "<p>For example, assume the 31 December 2026 deadline applies. If GSTR-9 is filed on 29 December and the required GSTR-9C on 4 January 2027, the delay is four days. If GSTR-9C was never required, the 29 December filing completed the annual return.</p>",
)
DEADLINE_Q = ("When is GSTR-9 due for FY 2025-26?", "The ordinary Rule 80 deadline is 31 December 2026, including GSTR-9C where required. Check for any notified extension applicable to the registration.")
REVISE_Q = ("Can I revise GSTR-9 once it is filed?", "No. Review the draft before filing. If you later find a discrepancy, preserve the filed return and work out the appropriate remedy for the specific issue.")


def publish(slug, description, heading, lead, sections, task, steps, faqs, related):
    checklist = "".join(f"<li><strong>{name}.</strong> {text}</li>" for name, text in steps)
    links = [(s + ".html", "Related", label) for s, label in NAV.items() if s != slug]
    links.extend([(ITC, "Related", "Section 16(4) credit deadline"), (GENERAL, "Related", "Annual GST returns")])
    links.extend((url, "Related", label) for url, label in related)
    html = page(
        slug=slug, title=TITLES[slug], description=description,
        keywords="GSTR-9 and 9C applicability FY 2025-26, aggregate turnover PAN, GSTIN reconciliation, Table 14, GST annual return deadline",
        hero_kicker="/ GST annual return &middot; FY 2025-26 &middot; Updated 17 December 2026",
        hero_title_html=heading, hero_lead=lead,
        sections=[*sections, ("/ Filing checklist", task, f"<ol>{checklist}</ol>")],
        faqs=faqs, related=links, cta_headline="", cta_body="", educational=True,
        howto={"name": task, "description": description,
               "steps": [{"name": name, "text": text} for name, text in steps]},
    )
    html = html.replace('href="insights.html" class="back"', 'href="all-guides.html" class="back"')
    html = html.replace("Prepared with AI assistance for general information.", "Prepared with AI assistance in research and drafting. General information only.")
    write_page(slug, html, newline="\n")


def build_checks():
    publish(
        CHECKS, "Reconcile GSTR-1, 3B, 2B and the books for FY 2025-26. Check blocked credit, reversals, next-year entries and the evidence for each GSTIN.",
        "GSTR-9 checklist. <em>Which figures need to match?</em>",
        "Start with a separate reconciliation for each GSTIN. Compare sales with GSTR-1 and GSTR-3B, then trace input tax credit from the purchase register to GSTR-2B and GSTR-3B. Explain differences before filing the annual return.",
        [
            ("/ Sales", "Why do the accounts and GSTR-1 differ?",
             f'<p>Start with the year’s books, split by registration. Check <a href="{TABLES}.html">whether GSTR-9C also applies</a>. Separate taxable supplies, exports, exemptions, credit notes, advances and branch transactions. Match the resulting totals to GSTR-1, applicable amendments and GSTR-3B.</p>'
             "<p>Suppose the books have ₹48 lakh of sales and GSTR-1 shows ₹50 lakh. If the ledger includes a ₹2 lakh credit note, check its date, tax treatment and return period before attributing the difference to it. A matching amount alone does not prove the explanation.</p>"),
            ("/ Purchases", "What should I do with a GSTR-2B mismatch?",
             "<p>Match supplier GSTIN, document number, date and tax. Identify duplicates, amendments, imports and reverse charge items separately. Reconcile Tables 6 to 8 against actual claims, reversals and reclaims. Check blocked credit under section 17(5) even when the invoice appears in GSTR-2B.</p>"
             f'<p>For each difference record the reason, evidence, return period and unresolved amount. Consult <a href="{ACT}#page=30">sections 16 and 17 of the CGST Act</a> and the <a href="{MANUAL}">GST portal annual return manual</a>.</p>'),
            CREDIT,
            ("/ Tax paid", "Does a mismatch mean more tax is due?",
             "<p>First distinguish timing or classification differences from unreported taxable supplies. Compare tax by rate and tax head with the returns and ledgers. If additional liability is confirmed, check the GST portal’s DRC-03 instructions and account for any earlier payments. An unexplained difference alone does not establish the amount payable.</p>"
             f'<p>Check the <a href="{PORTAL}">portal FAQs on additional liability and filing</a> and the <a href="{SHORTFALL}">shortfall guide</a>. If a notice exists, review the proceeding and its deadline separately.</p>'),
        ],
        "How to prepare a GSTIN reconciliation file",
        [
            ("Gather source files", "Save the trial balance, sales and purchase registers, filed returns, statements and tax ledgers for the registration."),
            ("Explain the differences", "Make a list by document and return period. Keep the supporting record and flag any missing evidence or uncertain credit separately."),
            ("Review the draft", "Compare the registration totals with the books, check the outward HSN summary and reconcile GSTR-9C where required. Save the draft before signing."),
        ],
        [DEADLINE_Q, ("Is GSTR-9 the reconciliation statement?", "GSTR-9 is the annual return. GSTR-9C is the separate self-certified reconciliation statement required above the applicable turnover threshold."),
         ("Can I claim every invoice in GSTR-2B?", "No. Check eligibility, timing, prior claims and restrictions on the credit before treating an entry as available."), REVISE_Q],
        [],
    )


def build_final():
    publish(
        FINAL, "Before submitting GSTR-9 for FY 2025-26, check pending returns, the draft and GSTR-9C status. See how January completion affects the late fee.",
        "GSTR-9 final checks. <em>What remains after filing?</em>",
        "The ordinary FY 2025-26 due date is 31 December 2026. Confirm the correct GSTIN, return year and whether GSTR-9C is also required. Keep an acknowledgement for each required form.",
        [
            ("/ Before signing", "Is the annual return ready to file?",
             f'<p>Use the <a href="{TABLES}.html">PAN turnover test</a> first. Check that GSTR-1 or IFF and GSTR-3B have been filed for all applicable periods. Compare the annual draft with the reconciled records for this registration. The <a href="{PORTAL}">GST portal FAQs, including question 46</a>, confirm that a filed GSTR-9 cannot be revised.</p>'
             f'<p>Review Tables 4 and 5 for supplies, 6 to 8 for input tax credit, 9 for tax paid and 10 to 13 for relevant later entries. Check outward HSN details against the <a href="{MANUAL}">filing manual</a>.</p>'),
            CREDIT, COMPLETE,
            ("/ Records", "What should I retain for January?",
             "<p>Save the final returns, filing dates and reference numbers. Keep a registration-wise reconciliation, records of adjustments, and any relevant DRC-03 payment acknowledgements. If the portal shows a pending return despite submission, confirm the status against the acknowledgement and raise the issue through official support.</p>"
             "<p>If a notice arrives, independently check the period, amount and response date. Preserve the notice and underlying documents even if the annual return has been filed.</p>"),
        ],
        "How to confirm annual filing is complete",
        [
            ("Check each registration", "List each GSTIN and the forms required for it. Record the applicable due date and any notified extension."),
            ("Verify filing status", "Check the filed status of GSTR-9 and, where required, GSTR-9C. A saved draft or payment receipt alone does not confirm submission."),
            ("Close the file", "Save the acknowledgements with the reconciled figures and flag missing forms, disputed amounts or notices for follow-up."),
        ],
        [DEADLINE_Q, REVISE_Q,
         ("Does paying through DRC-03 complete GSTR-9?", "No. A separate payment acknowledgement does not establish that the annual return or reconciliation statement has been filed."),
         ("Can GSTR-9C be filed in January without late fees?", "Where GSTR-9C is required and the December deadline applies, January completion can trigger a late fee even when GSTR-9 was timely.")],
        [("gst-notice-response-india-asmt-drc-gstr.html", "GST notice records")],
    )
