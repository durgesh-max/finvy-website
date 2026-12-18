"""NRI seller guide for the timing and scope of lower deduction certificates."""
from build_lib import page, write_page
from build_batch_jl_ca_for_nri_india import SLUG as CONSULT

SLUG = "nri-india-property-ldc-lower-deduction-certificate"
TITLE = "Lower TDS certificate for an NRI property sale | Form 128"
DESC = "When can a buyer use a lower TDS rate on an NRI property sale? Check Form 128, advances already paid, the certificate limit and any excess tax deducted."
ACT = "https://www.incometaxindia.gov.in/documents/d/guest/income_tax_act_2025_as_amended_by_fa_act_2026-pdf#page=494"
RULES = "https://www.incometaxindia.gov.in/documents/81799/11848482/En-Notified-IT-Rules-2026-20-03-2026.pdf/a332bf2a-da14-8b94-dde2-5a2ea1428318?t=1773990110473#page=158"
REPORT = "https://www.incometax.gov.in/iec/foportal/help/all-topics/e-filing-services/form-141-faqs"
TASK = "What documents should the seller gather for Form 128?"
STEPS = [
    ("Confirm ownership and residence", "Gather the seller’s PAN, travel dates for the tax year, title deed, ownership shares and any inheritance documents. Confirm Indian tax residence separately for each seller."),
    ("List the payments", "Keep the draft agreement, buyer details, payment schedule, advance receipts, bank entries and any TDS records. Record when each buyer credited or paid each amount."),
    ("Support the estimate", "Collect purchase and improvement costs, transfer expenses, the capital gain calculation and estimates of other income. Keep earlier returns, outstanding demands, advance tax and tax credits available."),
]
FAQS = [
    ("What is the LDC rate for an NRI property sale?", "There is no single lower deduction certificate rate for all NRI sellers. The buyer checks the rate or nil deduction stated in the issued certificate for the covered payment."),
    ("Is Form 13 still used for an NRI selling property?", "For the tax year starting 1 April 2026, the seller’s application under section 395(1) uses Form 128. Form 13 is the earlier form number."),
    ("Can both buyers use one buyer’s certificate?", "Check the deductor identified on the certificate. A certificate covering one named buyer does not automatically cover a second buyer’s share."),
    ("Will the seller get a refund if the buyer already deducted TDS?", "A refund depends on the tax due for the year and the credits allowed. Reconcile the deduction with the buyer’s records and the tax credit shown against the seller’s PAN before claiming credit in the return."),
]
RELATED = [
    ("nri-property-tds-ldc-calculator", "Calculate the amount covered by a certificate"),
    ("nil-lower-tds-certificate-form-128-formerly-form-13-section-395-how-to-apply-2026", "Form 128 application process"),
    ("nri-selling-indian-property-capital-gains", "Capital gains on an Indian property sale"),
    ("sell-property-in-india-living-in-uk-usa-canada-australia-tax-both-countries-2026", "Reporting a sale in two countries"),
    ("income-tax-act-2025-section-mapping-old-vs-new-54-is-82-80c-is-123-nri", "Earlier and current section numbers"),
    ("old-vs-new-income-tax-form-numbers-2026-15ca-145-15cb-146-10f-41", "Earlier and current form numbers"),
    ("durgesh", "CA Durgesh Chavda at Bharat Quantum Prospera"),
]


