"""Keep the gift route, Indian tax exception and overseas reporting tests separate."""
from build_lib import page, write_page
from build_batch_jl_ca_for_nri_india import GIFT as SLUG, SLUG as CONSULT

TITLE = "Gift to an NRI by a resident Indian | LRS, NRO and tax"
DESC = "Compare a rupee gift to an NRI with money sent to parents in India. Check the donor’s LRS limit, family relationship, TCS and US Form 3520."
RBI = "https://rbi.org.in/commonman/english/Scripts/FAQs.aspx?Id=1834"
LAW = "https://www.incometaxindia.gov.in/documents/d/guest/income_tax_act_2025_as_amended_by_fa_act_2026-pdf"
RULE = "https://www.mca.gov.in/Ministry/pdf/NCARules_Chapter1.pdf#page=5"
FCRA = "https://fcraonline.nic.in/home/PDF_Doc/fc_faq_04102022.pdf#page=3"
IRS = "https://www.irs.gov/businesses/gifts-from-foreign-person"
USA = "how-to-repatriate-money-from-india-to-usa-nro-usd-1-million-form-145-146-property-sale-inheritance-tax-form-3520-2026"
TASK = "What records should both sides keep?"
STEPS = [
    ("Identify the parties", "Record the donor, recipient, relationship, citizenship, country of residence and the reason for the payment. Retain evidence of the relationship."),
    ("Document the gift", "Keep a truthful dated gift letter, source of funds, amount and currency. Preserve the bank debit, transfer reference and matching credit. Record any repayment obligation as such."),
    ("Reconcile the year", "List earlier LRS use, any tax collected, receipt dates and related donors. Keep the Indian April to March totals separate from any US calendar-year totals."),
]
FAQS = [
    ("How much can a resident Indian gift to an NRI close relative under LRS?", "The ordinary USD 250,000 limit is shared across the resident donor’s permitted LRS uses for the Indian financial year. Count earlier uses before planning a gift."),
    ("Should a local rupee gift go to NRE or NRO?", "RBI FAQ 26 identifies the NRO account for this close-relative rupee gift. Check an overseas remittance separately."),
    ("Does the same LRS ceiling apply when an NRI sends money home?", "The Indian resident donor’s LRS limit does not set the ceiling for a transfer from overseas savings to India. Check the sending country, bank and recipient rules."),
    ("Is every family transfer a gift?", "No. A transfer of your own funds, a loan, a reimbursement, consideration for a sale and a genuine gift have different evidence and consequences."),
]
RELATED = [
    (CONSULT, "NRI tax consultation and Gujarat property records"),
    (USA, "US reporting and transfers of existing savings"),
    ("how-to-send-money-to-nre-account-from-india-parents-gift-to-nri-nro-route-lrs-nro-to-nre-transfer-form-145-146-2026", "Rupee gifts and NRO accounts"),
    ("nri-send-money-to-from-india-checker", "Money transfer checklist"),
    ("send-money-uk-to-india-india-to-uk-nri-tax-fema-2026", "UK transfers"),
    ("send-money-usa-to-india-india-to-usa-nri-tax-fema-2026", "US transfers"),
    ("send-money-canada-to-india-india-to-canada-nri-tax-2026", "Canada transfers"),
    ("send-money-australia-to-india-india-to-australia-nri-tax-2026", "Australia transfers"),
    ("send-money-europe-to-india-germany-netherlands-ireland-nri-2026", "European transfers"),
    ("parents-send-money-child-studying-abroad-uk-usa-canada-australia-lrs-tcs-2026", "Education payments"),
    ("inherit-money-property-from-india-living-in-uk-usa-canada-australia-2026", "Inheritance"),
    ("nri-money-transfer-questions-answered-uk-usa-canada-australia-2026", "Family transfer questions"),
    ("section-56-2-x-gift-tax-india-2026", "Earlier years and section 56"),
    ("tcs-20-foreign-remittance-lrs-india-2026", "Tax collected on remittances"),
    ("parents-joint-holder-nri-child-foreign-account-schedule-fa-india", "Joint accounts"),
    ("nri-oci-agricultural-land-india-buy-inherit-sell-tax-fema-2026", "Agricultural land"),
    ("nri-visiting-india-december-2026-baggage-rules-gold-cash-gifts-property-tax-checklist", "Visiting India"),
    ("gift-money-from-parents-in-india-tax-usa-uk-canada-australia-form-3520-lrs-tcs-2026", "Gifts from parents abroad"),
    ("gift-deed-to-nri-son-daughter-india-property-registration-fema-tax-stamp-duty-2026", "Gifting real estate"),
]


