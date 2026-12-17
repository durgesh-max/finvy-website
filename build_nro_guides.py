"""Educational guides to remitting funds from India. Keep the account and tax tests aligned."""
from build_lib import page, write_page

GENERAL = "repatriate-money-from-india-to-abroad-nro-usd-1-million-15ca-15cb-2026"
CODE = "purpose-code-for-repatriation-of-funds-from-nro-account-2026-s0014-vs-s1301-form-145-146-usd-1-million-documents-property-sale-rent-nri"
USA = "how-to-repatriate-money-from-india-to-usa-nro-usd-1-million-form-145-146-property-sale-inheritance-tax-form-3520-2026"
TITLES = {
    GENERAL: "NRO repatriation | Current income and the USD 1 million limit",
    CODE: "S0014 purpose code for NRO repatriation | S1301 and Form 146",
    USA: "Repatriate money from India to the USA | NRO and Form 3520",
}
RBI = (
    '<li><a href="https://www.rbi.org.in/commonman/english/scripts/FAQs.aspx?Id=3">RBI accounts FAQ</a>, '
    'NRO permissible debits and repatriability.</li>'
    '<li><a href="https://www.rbi.org.in/Scripts/NotificationUser.aspx?Id=10197">RBI Master Direction on Remittance of Assets</a>, '
    'paragraphs 3.2, 4.1 and 5 on eligibility, instalments, approval and tax.</li>'
)
TAX = (
    '<li><a href="https://www.incometax.gov.in/iec/foportal/sites/default/files/2026-03/En-Notified-IT-Rules-2026-20-03-2026.pdf#page=163">Income-tax Rules, 2026</a>, '
    'rule 220(1)–(3) and the specified list.</li>'
    '<li><a href="https://www.incometax.gov.in/iec/foportal/help/all-topics/e-filing-services/%20income%20tax%20forms-faq">Income Tax Department FAQs 23–27</a> on Forms 145 and 146.</li>'
)
FORMS = (
    "<p>For remittances from 1 April 2026, Form 145 replaces Form 15CA and Form 146 replaces Form 15CB. "
    "First establish whether the payment falls under rule 220 and whether the sum is chargeable to Indian tax. "
    "The bank’s document checklist is a separate question.</p>"
    "<ul><li><strong>Part A.</strong> For a chargeable payment where the relevant total for the tax year is ₹5 lakh or less.</li>"
    "<li><strong>Part B.</strong> Above ₹5 lakh for a chargeable sum covered by a qualifying Assessing Officer certificate or order. "
    "When Part B is furnished, Part C and Form 146 are unnecessary for that payment.</li>"
    "<li><strong>Part C.</strong> For a chargeable sum above that threshold under the accountant’s certificate route. The certificate is Form 146.</li>"
    "<li><strong>Part D.</strong> For a non-chargeable payment unless an exception in rule 220(3) removes the reporting requirement.</li></ul>"
)
ROUTES = (
    "<p><strong>Current income sent abroad.</strong> RBI permits remittance of current income such as rent, pension, dividends and interest from a non-resident ordinary (NRO) account. "
    "Keep evidence of the income and applicable Indian tax. This is a separate route from the annual asset limit.</p>"
    "<p><strong>Other eligible balances and assets.</strong> An eligible NRI or person of Indian origin may use the USD 1 million facility for the April–March financial year. "
    "It covers qualifying NRO balances, asset sale proceeds and inheritance together. Using several accounts does not multiply the limit. A transfer to an NRE account under this facility counts too.</p>"
)
LINKS = {
    GENERAL: (GENERAL + ".html", "Banking", "Current income and the annual asset limit"),
    CODE: (CODE + ".html", "Bank forms", "S0014 and other outward payment codes"),
    USA: (USA + ".html", "US reporting", "Transfers to the US and Form 3520"),
    "nre": ("nro-to-nre-transfer-limit-tax-form-145-146-15ca-15cb-documents-usd-1-million-2026.html", "Related", "NRO to NRE transfers"),
    "sale": ("sell-property-in-india-living-in-uk-usa-canada-australia-tax-both-countries-2026.html", "Related", "Selling an Indian property from abroad"),
    "inheritance": ("inherit-money-property-from-india-living-in-uk-usa-canada-australia-2026.html", "Related", "Inheriting money or property"),
    "forms": ("form-15ca-15cb-foreign-remittance-india.html", "Related", "Remittance tax forms"),
    "closure": ("how-to-close-nri-bank-account-from-abroad-nre-nro-closure-letter-form-repatriate-balance-usd-1-million-form-145-146-returning-nri-2026.html", "Related", "Closing a bank account from abroad"),
    "fema": ("fema-rules-for-nri-2026-savings-account-nro-property-agricultural-land-investment-repatriation-penalty.html", "Related", "FEMA rules for NRIs"),
    "outward": ("outward-remittance-purpose-code-list-india-2026-s1301-family-maintenance-s1302-gift-s0305-education-s1099-rbi-s-codes.html", "Related", "Outward payment codes"),
    "inward": ("inward-remittance-purpose-codes-list-india-2026-p0802-software-consultancy-p0803-p1005-p1006-p1007-p1301-for-freelancers-and-service-exporters.html", "Related", "Inward receipt codes"),
    "oci": ("can-oci-open-nre-nro-account-nri-bank-accounts-tax-repatriation-2026.html", "Related", "Bank accounts for OCI holders"),
    "property": ("us-citizen-buy-own-property-india-oci-fema-tax-fbar-2026.html", "Related", "US citizens owning Indian property"),
    "ldc": ("nri-india-property-ldc-lower-deduction-certificate.html", "Related", "Property withholding certificates"),
}


