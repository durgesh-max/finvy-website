"""Separate resident-first mandates from non-resident accounts and deposit tax."""
from build_lib import page, write_page

JOINT = "nri-joint-bank-account-with-resident-parent-nre-nro-former-or-survivor-power-of-attorney-tax-2026"
BANK = "nre-nro-fcnr-account-tax-rules"
TITLES = {
    JOINT: "Can an NRI share a bank account with a resident parent?",
    BANK: "NRE, NRO and FCNR(B) accounts | Interest tax and joint holders",
}
DEPOSITS = "https://www.rbi.org.in/scripts/NotificationUser.aspx?Id=10198"
RESIDENT = "https://rbi.org.in/Scripts/BS_ViewMasterDirections.aspx?id=10203"
ACCOUNT = "https://www.rbi.org.in/commonman/Upload/English/FAQs/PDFs/Accountresidents16012025.pdf"
RATES = "https://www.rbi.org.in/Scripts/NotificationUser.aspx?Id=13157"
LAW = "https://www.incometaxindia.gov.in/documents/d/guest/income_tax_act_2025_as_amended_by_fa_act_2026-pdf"
OLD = "https://wm.incometaxindia.gov.in/w/section-10-10"
MOVE = "nri-nre-nro-conversion-returning-india-2026"
CLOSE = "how-to-close-nri-bank-account-from-abroad-nre-nro-closure-letter-form-repatriate-balance-usd-1-million-form-145-146-returning-nri-2026"


def checklist(task, steps):
    return ("/ Bank checklist", task,
            "<ol>" + "".join(f"<li><strong>{label}.</strong> {text}</li>" for label, text in steps) + "</ol>")


def render(slug, description, heading, lead, sections, faqs, related, task, steps):
    doc = page(
        slug=slug, title=TITLES[slug], description=description,
        keywords="NRI joint bank account, resident parent, NRE, NRO, FCNR(B)",
        hero_kicker="/ NRI banking &middot; Updated 18 December 2026",
        hero_title_html=heading, hero_lead=lead, sections=sections, faqs=faqs,
        related=[(url + ".html", "Related", label) for url, label in related],
        educational=True, cta_headline="", cta_body="",
        howto={"name": task, "description": description,
               "steps": [{"name": label, "text": text} for label, text in steps]})
    doc = doc.replace('href="insights.html" class="back"', 'href="all-guides.html" class="back"')
    doc = doc.replace("Prepared with AI assistance for general information.",
                      "Prepared with AI assistance in research and drafting. General information only.")
    write_page(slug, doc, newline="\n")


