"""Cross-border employment guides for the tax year starting 1 April 2026."""
from build_lib import page, write_page

NRI = "nri-salary-taxable-in-india-remote-work-indian-employer-tds-2026"
MOVE = "can-nri-work-in-india-fema-resident-on-arrival-tax-day-count-remote-work-oci-2026"
REMOTE = "working-remotely-from-india-for-foreign-company-tax-2026-employee-salary-no-tds-advance-tax-form-44-foreign-tax-credit-contractor-44ada-gst-lut"
PAY = "salary-from-foreign-employer-while-living-in-india-tax-2026-remote-employee-advance-tax-no-tds-foreign-tax-credit-rsu-schedule-fa"
TITLES = {
    NRI: "Is NRI salary taxable in India? Workdays and bank credits",
    MOVE: "Can an NRI work in India? Visits, OCI, tax and bank accounts",
    REMOTE: "Working remotely from India for a foreign company | Tax and GST",
    PAY: "Foreign salary in India | No TDS, advance tax and Form 44",
}
ACT = "https://www.incometaxindia.gov.in/documents/d/guest/income_tax_act_2025_as_amended_by_fa_act_2026-pdf"
LAW = (
    f'<li><a href="{ACT}#page=27">Income-tax Act, 2025</a>, sections 5, 6 and 9(3) on receipt, residence and salary earned in India.</li>'
    f'<li><a href="{ACT}#page=619">Section 11 and Schedule IV, item 3</a> on certain employees of foreign enterprises.</li>'
    '<li><a href="https://www.irs.gov/pub/irs-trty/india.pdf#page=35">India–US income tax treaty</a>, Articles 4 and 16 on treaty residence and employment.</li>'
)
PAYROLL = (
    f'<li><a href="{ACT}#page=465">Section 392</a> on salary deductions and <a href="{ACT}#page=509">sections 403–408</a> on advance tax.</li>'
    '<li><a href="https://www.incometax.gov.in/iec/foportal/sites/default/files/2026-03/En-Notified-IT-Rules-2026-20-03-2026.pdf#page=55">Income-tax Rules, 2026, rule 76</a> and the '
    '<a href="https://www.incometaxindia.gov.in/documents/d/guest/fn-44">department’s guidance on Forms 44 and 45</a>.</li>'
)
VISIT = (
    "<p>For an employee who is a US treaty resident working temporarily in India, Article 16(2) can reserve taxation of ordinary employment pay to the US. "
    "All three conditions must hold.</p>"
    "<ol><li>Presence in India totals <strong>183 days or fewer</strong> in the relevant taxable year. Include days off spent in India.</li>"
    "<li>The employer paying the salary, or on whose behalf it is paid, is not resident in India.</li>"
    "<li>No Indian permanent establishment, fixed base, trade or business of that employer bears the pay.</li></ol>"
    "<p>Ask payroll which entity ultimately bears the salary cost. A US payslip alone cannot establish the third condition. "
    "Other treaties can use different periods and tests.</p>"
)
SHORT = (
    "<p>India also has a separate domestic exclusion under Schedule IV, item 3. It covers an employee of a foreign enterprise who is <strong>not an Indian citizen</strong> if the stay totals at most 90 days in the tax year, the enterprise has no trade or business in India and the pay is not deductible against its income chargeable in India. Check all conditions separately from treaty relief.</p>"
)
BANK = "nri-nre-nro-conversion-returning-india-2026.html"
ADVANCE = "advance-tax-q3-december-15-shortfall-234c-interest-urgent-india.html"
EXPORT = "gst-on-export-of-services-lut-without-lut-invoice-format-refund-freelancer-startup-2026.html"


