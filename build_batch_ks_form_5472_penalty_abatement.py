"""Generate the Form 5472 notice, filing and foreign-owned LLC guides."""
from build_lib import page, write_page

NOTICE = "form-5472-penalty-abatement-reasonable-cause-form-843-foreign-owned-us-llc-2026"
FILING = "how-to-file-form-5472"
LLC = "file-form-5472-foreign-owned-us-llc"
TITLES = {
    NOTICE: "Form 5472 penalty notice | CP215 and the $25,000 penalty",
    FILING: "How to file Form 5472 | Related parties and transaction records",
    LLC: "Foreign-owned US LLC | Form 5472 and pro forma 1120 for 2026",
}
INSTRUCTIONS = '<a href="https://www.irs.gov/instructions/i5472">IRS Form 5472 instructions, December 2026</a>'
DEADLINES = (
    "<p>For a calendar year ending 31 December 2026, the ordinary Form 1120 deadline is "
    "<strong>15 April 2027</strong>. A timely, valid six-month extension using Form 7004 generally moves "
    "the filing deadline to <strong>15 October 2027</strong>. Any tax due keeps its own payment deadline.</p>"
    "<p>Check the filing period separately for a short year, a dissolution or a different year-end.</p>"
)
FILING_SOURCES = (
    f"<ul><li>{INSTRUCTIONS}, including the filing exceptions, delivery methods and Parts IV–VII.</li>"
    '<li><a href="https://www.irs.gov/instructions/i1120">Form 1120 instructions</a> for corporate filing dates.</li>'
    '<li><a href="https://www.irs.gov/instructions/i7004">Form 7004 instructions</a> for extension requirements.</li></ul>'
)
LINKS = {
    NOTICE: (NOTICE + ".html", "IRS notices", "Responding to a Form 5472 penalty"),
    FILING: (FILING + ".html", "Filing", "Related parties and transaction records"),
    LLC: (LLC + ".html", "US LLCs", "Pro forma Form 1120 and delivery options"),
    'definition': ('what-is-form-5472.html', 'Related', 'What is Form 5472?'),
    'calculator': ('form-5472-penalty-calculator.html', 'Related', 'Penalty calculator'),
    'notices': ('irs-notices-for-indian-owned-us-companies-and-nris-2026-cp14-cp504-cp161-cp2100-cp2100a-b-notice-cp575-what-they-mean-how-to-respond-from-india.html', 'Related', 'Other IRS notices'),
    'abatement': ('irs-penalty-abatement-for-indian-owned-us-companies-and-nris-2026-first-time-abate-automatic-exemption-from-penalty-aep-2027-reasonable-cause-form-843-letter.html', 'Related', 'IRS penalty relief'),
    'books': ('us-bookkeeping-accounting-tax-compliance-for-indian-founders-2026-us-llc-c-corp-form-1120-5472-delaware-franchise-tax-quickbooks-month-end.html', 'Related', 'US bookkeeping records'),
    'parts': ('form-5472-part-by-part-guide-for-indian-owned-us-llc-2026-part-iv-v-vi-vii-reportable-transactions-foreign-owned-de-nonmonetary-less-than-full-consideration.html', 'Related', 'Part-by-part guide'),
    'accountant': ('do-i-need-an-accountant-for-my-us-llc-2026-indian-non-resident-owner-form-5472-pro-forma-1120-25000-penalty-form-1065-bookkeeping-when-diy-works.html', 'Related', 'LLC accounting requirements'),
    'formation': ('how-to-register-llc-company-in-usa-from-india-odi-ein-form-5472-tax-2026.html', 'Related', 'US company registration'),
    'closure': ('close-us-llc-or-c-corp-from-india-2026-delaware-certificate-of-cancellation-dissolution-final-return-form-5472-close-ein-irs-odi-closure.html', 'Related', 'Closing a US LLC'),
    'extension': ('irs-form-7004-extension-for-indian-owned-us-llc-and-c-corporation-2026-6-months-form-1120-5472-foreign-owned-de-fax-mail-does-not-extend-payment.html', 'Related', 'Form 7004 extensions'),
    'classification': ('single-member-llc-tax-filing-requirements-2026-us-owner-schedule-c-vs-foreign-owner-form-5472-pro-forma-1120-due-dates-form-7004-1099-nec-2000-boi-exempt.html', 'Related', 'Single-member LLC filing rules'),
    'delaware': ('delaware-franchise-tax-calculator.html', 'State taxes', 'Delaware franchise tax calculator'),
}