def build_joint():
    task = "How to check a joint account before using it"
    steps = [
        ("Read the mandate", "Ask the bank for the account type, holder order and operating instructions in writing. Check whether either holder can sign or only the first holder can act."),
        ("Match the purpose", "List whose money will enter the account and which bills need paying. Keep proof of relationship, identity and residence, plus any declaration or power of attorney the bank requires."),
        ("Confirm access", "Ask which transactions the bank permits and how each holder can use their own credentials. Never share a password, PIN or one-time code."),
    ]
    sections = [
        ("/ Parent’s resident account", "Can I pay my parent’s bills from abroad?",
         f'<p>Under <a href="{RESIDENT}">RBI Master Direction 19, paragraph 3</a>, a bank may add an NRI close relative to a resident’s account on an <strong>either or survivor</strong> basis. The bank checks the need and obtains a signed declaration. If there are several resident holders, the NRI must qualify as a close relative of each.</p>'
         '<p>Suppose a mother in Ahmedabad wants her son abroad to pay her electricity bill from her savings. If the bank has approved this arrangement, he can make domestic payments on her behalf. He cannot credit his own funds to that joint account or use her balance for his own benefit.</p>'
         '<p>The account remains resident. If the NRI becomes the survivor, the NRI must tell the bank so it can reclassify the account as NRO. Ask separately about succession documents.</p>'),
        ("/ NRI’s account", "Can my parent operate my NRE or NRO account?",
         f'<p><strong>NRE and FCNR(B).</strong> An eligible resident relative can join on a <strong>former or survivor</strong> basis. The NRI is first. While the NRI is alive, the relative needs a power of attorney to operate within the permitted scope. See <a href="{DEPOSITS}">RBI Deposits and Accounts, paragraphs 4.3, 4.11 and 5.3</a>.</p>'
         '<p>For example, a bank may accept authority to pay the NRI’s maintenance bill in Rajkot. That authority does not let the parent make a gift from the NRE account to a resident on the NRI’s behalf.</p>'
         f'<p><strong>NRO.</strong> A resident may join on a former or survivor basis. Check any power of attorney separately under paragraphs 6.6 and 6.11 and the <a href="{ACCOUNT}#page=2">RBI joint account comparison</a>. A second name alone does not give unrestricted access.</p>'),
        checklist(task, steps),
        ("/ Moving abroad", "What happens to an existing joint savings account?",
         f'<p>Identify whose account it is. If it is your own resident account and you become resident outside India under FEMA, tell the bank to redesignate it as NRO under <a href="{DEPOSITS}">paragraph 6.10</a>. Opening another NRO account does not update the old one.</p>'
         '<p>If it is your parent’s resident account, ask whether you qualify for the resident account arrangement above. Have the bank confirm any change before using the account. Retain statements, interest certificates and source records so the family can reconcile income and tax credits separately from access rights.</p>'),
    ]
    faqs = [
        ("Can an NRI be the second holder of a resident parent’s savings account?",
         "Yes, subject to the bank’s checks and declaration. The NRI close relative may make domestic payments for the resident under an approved either or survivor mandate."),
        ("Can I deposit my overseas salary in my parent’s resident account that I jointly hold?",
         "The resident joint holder arrangement excludes the NRI’s own funds. Ask the bank for an account suitable for the NRI’s own receipts."),
        ("Does former or survivor let my father sign on my NRE account now?",
         "His name alone does not give him signing authority during your lifetime. The bank must check a power of attorney and the proposed transaction."),
        ("Does becoming an NRI automatically convert my old savings account?",
         "Tell the bank when your FEMA status changes. Ask for written confirmation that it has updated your own account and reviewed any separate joint mandates."),
    ]
    related = [
        (BANK, "Interest and tax on NRE, NRO and FCNR(B) accounts"),
        ("moving-abroad-from-india-becoming-nri-checklist-savings-account-to-nro-demat-mutual-funds-tax-2026", "Moving abroad checklist"),
        ("can-oci-open-nre-nro-account-nri-bank-accounts-tax-repatriation-2026", "Bank accounts for OCI holders"),
        ("nri-senior-citizen-tax-india-2026-exemption-limit-80ttb-advance-tax-15h-pension-retire-to-india", "Senior citizens and tax residence"),
        ("nro-to-nre-transfer-limit-tax-form-145-146-15ca-15cb-documents-usd-1-million-2026", "Transfers from NRO to NRE"),
        (CLOSE, "Closing accounts from abroad"),
    ]
    render(JOINT, "Compare an NRI joining a parent’s resident savings account with a parent joining an NRE or NRO account. Check who can pay bills and whose funds can be credited.",
           "NRI joint account with a parent <em>Whose account is it?</em>",
           "A resident parent can ask the bank to add an NRI child for limited domestic payments. If the parent joins the child’s NRE account instead, different signing rules apply. Check the account type and the bank’s written instructions first.",
           sections, faqs, related, task, steps)