CHECKLISTS = {
    NRI: ("How to document a cross-border salary payment", [
        ("Mark the earning period", "Match the payslip to the actual duty dates, country and leave records."),
        ("Trace the deposit", "Record who paid, where the salary first became available and when you moved it."),
        ("Check relief", "Match the residence certificate, employer confirmation and cost records to the applicable treaty."),
    ]),
    MOVE: ("How to prepare for a job in India", [
        ("Check the role", "Record the joining date and obtain any activity-specific permission before starting."),
        ("Update the bank", "Explain the purpose of the move and request written account instructions."),
        ("Prepare for payroll", "Give payroll the work location, travel dates and prior salary details relevant to the year."),
    ]),
    REMOTE: ("How to document a change from employee to contractor", [
        ("Close the payroll period", "Retain the last payslip, settlement and withholding records."),
        ("Record the change", "Document the new scope, working arrangements, start date and client entity."),
        ("Check the first invoice", "Verify GST status, the recipient, payment terms and the evidence needed for any export treatment."),
    ]),
    PAY: ("How to reconcile overseas pay for the March instalment", [
        ("Rebuild gross income", "Add year-to-date salary and expected pay through March, including taxable benefits."),
        ("Verify deductions", "Match Indian tax deducted to payroll records. List any foreign tax separately for review."),
        ("Reconcile payments", "Compare the revised advance tax estimate with earlier payments and check interest separately."),
    ]),
}


def render(slug, heading, description, lead, sections, sources, faqs, extra):
    related = [(s + ".html", "Employment", title) for s, title in TITLES.items() if s != slug]
    name, steps = CHECKLISTS[slug]
    checklist = "<ol>" + "".join(f"<li><strong>{label}.</strong> {text}</li>" for label, text in steps) + "</ol>"
    sections = sections + [("/ Checklist", name, checklist)]
    howto = {"name": name, "description": description,
             "steps": [{"name": label, "text": text} for label, text in steps]}
    html = page(
        slug=slug, title=TITLES[slug], description=description, keywords=TITLES[slug],
        hero_kicker="/ Cross-border work &middot; Tax year 2026–27 &middot; Updated 17 December 2026",
        hero_title_html=heading, hero_lead=lead,
        sections=sections + [("/ Official sources", "Rules and guidance", "<ul>" + LAW + sources + "</ul>")],
        faqs=faqs, related=related + extra, cta_headline="", cta_body="", educational=True, howto=howto,
    )
    html = html.replace('href="insights.html" class="back"', 'href="all-guides.html" class="back"')
    html = html.replace("Prepared with AI assistance for general information.",
                        "Prepared with AI assistance in research and drafting. General information only.")
    write_page(slug, html, newline="\n")


def write_nri():
    render(
        NRI, "Is NRI salary taxable <em>in India?</em>",
        "Compare work abroad, a direct salary credit to India and a later transfer of savings. Check the India–US treaty before counting remote workdays.",
        "India can tax a non-resident’s salary for duties performed in India. Income received or deemed received here can also be taxable. For work abroad, trace the first payment. A later transfer of savings and a direct payroll deposit raise different questions.",
        [
            ("/ Bank records", "Where did you first receive the salary?",
             "<p><strong>Paid abroad, then transferred.</strong> An employee works in Dubai, receives salary in a UAE account and later sends savings to India. The transfer does not create a second salary payment. Retain both bank statements and the original payslip.</p>"
             "<p><strong>Payroll pays directly into India.</strong> Check the contract, payment instructions and when the money first came under the employee’s control. Section 5(2) covers receipt in India as well as Indian accrual. Review the applicable treaty before drawing a conclusion from the bank entry.</p>"
             "<p><strong>Seafarers.</strong> CBDT Circular 13/2017, corrected by Circular 17/2017, addresses a non-resident seafarer’s service outside India on a foreign-going ship under an Indian or foreign flag. An NRE account credit alone does not bring that salary into Indian income. Its scope is narrow. Other workers need their own receipt analysis.</p>"),
            ("/ Work location", "What if the employer is Indian?",
             "<p>For ordinary private employment, the company’s address alone does not decide where salary is earned. Map duties to the countries where they were performed. Include contractual rest or leave periods preceded and followed by Indian service when applying section 9(3). Government pay to Indian citizens serving abroad has a separate rule.</p>"
             "<p>Keep the assignment letter, work calendar and tax deductions alongside the payment trail. If the year includes a move, determine Indian residence again for that year.</p>"),
            ("/ Visits", "Does a short working visit trigger Indian tax?", VISIT + SHORT),
            ("/ Example", "A 28-day visit with ten workdays",
             "<p>Record 28 days for the presence test and identify the ten workdays for salary analysis. Keep leave dates separately. If an Indian branch bears the pay, the visit length alone cannot secure Article 16(2) relief. Review any other available relief before allocating taxable salary.</p>"),
        ],
        '<li><a href="https://www.incometaxindia.gov.in/documents/d/guest/circular132017-pdf#page=1">CBDT Circular 13/2017</a> and <a href="https://www.incometaxindia.gov.in/documents/d/guest/circular17_2017-pdf#page=1">corrigendum 17/2017</a> on non-resident seafarers.</li>',
        [
            ("Is all NRI salary exempt under one section?", "No. Section 5 defines the scope of income, section 9(3) deals with salary earned in India and specific exclusions or treaty provisions may then apply."),
            ("Does an NRE credit by itself settle my salary tax?", "No. Keep evidence of where services were performed and when and where salary was first received."),
            ("Does the 183-day test count only working days?", "No. Article 16(2) of the India–US treaty measures presence. Keep a separate record of working days and leave."),
        ],
        [(BANK, "Banking", "Account changes on returning to India"),
         ("nri-status-for-seafarers-merchant-navy-2026-182-day-rule-cdc-eligible-voyage-rule-8-salary-nre-account-not-taxable-itr.html", "Maritime work", "Seafarer residence and voyage records")],
    )


