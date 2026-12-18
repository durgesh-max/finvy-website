"""Indian return corrections across the 1961 and 2025 Acts."""
from build_lib import page, write_page
from build_return_deadlines import (
    FAST, FAST_Q, FAST_SOURCE, FINANCE, FIRST_Q, LATE, PORTAL, REV, REV_Q,
    TAX_SOURCES, VERIFY, WINDOWS,
)

UPDATE = "itr-u-updated-return-48-months-section-139-8a-india"
NRI = "nri-missed-itr-deadline-what-to-do-india"
MISSED = "what-happens-if-i-dont-file-itr-india-belated-itr-u-late-fee-notice-prosecution-2026"
NEW = "updated-return-itr-u-income-tax-act-2025-section-263-6-replaces-139-8a-additional-tax-section-267-after-reassessment-notice-2026"

TITLES = {
    LATE: "Belated ITR Last Date 31 December 2026 | Late Fee and Interest",
    REV: "Revised ITR FY 2025–26 | 31 March 2027 Deadline and January Fee",
    UPDATE: "ITR-U under Section 139(8A) | Last Dates, Tax and Section 148",
    NRI: "NRI Missed the ITR Deadline | TDS Refunds After 31 December",
    MISSED: "What Happens If I Don’t File My ITR? | Tax, Refunds and Notices",
    NEW: "ITR-U under the 2025 Act | Sections 263(6), 267 and 280",
}
LABELS = {
    LATE: "First belated return",
    REV: "Revising an existing return",
    UPDATE: "ITR-U dates and section 148",
    NRI: "NRI refund claims after the deadline",
    MISSED: "Consequences of missing an ITR",
    NEW: "ITR-U under the 2025 Act",
}
OTHER = {
    "belated-itr-late": ("belated-itr-late-fee-interest-calculator-234f-234a-2026", "Late fee and interest calculator"),
    "condonation-of-delay": ("condonation-of-delay-income-tax-section-119-2-b-itr-refund-loss-application-2026", "Condonation of delay"),
    "deadline-desk": ("deadline-desk-20-november-2026-to-31-january-2027-income-tax-gst-roc-nri-foreign-companies", "Year-end filing deadlines"),
    "does-foreign-company": ("does-foreign-company-need-to-file-income-tax-return-in-india-royalty-fees-dividend-capital-gains-itr-6-2026", "Foreign company filing in India"),
    "intraday-fo": ("intraday-fo-trading-income-tax-itr-3-business-code-21009-21010-turnover-audit-loss-carry-forward-2026", "Trading income and losses"),
    "missed-itr-due": ("missed-itr-due-date-21-november-2026-audit-case-what-you-lose-loss-carry-forward-10-iea-80ac", "Missed November filing date"),
    "nri-year-end": ("nri-year-end-tax-checklist-before-31-december-2026-refund-belated-itr-fast-ds-residency", "NRI year-end checklist"),
    "which-itr-to-file": ("which-itr-to-file-for-nri-ay-2026-27-itr-2-itr-3-refund-80c-deductions", "Choosing an NRI return form"),
    "how-to-respond": ("how-to-respond-to-income-tax-notice-india", "Responding to income tax notices"),
    "income-tax-notice-for-cash": ("income-tax-notice-for-cash-deposit-reply-sft-10-lakh-limit-ais-compliance-portal-section-69a-2026", "Cash deposit notices"),
    "penalty-section-270a": ("penalty-section-270a-under-reporting-50-misreporting-200-immunity-270aa-now-section-439-440-2026", "Under-reporting and section 270A"),
    "rental-income-not": ("rental-income-not-declared-in-itr-what-to-do-2026-ais-tenant-tds-notice-itr-u-updated-return-revised-return-penalty-under-reporting", "Missed rental income"),
    "income-tax-notices-and": ("income-tax-notices-and-disputes-hub-india-2026-scrutiny-reassessment-148a-search-survey-rectification-revision-penalty-appeal-itat", "Understanding tax notices"),
    "section-148-148a": ("section-148-148a-reassessment-notice-response-india", "Sections 148 and 148A"),
    "income-tax-notice-reply": ("income-tax-notice-reply-letter-format-sample-how-to-submit-e-proceedings-2026", "Notice response checklist"),
    "ais-mismatch": ("ais-mismatch-itr-what-to-do-feedback-revised-return-31-december-2026-e-campaign-nri", "AIS mismatches"),
    "do-i-need-to-report": ("do-i-need-to-report-foreign-assets-itr-schedule-fa-who-must-file-penalty-2026", "Foreign asset reporting"),
    "how-to-file-form-67": ("how-to-file-form-67-ftc-claim-india-step-by-step", "Form 67 and foreign tax credits"),
    "income-tax-notice-salaried": ("income-tax-notice-salaried-employees-bogus-deduction-hra-80g-80ggc-nudge-campaign-revised-return-2026", "Notices for employees"),
    "best-ca-for-nri": ("best-ca-for-nri-tax-return-filing-india-2026", "NRI return filing"),
    "nri-nro-interest": ("nri-nro-interest-tds-refund-calculator-treaty-rate-by-country-2026", "NRO interest and TDS calculator"),
    "nri-property-tds": ("nri-property-tds-ldc-calculator", "Property TDS calculator"),
}
RELATED = {
    LATE: ['belated-itr-late', 'condonation-of-delay', 'deadline-desk', 'does-foreign-company', 'intraday-fo', 'missed-itr-due', 'nri-year-end', 'which-itr-to-file'],
    REV: ['ais-mismatch', 'deadline-desk', 'do-i-need-to-report', 'how-to-file-form-67', 'income-tax-notice-salaried', 'intraday-fo'],
    UPDATE: ['deadline-desk', 'how-to-respond', 'income-tax-notice-for-cash', 'penalty-section-270a', 'rental-income-not'],
    NRI: ['belated-itr-late', 'best-ca-for-nri', 'deadline-desk', 'nri-nro-interest', 'nri-property-tds', 'nri-year-end', 'which-itr-to-file'],
    MISSED: ['condonation-of-delay', 'income-tax-notice-reply'],
    NEW: ['income-tax-notices-and', 'section-148-148a'],
}


