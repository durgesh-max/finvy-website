"""Two related employee share guides. Keep the tax return and scheme questions separate."""
from build_lib import page, write_page
from fastds_corrections import FAQ, SUPP, PAY, RETURNS, FTC, NOV, FORM3

RSU = "rsu-taxation-india-us-stocks-vesting-perquisite-capital-gains-schedule-fa-2026"
FAST = "fast-ds-rsu-espp-us-shares-401k-which-category"
TITLES = {
    RSU: "RSU taxation in India for US stocks | Form 16, sales and Schedule FA",
    FAST: "FAST-DS for RSUs, ESPP and 401(k) | Category and filing checks",
}
FA = "do-i-need-to-report-foreign-assets-itr-schedule-fa-who-must-file-penalty-2026"
CREDIT = "form-67-foreign-tax-credit-india-2026"
STOCKS = "us-stocks-bought-from-india-not-in-schedule-fa-fast-ds-vested-indmoney"
FINANCE = "https://egazette.gov.in/WriteReadData/2026/271439.pdf"
NEW_ACT = "https://www.incometaxindia.gov.in/documents/d/guest/income_tax_act_2025_as_amended_by_fa_act_2026-pdf"
OLD_COST = "https://wmstatic-prd.incometaxindia.gov.in/documents/20117/42998/Section-49_2025-11-01_09-43-44_bec3e9_en.pdf/931fee16-c2f7-ba69-dcd4-339903695a72?t=1774081077941&amp;version=1.0"
PORTAL = "https://www.incometax.gov.in/iec/foportal/"
FORM = PORTAL + "newdownloads/form1%20of%20fast%20ds"
RET_FAQ = PORTAL + "help/all-topics/e-filing-services/%20income%20tax%20returns-faq"
ITR = PORTAL + "help/individual/return-applicable-1"
MANUAL = PORTAL + "help/all-topics/e-filing-services/file-itr-2-online/itr-2-UM"
SCHEDULE = PORTAL + "sites/default/files/2026-04/Notification%20No.46_2026.pdf#page=27"

REPORT = (
    "/ AY 2026-27", "My employer included the shares in Form 16. What else should I check?",
    f'<p><strong>Residence.</strong> Check Indian tax residence for FY 2025-26. The <a href="{MANUAL}">ITR-2 manual, section 3.21</a>, excludes non-residents and residents who are not ordinarily resident from Schedule FA. Review any taxable salary or other income separately.</p>'
    f'<p><strong>Foreign holdings.</strong> For a resident and ordinarily resident individual, review the period from 1 January to 31 December 2025. In <a href="{SCHEDULE}">Schedule FA</a>, check a foreign custodial account under A2 and shares held at any time under A3. A sale before year-end can leave a zero closing value even though the shares were held during the year.</p>'
    '<p><strong>Income.</strong> Reconcile salary, dividends and sales for 1 April 2025 to 31 March 2026. For example, a first share delivery in February 2026 falls outside the 2025 holdings period. Still check the salary and any sale in the FY 2025-26 return. Keep statements for both periods.</p>'
)
REVISION = (
    "/ Return correction", "What if I filed ITR-1 or left Schedule FA blank?",
    f'<p>The <a href="{ITR}">Department’s AY 2026-27 form guidance</a> excludes foreign assets and foreign-source income from ITR-1. Check ITR-2 for an individual without business or professional income and ITR-3 where that income exists. Confirm the applicable form and schedules before changing a return.</p>'
    f'<p>For an eligible original or belated return for AY 2026-27, <a href="{FINANCE}#page=31">section 139(5)</a> permits revision by 31 March 2027 or before completion of assessment, whichever comes first. For a revision after December, check the separate <a href="{FINANCE}#page=34">section 234-I fee</a>. See <a href="{RET_FAQ}">return FAQ 6</a>. If no return was filed, the year has closed or a formal notice has arrived, check the available procedure separately.</p>'
    f'<p>Revising a return does not reopen FAST-DS or establish immunity for earlier years. Check <a href="{RETURNS}.html">the available return routes</a> for each year. Do not assume ITR-U is available for a disclosure-only change.</p>'
)
COMMON = [
    (FA, "Schedule FA reporting periods"), (CREDIT, "Foreign tax credit records"),
    (STOCKS, "US share and broker records"), (FTC, "Foreign income and FAST-DS"),
]