def write_move():
    render(
        MOVE, "Can an NRI <em>work in India?</em>",
        "Returning for a job or working during a visit? Compare OCI permissions, tax residence, the 90-day exclusion and bank account changes.",
        "An Indian citizen living abroad can take a job in India. For an OCI cardholder, check the activity and any permission needed. A permanent return and a short working visit can have different consequences for banking and tax.",
        [
            ("/ Before you start", "A job in India or a visit?",
             f'<p><strong>Returning for employment.</strong> Tell the bank when the move takes effect. RBI requires prompt redesignation of NRE accounts or transfer to an eligible resident foreign currency account on return for employment. Review NRO status and FCNR(B) deposit instructions separately. See the <a href="{BANK}">returning resident banking checklist</a>.</p>'
             "<p><strong>Temporary visit.</strong> Keep the employer’s remote-work permission, dates, duties and intended return date. Check the purpose and expected duration with the bank. The income-tax day count alone cannot settle account status.</p>"
             "<p><strong>OCI cardholders.</strong> Check the Ministry of Home Affairs list before undertaking activities such as research, journalism or employment in a foreign diplomatic mission in India. These activities require prior permission.</p>"),
            ("/ Tax residence", "Which days count?",
             "<p>For 1 April 2026 to 31 March 2027, the ordinary tests are at least 182 days in India, or at least 60 days plus 365 days in the preceding four years. Count all trips.</p>"
             "<p>For an Indian citizen or person of Indian origin living abroad who comes on a visit, the second test generally drops out. If total income excluding foreign-source income exceeds ₹15 lakh, use 120 days in place of 60 and still check the prior 365 days. Establish whether the trip was genuinely a visit.</p>"
             "<p>Section 6(7) also covers certain Indian citizens above that income threshold who are not liable to tax elsewhere by residence, domicile or a similar criterion. A zero tax bill alone cannot establish this. If resident, check ordinary residence separately under section 6(13).</p>"),
            ("/ Salary", "Can a visitor qualify for relief?",
             "<p>Work done in India generally gives rise to Indian-source salary, including for someone who remains non-resident.</p>" + SHORT +
             f'<p>For US treaty residents, review the <a href="{NRI}.html">three employment conditions in Article 16</a>. The 183-day treaty test serves a different purpose from the 182-day residence test.</p>'),
            ("/ Records", "What to gather before the first payslip",
             "<p>Keep travel history for the current and preceding ten tax years, the employment or secondment letter, OCI and permission records if applicable, foreign residence evidence, and the bank’s confirmation of account changes. Ask payroll to confirm work location and salary cost allocation.</p>"),
        ],
        '<li><a href="https://www.rbi.org.in/commonman/english/scripts/FAQs.aspx?Id=3">RBI account FAQ</a>, change in residential status.</li>'
        '<li><a href="https://ociservices.gov.in/onlineOCI/faq">Ministry of Home Affairs OCI FAQs</a> on permitted activities.</li>',
        [
            ("Should I wait 182 days to notify my bank after returning for a job?", "No. Tell the bank when you return for employment. Income-tax residence and account redesignation follow separate rules."),
            ("Does RNOR status exempt pay for duties in India?", "RNOR status limits certain foreign income. It does not by itself exclude salary earned in India."),
            ("Does the 90-day employee exclusion cover Indian citizens?", "No. Schedule IV, item 3 requires a non-citizen employee of a foreign enterprise and several additional conditions."),
        ],
        [(BANK, "Banking", "NRE, NRO and FCNR(B) after a move"),
         ("person-resident-outside-india-under-fema-definition-section-2w-vs-person-resident-in-india-2v-182-days-preceding-year-intention-test-nri-returning-2026.html", "FEMA", "Residence under FEMA")],
    )


