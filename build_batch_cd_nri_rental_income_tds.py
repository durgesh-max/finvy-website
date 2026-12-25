"""NRI rent, tenant reporting and bank credits. Retain the published URL."""
from build_lib import page, write_page
from build_batch_jl_ca_for_nri_india import SLUG as CONSULT

SLUG = "nri-rental-income-india-tenant-tds-31-2-percent-tan-form-144-2026"
TITLE = "TDS on rent paid to an NRI landlord | FY 2026–27"
DESC = "Does TDS apply below ₹50,000? Check the tenant’s TAN, Form 144 dates, a ₹30,000 rent example and when an NRI landlord can receive rent in an NRE account."
ACT = "https://www.incometaxindia.gov.in/documents/d/guest/income_tax_act_2025_as_amended_by_fa_act_2026-pdf"
FINANCE = "https://www.incometaxindia.gov.in/documents/d/guest/finance-act-2026-pdf-1"
RULES = "https://www.incometax.gov.in/iec/foportal/sites/default/files/2026-03/En-Notified-IT-Rules-2026-20-03-2026.pdf"
RBI = "https://www.rbi.org.in/scripts/NotificationUser.aspx?Id=10198"
FAQ = "https://www.rbi.org.in/commonperson/Upload/English/FAQs/PDFs/Accountresidents16012025.pdf#page=2"
MANUAL = "https://www.incometax.gov.in/iec/foportal/newformpage/forms/form144-um"
TASK = "How a tenant can prepare the rent and TDS records"
STEPS = [
    ("Identify the owner", "Check the lease, the landlord’s PAN and their Indian income-tax residence for the year. If there are joint owners, confirm each share and each owner’s status."),
    ("Check the deduction", "Register the tenant’s tax deduction account number (TAN) on the filing portal. Check the rate and any valid certificate before paying or crediting rent."),
    ("Reconcile the quarter", "Match gross rent, tax withheld, net transfers and deposit challans to each landlord. Keep the Form 144 acknowledgement and give the owner the TDS certificate."),
]
FAQS = [
    ("Is TDS required on ₹30,000 rent paid to an NRI?",
     "Generally yes for taxable Indian rent paid to a non-resident landlord. The ₹50,000 monthly threshold belongs to the resident rent rules."),
    ("Does paying rent into an NRO account remove the tenant’s TDS duty?",
     "No. The landlord’s income-tax residence and the payment determine withholding. The bank account alone does not decide it."),
    ("Can the tenant use Form 141 for NRI rent?",
     "For ordinary rent paid to a non-resident, use the TAN and quarterly Form 144 process. The separate Form 141 Schedule E procedure concerns a property purchase."),
    ("Can the tenant reduce TDS as soon as the landlord applies in Form 128?",
     "An application alone does not change the rate. Verify that an issued certificate covers the tenant, landlord, rent, period and amount before applying its terms."),
]
RELATED = [
    (CONSULT, "Gujarat property records and NRI tax documents"),
    ("best-ca-for-nri-tax-return-filing-india-2026", "NRI return and TDS records"),
    ("repatriate-money-from-india-to-abroad-nro-usd-1-million-15ca-15cb-2026", "Sending funds abroad from an NRO account"),
    ("nil-lower-tds-certificate-form-128-formerly-form-13-section-395-how-to-apply-2026", "Form 128 applications"),
    ("nri-rental-income-tds-refund-calculator-31-2-percent-vs-actual-tax-2026", "Rent and refund estimates for FY 2025–26"),
    ("nri-property-management-india-from-abroad-power-of-attorney-rent-tds-itr-repatriation-2026", "Managing property from abroad"),
    ("tds-on-rent-limit-fy-2026-27-section-393-194ib-194i-194ia-property-purchase-1-percent-nri-landlord", "Resident rent thresholds"),
    ("income-from-house-property-calculation-deductions-30-percent-home-loan-interest-new-regime-2026", "House property income calculation"),
    ("buying-property-from-nri-no-tan-form-141-from-1-october-2026", "Buying property from a non-resident"),
    ("old-vs-new-income-tax-form-numbers-2026-15ca-145-15cb-146-10f-41", "Old and new form numbers"),
]