def publish(slug, heading, summary, lead, sections, faqs, related, howto=None):
    html = page(
        slug=slug, title=TITLES[slug], description=summary,
        keywords="Form 5472, " + TITLES[slug].split(" | ")[1],
        hero_kicker="/ US reporting &middot; Updated 17 December 2026",
        hero_title_html=heading, hero_lead=lead, sections=sections, faqs=faqs,
        related=[LINKS[key] for key in related], howto=howto,
        educational=True, cta_headline="", cta_body="",
    )
    write_page(slug, html, newline="\n")


def write_notice():
    publish(
        NOTICE, "Form 5472 penalty notice. <em>What should you check first?</em>",
        "Received IRS CP215 for Form 5472? Check the year, filing proof, reasonable cause, the limited Form 1120 relief route and when Form 843 may be needed.",
        "CP215 is a civil penalty notice. Check that it names Form 5472 or section 6038A, then record the tax period, amount and deadlines. If a filing is missing, deal with it promptly while you review the penalty. The 90-day continuation rule is separate from the reply and payment dates on the notice.",
        [
            ("/ First checks", "Match the notice to the filing.",
             "<ol><li><strong>Keep every page and the envelope.</strong> Record the notice date, date received, entity name, employer identification number (EIN), tax year and response instructions. Check whether a registered agent received earlier correspondence.</li>"
             "<li><strong>Rebuild the timeline.</strong> Match the due date to the signed return, attached Forms 5472, any Form 7004 extension and evidence of delivery. Compare the tax period and EIN on each document.</li>"
             "<li><strong>Check what the IRS says is missing.</strong> A late filing, a substantially incomplete form and missing records can raise different issues. If the return was timely, locate the transmission report, receipt or electronic acceptance where permitted.</li></ol>"
             "<p>If you disagree, follow the contact and response instructions on the notice. Keep a dated copy of the response and proof of delivery. If a date has passed or a collection notice has arrived, obtain prompt US tax advice on the remaining options.</p>"),
            ("/ Exposure", "How can the $25,000 penalty increase?",
             "<p>Section 6038A can impose an initial $25,000 penalty for a filing or recordkeeping failure. If the failure persists beyond 90 days after the IRS mails the relevant notice of failure, another $25,000 can apply per affected related party for each further 30 days or part of that period.</p>"
             "<p>Identify the notice that started that period. Do not assume that a later bill starts a new 90 days or that requesting relief fixes a missing return.</p>"),
            ("/ Relief", "Does First Time Abate apply to Form 5472?",
             "<p>There is no general first-time waiver for Form 5472 itself. For earlier periods, IRS staff guidance describes a narrow route for an <strong>initial penalty assessed automatically under penalty reference number (PRN) 711</strong> when Form 5472 accompanied a late Form 1120.</p>"
             "<ul><li>The related Form 1120 late-filing penalty must have received First Time Abate, or would have qualified if no penalty arose because the tax was zero or fully paid.</li>"
             "<li>In the three preceding periods, there must be no similar penalties under PRN 625 or 711 and no late related Forms 1120.</li></ul>"
             "<p>Confirm the assessment type and filing history. A CP215 alone cannot establish these facts. The procedure does not automatically extend to examination or continuation penalties. A disregarded LLC’s pro forma cover sheet alone cannot establish eligibility either.</p>"
             "<p>IRS fact sheet FS-2026-12 says Automatic Exemption from Penalty replaces First Time Abate for original returns due <strong>from 1 January 2027</strong>. It excludes information-return penalties. Do not assume automatic relief for Form 5472.</p>"),
            ("/ Evidence", "What supports a reasonable-cause request?",
             "<p>Prepare a chronology for each affected year. Describe what prevented compliance, what steps were taken before the deadline, when the issue came to light and how it was corrected. Include dated evidence, such as extension records, adviser correspondence, relevant accounting records and proof of corrective filing.</p>"
             "<p>The regulation calls for a written statement with a declaration under penalties of perjury. Use only facts the authorised signer can verify. Reliance on an adviser alone does not establish reasonable cause. If information is missing, identify the gap instead of guessing.</p>"),
            ("/ Response", "When is Form 843 needed?",
             "<p>Read the notice first. A direct response may be enough. Form 843 can be relevant to a request to reduce an assessed penalty or refund a penalty already paid. It does not replace a missing Form 5472. Check the applicable instructions before choosing where to send each document.</p>"
             "<p>If the IRS refuses relief, check the decision letter for available appeal rights, the submission address and the deadline. Keep it with the original notice and response.</p>"),
            ("/ Primary sources", "IRS guidance and the regulation",
             '<ul><li><a href="https://www.irs.gov/individuals/understanding-your-cp215-notice">Understanding CP215</a> and <a href="https://www.irs.gov/instructions/i843">Form 843 instructions</a>.</li>'
             f'<li>{INSTRUCTIONS}, penalties and filing requirements.</li>'
             '<li><a href="https://www.irs.gov/irm/part20/irm_20-001-009">Internal Revenue Manual 20.1.9.5.5(3)</a> and <a href="https://www.irs.gov/irm/part21/irm_21-008-002r">21.8.2.21.2</a> on initial penalties linked to Form 1120.</li>'
             '<li><a href="https://www.law.cornell.edu/cfr/text/26/1.6038A-4">Treasury Regulation 1.6038A-4(b) and (d)</a> on reasonable cause and continuing failures.</li>'
             '<li><a href="https://www.irs.gov/newsroom/automatic-exemption-from-penalty-what-taxpayers-should-know">IRS FS-2026-12</a> on the 2027 transition.</li></ul>'),
        ],
        [
            ("Does CP215 always concern Form 5472?", "No. CP215 covers civil penalties. Match the form, legal provision, entity and tax period before responding."),
            ("Can I wait 90 days to respond?", "Use the deadline on the notice. The separate 90-day period concerns potential additional penalties for a continuing failure."),
            ("Can a first Form 5472 penalty be removed?", "Possibly. Check for a filing error, documented reasonable cause or the limited earlier-period PRN 711 procedure linked to Form 1120. Being a first-time filer alone is insufficient."),
            ("Does a penalty request count as filing the missing return?", "No. Check which returns and attachments are outstanding and keep separate evidence of filing and correspondence."),
        ],
        [FILING, LLC, "notices", "abatement", "definition", "calculator"],
    )