def build():
    checklist = "".join(f"<li><strong>{n}.</strong> {t}</li>" for n, t in STEPS)
    sections = [
        ("/ Before the first payment", "Can the buyer use a lower rate while Form 128 is pending?",
         '<p>No. Check the tax deduction at source (TDS) obligation before the first credit or payment, including a token advance. A pending application gives the buyer no authority to apply the requested rate. Waiting for registration can leave an earlier payment unresolved.</p>'
         f'<p>Under <a href="{ACT}">section 395(1) of the Income-tax Act, 2025</a>, the Assessing Officer considers the seller’s total income. <a href="{RULES}">Rule 213(3)</a> also takes account of earlier years, existing liabilities and taxes already paid or credited. A small expected gain alone cannot tell you the rate.</p>'),
        ("/ Worked example", "What if the buyer already paid an advance?",
         '<p>Suppose an NRI sells a flat in Anand for ₹80 lakh. The buyer pays ₹8 lakh in November. A certificate valid from 1 December covers up to ₹60 lakh of specified payments by that buyer. Assume no earlier use of the limit and no credit of the balance before December.</p>'
         '<ul><li><strong>November advance of ₹8 lakh.</strong> This falls outside the stated dates. Check what the buyer deducted, deposited and reported for November. If a deduction was missed, have that payment reviewed separately.</li>'
         '<li><strong>December balance of ₹72 lakh.</strong> With the certificate still valid, up to ₹60 lakh can use its rate. The remaining ₹12 lakh requires a separate withholding calculation under the applicable rules.</li></ul>'
         '<p>The ₹60 lakh limit applies to the payment amount. The final tax on the gain still depends on the seller’s return and circumstances.</p>'
         '<p><a href="how-to-use-nri-india-property-tds-ldc-calculator-guide.html">Work through an instalment when some of the limit has already been used</a>.</p>'),
        ("/ Seller records", TASK,
         f'<ol>{checklist}</ol><p>For a Gujarat sale, use the <a href="{CONSULT}.html">Gujarat property records checklist</a> to match the property description and ownership details to the agreement.</p>'),
        ("/ Certificate checks", "Which payments can use the certificate?",
         f'<p>Match the buyer, seller, specified payment, validity period and unused amount to the issued document. Confirm that the officer has not cancelled it. Keep a running total of the gross amounts already covered. See <a href="{RULES}">rule 213(7)–(9)</a>.</p>'
         '<p>For joint ownership, prepare one line per buyer and seller share. Record the gross payment, date, applicable certificate, amount covered, TDS and balance of the limit after each instalment.</p>'),
        ("/ Buyer records", "How do Form 129 and Form 141 differ?",
         f'<p><strong>Form 129.</strong> If the buyer considers that only part of a payment to a non-resident is chargeable in India, the buyer can apply to the Assessing Officer to determine that proportion under <a href="{ACT}">section 395(2)</a> and <a href="{RULES}">rule 214</a>. The proportion tells the buyer how much of the payment is chargeable. The rate is a separate question.</p>'
         f'<p><strong>Form 141 Schedule E.</strong> From 1 October 2026, a resident individual or resident Hindu undivided family buying property from a non-resident can use this schedule to report qualifying deductions under section 393(2), table entry 17. Other buyers use the applicable TAN-based statements. See the <a href="{REPORT}">Income Tax Department’s Form 141 FAQs</a>.</p>'
         '<p><a href="buying-property-from-nri-no-tan-form-141-from-1-october-2026.html">Check reporting dates and the buyer’s TDS certificate</a>.</p>'),
        ("/ After the sale", "What if TDS exceeds the seller’s final tax?",
         '<p>Match each buyer’s TDS certificate and payment details to the tax credit recorded against the seller’s PAN. If a credit is missing, ask the buyer to check the PAN, amount and filing details and correct any reporting error.</p>'
         '<p>Calculate the gain and other taxable income for the year. Claim eligible credit in the Indian income tax return. A refund may arise if credits exceed the final liability. Keep the sale papers and deduction records until the return and any mismatch are resolved.</p>'),
    ]
    doc = page(
        slug=SLUG, title=TITLE, description=DESC, keywords="NRI property sale, lower deduction certificate, Form 128, TDS refund",
        hero_kicker="/ NRI property sales &middot; Updated 18 December 2026",
        hero_title_html="Lower TDS certificate for an NRI property sale <em>When can the buyer use it?</em>",
        hero_lead="An NRI seller can apply for lower or nil deduction using Form 128 (formerly Form 13). The buyer can use the approved rate only for payments the issued certificate covers. Check any advance separately. The certificate does not settle the seller’s final income tax.",
        sections=sections, faqs=FAQS, related=[(slug+".html", "Related", label) for slug, label in RELATED],
        educational=True, cta_headline="", cta_body="",
        howto={"name": TASK, "description": DESC, "steps": [{"name": n, "text": t} for n, t in STEPS]})
    doc = doc.replace('href="insights.html" class="back"', 'href="all-guides.html" class="back"')
    doc = doc.replace("Prepared with AI assistance for general information.", "Prepared with AI assistance in research and drafting. General information only.")
    write_page(SLUG, doc, newline="\n")


if __name__ == "__main__":
    build()
