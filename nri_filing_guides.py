"""Keep historical URLs. One guide prepares a return, the other explains delegated access."""
from build_lib import page, write_page
from build_batch_jl_ca_for_nri_india import SLUG as CONSULT, PORTAL, TAX

FILING = "best-ca-for-nri-tax-return-filing-india-2026"
CHOICE = "which-ca-is-best-for-nri-tax-filing-india"
TITLES = {
    FILING: "NRI tax return filing in India | Documents and TDS refunds",
    CHOICE: "How to choose a CA for NRI tax filing in India | Portal access",
}
AIS = "https://www.incometax.gov.in/iec/foportal/ais-faq"
CREDIT = "https://www.incometax.gov.in/iec/foportal/help/e-filing-manage-tax-credit-mismatch-faq"
VERIFY = "https://www.incometax.gov.in/iec/foportal/itr-v-faqs"
ICAI = "https://traceamember.icai.org/"
MY_CA = "https://www.incometax.gov.in/iec/foportal/help/how-to-work-with-ca"
CA_FAQ = "https://www.incometax.gov.in/iec/foportal/help/work-with-ca-faq"
COMMON = [
    ("durgesh", "CA Durgesh Chavda, founder of Bharat Quantum Prospera"),
    (CONSULT, "NRI tax consultation and Gujarat property records"),
    ("income-tax-act-2025-section-mapping-old-vs-new-54-is-82-80c-is-123-nri", "Earlier and current income tax sections"),
]


def render(slug, description, keywords, title, lead, task, steps, sections, faqs, related):
    checklist = "".join(f"<li><strong>{heading}.</strong> {body}</li>" for heading, body in steps)
    doc = page(
        slug=slug, title=TITLES[slug], description=description, keywords=keywords,
        hero_kicker="/ NRI tax filing &middot; Updated 18 December 2026",
        hero_title_html=title, hero_lead=lead,
        sections=[("/ Checklist", task, f"<ol>{checklist}</ol>"), *sections],
        faqs=faqs, related=[(key+".html", "Related", label) for key, label in related + COMMON],
        educational=True, cta_headline="", cta_body="",
        howto={"name": task, "description": description, "steps": [{"name": n, "text": t} for n, t in steps]})
    doc = doc.replace('href="insights.html" class="back"', 'href="all-guides.html" class="back"')
    doc = doc.replace("Prepared with AI assistance for general information.", "Prepared with AI assistance in research and drafting. General information only.")
    write_page(slug, doc, newline="\n")


def build_filing():
    render(
        FILING,
        "Prepare an Indian return for AY 2026–27 from abroad. Check ITR-2 or ITR-3, reconcile rent and sale proceeds with Form 26AS and AIS, and review a TDS refund.",
        "NRI income tax return, ITR-2, ITR-3, TDS refund, Form 26AS",
        "NRI tax return filing in India <em>What records do you need?</em>",
        "Start with travel dates, Indian income statements and tax deducted at source (TDS). Match each payment to its tax credit before estimating a refund. For income earned from April 2025 to March 2026, check the forms for assessment year (AY) 2026–27.",
        "How to prepare an Indian tax return from abroad",
        [
            ("Confirm the year and residence", "List arrivals and departures, earlier India stays and the reason for each move. Check Indian tax residence for that year before choosing a return form."),
            ("Separate the income sources", "Collect bank interest certificates, rental agreements, broker statements and property deeds as applicable. Identify each co-owner’s share and keep any treaty documents separately."),
            ("Match each tax credit", "Record the payer, gross amount, tax deducted and net bank receipt. Compare the TDS certificate with Form 26AS and check the Annual Information Statement (AIS) for missing or duplicate entries."),
        ],
        [
            ("/ Return form", "Should an NRI use ITR-2 or ITR-3?",
             f'<p>For AY 2026–27, a non-resident individual with rent, interest or capital gains and no business or professional income generally uses ITR-2. If the individual has income taxable as business or professional profits, review ITR-3. The <a href="{PORTAL}">Income Tax Department’s non-resident return guide</a> lists both forms.</p>'
             '<p>If you moved back to India, check residence again for the year of return. A bank account label alone cannot establish Indian income tax residence.</p>'),
            ("/ Rent example", "Why is the bank deposit smaller than the rent?",
             '<p>Suppose a tenant in Rajkot records ₹50,000 rent and transfers ₹40,000. The difference is ₹10,000. Check the rent statement and deduction certificate before treating that difference as TDS. A repair adjustment or deposit could also explain it.</p>'
             '<p>If the certificate confirms ₹10,000 TDS, match that amount to the tenant’s entry in Form 26AS. Keep the gross rent, credit and bank receipt on the same line. The figures illustrate reconciliation only. They do not set a withholding rate.</p>'),
            ("/ Missing credit", "What if the TDS certificate and Form 26AS disagree?",
             f'<p>Check the PAN, year and payer first. Ask the deductor to correct any error in its TDS statement. Use <a href="{AIS}">AIS feedback</a> for inaccurate information there and track the TDS correction separately. See the <a href="{CREDIT}">official tax credit mismatch FAQs</a>.</p>'
             '<p>For a property sale, match each buyer’s payments and certificates to the sale deed. Keep acquisition and improvement records for the gain calculation. Sale proceeds, taxable gains and TDS are three different amounts.</p>'),
            ("/ After filing", "How do I check the refund and verification?",
             f'<p>Compare eligible credits with the tax due on the complete return. A refund may arise if credits exceed the final liability. Save the computation, filed return and acknowledgement. Check verification status and the <a href="{VERIFY}">Department’s verification instructions</a>. Keep the processing intimation to compare with the refund claimed.</p>'
             '<p>If a return has already been filed or a deadline has passed, identify the filing date, verification status and any notice before <a href="nri-missed-itr-deadline-what-to-do-india.html">checking the available correction or late filing route</a>.</p>'),
        ],
        [
            ("Is the TDS amount my refund?", "Only the excess of eligible credits over the final tax liability may be refundable. Include the other income and taxes for that year in the calculation."),
            ("Can an NRI use ITR-2 for Indian rent and interest?", "For AY 2026–27, generally yes if the individual is non-resident for Indian tax purposes and has no business or professional income."),
            ("What should joint owners check?", "Compare the deed, each owner’s share, the amounts paid and the PAN against which each payer reported TDS. Resolve any inconsistent allocation before claiming the credit."),
            ("What should I keep after filing from abroad?", "Keep the full return, computation, acknowledgement, verification confirmation and any later intimation. Retain records supporting the figures and any corrections."),
        ],
        [
            (CHOICE, "Checking a CA and managing portal access"),
            (TAX, "NRI taxation in India"),
            ("which-itr-to-file-for-nri-ay-2026-27-itr-2-itr-3-refund-80c-deductions", "ITR forms for AY 2026–27"),
            ("nri-rental-income-india-tenant-tds-31-2-percent-tan-form-144-2026", "Rental income and tenant records"),
            ("nri-salary-taxable-in-india-remote-work-indian-employer-tds-2026", "Salary and remote work"),
            ("nri-epf-pf-withdrawal-process-online-tax-form-19-15g-2026", "Provident fund withdrawals"),
            ("for-foreign-clients", "Cross-border matters"),
        ])