def write_filing():
    steps = [
        ("Identify the reporting entity", "Check the US tax classification, ownership history and tax year. A US corporation with a foreign shareholder holding at least 25% by vote or value during the year can qualify, including indirect ownership. A wholly foreign-owned US disregarded entity has separate rules. A foreign corporation doing business in the US should also check the filing test."),
        ("List the related parties", "Use the ownership chart, shareholder records and agreements. Identify each party with reportable transactions. Generally prepare a separate Form 5472 for each such party."),
        ("Reconcile the transactions", "Match bank entries to invoices, loans, capital records and owner-paid costs. Keep amounts paid and received separate. Check for noncash transfers too."),
        ("Choose the right sections", "Check Parts I to III for identifying details. Review Parts IV, V and VI using the transaction checklist below. Complete the other applicable parts for the year."),
        ("Attach the return correctly", "A US C corporation generally attaches Form 5472 to its corporate return. A foreign-owned US disregarded entity uses a pro forma Form 1120 and follows special delivery instructions."),
        ("Keep proof", "Retain the final forms, schedules, extension evidence, reconciliations and proof of submission together by tax year. Check the recordkeeping rules before discarding anything."),
    ]
    publish(
        FILING, "How to file Form 5472. <em>Start with the transactions.</em>",
        "A six-step Form 5472 checklist covering related parties, Parts IV to VI, the December 2026 revisions and filing dates for a calendar-year US company.",
        "Check who owned the entity and what passed between related parties during the year. An owner’s capital contribution can matter even when a US LLC has no sales. The filing package depends on the entity’s US tax classification.",
        [
            ("/ Filing checklist", "How to prepare Form 5472",
             "<ol>" + "".join(f"<li><strong>{name}.</strong> {detail}</li>" for name, detail in steps) + "</ol>"),
            ("/ Classifying transactions", "Which part of the form applies?",
             "<ul><li><strong>Part IV.</strong> Review monetary transactions with foreign related parties, including loans, interest, rent and services. Use the appropriate line for each category.</li>"
             "<li><strong>Part V.</strong> Foreign-owned US disregarded entities use an attached statement for additional reportable transactions outside Part IV. Check formation, contributions, distributions and dissolution.</li>"
             "<li><strong>Part VI.</strong> Review noncash transactions and transfers for less than full consideration with a foreign related party. Document the nature and approximate value.</li></ul>"
             "<p>For example, a foreign owner puts $2,000 into a new disregarded LLC as capital. The LLC sells nothing. Check the contribution under Part V even though the sales account is empty.</p>"),
            ("/ December 2026 revision", "Check Part VII before reusing last year’s file.",
             "<p>The December instructions flag changes to lines 38a–38c concerning imports from related parties and to the section 250 terminology on line 41a. Compare the form for the relevant year with the underlying import and tax records.</p>"),
            ("/ Dates", "When is the calendar-year filing due?", DEADLINES +
             f'<p>If the IRS has already issued a notice, use the <a href="{NOTICE}.html">Form 5472 notice checklist</a> for the separate response dates.</p>'),
            ("/ Official references", "IRS filing instructions", FILING_SOURCES),
        ],
        [
            ("Does each transaction require its own Form 5472?", "Generally, organise the filing by related party. Several transactions with the same party can appear on that party’s form and schedules."),
            ("Does every LLC with a foreign member need a pro forma Form 1120?", "No. Confirm US tax classification and ownership first. The special package applies to a foreign-owned US disregarded entity with a filing requirement."),
            ("What if a Form 5472 is substantially incomplete?", "The IRS can treat it as a failure to file. Check the affected year, missing information and any notice before deciding how to correct it."),
        ],
        [LLC, NOTICE, "parts", "books", "accountant"],
        dict(name="How to prepare Form 5472", description="Reporting entity and transaction checklist.",
             steps=[dict(name=name, text=detail) for name, detail in steps]),
    )