def publish(slug, description, heading, lead, sections, task, steps, faqs, related):
    checklist = "".join(f"<li><strong>{name}.</strong> {text}</li>" for name, text in steps)
    other = FAST if slug == RSU else RSU
    html = page(
        slug=slug, title=TITLES[slug], description=description,
        keywords="RSU taxation India US stocks, Form 16, ESPP, 401(k), Schedule FA, FAST-DS",
        hero_kicker="/ Employee shares &middot; Updated 18 December 2026",
        hero_title_html=heading, hero_lead=lead,
        sections=[*sections, ("/ Records", task, f"<ol>{checklist}</ol>")],
        faqs=faqs, related=[(s + ".html", "Related", label)
                            for s, label in [(other, TITLES[other]), *COMMON, *related]],
        cta_headline="", cta_body="", educational=True,
        howto={"name": task, "description": description,
               "steps": [{"name": name, "text": text} for name, text in steps]},
    )
    html = html.replace('href="insights.html" class="back"', 'href="all-guides.html" class="back"')
    html = html.replace("Prepared with AI assistance for general information.",
                        "Prepared with AI assistance in research and drafting. General information only.")
    write_page(slug, html, newline="\n")


def payroll():
    publish(
        RSU, "Match US restricted stock units to Form 16, broker sales and Schedule FA. See how to check shares sold for tax, the cost of each share and dividends.",
        "RSU taxation in India <em>for US stocks</em>",
        "Under a share-settled restricted stock unit (RSU) plan, the employer’s transfer of shares can create salary income. If you later sell them, the gain or loss is measured separately. The fair market value already used to calculate the salary benefit generally becomes the cost of those shares. Check dividends and foreign holdings as separate entries.",
        [
            ("/ Worked example", "Why did only 14 of my 20 shares reach my account?",
             '<p>Suppose an employer transfers 20 shares free of charge under a share-settled award. Payroll uses a fair market value of ₹5,000 per share. The broker sells six shares at ₹5,050 each to fund payroll withholding. Ignore fees and currency movements for this example.</p>'
             '<ul><li><strong>Salary benefit.</strong> The gross award is 20 × ₹5,000, or ₹1,00,000. Match it to the payroll calculation and Form 16.</li>'
             '<li><strong>Broker sale.</strong> Six shares bring in ₹30,300. Their cost is ₹30,000, so the illustrative gain is ₹300. Match the actual tax deducted separately.</li>'
             '<li><strong>Shares retained.</strong> The remaining 14 shares have a combined cost of ₹70,000. Keep that figure with the lot for a future sale.</li></ul>'
             '<p>Some plans withhold units before delivery instead of selling shares through a broker. Look for a trade confirmation. A lower share count alone does not establish a sale.</p>'),
            ("/ Payroll", "Which value should I use for the shares?",
             '<p>Line up the grant, vesting, allotment or transfer and trade dates. Check the plan terms and the employer’s valuation. For an employee stock purchase plan (ESPP), also match the amount paid through salary deductions and the discount. The value of the shares and the taxable benefit can differ when the employee pays part of the price.</p>'
             f'<p>For FY 2025-26, see the Income-tax Act, 1961, sections 17(2)(vi) and <a href="{OLD_COST}">49(2AA)</a>. For tax year 2026-27, see the Income-tax Act, 2025, <a href="{NEW_ACT}#page=43">section 17(1)(d)</a> and <a href="{NEW_ACT}#page=139">section 73(1), table item 4</a>. For covered shares, check the fair market value used for the perquisite before using a broker’s cost figure.</p>'
             '<p>Cash-settled awards, changes of residence and work across countries require individual review. Keep the award agreement, work locations and travel dates.</p>'),
            ("/ Broker records", "What if I received a dividend or sold other shares?",
             '<p>Match each sale to the corresponding lot, quantity and cost. Retain trade dates, original currencies, conversion workings and expenses. Check the holding period and applicable tax rules for the date of sale before applying a rate.</p>'
             f'<p>Record gross dividends, foreign tax withheld and the amount received, including any automatic reinvestment. Check the applicable income schedules and <a href="{CREDIT}.html">foreign tax credit evidence</a>. A US deduction shown by the broker does not guarantee an equal Indian credit.</p>'),
            REPORT, REVISION,
        ],
        "How to reconcile an RSU award",
        [("Collect payroll evidence", "Keep the award statement, vesting and delivery records, valuation, payslips, Form 16 and any perquisite annexure."),
         ("Balance the shares", "Start with opening shares. Add deliveries and purchases, then subtract sales and transfers out. Explain the difference from the closing broker statement."),
         ("Compare the filed return", "Check the salary, capital gains, dividends, foreign tax relief and foreign asset schedules against the statements for the correct periods.")],
        [("Are US RSUs taxed twice on the same amount in India?", "For covered shares, the fair market value used for the salary benefit generally becomes the acquisition cost. A later sale measures the gain or loss against that cost."),
         ("Is a sell-to-cover trade reportable even if I received no cash?", "Check the broker trade separately. Using proceeds for payroll withholding does not remove the need to work out the sale result."),
         ("What if I still own all my shares?", "Check payroll income, dividends and the applicable foreign asset schedule even if there is no sale."),
         ("Does Form 16 cover Schedule FA?", "No. Compare the filed return with the custodian statement and share records for the applicable calendar year.")],
        [("esop-vs-rsu-vs-phantom-stock-india-us", "Employee award types"),
         ("esop-perquisite-tax-calculator", "ESOP calculation example"),
         ("expat-tax-india-foreign-employee-residency-rnor-salary-pf-dtaa-2026", "Cross-border work and residence"),
         ("foreign-company-india-advisor-market-research-entity-due-diligence-m-and-a-joint-venture-2026", "Foreign employers in India")],
    )