def build():
    checklist = "".join(f"<li><strong>{n}.</strong> {t}</li>" for n,t in STEPS)
    sections = [
        ("/ India to NRI", "What is the LRS limit for a gift to a close relative?",
         f'<p>Under <a href="{RBI}">RBI FAQs 1, 3 and 26</a>, a resident individual can give rupees to an eligible NRI or PIO close relative by crossed cheque or electronic transfer to the recipient’s NRO account. The gift uses the donor’s Liberalised Remittance Scheme (LRS) allowance, even though the account is in India.</p>'
         '<p><strong>Example.</strong> A parent has already used USD 180,000 under LRS since 1 April. Under the ordinary USD 250,000 annual limit, USD 70,000 equivalent remains through 31 March, assuming no other use. The allowance belongs to the donor across permitted purposes and recipients.</p>'
         '<p>For a direct transfer overseas, check the gift purpose, bank documentation and previous remittances with the authorised dealer. Treat a later remittance from the recipient’s NRO account as a separate transaction.</p>'),
        ("/ NRI to India", "How much can an NRI send to parents in India?",
         '<p>The resident donor’s USD 250,000 allowance does not cap an inward transfer from a non-resident’s overseas savings. Verify the sending country’s rules, the bank’s transaction limits and the source of the money. If the money is already in an Indian account, identify that account before choosing a route.</p>'
         f'<p>Citizenship matters. The <a href="{FCRA}">Home Ministry’s FCRA FAQs 8–10</a> distinguish an Indian citizen abroad sending personal savings through normal banking channels from a foreign citizen, including an OCI cardholder. Where a receipt qualifies as foreign contribution from a relative, check the separate Rule 6 reporting test. Above ₹10 lakh in a financial year, the FAQ specifies Form FC-1 within three months of receipt.</p>'),
        ("/ Relationship", "Does the same relative test apply to tax and banking?",
         f'<p>The RBI rupee route uses section 2(77) of the Companies Act, 2013 and the <a href="{RULE}">relationships in Rule 4</a>. Indian income tax has its own list. For money received from 1 April 2026, see <a href="{LAW}#page=161">section 92(2)(m)(i) and 92(3)(a)</a> and <a href="{LAW}#page=163">section 92(5)(g)</a> of the Income-tax Act, 2025.</p>'
         '<p><strong>Parent and child.</strong> A genuine gift from a parent to a child, or from a child to a parent, falls within the Indian relative exception. Keep evidence even when the amount exceeds ₹50,000.</p>'
         '<p><strong>Uncle and niece.</strong> A mother’s brother qualifies for the niece receiving his gift. A niece giving money to her uncle does not qualify solely through that relationship. Check the separate RBI definition before using the NRO route.</p>'
         '<p>For an Indian resident receiving two non-exempt money gifts of ₹30,000 and ₹25,000 in the same tax year, the aggregate exceeds ₹50,000. The full ₹55,000 is included under income from other sources. Separate exceptions include gifts on the recipient’s marriage and receipts under a will or inheritance.</p>'),
        ("/ Evidence", TASK, f"<ol>{checklist}</ol>"),
        ("/ Collection at source", "Does the bank collect TCS on an overseas gift?",
         f'<p>For a direct LRS remittance classified as a gift, <a href="{LAW}#page=493">section 394(1), table item 7</a> generally applies 20% tax collected at source (TCS) to the amount over the ₹10 lakh aggregate threshold. With no earlier LRS use or exception, a ₹12 lakh overseas gift gives ₹40,000 TCS on the ₹2 lakh excess.</p>'
         '<p>This collection concerns the remitter. Check the recipient’s gift tax treatment separately. Ask the bank how it will classify a domestic rupee credit to NRO before applying the overseas example.</p>'),
        ("/ US recipients", "Do gifts from parents require Form 3520?",
         f'<p>Under the <a href="{IRS}">IRS foreign gift rules</a>, a US person generally reports gifts or bequests from a nonresident alien individual or foreign estate when the relevant annual amount exceeds USD 100,000. Combine amounts from donors known or reasonably believed to be related. A foreign trust or entity needs a different analysis.</p>'
         '<p>For example, a US person receives USD 60,000 from one parent and USD 45,000 from the other in 2026. Assume the parents are married to each other and both are nonresident aliens. The combined USD 105,000 exceeds the threshold. Identify each gift over USD 5,000 separately in Part IV.</p>'
         '<p>For a calendar-year individual living in the US, the ordinary 2026 reporting date is 15 April 2027, subject to applicable extensions. File separately from the income tax return. Moving previously received funds between your own accounts does not itself create a second gift.</p>'),
    ]
    doc = page(slug=SLUG,title=TITLE,description=DESC,keywords="gift to NRI by resident Indian, LRS, NRO account, gifts to parents, Form 3520",
        hero_kicker="/ Family transfers &middot; Updated 18 December 2026",
        hero_title_html="Gifts to and from NRIs <em>Who is sending the money?</em>",
        hero_lead="A resident parent giving rupees to an eligible NRI child uses the child’s NRO account and the parent’s available LRS limit. An NRI child sending overseas savings to parents in India is making an inward transfer. Start by identifying the donor, recipient and source account.",
        sections=sections,faqs=FAQS,related=[(slug+".html","Related",label) for slug,label in RELATED],
        educational=True,cta_headline="",cta_body="",howto={"name":TASK,"description":DESC,"steps":[{"name":n,"text":t} for n,t in STEPS]})
    doc = doc.replace('href="insights.html" class="back"', 'href="all-guides.html" class="back"')
    doc = doc.replace("Prepared with AI assistance for general information.", "Prepared with AI assistance in research and drafting. General information only.")
    write_page(SLUG,doc,newline="\n")


if __name__ == "__main__":
    build()