def build():
    checklist = "".join(f"<li><strong>{name}.</strong> {text}</li>" for name, text in STEPS)
    sections = [
        ("/ Tenant", "Which rule applies below ₹50,000 a month?",
         f'<p>For rent paid to a resident, see <a href="{ACT}#page=468">section 393(1), table item 2</a>. For ordinary taxable rent paid to a non-resident, see <a href="{ACT}#page=475">section 393(2)</a> and <a href="{ACT}#page=479">table item 17</a>. Deduct at the earlier of credit to the landlord or payment. Confirm the landlord’s status even if a relative collects the rent.</p>'
         f'<p>Suppose an individual rents a flat in Rajkot for ₹30,000 a month from a non-resident Indian owner. Assume the full rent is subject to withholding, with no surcharge, treaty reduction or lower deduction certificate. The <a href="{FINANCE}#page=90">30% base rate</a> gives ₹9,000. The <a href="{FINANCE}#page=29">4% cess on that tax</a> adds ₹360. The tenant deposits <strong>₹9,360</strong> and pays the owner <strong>₹20,640</strong>. The effective rate in this example is 31.2%.</p><p><strong>What if the monthly rent is ₹1.4 lakh?</strong> Under the same assumptions, ₹1,40,000 × 31.2% gives ₹43,680 in TDS. The landlord receives ₹96,320. These two amounts add up to the agreed gross rent. If the lease promises a fixed amount after tax, have that clause reviewed before using this calculation.</p>'),
        ("/ Bank account", "Can an NRI receive rent in an NRE account?",
         f'<p>Yes, subject to the bank’s checks. An NRO account can receive Indian rent. For an NRE credit, the authorised dealer must be satisfied that the rent is the account holder’s current income and that applicable tax has been deducted, paid or provided for. See <a href="{RBI}">RBI Master Direction on Deposits and Accounts, paragraph 4.7</a> and the <a href="{FAQ}">RBI account comparison</a>.</p>'
         '<p>Before changing the payment instructions, ask the bank what proof it needs. Keep the lease, evidence of ownership, rent ledger and tax records. If the property is sold, check the sale proceeds separately.</p>'),
        ("/ Checklist", TASK, f"<ol>{checklist}</ol>"
         '<p><strong>Two owners, one rent payment?</strong> If the ownership records and lease agree on a 60/40 split of ₹30,000, record ₹18,000 and ₹12,000 separately before withholding. Confirm each owner’s tax residence and payment instructions. If the lease and ownership records disagree, resolve the split before using this example.</p>'
         '<p>If a relative or manager collects rent, match the tenant’s payment reference to the transfer received by the owner. Use the <a href="nri-property-management-india-from-abroad-power-of-attorney-rent-tds-itr-repatriation-2026.html#rent-sheet">printable rent worksheet</a> to separate tax withheld, manager fees and approved repair costs.</p>'),
        ("/ Calendar", "When are the tax deposit and Form 144 due?",
         f'<p>For a private tenant under <a href="{RULES}#page=161">Rule 218(2)</a>, the usual deposit deadline is seven days after month-end. For March rent credited or paid in March, the usual deadline is 30 April. The quarterly statement has a separate deadline.</p>'
         f'<p>For rent credited and paid in December 2026, with tax deducted that month, the ordinary deposit deadline is <strong>7 January 2027</strong>. The <a href="{MANUAL}">Form 144 manual</a> gives <strong>31 January 2027</strong> for the October–December statement and <strong>31 May 2027</strong> for January–March. Check for any official extensions.</p>'
         f'<p>Give the landlord Form 131 within 15 days of the statement due date under <a href="{RULES}#page=160">Rule 215, table item 2</a>. If a month was missed, reconstruct the payment and deduction dates and review the deposit, interest and any statement correction before filing.</p>'),
        ("/ Landlord", "Will the landlord receive a refund?",
         f'<p>Compare the tax credit with the final tax on all relevant income. For a normally let flat, <a href="{ACT}#page=53">sections 21 and 22</a> cover annual value, municipal taxes actually paid by the owner, the 30% standard deduction on annual value and eligible loan interest. The tenant does not subtract that standard deduction from the monthly rent when calculating ordinary withholding.</p>'
         '<p>Match the rent ledger and certificates to the tax credits on the portal. If the tenant used an incorrect PAN, ask the tenant to check the statement and correct it where necessary. Claim any excess credit through the applicable return. A refund depends on the final computation.</p><p>For a credit mismatch, note the quarter, tax withheld and credit shown. The <a href="contact.html#methods">contact page</a> explains what to include without sending a PAN or tax statement.</p>'
         f'<p>If the expected tax is lower, the landlord can apply in Form 128 under <a href="{RULES}#page=158">Rule 213</a>. Keep the issued certificate and track the amount used. An application receipt does not authorise a reduced deduction.</p>'),
    ]
    doc = page(
        slug=SLUG, title=TITLE, description=DESC, keywords="NRI rent, tenant TDS, Form 144, NRE rent credit",
        hero_kicker="/ Indian rental income &middot; FY 2026–27",
        hero_title_html="TDS on rent paid to an NRI landlord <em>What if rent is below ₹50,000?</em>",
        hero_lead="For FY 2026–27, a tenant paying taxable Indian rent to a non-resident landlord generally deducts tax even below ₹50,000 a month. Check the landlord’s tax residence first. The bank account used for rent is a separate question.",
        sections=sections, faqs=FAQS, related=[(slug+".html", "Related", label) for slug, label in RELATED],
        educational=True, cta_headline="", cta_body="",
        howto={"name": TASK, "description": DESC, "steps": [{"name": n, "text": t} for n, t in STEPS]})
    doc = doc.replace('href="insights.html" class="back"', 'href="all-guides.html" class="back"')
    doc = doc.replace("Prepared with AI assistance for general information.", "Prepared with AI assistance in research and drafting. General information only.")
    write_page(SLUG, doc, newline="\n")


if __name__ == "__main__":
    build()