def write_llc():
    publish(
        LLC, "Foreign-owned US LLC. <em>Does a year without sales need Form 5472?</em>",
        "Check owner funding, pro forma Form 1120, the IRS fax and mail options, Form 7004 and the April 2027 deadline for a foreign-owned disregarded US LLC.",
        "A US LLC wholly owned by one foreign person and disregarded for US federal income tax can still have a Form 5472 filing. Review contributions, distributions and formation transactions even if the business earned nothing.",
        [
            ("/ No sales", "What happened between the LLC and its owner?",
             "<ul><li><strong>The owner funded a new bank account.</strong> A capital contribution can trigger reporting. Keep the transfer confirmation and the capital ledger.</li>"
             "<li><strong>The owner paid expenses personally.</strong> Reconcile the receipts with the books. Determine whether they represent a contribution, a loan or another transaction.</li>"
             "<li><strong>The LLC closed.</strong> Review final distributions and dissolution transactions before concluding that no filing is due.</li></ul>"
             "<p>If there were genuinely no reportable transactions under Parts IV, V or VI, check the no-transaction exception in the IRS instructions. A zero bank balance alone cannot establish that.</p>"),
            ("/ Filing package", "What goes on the pro forma Form 1120?",
             "<p>For a foreign-owned US disregarded entity required to file, use the entity’s name and address and complete items B and E on page one. Mark the top <strong>Foreign-owned U.S. DE</strong>. Attach the required Forms 5472 and supporting statements.</p>"
             "<p>Check the EIN, related-party details and relevant tax year across all pages. A US LLC taxed as a corporation follows its corporate filing rules instead.</p>"),
            ("/ Delivery", "Can the LLC fax its return?",
             f"<p>Yes. Under the {INSTRUCTIONS}, the foreign-owned disregarded entity may fax its package at 300 DPI or higher or use the dedicated mailing address. Look under <em>When and Where To File</em> for the current destination. The standard Form 1120 mailing address and ordinary electronic filing do not apply to this package.</p>"
             "<p>Keep the signed copy and a fax confirmation showing the destination, date and page count, or retain the mailing and delivery evidence. Verify the destination directly with the IRS before transmitting tax records.</p>"),
            ("/ Calendar", "Which year and extension apply?",
             "<p>Use the owner’s US tax filing year, or the calendar year if the owner has none.</p>" + DEADLINES +
             "<p>To request an extension, use the Form 1120 code on Form 7004 and mark it Foreign-owned U.S. DE. Follow the special fax or mail instructions for this entity by the original due date.</p>"),
            ("/ Official references", "IRS filing instructions", FILING_SOURCES),
        ],
        [
            ("Does the LLC use its owner’s Indian financial year?", "Use the owner’s US tax filing year if there is one. Otherwise use the calendar year."),
            ("Can a foreign-owned disregarded entity e-file Form 5472?", "No. The IRS provides a dedicated fax or mailing route for the pro forma Form 1120 package."),
            ("What if an IRS notice arrives after filing?", "Compare the EIN and period with the filed package, extension and delivery evidence. Follow the notice deadlines and review any missing or incomplete filing separately."),
        ],
        [FILING, NOTICE, "extension", "parts", "books", "closure", "classification", "formation", "delaware"],
    )


if __name__ == "__main__":
    write_notice()
    write_filing()
    write_llc()