def render(slug, heading, description, lead, sections, faqs, related, howto=None):
    write_page(slug, page(
        slug=slug, title=TITLES[slug], description=description,
        keywords="NRO repatriation, " + TITLES[slug].split(" | ")[1],
        hero_kicker="/ NRI banking &middot; Updated 17 December 2026",
        hero_title_html=heading, hero_lead=lead, sections=sections, faqs=faqs,
        related=[LINKS[k] for k in related], howto=howto,
        cta_headline="", cta_body="", educational=True,
    ), newline="\n")


def write_general():
    steps = [
        ("Separate the credits", "Mark the source and date of each deposit. Split current income, old savings, sale proceeds and inherited funds. Ask the bank how to classify accumulated income and mixed balances."),
        ("Trace the source", "Match rent to leases and receipts, interest to bank certificates, sale proceeds to the purchase and sale deeds, and inheritance to the estate and distribution records."),
        ("Check the financial year", "List earlier transfers under the asset facility since 1 April, including transfers to NRE under that route. For instalments of the same remittance, use the same authorised dealer."),
        ("Check the tax position", "Gather withholding certificates, tax calculations and payment records. Confirm which part of Form 145, if any, applies and whether Form 146 is needed."),
        ("Confirm the bank instructions", "Check the current bank form, purpose code, beneficiary details and any source declaration. Save the application, bank acknowledgement and final credit advice together."),
    ]
    render(
        GENERAL, "Sending money from an NRO account. <em>What counts towards USD 1 million?</em>",
        "Separate NRO rent, pension and interest from sale proceeds and savings. Check the April–March limit, Forms 145 and 146 and the records the bank may need.",
        "The USD 1 million limit applies to eligible asset remittances. RBI separately permits sending current income abroad from an NRO account. Start by tracing each deposit, especially when rent and sale proceeds share the same account.",
        [
            ("/ Account routes", "Which money is moving?", ROUTES +
             "<p><strong>NRE and FCNR(B).</strong> Repatriable balances in these accounts can generally be sent abroad outside the NRO asset facility. Keep the account statement and confirm the bank’s requirements.</p>"),
            ("/ Example", "A property sale and rent in the same account",
             "<p>Suppose a bank has already processed USD 800,000 under the asset facility this financial year. A further USD 150,000 of qualifying sale proceeds would take usage to USD 950,000, leaving USD 50,000.</p>"
             "<p>If the bank separately verifies USD 12,000 of current rent for remittance abroad, that rent does not reduce the USD 50,000 balance. Keep the rent evidence separate from the sale deed and sale credits.</p>"
             "<p>For a property originally funded from abroad, keep the original inward transfer and NRE or FCNR(B) records. Have the bank confirm whether a separate property route applies before calculating the amount under the asset facility.</p>"),
            ("/ Documents", "How to prepare for an outward remittance",
             "<ol>" + "".join(f"<li><strong>{name}.</strong> {body}</li>" for name, body in steps) + "</ol>"
             "<p>For NRO balances, the RBI direction calls for an undertaking about the origin of the money. If a credit came from borrowing or another NRO account, raise that with the bank before signing any declaration.</p>"),
            ("/ Indian tax forms", "When does the bank need Form 146?", FORMS),
            ("/ Official references", "RBI and Income Tax Department guidance", "<ul>" + RBI + TAX + "</ul>"),
        ],
        [
            ("Does the USD 1 million limit reset on 1 January?", "No. The facility follows the Indian financial year from April to March. The year ending 31 March 2027 includes transfers made since 1 April 2026."),
            ("Can I use a second bank to increase the limit?", "No. Count eligible transfers together. Prior RBI approval is required to exceed the limit under the asset facility."),
            ("Can current rent be sent abroad after using the asset limit?", "RBI permits a separate route for current income. Show the bank the lease, account credits and applicable tax evidence so it can verify the source."),
            ("Is Form 146 compulsory for every NRO transfer over ₹5 lakh?", "No. Check chargeability, the tax-year aggregate, any applicable Assessing Officer order and the rule 220 exceptions."),
        ],
        [CODE, USA, "nre", "sale", "inheritance", "forms", "closure", "fema"],
        dict(name="How to prepare for an outward remittance", description="Source and bank records for NRO remittances.",
             steps=[dict(name=name, text=text) for name, text in steps]),
    )


