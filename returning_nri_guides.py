"""Annual residence, RNOR examples and records for the year of return."""
from build_lib import page, write_page
from build_batch_jl_ca_for_nri_india import SLUG as CONSULT, GIFT

TAX = "nri-taxation-india-complete-guide"
STATUS = "nri-residential-status-rnor-india"
MOVE = "nri-returning-india-tax-rnor-transition"
RNOR = "rnor-status-india-how-many-years-conditions-729-days-9-of-10-years-returning-nri-tax-2026"

TITLES = {
    TAX: "NRI taxation in India 2026 | Residence, TDS, treaty relief and ITR",
    STATUS: "NRI Residential Status & RNOR India 2026 | Full Rules - BQP",
    MOVE: "NRI returning to India | RNOR, 401(k), property and NRE accounts",
    RNOR: "RNOR status in India | How many years? 729-day examples",
}
LABELS = {
    TAX: "NRI taxation, withholding and returns",
    STATUS: "Residence for a visit or a permanent move",
    MOVE: "Returning to India with overseas assets",
    RNOR: "RNOR duration and the 729-day test",
}
OTHER = {
    "gold": ("can-nri-buy-gold-in-india-physical-digital-gold-etf-sgb-tax-repatriation-2026", "Gold purchases"),
    "bonds": ("can-nri-invest-in-bonds-india-government-securities-rbi-retail-direct-ncd-tax-free-bonds-2026", "Bonds and interest"),
    "work": ("can-nri-work-in-india-fema-resident-on-arrival-tax-day-count-remote-work-oci-2026", "Working in India after the move"),
    "demat": ("change-nri-status-mutual-funds-demat-resident-to-nri-nri-to-resident-kyc-2026", "Updating demat and fund records"),
    "dates": ("deadline-desk-20-november-2026-to-31-january-2027-income-tax-gst-roc-nri-foreign-companies", "Filing dates"),
    "fa": ("do-i-need-to-report-foreign-assets-itr-schedule-fa-who-must-file-penalty-2026", "Foreign asset reporting"),
    "uae-status": ("dubai-uae-nri-indian-income-above-15-lakh-deemed-resident-india-tax-2026", "UAE residence and the ₹15 lakh test"),
    "expat": ("expat-tax-india-foreign-employee-residency-rnor-salary-pf-dtaa-2026", "Expat employment"),
    "fast-faq": ("fast-ds-2026-supplementary-faqs-november-2026-20-lakh-bank-account-joint-accounts-one-fee-returning-nri", "FAST-DS supplementary questions"),
    "fast-accounts": ("fast-ds-returning-nri-foreign-accounts-not-reported", "Earlier foreign accounts"),
    "income": ("foreign-income-tax-india-2026-taxable-for-residents-rnor-nri-schedule-fsi-fa-foreign-tax-credit", "Foreign income in India"),
    "form40": ("form-40-foreign-retirement-account-401k-ira-uk-pension-rrsp-super-defer-tax-india", "Form 40 and foreign retirement accounts"),
    "us-return": ("h1b-holders-returning-to-india-tax-rnor-401k-2026", "Returning from the US"),
    "sections": ("income-tax-act-2025-section-mapping-old-vs-new-54-is-82-80c-is-123-nri", "Old and new section numbers"),
    "uae-treaty": ("india-uae-tax-treaty-dtaa", "India–UAE treaty"),
    "us-treaty": ("india-us-dtaa-withholding-rates", "India–US treaty"),
    "rebate": ("is-nri-eligible-87a-rebate-indexation-nps-ppf-scss-sukanya-post-office-schemes-2026", "Rebate eligibility"),
    "departure": ("moving-abroad-from-india-becoming-nri-checklist-savings-account-to-nro-demat-mutual-funds-tax-2026", "Leaving India"),
    "nps": ("nps-for-nri-oci-account-opening-nre-nro-tax-deduction-80-percent-lump-sum-exit-2026", "National Pension System"),
    "epf": ("nri-epf-pf-withdrawal-process-online-tax-form-19-15g-2026", "EPF withdrawals"),
    "tax-calculator": ("nri-income-tax-calculator-india-2026-27-new-old-regime-capital-gains-tds-refund", "NRI income tax calculator"),
    "huf": ("nri-karta-huf-residential-status-tax-india-can-nri-be-karta-2026", "HUF residence"),
    "bank": ("nri-nre-nro-conversion-returning-india-2026", "NRE, NRO and FCNR deposits"),
    "ppf": ("nri-ppf-account-rules-continue-maturity-premature-closure-extension-repatriation-2026", "PPF accounts"),
    "rent": ("nri-rental-income-india-tenant-tds-31-2-percent-tan-form-144-2026", "Rental income"),
    "salary": ("nri-salary-taxable-in-india-remote-work-indian-employer-tds-2026", "Salary and workdays"),
    "rbi": ("rbi-guidelines-for-nri-2026-kyc-updation-nre-nro-fcnr-accounts-property-home-loans-repatriation-returning-to-india-fema", "RBI account guidance"),
    "days": ("residential-status-calculator-india-nri-rnor-section-6", "Residential status calculator"),
    "uae": ("returning-from-uae-dubai-to-india-gratuity-uae-bank-account-tax-2026", "Returning from the UAE"),
    "australia": ("returning-to-india-from-australia-super-dasp-cgt-property-india-tax-2026", "Returning from Australia"),
    "canada": ("returning-to-india-from-canada-rrsp-tfsa-departure-tax-india-tax-2026", "Returning from Canada"),
    "singapore": ("returning-to-india-from-singapore-cpf-ir21-singapore-accounts-india-tax-2026", "Returning from Singapore"),
    "uk": ("returning-to-india-from-uk-isa-uk-pension-property-split-year-india-tax-2026", "Returning from the UK"),
    "receipt": ("rnor-foreign-income-credited-to-indian-bank-account-taxable-received-in-india-returning-nri-2026", "First receipt in an Indian bank"),
    "us-citizen": ("us-citizen-living-in-india-taxes-2026-file-in-both-countries-feie-132900-foreign-tax-credit-fbar-fatca-pfic-schedule-fa-rnor", "US citizenship and Indian residence"),
}
RELATED = {
    TAX: [
        "gold", "bonds", "dates", "uae-status",
        "sections", "uae-treaty", "us-treaty", "rebate",
        "departure", "epf", "bank", "ppf",
        "rent", "salary", "rbi", "days",
        "us-citizen",
    ],
    STATUS: [
        "work", "uae-status", "income", "uae-treaty",
        "departure", "tax-calculator", "huf", "bank",
        "days",
    ],
    MOVE: [
        "work", "demat", "fa", "fast-faq",
        "us-return", "us-treaty", "nps", "bank",
        "ppf", "days", "uae", "australia",
        "canada", "singapore", "uk", "receipt",
    ],
    RNOR: [
        "uae-status", "expat", "fast-accounts", "form40",
        "us-return", "bank", "days", "receipt",
    ],
}


