"""Educational pages on overseas investment and annual reporting."""
from build_lib import page, write_page

APR = "form-odi-apr-annual-performance-report-india-2026"
FOUNDER = "fema-odi-us-entity-indian-founder"
REG = "https://www.rbi.org.in/Scripts/BS_FemaNotifications.aspx?Id=12380"
MD = "https://rbi.org.in/scripts/BS_ViewMasDirections.aspx?id=12710"
RULES = "https://rbi.org.in/Scripts/Bs_viewcontent.aspx?Id=5087"
LRS = "https://www.rbi.org.in/Scripts/BS_ViewMasDirections.aspx?id=10192"
US_SETUP = "how-to-register-llc-company-in-usa-from-india-odi-ein-form-5472-tax-2026.html"

AUDIT = (
    "<p>Start with the foreign entity’s audited financial statements. Regulation 10(4), "
    "Explanation (a), allows unaudited statements only if <strong>both</strong> conditions hold.</p>"
    "<ol><li>The Indian resident investor has <strong>no control</strong> over the foreign entity.</li>"
    "<li>The law where the entity is based does <strong>not require an audit</strong> of its books.</li></ol>"
    "<p>Even then, the Indian entity’s statutory auditor must certify the unaudited statements. "
    "Where statutory audit does not apply, a chartered accountant must certify them. "
    "RBI also requires a chartered accountant to certify the APR where statutory audit does not apply, "
    "including for resident individuals.</p>"
)
SOURCES = (
    f'<li><a href="{REG}">Overseas Investment Regulations, 2022</a>, regulations 9 to 12 '
    'on the designated bank, reporting, delay and restrictions.</li>'
    f'<li><a href="{MD}">RBI Master Direction on Overseas Investment</a>, '
    'paragraphs 16 to 18 on Form FC, APR certification and late fees.</li>'
    f'<li><a href="{RULES}">Overseas Investment Rules, 2022</a>, '
    'rule 2 on control and ODI, and Schedules I and III on permitted investments.</li>'
)


