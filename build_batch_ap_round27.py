# -*- coding: utf-8 -*-
"""Batch AP: Round 27 - pages answering what people ask on X: FAST-DS emails, ITR refund delays, foreign cloud tax holiday."""
from build_lib import page, write_page

CONTACT = "Email info@bharatquantumprospera.com or WhatsApp +91 78018 87130."


def ul(*items):
    return "<ul>" + "".join(f"<li>{i}</li>" for i in items) + "</ul>"


def src(*pairs):
    return "<p><strong>Sources:</strong> " + "; ".join(f'<a href="{u}" rel="nofollow noopener" target="_blank">{t}</a>' for t, u in pairs) + ".</p>"


def steps(*pairs):
    return [{"name": n, "text": t} for n, t in pairs]


PAGES = [
    dict(
        slug="income-tax-email-foreign-assets-fast-ds-what-to-do",
        title="FAST-DS Email About Foreign Assets? What to Check in AIS and Your ITR",
        hero_title="Got a FAST-DS email? <em>Check your AIS and filed returns.</em>",
        kicker="/ FAST-DS &middot; Updated 2026-12-15",
        lead="If you received an Income Tax Department advisory about overseas financial interests, check your filed returns and your own records even if AIS shows no foreign entry. Start by signing in to the e-filing portal directly. If you find a formal notice or pending action, follow the instructions and deadline on the portal.",
        sections=[
            ("/ First, check the facts", "Start with your returns and source records",
             "<ol><li>Open the e-filing portal yourself. Check AIS for each relevant year and look under Pending Actions or e-Proceedings for a formal communication.</li>"
             "<li>Work out your Indian tax residential status for each year. If you were resident and ordinarily resident, check Schedule FA for the reporting period specified in the applicable ITR form. Review any foreign income in the relevant income schedules and Schedule FSI where applicable.</li>"
             "<li>Compare those returns with bank, broker and employer records. The Department's AIS FAQ says AIS may omit transactions. An empty AIS cannot settle whether an account, holding or income item had to be reported. If AIS shows an incorrect entry, use the portal's feedback option and save the acknowledgement.</li></ol>"),
            ("/ Employee shares", "Shares sold at a loss or a broker account at zero",
             "<p>Suppose you bought shares through an employee stock purchase plan (ESPP), sold them at a loss, and your overseas broker now shows a zero balance. Check whether you held the shares or a reportable account during the period covered by the relevant Schedule FA. Review the salary perquisite, any dividends, and the capital gain or loss separately for the relevant Indian financial year.</p>"
             "<p>Gather filed ITRs and acknowledgements, AIS for each relevant year, and records supporting your residential status. For employee equity, collect the plan and purchase or vesting statements, payslips or Form 16, and full broker statements showing holdings, peak and closing balances where relevant, dividends, sale dates, proceeds and cost. For foreign bank accounts, gather statements and records showing the source of deposits.</p>"),
            ("/ Then pick the right route", "Check which year and what was omitted",
             ul("<strong>Reporting was complete:</strong> Keep the reconciliation and address any separate portal notice by its deadline.",
                "<strong>AY 2026-27 return has an omission:</strong> Check whether you can revise under section 139(5), ordinarily by 31 March 2027 or before completion of assessment, whichever is earlier. A section 234-I fee applies for revisions after 31 December 2026.",
                "<strong>Earlier year or more than one year affected:</strong> Check each year's filing options and FAST-DS eligibility before acting. An updated return (ITR-U) has separate statutory conditions.") +
             "<p>In CBDT supplementary FAQ 68, a taxpayer became resident in FY 2025-26 and omitted a pre-existing foreign bank account funded by post-tax income and the interest for that year. The CBDT says a revised AY 2026-27 return reporting both items is sufficient on those facts.</p>"
             "<p>See <a href='fast-ds-vs-revised-return-vs-updated-return-itr-u.html'>FAST-DS vs revised return vs ITR-U</a> for the decision process.</p>"),
            ("/ FAST-DS filing", "Form 1 deadline and what follows",
             "<p>The Department's Form 1 FAQ (Q5 and Q11) gives 31 December 2026 as the declaration deadline. Check eligibility under sections 132 and 140 of the Finance Act, 2026, and the applicable category under section 133 before declaring. Form 2 determines the amount payable, Form 3 records payment, and Form 4 certifies the valid declaration. Check the payment timeline against your Form 2 and the applicable rules.</p>"),
            ("/ Watch for phishing", "Check through the e-filing portal",
             "<p>Open the official portal yourself. Keep your password and OTP private. If the message looks suspicious, verify it using the Department's official contact channels.</p>" +
             src(("Income Tax Department AIS FAQ", "https://www.incometax.gov.in/iec/foportal/ais-faq"),
                 ("Schedule FA and foreign income guidance", "https://www.incometax.gov.in/iec/foportal/sites/default/files/2026-02/Note%20-%20Sch%20FA%20FSI.pdf"),
                 ("Finance Act, 2026, section 5 (revised returns)", "https://www.incometaxindia.gov.in/documents/d/guest/finance-act-2026-pdf-1#page=31"),
                 ("Income Tax Department ITR-2 FAQs (revision fee)", "https://www.incometax.gov.in/iec/foportal/help/all-topics/e-filing-services/file-itr-2-online"),
                 ("FAST-DS Form 1 FAQ", "https://www.incometax.gov.in/iec/foportal/newdownloads/form1/of%20fast-ds-faq"),
                 ("CBDT supplementary FAQ 68", "https://www.incometaxindia.gov.in/documents/d/guest/supplementary-faqs-fast-ds-pdf#page=5"))),
        ],
        howto=dict(name="What to do after a FAST-DS email", description="Check the portal, your foreign asset records and the affected return years.",
                   steps=steps(("Check the portal", "Review AIS and any formal notices or pending actions."),
                               ("Reconcile each year", "Compare filed returns with residency, bank, employer and broker records, even if AIS is blank."),
                               ("Check your filing options", "Confirm whether a revised return is available for the affected year or FAST-DS or another route needs review."))),
        faqs=[
            ("I received a FAST-DS email but AIS shows no foreign assets. What should I do?", "Compare your filed returns with your bank, employer and broker records for the relevant years. AIS may omit transactions. Check whether Schedule FA or foreign-income reporting applied based on your residency, holdings and income."),
            ("Do I need to check shares I sold at a loss or a broker account with a zero balance?", "Yes. Check whether you held shares or a reportable account during the relevant Schedule FA period. Separately reconcile any salary perquisite, dividends and capital gain or loss."),
            ("Is the FAST-DS email a formal notice?", "An advisory email alerts you to review your returns. Sign in directly and check Pending Actions or e-Proceedings separately for a formal notice and its response deadline."),
            ("When can I revise my ITR after a FAST-DS email?", "If the omission is in AY 2026-27, check whether section 139(5) still allows revision. The ordinary deadline is 31 March 2027 or completion of assessment, whichever is earlier. The section 234-I fee applies after 31 December 2026. Review older years separately."),
            ("Does the FAST-DS email mean I have to file Form 1?", "Receiving the email is a reason to review your records. Whether Form 1 is appropriate depends on what was omitted and whether the scheme's eligibility conditions apply. The Department's Form 1 FAQ gives 31 December 2026 as the declaration deadline."),
            ("Can BQP review my FAST-DS email and returns?", "BQP can review the records, residency and filing options. " + CONTACT),
        ],
        related=[("fast-ds-vs-revised-return-vs-updated-return-itr-u.html", "FAST-DS vs revised return vs ITR-U"), ("fast-ds-2026-foreign-asset-disclosure-scheme-31-december-deadline.html", "FAST-DS 2026 guide"), ("fast-ds-2026-calculator-foreign-asset-disclosure-cost.html", "FAST-DS calculator")],
        cta_h="Received the foreign assets email?", cta_b=CONTACT,
        keywords="FAST-DS email, foreign assets nil AIS, no foreign assets in AIS, ESPP Schedule FA, revise ITR foreign assets",
        desc="Received a FAST-DS email with no foreign assets in AIS? Check your ITR, gather employee-share and broker records, and see when you can revise the return.",
    ),
    dict(
        slug="itr-refund-delayed-2026-why-and-what-to-do",
        title="ITR Refund Not Received? Check Status, Reissue or Raise a Grievance",
        hero_title="ITR refund not received? <em>Check the status before taking action.</em>",
        kicker="/ Income Tax &middot; Updated 2026-12-15",
        lead="Start with the status for the assessment year on the e-filing portal. If the return is still processing, check verification and pending actions. If the refund was issued but the credit is missing, trace it with your bank. Request reissue once the portal records a refund failure.",
        sections=[
            ("/ Check your refund status", "Open the filed return for the correct assessment year",
             "<p>Sign in to the e-filing portal and go to <strong>e-File &gt; Income Tax Returns &gt; View Filed Returns &gt; View Details</strong>. Check your e-verification status, download any intimation, and note the refund status shown for that year.</p>"
             "<table><thead><tr><th scope='col'>What you see</th><th scope='col'>What to do</th></tr></thead><tbody>"
             "<tr><td>Awaiting e-verification or under processing</td><td>Confirm that the return was e-verified. If verification is overdue, check the portal's late verification or condonation guidance. Look for outstanding tasks under Pending Actions and e-Proceedings.</td></tr>"
             "<tr><td>Notice or proposed adjustment</td><td>Open the communication, check what is being questioned and respond by the deadline shown. If the issue is a tax credit, reconcile the return with Form 26AS, AIS where relevant, and the supporting tax records.</td></tr>"
             "<tr><td>Processed with refund due, payment pending</td><td>Download the intimation and check the amount. Confirm that the intended bank account is active, pre-validated and nominated for refund. If the delay persists, use the portal grievance facility.</td></tr>"
             "<tr><td>Processed with less refund, no refund, or set-off against a demand</td><td>Compare the intimation with the filed return. For a set-off, review the demand and adjustment notice. Use the applicable demand response or correction route if there is a discrepancy.</td></tr>"
             "<tr><td>Refund issued, credit missing</td><td>Check the issue date, destination account and payment reference if shown. Ask your bank to trace the credit or confirm if it was returned. Raise a refund grievance if the payment remains unresolved.</td></tr>"
             "<tr><td>Refund failed</td><td>Fix the recorded issue and pre-validate the correct account. Go to <strong>Services &gt; Refund Reissue</strong>, create the request, select the account and e-verify the request.</td></tr>"
             "</tbody></table>"),
            ("/ Refund grievance or CA review", "Gather the records that show where it stopped",
             ul("Assessment year, filed ITR acknowledgement number, filing date and e-verification confirmation.",
                "Processing intimation (for example, section 143(1) for AY 2026-27), relevant notices, and any outstanding demand or adjustment details.",
                "Refund status screenshot, amount, issue or failure date and payment reference if available.",
                "Masked proof of bank account validation and a redacted statement or bank response if the credit is missing. Include Form 26AS, AIS or relevant tax documents when a credit differs from the return.") +
             "<p>Use <strong>Grievances &gt; Submit Grievance</strong> on the portal for a payment issue, select the CPC-ITR refund category and keep the grievance reference. For a CA review, use a secure channel to share documents and keep your login and OTP private.</p>"),
            ("/ Processing time and interest", "Check the intimation and the law for your year",
             "<p>For AY 2026-27, section 143(1) of the Income-tax Act, 1961 generally allows up to nine months from the end of the financial year in which the return was filed for sending the processing intimation. For example, a return filed in July 2026 falls in FY 2026-27, so that period runs to 31 December 2027. The timing of the bank credit is a separate question.</p>"
             "<p>Eligible refunds under section 244A of the 1961 Act generally earn simple interest at 0.5% per month or part of a month. The start date depends on the type of tax and when the return was filed. The section also sets a minimum refund threshold for certain categories and excludes delays attributable to the taxpayer. Check the interest line in the intimation.</p>" +
             src(("Income Tax Department refund status manual", "https://www.incometax.gov.in/iec/foportal/help/all-topics/e-filing-services/check-refund-status-UM"),
                 ("Refund reissue manual", "https://www.incometax.gov.in/iec/foportal/help/all-topics/e-filing-services/refund-reissue-UM?mobile-app=1"),
                 ("Grievance manual", "https://www.incometax.gov.in/iec/foportal/help/how-to-raise-grievances-UM"),
                 ("Respond to an outstanding demand", "https://www.incometax.gov.in/iec/foportal/help/all-topics/e-filing-services/response-outstanding-demand"),
                 ("Section 143 of the 1961 Act", "https://wmstatic-prd.incometaxindia.gov.in/web/guest/w/section-143-63"),
                 ("Section 244A of the 1961 Act", "https://wmstatic-prd.incometaxindia.gov.in/web/guest/w/section-244a-37"))),
        ],
        howto=None,
        faqs=[
            ("How do I check my ITR refund status?", "Sign in to the e-filing portal and open e-File > Income Tax Returns > View Filed Returns > View Details. Select the correct assessment year and check verification, processing and refund status."),
            ("My ITR is processed with a refund due. Can I request reissue?", "Use Refund Reissue once the portal records a refund failure. While payment is pending, confirm the refund in the intimation, check your nominated bank account and raise a grievance if the delay persists."),
            ("The refund shows as issued but my bank has no credit. What should I do?", "Check the issue date, destination account and any payment reference. Ask the bank to trace the credit. Raise a refund grievance if the payment remains unresolved, or request reissue if the portal records a failure."),
            ("How do I request an income tax refund reissue?", "Once a refund failure is recorded, fix the cause and pre-validate the correct account. Go to Services > Refund Reissue, create a request, select the account and e-verify it."),
            ("Why was my refund reduced or adjusted against a demand?", "Compare the return with the processing intimation and read any demand or set-off notice. If you disagree with a demand or proposed adjustment, use the applicable portal response and follow the date shown in the notice."),
            ("Will I get interest on a delayed refund?", "Eligible refunds under section 244A of the 1961 Act generally earn 0.5% simple interest per month or part of a month. Eligibility and the start date depend on the type of tax, filing date and statutory conditions."),
            ("What documents should I gather if my refund is stuck?", "Keep your assessment year, ITR acknowledgement and verification details, intimation, any demand or notice, and the refund status and payment reference. For a missing credit, add masked bank validation details and a redacted statement or bank response."),
            ("Where can I track a personal refund of excess TDS?", "Track it against the income tax return for the relevant assessment year. If the processed refund differs from your claim, check the intimation and reconcile the TDS credit with Form 26AS and any supporting certificates."),
            ("What if a refund for an older year is still outstanding?", "Find the intimation or order that determined the refund, check the portal for payment or set-off, and use the route that matches the status. A year for which you never filed a return needs a separate assessment of the available filing or condonation route."),
            ("Can BQP review a delayed refund for an NRI or an older assessment year?", "BQP can review the intimation, refund status and any notices to identify the appropriate next step. " + CONTACT),
        ],
        related=[("section-143-1-intimation-response-india-2026.html", "Responding to a Section 143(1) intimation"), ("form-26as-vs-ais-vs-tis-india-2026.html", "Form 26AS, AIS and TIS")],
        cta_h="Refund stuck?", cta_b=CONTACT,
        keywords="ITR refund not received, income tax refund status, refund issued not credited, refund failed, refund reissue, income tax refund grievance",
        desc="ITR refund pending, issued but missing or marked failed? Check the e-filing status, see when reissue applies and gather the records for a grievance.",
    ),
    dict(
        slug="foreign-cloud-companies-tax-holiday-indian-data-centres-2047",
        title="Tax Holiday Until 2047 for Foreign Cloud Companies Using Indian Data Centres",
        em="what the law offers and the conditions.",
        kicker="/ Foreign Companies &middot; Updated 2026-10-30",
        lead="India gives a tax holiday until 2047 to foreign companies that provide cloud services to customers worldwide using data centre services from India. It was announced in Budget 2026-27 (1 February 2026), is now law, and was relaxed by the Taxation and Other Laws (Amendment) Act, 2026 (17 August 2026). The conditions: the data centre is operated by an Indian company that owns or leases it, and services to Indian customers go through an Indian reseller, which remains taxable in India. Where the Indian data centre is a related party working on cost-plus, a 15% safe harbour margin on cost was announced in the Budget; check the notified safe harbour rules before relying on it.",
        sections=[
            ("/ The conditions", "As announced.",
             ul("The foreign company provides cloud services to customers globally using data centre services procured from India.",
                "The data centre services come from an Indian company operating a data centre in India.",
                "Sales to Indian customers are made through an Indian reseller entity, which is taxed in India normally.",
                "Since the <a href='taxation-and-other-laws-amendment-act-2026-foreign-companies-electronics-contract-manufacturing-funds-fii.html'>Taxation and Other Laws (Amendment) Act, 2026</a> (17 August 2026), the foreign company no longer needs to be individually notified, and the data centre may be owned or leased by the Indian company that operates it; further conditions are to be prescribed.",
                "Related-party Indian data centres operating on cost-plus can use a 15% margin on cost as a safe harbour.")),
            ("/ Why it matters", "The permanent establishment question.",
             "<p>Foreign cloud providers have been cautious about putting large infrastructure in India because of the risk that it creates a permanent establishment and exposes global cloud income to Indian tax. The holiday removes that cost for the specified income, while keeping the Indian data centre operator and the Indian reseller fully taxable.</p>"),
            ("/ What foreign cloud and SaaS companies should check", "Practical points.",
             ul("Whether your Indian data centre arrangement meets the conditions, including those still to be prescribed.",
                "Reseller structure for Indian customers: contracts, pricing, GST on supplies to Indian customers and transfer pricing.",
                "Transfer pricing for a related Indian data centre: whether to use the 15% safe harbour.",
                "Permanent establishment exposure for other activities in India not covered by the holiday.",
                "Separately, Budget 2026 announced a single IT services safe harbour (15.5% margin) with the eligibility threshold raised from INR 300 crore to INR 2,000 crore.") +
             src(("Business Today", "https://www.businesstoday.in/amp/union-budget/news/story/budget-2026-nirmala-sitharaman-announces-tax-holiday-to-lure-foreign-data-centre-firms-as-ai-demand-surges-513930-2026-02-01"),
                 ("Outlook Business", "https://www.outlookbusiness.com/budget/budget-govt-proposes-tax-holiday-till-2047-to-boost-data-centre-investments"),
                 ("Takshashila Institution", "https://takshashila.org.in/content/blogs/20260201-union-budget-proposes-tax-holiday-for-global-cloud-services.html")) +
             "<p><em>Last updated: 21 November 2026. The exemption sits in Schedule IV of the Income-tax Act, 2025, as amended by the Taxation and Other Laws (Amendment) Act, 2026; check the rules and notifications for the final conditions.</em></p>"),
        ],
        howto=None,
        faqs=[
            ("What is the Budget 2026 tax holiday for cloud companies?", "A tax holiday until 2047 for foreign companies providing cloud services globally using data centre services from India, subject to conditions including an Indian reseller for Indian customers and notification of the foreign company."),
            ("Does the Indian data centre also get a tax holiday?", "No. The Indian data centre operator and the Indian reseller remain taxable in India. A related-party data centre on cost-plus can use a 15% margin on cost as a safe harbour."),
            ("Why was this introduced?", "To attract global cloud workloads to Indian data centres by removing the permanent establishment tax risk that foreign providers feared."),
            ("Can BQP structure the Indian side for a foreign cloud provider?", "Yes: reseller entity set-up, transfer pricing, GST, FEMA and permanent establishment review. " + CONTACT),
        ],
        related=[("transfer-pricing-india-foreign-mnc.html", "Transfer pricing for foreign MNCs"), ("best-ca-oidar-gst-foreign-saas-india-2026.html", "GST for foreign SaaS")],
        cta_h="Foreign cloud or SaaS company using India?", cta_b=CONTACT,
        keywords="tax holiday 2047 foreign cloud companies India, Budget 2026 data centre tax holiday, foreign cloud provider Indian data centre tax, data centre safe harbour 15%, permanent establishment cloud India",
        desc="India exempts foreign cloud companies using Indian data centres from tax until 2047, with an Indian reseller for Indian customers. Announced in Budget 2026-27, now law and relaxed in August 2026: no individual notification, leased data centres covered. Conditions and what to check.",
    ),
]

for p in PAGES:
    html = page(slug=p["slug"], title=p["title"], description=p["desc"], keywords=p["keywords"],
                hero_kicker=p["kicker"], hero_title_html=p["hero_title"] if "hero_title" in p else f'{p["title"]}, <em>{p["em"]}</em>',
                hero_lead=p["lead"], sections=p["sections"], faqs=p["faqs"],
                related=[(h, "Related", t) for h, t in p["related"]],
                cta_headline=p["cta_h"], cta_body=p["cta_b"], howto=p["howto"])
    write_page(p["slug"], html)
print(f"Batch AP complete: {len(PAGES)} pages")