def scheme():
    publish(
        FAST, "Check how RSUs, ESPP shares or a 401(k) were acquired, which income was reported and what to do if you find an omission after FAST-DS Form 2.",
        "FAST-DS for RSUs, ESPP shares <em>and a 401(k)</em>",
        "A Form 16 entry alone cannot establish a FAST-DS category. Check each year’s residence, how the asset was acquired, the income reported in the filed return and what was omitted. Review dividends and sales separately. The published Form 1 deadline is 31 December 2026.",
        [
            ("/ First comparison", "Was the asset missing, the income missing, or both?",
             f'<p><strong>Employee shares.</strong> Compare the <a href="{RSU}.html">share delivery and payroll records</a> with the actual return. Identify shares acquired for free, purchases funded through payroll, broker sales and any cash dividends. If the salary was included, check whether the asset and its later income were reported too. For example, a dividend reinvested in another share may appear only in the brokerage records.</p>'
             '<p><strong>401(k) or IRA.</strong> Reconstruct the balance before returning to India, employee and employer contributions, rollovers, growth and withdrawals. Separate periods of non-residence from later years. Review any retirement-income election and the asset reporting obligation independently.</p>'
             f'<p><strong>Eligibility.</strong> Check the original return filing date, omissions, residence and any proceedings under <a href="{FINANCE}#page=72">Finance Act 2026, sections 131–133 and 140</a>. The <a href="{FORM}">Form 1 FAQs 2–5</a> explain the conditions, exclusions and filing window. An advisory email alone does not determine eligibility.</p>'),
            ("/ Categories", "When can Category B be considered?",
             f'<p>Under <a href="{FINANCE}#page=73">section 133, table item 2</a>, check whether the omitted foreign asset came from income offered to tax in India or qualifying foreign income arising during non-residence. Confirm the relevant return omission and scheme valuation. The aggregate ceiling is ₹5 crore. <a href="{NOV}#page=9">CBDT FAQs 82–83</a> describe one ₹1 lakh fee across qualifying assets and years.</p>'
             f'<p><strong>Mixed funding.</strong> Under <a href="{NOV}#page=6">FAQs 70–71</a>, an asset bought partly with undisclosed income cannot use Category B. Check Category A eligibility for that asset. Separate eligible items in both categories can be included in a single Form 1.</p>'
             f'<p><strong>Unreported income.</strong> Check whether a dividend or sale gain was taxable in India and omitted. Category A covers eligible undisclosed foreign income or assets up to a combined ₹1 crore, with 30% tax plus an equal amount. <a href="{NOV}#page=10">FAQ 87</a> excludes foreign tax credit within the scheme. Reconcile reinvested income to the asset it funded before calculating any amounts.</p>'),
            ("/ Filing status", "What if I find another share account after Form 1?",
             f'<p><strong>Before Form 2.</strong> Check the current portal status. <a href="{NOV}#page=9">FAQs 84–86</a> describe replacement before Form 2 and fresh filing after rejection, subject to the filing window. A replacement supersedes the earlier declaration, so check all schedules together.</p>'
             '<p><strong>Form 2 accepted the declaration.</strong> No further Form 1 is available for the missed item. Record the omission and review the relevant returns and any notices separately.</p>'
             f'<p><strong>After 31 December 2026.</strong> The published deadline for a new declaration will have passed. For a timely filing, retain Form 1, track the Form 2 issue and receipt dates, and <a href="{PAY}.html">check the payment timetable</a>. The <a href="{FORM3}">Form 3 manual</a> allows one submission per PAN after full payment including any interest. Reconcile the receipts first, then keep the e-verification acknowledgement and subsequent Form 4 order.</p>'),
            REVISION,
        ],
        "How to prepare the employee share records",
        [("Map each year", "Record residence, work locations, return type, filing date and the asset schedules actually submitted."),
         ("Trace each acquisition", "Match payroll, plan statements and bank or brokerage entries. Flag unexplained funding, reinvestments and missing valuation records."),
         ("Separate unresolved items", "List unreported holdings, income, any Form 1 submission and outstanding notices. Keep personal records private for individual review.")],
        [("Are shares taxed through payroll automatically Category B?", "No. Verify the source, income offered to tax, omitted disclosure, relevant years, valuation and scheme eligibility."),
         ("Is a 401(k) automatically covered because it was opened abroad?", "No. Check when and how the balance arose, residence in each year, later contributions and the returns actually filed."),
         ("Can I add a missed RSU account after Form 2 accepts Form 1?", "No. CBDT FAQ 84 bars a further Form 1 after acceptance. Review the omitted item separately."),
         ("Does the AY 2026-27 revised return window extend FAST-DS?", "No. A revised return has its own eligibility and deadline. It does not extend the published 31 December 2026 Form 1 cutoff.")],
        [(FAQ, "FAST-DS eligibility and forms"), (SUPP, "November CBDT clarifications"),
         ("form-40-foreign-retirement-account-401k-ira-uk-pension-rrsp-super-defer-tax-india", "Foreign retirement accounts"),
         ("espp-tax-india-employee-stock-purchase-plan-perquisite-discount-capital-gains-24-months-schedule-fa-form-67-2026", "Employee stock purchase plans"),
         ("fast-ds-2026-eligibility-checker", "Preliminary eligibility questions"),
         ("fast-ds-2026-filing-help-chartered-accountant", "Declaration preparation")],
    )


def build(slug):
    {RSU: payroll, FAST: scheme}[slug]()


if __name__ == "__main__":
    for slug in TITLES:
        build(slug)