def write_apr():
    write_page(APR, page(
        slug=APR, educational=True, cta_headline="", cta_body="",
        title="Form APR due 31 December 2026 | ODI audit rules and late fee",
        description="Which accounts are due by 31 December 2026? Check Form APR (Form ODI Part II) deadlines, exemptions, audit requirements and the RBI late submission fee.",
        keywords="Form ODI Part II, annual performance report, APR due date FY 2025-26, overseas investment, RBI",
        hero_kicker="/ FEMA &middot; Updated 17 December 2026",
        hero_title_html="Form APR due 31 December 2026. <em>Which accounts to use?</em>",
        hero_lead="For a foreign entity with a December year-end, the report due on 31 December 2026 covers the year ended 31 December 2025. For a March year-end, it covers the year ended 31 March 2026. If the investor controls the entity, a local audit exemption alone cannot justify unaudited accounts.",
        sections=[
            ("/ Deadline", "Start with the foreign entity’s year-end.",
             "<p>The Annual Performance Report (APR), also known as Form ODI Part II, is an annual report for overseas direct investment (ODI). Use the accounting period of each foreign entity, even if the Indian investor closes its own books on a different date.</p>"
             "<ul><li><strong>31 December 2025 year-end</strong> → file by 31 December 2026.</li>"
             "<li><strong>31 March 2026 year-end</strong> (FY 2025–26) → file by 31 December 2026.</li>"
             "<li><strong>31 December 2026 year-end</strong> → file by 31 December 2027.</li></ul>"
             "<p>Ask the designated authorised dealer (AD) bank when it needs the signed documents to process a complete report. RBI treats an incomplete submission as unfiled.</p>"),
            ("/ Filing responsibility", "Who needs to file?",
             "<p>Regulation 10(4) generally covers a person resident in India under FEMA who holds equity classified as ODI. This can include a resident individual as well as an Indian company.</p>"
             "<ul><li><strong>Small holding.</strong> The exception requires all three facts together — less than 10% of equity, no control and no financial commitment beyond equity. Check loans and guarantees too.</li>"
             "<li><strong>Liquidation.</strong> A separate exception applies while the foreign entity is under liquidation. A quiet year with no sales is different.</li>"
             "<li><strong>Several Indian investors.</strong> The resident ODI investor with the largest stake files. Investors tied for the largest stake can file jointly or authorise one of them to file.</li></ul>"),
            ("/ Accounts", "Can the APR use unaudited figures?",
             AUDIT + "<p>For example, a founder who controls a US LLC cannot rely on this exception simply because the LLC has few transactions or its state requires no audit. Check the operating agreement, voting rights and powers over management before deciding who has control.</p>"),
            ("/ Bank checklist", "What to gather before filing",
             "<ul><li>The foreign entity’s Unique Identification Number (UIN), accounting dates, prior APR acknowledgements and bank correspondence.</li>"
             "<li>Financial statements, the audit report or permitted certification, and a record of how control and local audit requirements were checked.</li>"
             "<li>Opening and closing ownership records, changes in shareholding, and details of any lower-tier subsidiary formed, acquired, transferred or wound up during the year.</li>"
             "<li>Records of capital contributions, loans, guarantees and dividends to reconcile with the bank’s records.</li></ul>"
             "<p>Confirm the bank’s document list, keep the acknowledgement and follow up on any outstanding items.</p>"),
            ("/ Overdue reports", "What if the deadline has passed?",
             "<p>List each missing year and its original due date. Under regulation 11 and RBI Master Direction paragraph 18, an eligible late APR carries a <strong>₹7,500 late submission fee per return</strong>. The facility is available for up to three years from the due date under the current regulations. A payment advice lapses if unpaid within 30 days.</p>"
             "<p>Regulation 12 restricts further financial commitments to that foreign entity and transfers of the investment until the reporting delay is resolved. For an older delay or a separate breach, have the facts assessed before proceeding. Paying a reporting fee does not resolve an underlying investment violation.</p>"),
            ("/ Official references", "RBI reporting rules", "<ul>" + SOURCES + "</ul>"),
        ],
        faqs=[
            ("When is the APR due for FY 2025–26?", "For a foreign entity whose year ended on 31 March 2026, the deadline is 31 December 2026. A year ending on 31 December instead has a deadline of 31 December the following year."),
            ("Is CA certification enough if the foreign audit is pending?", "A pending audit alone does not qualify. The investor must lack control and local law must allow the books to go unaudited. The prescribed certification is still required."),
            ("Does a US LLC with no revenue need an APR?", "Zero revenue alone gives no exemption. Check the ODI holding, control, other commitments and any formal liquidation before relying on an exception."),
            ("Does the APR replace the FLA return?", "No. Regulation 10(5) separately requires an Indian entity that has made ODI to submit the annual Foreign Liabilities and Assets return."),
        ],
        related=[
            (FOUNDER + ".html", "Founders", "US LLC funding and Form FC"),
            ("fema-compounding-foreign-subsidiary-india.html", "FEMA", "Foreign subsidiary reporting issues"),
            ("fema-compounding-odi-rbi-regional-office-uin-circular-28-october-2026.html", "FEMA", "RBI regional offices and UINs"),
            ("fema-late-submission-fee-calculator-fc-gpr-fc-trs-form-di-fla-apr-lsf-rbi-2026.html", "Calculator", "Late submission fees"),
            (US_SETUP, "US entities", "US company formation and reporting"),
        ],
    ), newline="\n")