def guide(slug, *, description, keywords, heading, lead, intro, task, steps, sections, faqs):
    checklist = "".join(f"<li><strong>{name}.</strong> {text}</li>" for name, text in steps)
    reading = [(k, v) for k, v in LABELS.items() if k != slug] + [OTHER[key] for key in RELATED[slug]]
    html = page(
        slug=slug, title=TITLES[slug], description=description, keywords=keywords,
        hero_kicker=("/ NRI taxation &middot; Updated 18 December 2026" if slug == TAX else
                     "/ Returning to India &middot; Updated 17 December 2026"),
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


PORTAL = "https://www.incometax.gov.in/iec/foportal/help/"
TRANSITION = ("https://www.incometaxindia.gov.in/documents/20117/43120/Updated-FQAs-on-Interplay%26Transitions.pdf/"
              "dda21cfd-28be-d931-ad5c-6459ecbd2ea7#page=88")
RBI = ("https://www.rbi.org.in/commonman/Upload/English/FAQs/PDFs/Accountresidents16012025.pdf#page=4",
       "RBI accounts FAQ, change in residential status")
RETIREMENT = ("https://www.incometaxindia.gov.in/documents/d/guest/form-40-faqs",
              "Form 40 FAQs 1, 2, 5 and 6 on eligibility, timing and records")
FA = (PORTAL + "how-to-file-itr2-form", "ITR-2 manual, Schedule FA and tax credits")
FORMS = (PORTAL + "individual/return-applicable-0", "Returns for non-resident individuals for AY 2026–27")


def sources(*extra):
    refs = [(TRANSITION, "Income Tax Department transition FAQs 9.1–9.5 and 9.11 on residence and prior years"), *extra]
    return (
        "/ Official sources", "Which rules apply?",
        "<p>For income from 1 April 2026, see the Income-tax Act, 2025, sections 5 and 6, including subsections "
        "6(2)–(8), 6(13) and 6(14). For earlier years see the Income-tax Act, 1961, sections 5 and 6, including "
        "section 6(6). Use the return instructions for the year being filed.</p>"
        "<ul>" + "".join(f'<li><a href="{url}">{label}</a></li>' for url, label in refs) + "</ul>",
    )


HISTORY = (
    "<p>First establish that you are resident for the year. Then check the two history tests for resident but "
    "not ordinarily resident (RNOR) status. <strong>Either one is enough.</strong></p>"
    "<ul><li>You were non-resident in at least nine of the preceding ten years.</li>"
    "<li>You were in India for a combined 729 days or fewer in the preceding seven years.</li></ul>"
    "<p>Exclude the current year from both counts. Separate RNOR rules cover qualifying higher-income visitors "
    "who become resident with 120–181 days and Indian citizens who are deemed resident.</p>"
)
SCOPE = (
    "<p><strong>Non-resident (NR).</strong> Check income received or deemed received in India and income that arises "
    "or is deemed to arise here. Check the source and first receipt separately.</p>"
    "<p><strong>RNOR.</strong> The same checks apply. Also include foreign income from a business controlled in India "
    "or a profession set up in India. An overseas bank account alone cannot establish the tax result.</p>"
    "<p><strong>Resident and ordinarily resident (ROR).</strong> Worldwide income comes within the Indian tax base. "
    "Check exemptions, the applicable treaty and foreign tax credit separately.</p>"
)
BANK = (
    "/ Banking", "When should the bank be told?",
    "<p>Banking follows FEMA residence rules. The RBI calls for immediate NRE account redesignation or transfer to "
    "a Resident Foreign Currency (RFC) account on return for employment or a change to resident status. "
    "Discuss NRO balances and the terms of any FCNR(B) deposits with the bank at the same time. "
    f'<a href="{OTHER["bank"][0]}.html">Check the account options</a> without waiting for the year-end tax calculation.</p>',
)
FA_Q = ("Do I need Schedule FA while RNOR?",
        "The ITR-2 instructions for AY 2026–27 exclude non-residents and RNOR individuals from Schedule FA. Check taxable income separately and use the instructions for the relevant year.")
DURATION_Q = ("Does everyone get three RNOR years after moving back?",
              "No. Check residence first, then apply the rolling history tests and any special rules each year. Someone can be ordinarily resident in the first year back.")
RESET_Q = ("Did the new Act restart the seven-year count?",
           "No. Earlier years still count. For tax year 2026–27, the seven preceding years run from 1 April 2019 through 31 March 2026.")
RECEIPT_Q = ("Does moving old savings to India create new income?",
             "A transfer of your own previously received savings generally does not create fresh income. Keep statements showing the original receipt, the later transfer and any separate interest or gains.")


def build_rnor():
    guide(
        RNOR, description="Check RNOR status year by year. See when 729 or 730 days changes the result, how nine prior non-resident years count and which income to review.",
        keywords="RNOR status India, RNOR conditions, 729 days, how many years RNOR",
        heading="RNOR status in India <em>How many years does it last?</em>",
        lead="There is no fixed RNOR period after returning to India. The answer can change from one April to the next as a year drops out of your travel history.",
        intro=("/ Section 6(13)", "Which years count?", HISTORY),
        task="How to count the years for 2026–27",
        steps=[("Check the current year", "Count stays from 1 April 2026 to 31 March 2027. Establish whether you are resident and whether a special visitor or deemed residence rule applies."),
               ("Total seven years of days", "Add the days in India from 1 April 2019 to 31 March 2026. Include short trips. Save a year-by-year breakdown."),
               ("Check ten status decisions", "For each year from 1 April 2016 to 31 March 2026 record NR, RNOR or ROR. Count only NR years towards the nine-year test.")],
        sections=[("/ Worked examples", "Does one extra day change your status?",
                   "<p>Assume each person is already resident and neither special RNOR rule applies.</p>"
                   "<ul><li><strong>Eight NR years and 729 days.</strong> The seven-year test is met. The result is RNOR.</li>"
                   "<li><strong>Eight NR years and 730 days.</strong> Neither history test is met. The result is ROR.</li>"
                   "<li><strong>Nine NR years and 730 days.</strong> The ten-year test is met. The result is RNOR.</li></ul>"
                   "<p>For 2027–28, remove the days from 2019–20 and add the days from 2026–27. "
                   "For example, 729 days less 20 days in the outgoing year plus 200 in the new year gives 909. "
                   "The day test now fails, so recalculate the ten-year test too.</p>"),
                  ("/ Income", "What can India tax during RNOR?", SCOPE), sources(FA)],
        faqs=[DURATION_Q, RESET_Q, ("Does a prior RNOR year count as non-resident?", "No. RNOR is a resident status. Only a non-resident year counts towards the nine years."), FA_Q],
    )


def build_status():
    guide(
        STATUS, description="Compare a visit with a move back to India under section 6. Check the 182-day and 60/365-day tests, the ₹15 lakh threshold and deemed residence.",
        keywords="NRI residential status India, section 6, 120 days, India day count",
        heading="Visit or move back? <em>Count your days in India.</em>",
        lead="Someone moving back to India can be resident with fewer than 182 days here. The purpose of the stay and the preceding four years can change the result.",
        intro=("/ January 2027 example", "Same 90 days, different results",
               "<p>Two Indian citizens spend 1 January to 31 March 2027 in India, with no other visits that tax year. Each spent 400 days here in the preceding four years. Each has ₹12 lakh of total income after excluding foreign-source income as defined in section 6.</p>"
               "<p><strong>Moving back permanently.</strong> With no exception applicable, 90 days meets the 60-day threshold and 400 meets the 365-day threshold. The returnee is resident. Check RNOR next.</p>"
               "<p><strong>Visiting from abroad.</strong> For a qualifying visitor at this income level the 60-day test falls away. With 90 days the visitor is non-resident.</p>"),
        task="How to check individual tax residence",
        steps=[("Apply the ordinary tests", "Count all stays in the April–March year. Residence arises at 182 days, or normally at 60 days plus at least 365 days in the preceding four years combined."),
               ("Check the purpose of travel", "Review the visitor rule and the separate exception for Indian citizens leaving for overseas employment or as crew of an Indian ship. The latter exception removes the 60-day test."),
               ("Review special cases", "Check citizenship, the statutory income threshold and liability to tax abroad. Once resident, test for RNOR before assuming worldwide taxation.")],
        sections=[("/ Visits", "When does 120 days matter?",
                   "<p>For an Indian citizen or person of Indian origin living abroad who comes on a visit, check total income excluding income from foreign sources under section 6(14). "
                   "The definition carves out income from a business controlled in India or a profession set up here, and income deemed to arise in India.</p>"
                   "<p>At exactly ₹15 lakh the higher-income visitor rule does not apply. Above ₹15 lakh, 120 days replaces 60 and the preceding four years must still total at least 365 days. The independent 182-day test remains.</p>"),
                  ("/ Deemed residence", "What if neither day test applies?",
                   "<p>For an Indian citizen above the same income threshold who is not already resident, check whether any other country or territory makes that person liable to tax by reason of residence, domicile or a similar criterion. "
                   "If none does, deemed residence can apply under section 6(7), giving RNOR status. A zero tax bill alone does not answer this question.</p>"),
                  ("/ Next test", "Resident for the year?", HISTORY), sources(FORMS)],
        faqs=[("Does 120 days alone make a visitor resident?", "No. The special visitor test also requires the income threshold and at least 365 days in the preceding four years. Check deemed residence separately."),
              ("Does an overseas passport decide Indian residence?", "No. Days, purpose and the precise statutory category matter. The deemed residence rule concerns Indian citizens."), RESET_Q, DURATION_Q],
    )


def build_move():
    guide(
        MOVE, description="Returning to India with a 401(k), NRE deposits or overseas property? Check RNOR history, first receipt, Form 40, banking changes and reporting dates.",
        keywords="returning NRI, RNOR, 401(k), NRE conversion, foreign property, Form 40",
        heading="Returning to India <em>What should you check first?</em>",
        lead="Keep separate dates for your move, the first receipt of income and any later transfer to India. RNOR status alone cannot settle the tax on a pension withdrawal or property sale.",
        intro=("/ Bank records", "Two credits to an Indian account",
               "<p><strong>Old savings.</strong> A salary payment reached your overseas account in an earlier year. Moving those savings to India later generally creates no fresh income. Preserve the original credit and both sides of the transfer.</p>"
               "<p><strong>Direct payment.</strong> A pension provider pays into your Indian account for the first time. Check whether income was first received in India, the nature of the payment and the treaty. A foreign payer alone does not establish an exemption.</p>"),
        task="Records to assemble for the move",
        steps=[("Before moving", "Reconstruct travel dates and prior tax residence. Download brokerage statements, pension plan terms, contribution history, property purchase documents and foreign returns."),
               ("On the move", "Save employment start dates, the bank’s response on account redesignation and records of where work was performed. Update investment account records separately."),
               ("Before a sale or withdrawal", "Document the proposed date, legal owner, acquisition cost, accrued income, payment destination and taxes withheld. Check the rules in both countries before committing.")],
        sections=[BANK,
                  ("/ Retirement accounts", "Does a 401(k) withdrawal or IRA conversion qualify for relief?",
                   "<p>Identify the plan, where you lived when it was opened, and how the foreign country taxes contributions, earnings and withdrawals. "
                   "A distribution and a conversion can have different consequences. Obtain a review of both countries’ rules and any treaty provision before choosing either.</p>"
                   "<p>For a qualifying retirement account in a notified country, section 158 and Form 40 may allow a qualifying resident to defer Indian taxation of account income until withdrawal or redemption. "
                   "The option has conditions and continuing effects. The department’s FAQ 5 gives the applicable return due date under section 263(1)(c) as the filing deadline. Check prior Form 10EE elections too.</p>"),
                  ("/ Overseas property", "What if the sale happens during RNOR?",
                   "<p>Establish residence for the sale year. Trace the transfer date, settlement statement and first receipt of the proceeds. Separate rent, the gain and any later remittance. Check foreign tax, Indian source and receipt rules, and treaty relief separately.</p>"),
                  ("/ Return filing", "Which year needs attention?",
                   f'<p>Recheck <a href="{RNOR}.html">RNOR each year</a>. For an earlier foreign account omission, use the residence status and return instructions for that earlier year. Keep account statements even if a foreign asset schedule was unnecessary.</p>'),
                  sources(RBI, RETIREMENT, FA)],
        faqs=[DURATION_Q, RECEIPT_Q, ("Can I keep an NRE account until RNOR ends?", "RNOR does not set the bank deadline. Check FEMA residence and contact the bank immediately on return for employment or change to resident status."), FA_Q],
    )


def build_tax():
    guide(
        TAX, description="Check Indian tax residence, income received in India, TDS on rent and investments, treaty records and which return to use for AY 2026–27.",
        keywords="NRI taxation India, residential status, TDS refund, DTAA, ITR-2, ITR-3",
        heading="NRI taxation in India <em>Which income belongs in the return?</em>",
        lead="Start with the year in which the income arose, where you were resident and where you first received it. Then compare the tax due with what was withheld.",
        intro=("/ Scope of income", "How do NR, RNOR and ROR differ?", SCOPE +
               f'<p>For a family transfer, check <a href="{GIFT}.html">who gave the money and who received it</a>. '
               f'For a property sale, see the <a href="{CONSULT}.html">NRI tax consultation checklist and Gujarat property records</a> '
               'from Bharat Quantum Prospera, founded by <a href="durgesh.html">CA Durgesh Chavda</a>.</p>'),
        task="How to prepare a year-by-year tax summary",
        steps=[("Identify the year", "For FY 2025–26 use AY 2026–27 and the 1961 Act. For income from 1 April 2026 to 31 March 2027 use tax year 2026–27 under the 2025 Act."),
               ("List income and credits", "Separate rent, interest, dividends, gains and salary. Match each payment to the underlying contract, first bank credit and withholding certificate."),
               ("Check the return", "Compare AIS, Form 26AS and tax payments with the calculation. Check filing obligations even if TDS covers the balance. Save the acknowledgement and verification record.")],
        sections=[("/ Residence", "How does a permanent move affect the calculation?",
                   f'<p>Count the days and check the <a href="{STATUS}.html">visitor and deemed residence rules</a> first. Moving back permanently can bring the ordinary 60-day and 365-day test into play. '
                   f'If resident, apply the <a href="{RNOR}.html">RNOR history tests</a> for that year. Recheck them before relying on any assumption about overseas gains.</p>'),
                  ("/ Evidence", "Which records matter for rent, salary and investments?",
                   "<ul><li><strong>Indian property.</strong> Keep the lease, rent receipts and tenant TDS certificate. For a sale, retain both deeds, costs, payment dates and buyer withholding records.</li>"
                   "<li><strong>Salary.</strong> Reconcile work locations and payroll dates. The employer’s address alone cannot determine the tax treatment.</li>"
                   "<li><strong>Shares and funds.</strong> Separate dividends from sale proceeds. Record the security, purchase date, disposal date, cost and tax withheld.</li></ul>"),
                  ("/ Treaty relief", "What if two countries tax the payment?",
                   "<p>Check residence under the relevant double taxation avoidance agreement (DTAA), then identify the article for that particular income. Keep the tax residence certificate, foreign assessment, withholding evidence and proof of payment. Check the applicable forms and deadlines for any relief.</p>"),
                  ("/ Filing", "Which Indian return applies for AY 2026–27?",
                   "<p>For a non-resident individual without business or professional income, check ITR-2. If business or professional income is present, check ITR-3. Use the form instructions for the relevant year.</p>"
                   '<p>For example, if verified TDS is ₹45,000 and total liability including fees and interest is ₹36,000, the potential excess is ₹9,000 before other adjustments. '
                   '<a href="nri-missed-itr-deadline-what-to-do-india.html">Check the filing and refund options</a> if the deadline has passed.</p>'),
                  BANK, sources(FORMS, FA, RBI)],
        faqs=[("Does deduction of TDS settle the final tax?", "The deduction is a credit. The annual calculation may show a balance due or an excess, subject to credit verification and other adjustments."),
              RECEIPT_Q, DURATION_Q, FA_Q],
    )


if __name__ == "__main__":
    for build in (build_tax, build_status, build_move, build_rnor):
        build()