def build_bank():
    task = "How to check bank interest for an Indian return"
    steps = [
        ("Separate the accounts", "List each account type, currency, holder and deposit period. Collect statements and annual interest certificates, including accounts closed during the year."),
        ("Check dates", "Record the date and purpose of any move. Obtain the bank’s confirmation of account redesignation, deposit continuation or conversion. Check tax residence for the year separately."),
        ("Match tax credits", "Compare gross interest with the tax withheld and the credit shown on the tax portal. Keep evidence for any exemption or treaty treatment and investigate differences before filing."),
    ]
    sections = [
        ("/ India · From 1 April 2026", "Which fixed deposit interest is taxable in India?",
         f'<p><strong>NRE (Non-Resident External).</strong> This rupee account may hold overseas remittances. Under <a href="{LAW}#page=618">section 11 and Schedule IV, item 1</a>, interest on a compliant NRE account is exempt for an individual resident outside India under FEMA or permitted by RBI to maintain it. RNOR tax status alone does not meet this test.</p>'
         f'<p><strong>NRO (Non-Resident Ordinary).</strong> Interest is generally taxable in India. Check the gross amount and any tax deducted at source under <a href="{LAW}#page=479">section 393(2), table item 17</a>. Treaty eligibility and the final tax calculation can affect how much is due.</p>'
         f'<p><strong>FCNR(B) (Foreign Currency Non-Resident Bank deposit).</strong> This is a foreign currency fixed deposit. <a href="{LAW}#page=625">Schedule IV, item 14</a> retains the conditions in <a href="{OLD}">section 10(15)(iv)(fa) of the 1961 Act</a>. Interest on a qualifying RBI-approved foreign currency deposit with a scheduled bank can be exempt for a non-resident or a resident but not ordinarily resident (RNOR) taxpayer.</p>'),
        ("/ Joint holders", "Can a resident relative join an NRE account?",
         f'<p>Yes. Two eligible non-residents can hold an NRE account together. An eligible resident relative can also join on a former or survivor basis. During the non-resident holder’s lifetime, the relative needs a power of attorney for permitted operations. The same joint holding rule applies to FCNR(B). An NRO account can have a resident joint holder on a former or survivor basis.</p>'
         f'<p>See <a href="{DEPOSITS}">RBI paragraphs 4.3, 5.3 and 6.6</a>. If the parent owns a resident account, read the <a href="{JOINT}.html">separate rules for an NRI helping a parent pay bills</a>.</p>'),
        ("/ Transfers", "Does the USD 1 million limit apply to rent?",
         f'<p>First separate current income from other balances. Under <a href="{DEPOSITS}">RBI paragraphs 4.7 and 6.8</a>, current income such as rent can be remitted from NRO subject to applicable taxes and bank checks. For direct NRE credit, the bank must verify the income belongs to the holder and that tax has been deducted, paid or provided for.</p>'
         '<p>The separate USD 1 million per financial year facility for eligible NRIs and PIOs covers qualifying balances subject to conditions. A transfer from NRO to NRE under that facility uses the limit. Ask the bank to identify the route and required evidence before instructing the transfer.</p>'),
        ("/ Returning to India", "Can an FCNR(B) deposit run to maturity?",
         f'<p>For an eligible depositor returning permanently, a commercial bank may agree on request to continue the contracted rate. The deposit is treated as resident from return. At maturity, check resident rupee or eligible Resident Foreign Currency options. See <a href="{RATES}">RBI commercial bank deposit directions</a>.</p>'
         f'<p>Contact the bank promptly on return. The <a href="{ACCOUNT}#page=4">RBI comparison</a> explains the separate NRE and NRO changes. An unchanged deposit rate does not establish a tax exemption.</p>'),
        checklist(task, steps),
        ("/ More guides", "Banking, transfers and investments", reading_list()),
    ]
    faqs = [
        ("Is NRE interest exempt everywhere?",
         "The Indian exemption depends on the account and the individual’s eligibility. Check the tax and reporting rules of the country where you live separately."),
        ("Can a resident parent join an NRE fixed deposit?",
         "An eligible resident relative may join on a former or survivor basis. Ask the bank to confirm who can give instructions during the NRI’s lifetime."),
        ("Does an NRO tax deduction settle my final tax?",
         "Compare the gross interest, other taxable income, treaty position and available credits. The amount withheld may differ from the final liability."),
        ("Does FCNR(B) remove all exchange risk?",
         "The deposit is denominated in foreign currency. Its value in rupees or another spending currency can still change."),
    ]
    render(BANK, "Compare NRE, NRO and FCNR(B) interest tax in India, joint accounts with a resident parent, rent credits and bank changes when you return to India.",
           "NRE, NRO and FCNR(B) <em>Which interest is taxable?</em>",
           "NRO interest is generally taxable in India. NRE and FCNR(B) interest have different exemption tests. Start with the account type, the source of funds and the date your residence changed.",
           sections, faqs, [(JOINT, "Joint accounts with a parent"), (MOVE, "Returning to India and changing accounts"), (CLOSE, "Closing an account from abroad")], task, steps)