def write_founder():
    write_page(FOUNDER, page(
        slug=FOUNDER, educational=True, cta_headline="", cta_body="",
        title="FEMA ODI for US LLCs | Form FC and APR for Indian founders",
        description="How Indian founders can check ODI eligibility, LRS limits, Form FC and UIN timing, and the annual audit rules for a US LLC or corporation.",
        keywords="US LLC India FEMA, overseas direct investment, ODI vs OPI, Form FC, LRS, APR",
        hero_kicker="/ Overseas investment &middot; Updated 17 December 2026",
        hero_title_html="Funding a US LLC from India. <em>When does FEMA apply?</em>",
        hero_lead="Check the investor’s FEMA residence, the rights being acquired and the US company’s structure before sending funds or accepting equity. An Indian resident’s acquisition of unlisted founder equity generally counts as overseas direct investment (ODI), even for a small stake.",
        sections=[
            ("/ Ownership", "What exactly is the founder acquiring?",
             "<p>For a US limited liability company (LLC), read the operating agreement. Identify the capital contribution, voting rights, management powers and date the membership interest takes effect. For a corporation, check the share subscription and shareholder agreements.</p>"
             "<p>Under the general ODI definition, buying unlisted equity qualifies. For a listed foreign company, an investment of at least 10% of paid-up equity, or a smaller investment with control, qualifies. A smaller listed holding without control may be overseas portfolio investment (OPI). An existing ODI holding retains its classification after dilution.</p>"
             "<p>Employee awards, inherited interests and investments acquired while living abroad can involve different rules. Establish when and how the interest was acquired before classifying it.</p>"),
            ("/ Investor", "Can the proposed investment use the usual route?",
             "<p><strong>Resident individual.</strong> Under Schedule III, paragraph 1(2)(i), the ordinary ODI route is for an operating foreign entity outside financial services. Where the individual has control, that route requires the foreign entity to have no subsidiary or step-down subsidiary. Check the structure before a US parent acquires an Indian company.</p>"
             "<p>The Liberalised Remittance Scheme (LRS) generally allows USD 250,000 per resident individual across permitted transactions in an April–March financial year. For example, USD 40,000 already counted under LRS leaves USD 210,000 of that general limit. The proposed investment must still be permitted.</p>"
             "<p><strong>Indian company.</strong> Schedule I sets a general financial commitment limit of 400% of net worth from the last audited balance sheet across all foreign entities together. Check existing commitments, sector rules and any approval requirements separately.</p>"),
            ("/ First investment", "When do Form FC and the UIN come in?",
             "<ol><li><strong>Before acquiring equity or remitting money</strong>, whichever happens first, arrange the Unique Identification Number (UIN) through the designated authorised dealer (AD) bank. Give the bank Form FC and supporting records in time for that step.</li>"
             "<li><strong>At the earlier of remittance and financial commitment</strong>, report the commitment through the bank. A UIN identifies the investment and does not establish RBI approval.</li>"
             "<li><strong>After investing</strong>, give the bank evidence of the equity acquisition, such as the relevant ownership certificate. Regulation 9(1) sets a six-month period. For a cash remittance, count from the remittance date. Confirm the trigger separately for a swap or capitalisation.</li></ol>"),
            ("/ Annual reporting", "What if the US LLC has very little activity?",
             "<p>Few transactions alone give no Annual Performance Report (APR) exemption. For a reportable US entity with a 31 December 2025 year-end, the APR is due by 31 December 2026. The year ending 31 December 2026 follows on 31 December 2027.</p>"
             + AUDIT +
             f'<p>For a controlling founder the first condition fails, even where local law allows unaudited books. Check the <a href="{APR}.html">APR exemptions, bank checklist and late filing rules</a> before the deadline.</p>'),
            ("/ Missed reporting", "Separate the initial investment from later reports.",
             "<p>Gather the formation records, signed agreements, dates of transfers, UIN, bank acknowledgements and each year’s financial statements. Ask the designated bank which filings remain open. The late fee for an eligible APR differs from the fee for a delayed Form FC.</p>"
             "<p>Check regulation 12 before adding funds, giving a guarantee or transferring an investment with overdue reporting. Questions about whether the original investment was permitted require a separate assessment.</p>"),
            ("/ Official references", "Rules for the Indian investor",
             "<ul>" + SOURCES + f'<li><a href="{LRS}">RBI Master Direction on LRS</a>, part A, paragraphs 1 and 7 on the shared annual limit.</li></ul>'),
        ],
        faqs=[
            ("Does forming a US LLC complete Indian reporting?", "No. Check the acquisition date and financial commitment with the designated bank. Form FC and the annual APR address different stages of the investment."),
            ("Does paying from a foreign bank account settle the ODI question?", "No. Review FEMA residence when the interest was acquired, the source of funds and the rights received. Keep the underlying records even where there was no new transfer from India."),
            ("Does an Indian founder with 5% of an unlisted US company have ODI?", "An ordinary purchase of unlisted founder equity generally counts as ODI even at 5%. The annual APR exemption is a separate test involving the percentage held, control and other commitments."),
            ("Can a controlling founder use unaudited LLC accounts for the APR?", "The exception in regulation 10(4) requires the investor to have no control. A local audit exemption or a CA certificate by itself cannot satisfy that condition."),
        ],
        related=[
            (APR + ".html", "Reporting", "Form APR due dates and audit rules"),
            (US_SETUP, "Formation", "US company registration from India"),
            ("triangular-structure-indian-founders-us-parent-indian-subsidiary-odi-schedule-iii-2026.html", "Structure", "US parent and Indian subsidiary"),
            ("difference-between-fdi-and-odi-india-2026-what-odi-stands-for-overseas-direct-investment-vs-foreign-direct-investment-fema-rules-limits-filings.html", "Definitions", "FDI and ODI"),
            ("india-us-dtaa-withholding-rates.html", "Tax", "India–US treaty withholding"),
            ("set-up-company-in-dubai-uae-from-india-odi-lrs-poem-corporate-tax-2026.html", "Other jurisdictions", "UAE companies and ODI"),
            ("register-company-in-australia-from-india-pty-ltd-odi-resident-director-tax-2026.html", "Other jurisdictions", "Australian companies and ODI"),
        ],
    ), newline="\n")


if __name__ == "__main__":
    write_apr()
    write_founder()