def build_choice():
    render(
        CHOICE,
        "Check a CA’s ICAI membership, agree on the Indian and overseas filing scope and use My CA for supported forms without sharing a password or OTP.",
        "CA for NRI tax filing, My CA, ICAI membership, e-Filing portal",
        "How to choose a CA for NRI tax filing <em>Who needs access to what?</em>",
        "Check the chartered accountant’s membership and agree in writing who will prepare, review, submit and verify the return. Keep your e-Filing password and one-time passwords (OTPs) private. For supported forms, use the portal’s My CA service.",
        "How to check a CA before sending tax records",
        [
            ("Check the person", "Ask for the full name and ICAI membership number. Match them to the official record. For a certificate, identify who will sign and check the authority required for that work."),
            ("Define the work", "List the tax year, countries and sources of income. Agree which returns, calculations and follow-up questions are included and who will handle overseas reporting."),
            ("Agree on access and review", "Choose a secure document channel. Ask for a draft return and computation before submission. Record who will verify the return and where the acknowledgement will be kept."),
        ],
        [
            ("/ Membership", "Where can I verify a chartered accountant?",
             f'<p>Use the Institute of Chartered Accountants of India’s <a href="{ICAI}">Trace a Member</a> with the membership registration number. Resolve name discrepancies before sharing financial records. For a certificate, check the signing requirements separately. See <a href="how-to-verify-ca-membership-number-udin-verification-icai-certificate-of-practice-india-2026.html">membership, practice status and document verification</a>.</p>'),
            ("/ Portal access", "Does a CA need my income tax password or OTP?",
             f'<p>Keep both private. Sign in yourself. For a supported form, open <strong>Authorized Partners → My Chartered Accountant(s)</strong>. Check the name displayed for the membership number. Once the CA accepts the addition, select the intended form and check the period and details before assigning it.</p>'
             f'<p>Adding a CA and assigning a form are separate actions. Confirm that the exact task is available. If you only need a draft, agree on the documents required and retain control of submission. See the <a href="{MY_CA}">My CA manual, sections 3.2 and 3.3</a>.</p>'),
            ("/ Scope example", "What if I sold a home in Gujarat while living overseas?",
             '<p>For a Vadodara property sale, ask who will calculate the Indian gain, reconcile each buyer’s TDS and follow up on a missing credit. Identify who will check the sale in your country of residence and whether they need the Indian return or proof of taxes paid.</p>'
             '<p>For an inherited property, flag missing acquisition records early. If the sale proceeds will move abroad, list the bank’s documentation request separately from the tax return work.</p>'),
            ("/ Handover", "What should I check when the work ends?",
             f'<p>Keep your return, computation, acknowledgement and verification record. Review active assignments. The <a href="{CA_FAQ}">My CA FAQs</a> describe withdrawing an assignment or deactivating a CA. Check the filing status separately before assuming any earlier submission has changed.</p>'),
        ],
        [
            ("How do I check the CA’s name?", "Compare the name and membership number with ICAI’s Trace a Member record and check the name displayed by the e-Filing portal before assigning a form."),
            ("Does adding a CA assign every form?", "No. After acceptance, select and assign the supported form for the intended period. Review existing assignments separately."),
            ("Is an overseas return included in an Indian filing?", "Confirm the countries and forms covered in writing. Identify who will handle any separate foreign filing or foreign tax credit calculation."),
            ("Can I review the computation before filing?", "Agree on a review step before submission. Check residence, income, tax credits, bank details and the proposed tax payable or refund against your records."),
        ],
        [
            (FILING, "NRI income tax return documents and refunds"),
            ("nri-returning-india-tax-rnor-transition", "Tax residence when returning to India"),
        ])


if __name__ == "__main__":
    build_filing()
    build_choice()