def write_code():
    render(
        CODE, "S0014 or S1301? <em>Choosing an NRO purpose code.</em>",
        "What S0014 means, how it differs from S1301 and S1402, and what to check when an NRO transfer form and Form 146 show different purpose codes.",
        "S0014 means repatriation of non-resident deposits. S1301 covers family maintenance and savings. The fact that money leaves an NRO account does not by itself select the code or make Form 146 compulsory.",
        [
            ("/ Bank codes", "What does each code describe?",
             "<ul><li><strong>S0014</strong> covers repatriation of non-resident deposits. If moving deposit proceeds to your own account abroad, ask the bank to confirm its classification using the deposit record.</li>"
             "<li><strong>S1301</strong> describes family maintenance and savings. Tell the bank who will receive the money and why.</li>"
             "<li><strong>S1402</strong> describes interest on non-resident deposits. Keep the interest certificate and identify the principal separately.</li></ul>"
             "<p>For a property sale, rent, a refund or inherited money, describe the actual source and destination. Ask for the applicable code on the bank’s current outward remittance form. An inward receipt code serves a different purpose.</p>"),
            ("/ Form 146", "What if the bank and the certificate show different codes?",
             "<ol><li>Compare the intended recipient, amount, currency, source and reason for the transfer on both records.</li>"
             "<li>Ask the authorised dealer to confirm the classification in writing. If the balance mixes deposit principal and interest, ask whether it needs a breakdown.</li>"
             "<li>Where a certificate has been issued, show the bank’s answer to the issuing accountant. Resolve the mismatch before submitting the transfer and retain the corrected records.</li></ol>"
             "<p>Rule 220(3) lists certain non-chargeable payments, including the stated family maintenance and savings category. Selecting S1301 on a form cannot turn a different transaction into an exempt one.</p>"),
            ("/ Example", "A fixed deposit matures.",
             "<p>A ₹10 lakh principal and ₹70,000 interest arrive together. The bank statement shows one credit of ₹10.70 lakh. Keep the original funding proof and maturity advice with the interest and tax details. This lets the bank check the two components before confirming the code.</p>"
             f'<p>See the <a href="{GENERAL}.html">NRO remittance checklist</a> for current income, the USD 1 million asset limit and the four parts of Form 145.</p>'),
            ("/ Sources", "Check the code against the actual transfer",
             '<ul><li><a href="https://www.hdfcbank.com/content/bbp/repositories/723fb80a-2dde-42a3-9793-7ae1be57c87f/?path=%2FFooter%2FNeed+Help%2FFAQ%2FFAQ+pdf%2FSimplified_Form_A2.pdf">HDFC Bank Form A2</a>, payment purpose codes. This is one bank’s reference list.</li>'
             + TAX + RBI + "</ul>"),
        ],
        [
            ("Is S0014 the purpose code for every NRO transfer?", "No. It describes repatriation of non-resident deposits. The bank must classify the underlying transaction."),
            ("Does S0014 require Form 146?", "The code alone cannot answer this. Form 146 supports Part C of Form 145. First check whether the sum is chargeable and which reporting route applies."),
            ("Does an NRO purpose code decide the USD 1 million limit?", "No. Current income remitted abroad and qualifying asset remittances follow separate RBI provisions. Document the source of each amount."),
        ],
        [GENERAL, USA, "outward", "inward", "fema", "closure", "oci"],
    )