def guide(slug, *, description, keywords, heading, lead, intro, task, steps, sections, faqs):
    checklist = "".join(f"<li><strong>{name}.</strong> {text}</li>" for name, text in steps)
    reading = [(k, v) for k, v in LABELS.items() if k != slug]
    reading += [OTHER[key] for key in RELATED[slug]]
    reading.append((FAST, "FAST-DS and ordinary return corrections"))
    html = page(
        slug=slug, title=TITLES[slug], description=description, keywords=keywords,
        hero_kicker=f"/ Income tax returns &middot; Updated {18 if slug in (LATE, MISSED, NRI) else 17} December 2026",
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


CIRCULAR = ("https://www.incometaxindia.gov.in/documents/20117/6507196/Circular-11-2024.pdf/"
            "109bc7d7-0c3a-c84e-3805-c74eecb35693?t=1762868845005")
NEW_ACT = "https://www.incometaxindia.gov.in/documents/d/guest/income_tax_act_2025_as_amended_by_fa_act_2026-pdf"
RATES = ("https://www.incometaxindia.gov.in/documents/20117/42998/Updated-Return-of-Income_2026-01-21_03-31-05_3f6059_en.pdf/"
         "e9e280e6-746e-764a-aced-534fdcd9a048?t=1774348252318&amp;version=1.0")
FEES = (PORTAL + "help/all-topics/e-filing-services/itr-2/itr-2-faqs", "ITR-2 FAQs on fees and interest")
AMENDMENTS = (FINANCE + "#page=31", "Finance Act 2026, sections 5 and 6 on revisions, losses and section 148")
REQUEST = PORTAL + "help/how-to-raise-e-filing-service-requests"
AFTER_ORDER = PORTAL + "help/raise-e-filing-service-requests-um"
RELIEF = [
    (CIRCULAR, "CBDT Circular 11/2024 on delayed refund and loss claims"),
    (REQUEST, "Requesting permission to file late or verifying a return late, sections 3.2 and 3.3"),
    (AFTER_ORDER, "Filing the return after approval under section 139(9A)"),
]
REFUND = (
    "<p>An updated return (ITR-U) cannot create or increase a refund. If the ordinary filing window has closed, "
    "section 119(2)(b) allows a request to admit a late refund or loss carry-forward claim in a case of genuine hardship. "
    "Explain the delay with dated evidence and show how the amount was calculated.</p>"
    f'<p>Under <a href="{CIRCULAR}">CBDT Circular 11/2024</a>, applications made from 1 October 2024 generally have a '
    "five-year limit from the end of the assessment year, subject to exceptions. Permission is discretionary. "
    "Acceptance of the delay does not establish the amount due.</p>"
    f'<p>Check the <a href="{OTHER["condonation-of-delay"][0]}.html">late filing and verification guide</a> before choosing a request. '
    'A delay in verifying an existing upload follows a different process from permission to file a missing return. '
    'If you already have approval, check the assessment year, order date and document identification number before preparing the return.</p>'
)
FEES_TEXT = (
    "<p>Section 234F generally applies if a person required to file misses the applicable due date. "
    "The late fee is ₹1,000 at total income up to ₹5 lakh and ₹5,000 above that threshold. "
    "Section 234A interest can also apply at 1% per month or part of a month on the unpaid balance after allowable credits.</p>"
)
FOREIGN = (
    "/ Foreign assets", "What if the issue concerns an overseas account?",
    "<p>Check residential status for the year, statements, source of funds and what the return disclosed. "
    "An AIS entry alone does not establish that a declaration was required. A disclosure-only omission needs separate review. "
    f'An ITR cannot extend the 31 December 2026 deadline for a new FAST-DS Form 1. See the <a href="{FAST}.html">comparison of filing routes</a>.</p>',
)
LOSS = (
    "<p>Consider a loss of ₹80,000 reported in a timely loss return. If corrected records show a ₹50,000 loss, "
    "the ₹30,000 reduction can fall within the amended exception. A correction to positive income may also qualify. "
    "The exception does not allow a new loss or an increase to ₹90,000. Check all other conditions and the effect on later years.</p>"
)
REFUND_Q = ("Can I use ITR-U to recover excess TDS?", "No. An updated return cannot create or increase a refund. Check whether a valid return already exists and whether a separate delayed claim is available.")
NOTICE_Q = ("I already filed ITR-U and then received a section 148 notice. Can I file a second one?",
            "The one-update restriction still matters. Check the prior acknowledgement, the year and the notice deadline promptly with a professional before choosing a response. The notice still needs attention.")


def sources(*extra):
    links = "".join(f'<li><a href="{url}">{name}</a></li>' for url, name in extra)
    return "/ Official sources", "Where to check the rules", f"<ul>{links}</ul>"


def build_late():
    guide(
        LATE, description="For AY 2026–27, check the 31 December belated ITR deadline, section 234F fee at ₹5 lakh, interest, verification and options if you miss it.",
        keywords="belated return section 139(4), last date, 234F, 234A",
        heading="Missed the ITR due date? <em>Check 31 December first.</em>",
        lead="If you have no valid return for FY 2025–26, the ordinary late filing window ends on 31 December 2026 or earlier completion of assessment. The March deadline applies to revisions.",
        intro=("/ First filing", "How much could a late return cost?", FEES_TEXT +
               "<p>For example, at exactly ₹5 lakh of total income, the section 234F fee is ₹1,000 if it applies. Even with enough TDS to cover the tax, the fee may remain due.</p>"),
        task="What to check before a belated return",
        steps=[("Check filing history", "Look up AY 2026–27 and confirm whether an earlier upload was verified. Check the applicable original due date and any assessment order."),
               ("Reconcile the year", "Compare income statements, AIS, Form 26AS, tax payments and the proposed return. Check loss carry-forward restrictions before relying on a later deduction."), VERIFY],
        sections=[("/ Dates", "When does the March deadline apply?", WINDOWS),
                  ("/ Missed deadline", "What if excess tax was deducted?", REFUND), FOREIGN,
                  sources(*TAX_SOURCES, FEES, *RELIEF, FAST_SOURCE)],
        faqs=[FIRST_Q, REV_Q, REFUND_Q, ("Is the ₹5 lakh limit based on turnover?", "No. The section 234F fee threshold uses total income. The lower amount applies at exactly ₹5 lakh.")],
    )


def build_revision():
    guide(
        REV, description="An eligible FY 2025–26 ITR can be revised up to 31 March 2027 or earlier assessment. Check section 234-I fees from January and verification.",
        keywords="finance act 2026 revised return, section 139(5), 234-I income tax",
        heading="Revised ITR for FY 2025–26 <em>What changes in January?</em>",
        lead="There is no section 234-I revision fee through 31 December 2026. From January an eligible revision costs ₹1,000 or ₹5,000. Additional tax and interest can still apply in either period.",
        intro=("/ Eligibility", "Was an original or belated return filed?", WINDOWS),
        task="How to check a proposed correction",
        steps=[("Find the accepted filing", "Save the original acknowledgement, date, verification record and any later orders. Check whether assessment is complete."),
               ("Compare the two calculations", "Identify the omitted amount or schedule. Reconcile tax credits, bank and broker statements and any refund already issued. Check the whole revised return."), VERIFY],
        sections=[("/ Example", "An omitted interest certificate arrives in January",
                   "<p>A taxpayer who validly filed in December discovers missing interest on 8 January 2027. If assessment remains open, a revision can still be possible. At corrected total income of ₹5 lakh the revision fee is ₹1,000. At ₹5.1 lakh it is ₹5,000.</p>"
                   "<p>If the bank duplicated a correct entry in AIS, check the source and give feedback as appropriate. AIS feedback alone does not change the filed return.</p>"),
                  FOREIGN, sources(*TAX_SOURCES, FAST_SOURCE, (PORTAL + "ais-faq", "AIS feedback FAQs"))],
        faqs=[REV_Q, FIRST_Q, FAST_Q, ("Is section 234-I the late filing fee?", "Section 234-I concerns the timing of a revision. Section 234F concerns missing the original filing due date when filing was required.")],
    )


def build_nri():
    guide(
        NRI, description="Missed an Indian return with TDS on NRO interest, rent or a property sale? Check filing status, refund evidence, verification and delayed claims.",
        keywords="NRI missed ITR deadline India, NRO interest TDS refund, delayed refund claim",
        heading="NRI missed the ITR deadline <em>What happens to TDS?</em>",
        lead="Start with the status of your Indian return. An unfiled return, an unverified upload and a refund that failed at the bank each need a different check.",
        intro=("/ Example", "The bank deducted ₹60,000 and the final tax may be ₹42,000",
               "<p>If the full credit belongs to the same year and no other amounts are due, the difference is ₹18,000. Confirm the calculation across all Indian income. A deduction showing in Form 26AS alone does not establish the refund.</p>"
               "<p>For AY 2026–27, check the belated filing window first. If January arrives with no valid filing, a new refund cannot be claimed through ITR-U. If you filed but omitted a valid credit, check the revision deadline.</p>"),
        task="Records to gather from abroad",
        steps=[("Establish the year", "Match travel dates and residential status to the year of income. Save the return acknowledgement, verification status and any processing intimation."),
               ("Match each deduction", "Collect interest certificates, rent statements, sale and purchase deeds where relevant, TDS certificates, AIS and Form 26AS. Flag missing or duplicate credits."),
               ("Trace the refund", "Check processing and bank validation. If a refund was issued but failed, check refund reissue. If filing was delayed, preserve evidence of the chronology and hardship.")],
        sections=[("/ Filing dates", "What can still be corrected?", WINDOWS),
                  ("/ No valid return", "Can a delayed refund claim be considered?", REFUND),
                  sources(*TAX_SOURCES, *RELIEF)],
        faqs=[("Does a bank deduction settle my Indian filing obligation?", "The obligation depends on the year, residential status, income and applicable filing conditions. Reconcile the deduction with the final tax."),
              REFUND_Q, REV_Q, ("What if I uploaded the return from abroad and missed verification?", VERIFY[1] + " Check the portal’s separate delay-in-verification request.")],
    )


def build_missed():
    guide(
        MISSED, description="No return on file? Check whether filing was required, late fees, tax due, excess TDS, loss claims and the deadline on any income tax notice.",
        keywords="what happens if I don't file ITR, belated return, missed refund, income tax notice",
        heading="What happens if I don’t file <em>my ITR?</em>",
        lead="First establish whether you had to file and whether the portal shows a valid return. The consequences depend on the year, unpaid tax, any refund or loss claim and any open notice.",
        intro=("/ After 31 December", "What if there is no AY 2026–27 return in January?",
               f'<p><strong>Tax due.</strong> Check eligibility for an <a href="{UPDATE}.html">updated return</a> and when it can be filed. Work out the tax, interest, fees and additional tax. The March revision date alone does not permit a first filing.</p>'
               "<p><strong>Refund or loss to claim.</strong> A late claim may require permission. A late filing can restrict carry-forward of certain losses. Establish what kind of loss arose and whether a timely loss return exists.</p>"
               "<p><strong>Notice received.</strong> Record the section, assessment year, issue date and response date immediately. An ordinary filing deadline does not postpone a notice deadline.</p>"),
        task="How to establish what is outstanding",
        steps=[("Check the filing obligation", "List income, residential status, relevant transactions and applicable filing conditions. A nil balance after TDS is only one part of the check."),
               ("Confirm the portal record", "Check the acknowledgement, verification date, pending actions and orders. An upload with verification pending may need separate attention."),
               ("Work out the balance", "Reconcile Form 26AS, AIS, income records and challans by year. Keep evidence of any delay and obtain prompt advice on any proceedings.")],
        sections=[("/ Timing", "Which deadline applies?", WINDOWS),
                  ("/ Cost", "Do I owe a late fee if TDS covers the tax?", FEES_TEXT),
                  ("/ Relief", "What happens to a missed claim?", REFUND),
                  sources(*TAX_SOURCES, FEES, *RELIEF, AMENDMENTS)],
        faqs=[FIRST_Q, REFUND_Q, ("Does a late return automatically mean prosecution?", "No. Any proceedings depend on the facts and statutory conditions. A notice or summons needs prompt professional review."),
              ("Does paying a challan finish the filing?", "No. Check filing and verification separately and retain both the challan and the return acknowledgement.")],
    )


def build_update():
    guide(
        UPDATE, description="Check ITR-U last dates for AY 2022–23 to AY 2026–27, the 25% to 70% bands, loss reductions, refund limits and the section 148 notice rule.",
        keywords="ITR U can be filed for how many years, 139(8A), 140B, section 148 notice",
        heading="How many years can I go back <em>with ITR-U?</em>",
        lead="For income through FY 2025–26, section 139(8A) generally gives up to 48 months from the end of the assessment year. A year can still be in time even when the taxpayer is ineligible.",
        intro=("/ January to March 2027", "Which years are approaching a deadline?",
               "<p>These are the ordinary outer dates. The percentages are the standard additional tax bands for an eligible filing during January to March 2027, calculated on the statutory tax and interest amount.</p>"
               "<ul><li><strong>AY 2022–23</strong> ends 31 March 2027 for ITR-U. The rate is 70%.</li>"
               "<li><strong>AY 2023–24</strong> runs to 31 March 2028. The rate is 60% in this quarter.</li>"
               "<li><strong>AY 2024–25</strong> runs to 31 March 2029. The rate is 50% in this quarter.</li>"
               "<li><strong>AY 2025–26</strong> runs to 31 March 2030. The rate is 25% in this quarter.</li></ul>"
               f'<p><strong>AY 2026–27</strong> has an outer date of 31 March 2031. In early 2027 check <a href="{REV}.html">revision of a valid return</a> first. If no return exists, check when the updated return route opens and whether it applies.</p>'),
        task="What to check before using ITR-U",
        steps=[("Check prior returns", "Retrieve the computation, original and revised returns, any prior ITR-U and refunds issued. An update cannot reduce tax liability or create or increase a refund."),
               ("Check exclusions", "Review pending and completed proceedings, searches, surveys, prosecution and any treaty information communicated to you. Read the exact section and response date on any notice."),
               ("Recompute the liability", "Reconcile the corrected income, credits, earlier refund and interest. Check the applicable additional tax and payment evidence before filing. Retain the verified acknowledgement.")],
        sections=[("/ Section 148", "What if a notice arrives after an earlier filing?",
                   "<p>An AIS entry, campaign email or section 148A show-cause notice is different from a section 148 notice. Check the document on the portal before acting.</p>"
                   "<p>The eighth proviso to section 139(8A) allows an otherwise eligible update in response to section 148 within the period set by that notice. Using this route rules out filing another type of return in response to the same notice. Check any previous ITR-U for that year first.</p>"
                   "<p>Under section 140B(3A), add a further 10% of the tax and interest base. For example, on a ₹20,000 base with a 25% ordinary rate, the ₹5,000 additional tax increases by ₹2,000 to ₹7,000. The underlying ₹20,000 is separate.</p>"),
                  ("/ Loss returns", "Can a loss be reduced?", LOSS), FOREIGN,
                  sources(AMENDMENTS, (RATES, "Department guide to the rate bands, read with the 2026 amendments above"), TAX_SOURCES[0], FAST_SOURCE)],
        faqs=[NOTICE_Q, REFUND_Q, ("Does 70% apply to the missed income?", "No. The percentage applies to the tax and interest amount determined under section 140B. It changes with the filing period."),
              ("Does an updated return settle every foreign asset issue?", "No. Check the reporting obligation, foreign income, source of funds and any communicated information or proceedings separately.")],
    )


def build_new():
    guide(
        NEW, description="Distinguish AY 2026–27 from tax year 2026–27. Check the 48-month ITR-U period under section 263(6), additional tax and a section 280 notice.",
        keywords="Income-tax Act 2025 updated return, section 263(6), section 267, section 280",
        heading="ITR-U under the 2025 Act <em>Which year starts the clock?</em>",
        lead="Check when you earned the income. AY 2026–27 and tax year 2026–27 refer to different periods. Filing in 2027 alone does not decide which Act applies.",
        intro=("/ Two examples", "Why 31 March 2031 and 31 March 2032 can both be right",
               f'<p><strong>Income from April 2025 to March 2026.</strong> This is AY 2026–27 under the 1961 Act. The ordinary <a href="{UPDATE}.html">section 139(8A) limit</a> runs 48 months from 31 March 2027 to 31 March 2031.</p>'
               "<p><strong>Income from April 2026 to March 2027.</strong> This is tax year 2026–27 under the 2025 Act. Section 263(6)(a) counts 48 months from the end of the following financial year. That year ends on 31 March 2028, so the ordinary outer date is 31 March 2032.</p>"),
        task="How to check an updated return under section 263(6)",
        steps=[("Identify the period", "Use the dates on the income records. Check whether a belated or revised return is still available and whether the year has already been updated."),
               ("Test eligibility", "Check proceedings, any communicated information, earlier claims and all statutory exclusions. An update cannot reduce tax liability or produce or increase a refund."),
               ("Check the notice separately", "Record the section, year and deadline. Review section 267 calculations, earlier payments, refunds and interest before considering a response.")],
        sections=[("/ Additional tax", "How do the section 267 bands work?",
                   "<p>After the applicable belated or revised return period expires, section 267(5)(i) sets rates of 25%, 50%, 60% and 70% for the successive 12-month bands measured from the end of the following financial year. The base is the statutory tax and interest amount.</p>"),
                  ("/ Section 280", "What changes on a reassessment notice?",
                   "<p>Section 263(6)(b)(ii) allows an eligible update within the time specified in a section 280 notice. Choosing it prevents another form of return in response to that notice. Section 267(5)(ii) adds a further 10% of the tax and interest base. An ordinary reminder does not trigger this rule.</p>"),
                  ("/ Section 263(6)(b)(i)", "Can the updated return still show a loss?", LOSS),
                  sources((NEW_ACT + "#page=344", "Income-tax Act 2025 as amended, section 263"),
                          (FINANCE + "#page=50", "Finance Act 2026, pages 50–52, sections 263 and 267"), TAX_SOURCES[0])],
        faqs=[("Which law applies to salary earned in February 2026?", "The 1961 Act governs that period, even if the return is corrected after April 2026."),
              ("Do the 48 months run from the end of tax year 2026–27?", "No. For that tax year the following financial year ends on 31 March 2028. Count from that date."),
              REFUND_Q, ("Does the outer limit extend a notice deadline?", "No. The notice specifies its own response period. Check that period immediately.")],
    )


def build_af():
    for build in (build_late, build_revision, build_update, build_nri):
        build()


if __name__ == "__main__":
    build_af()
    build_missed()
    build_new()