READING = {
    "Deposits and accounts": [
        ("can-oci-open-nre-nro-account-nri-bank-accounts-tax-repatriation-2026.html", "OCI accounts"),
        ("is-nre-fd-interest-taxable-in-uk-usa-canada-australia-singapore-uae-2026.html", "NRE interest abroad"),
        ("nri-nro-interest-tds-refund-calculator-treaty-rate-by-country-2026.html", "NRO tax calculator"),
        ("moving-abroad-from-india-becoming-nri-checklist-savings-account-to-nro-demat-mutual-funds-tax-2026.html", "Moving overseas"),
        ("nro-to-nre-transfer-limit-tax-form-145-146-15ca-15cb-documents-usd-1-million-2026.html", "NRO to NRE"),
        ("fema-rules-for-nri-2026-savings-account-nro-property-agricultural-land-investment-repatriation-penalty.html", "FEMA overview"),
        ("can-foreigner-open-bank-account-in-india-resident-nro-nre-snrr-oci-tourist-company-2026.html", "Foreign nationals"),
        ("how-to-send-money-to-nre-account-from-india-parents-gift-to-nri-nro-route-lrs-nro-to-nre-transfer-form-145-146-2026.html", "Family transfers"),
    ],
    "Residence and taxes": [
        ("nri-taxation-india-complete-guide.html", "NRI tax returns"),
        ("nri-returning-india-tax-rnor-transition.html", "Returning to India"),
        ("nri-residential-status-rnor-india.html", "Residence tests"),
        ("india-uae-dtaa-for-nris-dubai-nro-interest-mutual-funds-property-trc-2026.html", "India–UAE treaty"),
        ("nri-year-end-tax-checklist-before-31-december-2026-refund-belated-itr-fast-ds-residency.html", "Year-end records"),
        ("nri-senior-citizen-tax-india-2026-exemption-limit-80ttb-advance-tax-15h-pension-retire-to-india.html", "Senior citizens"),
        ("nri-gst-refund-insurance-premium-india-2026-nre-export-of-service-gst-exempt.html", "Insurance GST"),
        ("tax-rates-in-india-2026-27-income-tax-slabs-percentage-corporate-gst-capital-gains-nri.html", "Indian tax rates"),
    ],
    "Sending money": [
        ("nri-send-money-to-from-india-checker.html", "Money transfer checklist"),
        ("nri-money-transfer-questions-answered-uk-usa-canada-australia-2026.html", "Remittance questions"),
        ("send-money-uk-to-india-india-to-uk-nri-tax-fema-2026.html", "United Kingdom"),
        ("send-money-usa-to-india-india-to-usa-nri-tax-fema-2026.html", "United States"),
        ("send-money-canada-to-india-india-to-canada-nri-tax-2026.html", "Canada"),
        ("send-money-australia-to-india-india-to-australia-nri-tax-2026.html", "Australia"),
        ("send-money-europe-to-india-germany-netherlands-ireland-nri-2026.html", "Europe"),
    ],
    "Property and business": [
        ("sell-property-in-india-living-in-uk-usa-canada-australia-tax-both-countries-2026.html", "Selling a property"),
        ("loan-from-nri-director-shareholder-to-indian-company-ecb-2026-rules.html", "Director loans"),
        ("can-nri-start-business-in-india-sole-proprietorship-partnership-opc-llp-company-2026.html", "Starting a company"),
        ("can-nri-buy-property-in-india-residential-commercial-fema-payment-home-loan-tds-2026.html", "Purchasing property"),
        ("nri-property-management-india-from-abroad-power-of-attorney-rent-tds-itr-repatriation-2026.html", "Managing property"),
    ],
    "Savings and investments": [
        ("nri-epf-pf-withdrawal-process-online-tax-form-19-15g-2026.html", "EPF withdrawals"),
        ("nri-oci-demat-trading-account-digital-kyc-from-abroad-sebi-3-december-2026.html", "Demat KYC"),
        ("nri-ppf-account-rules-continue-maturity-premature-closure-extension-repatriation-2026.html", "PPF"),
        ("gift-city-for-nri-investment-fd-funds-insurance-tax-2026.html", "GIFT City"),
        ("nri-capital-gains-tax-on-indian-shares-ltcg-12-5-stcg-20-tds-refund-2026.html", "Share sales"),
        ("can-nri-invest-in-bonds-india-government-securities-rbi-retail-direct-ncd-tax-free-bonds-2026.html", "Bonds"),
        ("how-to-invest-in-indian-stock-market-from-usa-uk-uae-nri-oci-foreigner-demat-pis-tax-2026.html", "Investing from abroad"),
        ("nps-for-nri-oci-account-opening-nre-nro-tax-deduction-80-percent-lump-sum-exit-2026.html", "NPS"),
        ("nri-investment-options-in-india-2026-schemes-nre-fd-fcnr-mutual-funds-shares-nps-bonds-gift-city-tax-repatriation.html", "Investment types"),
    ],
}


def reading_list():
    groups = []
    for label, links in READING.items():
        items = "".join(f'<li><a href="{url}">{name}</a></li>' for url, name in links)
        groups.append(f'<details><summary style="cursor:pointer;padding:12px 0"><strong>{label}</strong></summary><ul>{items}</ul></details>')
    return "".join(groups)


if __name__ == "__main__":
    build_joint()
    build_bank()