def write_usa():
    render(
        USA, "Moving money from India to the USA. <em>Whose money is it?</em>",
        "Moving savings, property proceeds or an inheritance to the US? Check India’s NRO rules, the Form 3520 gift threshold, FBAR and Form 8938 separately.",
        "Transferring your own savings from India to your US account does not by itself create a foreign gift. Check how you acquired the money, when you received it and which Indian accounts you held. These questions affect different reporting obligations.",
        [
            ("/ Before wiring", "Separate the original event from the transfer.",
             "<ul><li><strong>Own savings.</strong> Match the names on the sending and receiving accounts and keep the original earnings and deposit records.</li>"
             "<li><strong>Sale of Indian property.</strong> Keep purchase and sale deeds, improvement costs, withholding records and tax payments. Check the gain for the sale year. US citizens and resident aliens generally report worldwide income, even if proceeds remain in India.</li>"
             "<li><strong>Gift or inheritance.</strong> Identify the donor or estate, its US tax status, the date and value received, and any related donors. Preserve the gift or estate records separately from the later wire confirmation.</li></ul>"),
            ("/ Indian bank", "What counts towards India’s USD 1 million facility?", ROUTES +
             f'<p>Confirm Indian taxes and the applicable <a href="{GENERAL}.html">Form 145 and Form 146 requirements</a> before sending. A large transfer alone cannot establish a certificate requirement.</p>'),
            ("/ US recipient", "When does Form 3520 come into the picture?",
             "<p>For a US person receiving gifts or bequests from a nonresident alien individual or a foreign estate, the relevant annual total must <strong>exceed USD 100,000</strong> for this reporting threshold. Include amounts from foreign persons the recipient knows or has reason to know are related to that donor or estate.</p>"
             "<p>For example, USD 65,000 and USD 40,000 from the same qualifying foreign parent in one tax year total USD 105,000. The recipient crosses the threshold even though neither payment exceeds it alone. The reporting test concerns receipt of the gift, which can precede a transfer from India.</p>"
             "<p>Foreign companies, partnerships and trusts have different rules. Do not use the individual donor threshold for those cases.</p>"),
            ("/ Indian accounts", "Check FBAR and Form 8938 separately.",
             "<p>For a US person with a financial interest in or signature authority over reportable foreign accounts, check whether their combined value exceeded USD 10,000 at any point in the calendar year. Emptying the account before year-end does not erase its earlier balance. Keep the annual statements even if the account was closed.</p>"
             "<p>Form 8938 has different asset coverage and thresholds that depend on filing status and where the taxpayer lives. Filing one report does not replace the other.</p>"),
            ("/ Official references", "US and Indian rules",
             '<ul><li><a href="https://www.irs.gov/businesses/gifts-from-foreign-person">IRS guidance on foreign gifts and bequests</a> and <a href="https://www.irs.gov/individuals/international-taxpayers/us-citizens-and-resident-aliens-abroad">worldwide income</a>.</li>'
             '<li><a href="https://www.irs.gov/businesses/comparison-of-form-8938-and-fbar-requirements">IRS comparison of FBAR and Form 8938</a>.</li>'
             + RBI + TAX + "</ul>"),
        ],
        [
            ("Does a USD 100,000 transfer between my own accounts trigger Form 3520?", "The wire itself is not a gift. Check separately whether you previously received a reportable foreign gift, estate distribution or trust distribution."),
            ("Is the Indian repatriation year the same as the FBAR year?", "No. The Indian asset facility runs from April to March. FBAR follows the calendar year."),
            ("What if a property sale and the US transfer happen in different years?", "Keep both dates. Review the sale in the relevant tax year, the account balances for every applicable reporting period and the later remittance with the Indian bank."),
        ],
        [GENERAL, CODE, "inheritance", "property", "ldc", "closure"],
    )


if __name__ == "__main__":
    write_general()
    write_code()
    write_usa()