def write_remote():
    render(
        REMOTE, "Working remotely from India <em>for a foreign company</em>",
        "Compare salary and contractor fees, short US work visits and GST export conditions. See what to ask payroll before working from India.",
        "If you do your job from India, salary for that work is generally earned in India even when you are paid abroad. Short visits may qualify for relief. Independent contractors have separate income tax and GST questions.",
        [
            ("/ Work arrangement", "Are you an employee or a contractor?",
             f'<p><strong>Employee.</strong> Compare the offer letter with actual supervision, leave, benefits and payroll. Work in the course of employment falls outside GST under Schedule III. If Indian tax is missing from the payslip, <a href="{PAY}.html">check withholding and advance tax</a>.</p>'
             "<p><strong>Independent professional.</strong> Review who controls delivery, bears business risk and invoices the client. Keep the agreement, work orders, invoices and payment records. Check business or professional income rules, including eligibility before using a presumptive method.</p>"
             "<p><strong>Changing contracts.</strong> If employment ends in December and consulting begins in January, reconcile the final payslip and first invoice separately. A new contract label alone cannot establish that the relationship changed.</p>"),
            ("/ Short stays", "Can I work from India for a US employer for a few weeks?", VISIT +
             f'<p>Document travel dates and employer cost allocations. See <a href="{MOVE}.html">residence, OCI and the separate 90-day test</a> for other checks.</p>'),
            ("/ Contractors", "Does an overseas invoice qualify as a GST export?",
             "<p>Check all five conditions in section 2(6) of the IGST Act. The supplier must be in India, the recipient outside India and the place of supply outside India. Payment must be in convertible foreign exchange or Indian rupees where RBI permits. The parties must also satisfy the restriction on establishments of the same person.</p>"
             f'<p>Identify the actual recipient and the nature of the service before deciding the place of supply. Check registration and the <a href="{EXPORT}">letter of undertaking and refund process</a> separately. A payment in dollars alone cannot answer these questions.</p>'),
            ("/ Before travelling", "What to ask the overseas company",
             "<ul><li>Which legal entity employs me or signs the services agreement?</li><li>Who bears the cost of India workdays, including any intercompany recharge?</li><li>Where will payroll withhold tax and issue year-end statements?</li><li>Can I sign contracts or negotiate for the company from India? Has the company checked its own Indian tax exposure?</li></ul>"),
        ],
        PAYROLL +
        '<li><a href="https://gstcouncil.gov.in/sites/default/files/2024-06/cir-172-04-2022-cgst.pdf#page=4">CBIC Circular 172/04/2022-GST, CGST Schedule III, item 1</a> on employment.</li>'
        '<li><a href="https://www.gstcouncil.gov.in/sites/default/files/2024-06/circular-no-202-14-2023.pdf#page=1">CBIC Circular 202/14/2023-GST</a> on IGST Act section 2(6) and permitted rupee receipts.</li>',
        [
            ("Can a remote employee use a freelancer tax method on salary?", "Salary remains employment income. Assess any genuine professional receipts separately, including whether the activity qualifies for presumptive taxation."),
            ("Can my US employer keep paying my US account?", "The account alone cannot decide the Indian tax result. Confirm payroll, banking rules and permission to work from India before the arrangement starts."),
            ("Do I need a GST export invoice for employee salary?", "Services by an employee in the course of employment fall outside GST. Review independent work separately."),
        ],
        [(EXPORT, "GST", "Export of services and LUT"), (ADVANCE, "Tax", "After the December instalment")],
    )


def write_pay():
    render(
        PAY, "Foreign salary in India. <em>What if there is no TDS?</em>",
        "Check Indian payroll deductions, the March 2027 advance tax instalment and Form 44 for eligible foreign tax credit on overseas income.",
        "A payslip with no Indian tax deducted at source (TDS) does not settle the tax bill. Check where the work was done, ask payroll about Indian withholding and estimate the tax still payable. Foreign tax deducted from the same pay may need a separate refund or credit review.",
        [
            ("/ Payslip", "Reconcile gross pay before using the bank deposit.",
             f'<p>Match each gross payslip to the work calendar, bonus period, taxes withheld and net deposit. Separate India duties from overseas duties. For a temporary visit, start with the <a href="{NRI}.html">employment treaty tests</a>.</p>'
             "<p>Section 392 covers deductions from chargeable salary. Ask the employer for the Indian payroll calculation and proof of deductions. Keep equity grants, vesting, exercise, allotment and sale statements separately. A bank credit alone can miss non-cash pay.</p>"),
            ("/ Tax year 2026–27", "What if the December instalment was missed?",
             "<p>Check advance tax where the amount computed under sections 403–405 reaches ₹10,000. A resident aged 60 or more at any time in the tax year with no taxable business or professional income falls within the section 403(3) exception.</p>"
             "<p>Under the ordinary four-instalment schedule, cumulative targets are 15% by 15 June, 45% by 15 September, 75% by 15 December and 100% by <strong>15 March 2027</strong> for this year. Recalculate after a bonus or payroll change and check any earlier interest shortfall.</p>"
             f'<p>Suppose the annual advance tax estimate stayed at ₹80,000. The December target was ₹60,000. With ₹45,000 paid, the December gap was ₹15,000 and the total still outstanding was ₹35,000 before any interest. The ₹15,000 is already part of that ₹35,000. See the <a href="{ADVANCE}">December shortfall guide</a>.</p>'),
            ("/ Foreign tax", "Is foreign withholding eligible for Indian credit?",
             "<p>First check whether the other country could tax the salary under the treaty. Withholding on India work may need correction abroad. For an eligible Indian resident, rule 76 limits credit by source and country to the lower of Indian tax on the income and qualifying foreign tax. Ignore amounts above the treaty limit. Disputed tax has separate rules.</p>"
             "<p>Keep the foreign tax certificate or statement, proof of deduction or payment, the return and any later refund record. Match the same income across calendar years and India’s April–March tax year.</p>"),
            ("/ Form 44", "When is the foreign tax credit statement due?",
             "<p>For tax year 2026–27, if the return is furnished within section 263(1) or (4), rule 76(12) allows 12 months from year-end for Form 44 and supporting evidence, through <strong>31 March 2028</strong>. The income tax return has its own earlier deadline. For income included in an updated return, furnish the relevant documents no later than filing that return.</p>"
             "<p>For an individual, rule 76(16) requires verification of Form 44 by an accountant when foreign tax paid for the tax year reaches ₹1 lakh. Check the tax paid abroad, even if the available Indian credit is smaller.</p>"),
        ],
        PAYROLL,
        [
            ("Is the ₹10,000 advance tax threshold based on salary?", "It applies to the advance tax payable under the statutory calculation. Start with estimated taxable income and account for applicable deductions of tax."),
            ("Does a foreign payslip guarantee foreign tax credit?", "No. Check the source of income, treaty taxing rights, actual tax paid, evidence and credit limits."),
            ("Is 31 March 2028 the return deadline?", "No. This date concerns Form 44 and its evidence for tax year 2026–27 under rule 76(12), subject to the return filing conditions."),
        ],
        [(ADVANCE, "Tax", "Review a December advance tax shortfall")],
    )


if __name__ == "__main__":
    write_nri()
    write_move()
    write_remote()
    write_pay()
