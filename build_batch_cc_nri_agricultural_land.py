"""Keep inheritance, permission to buy and tax on transfer separate."""
from build_lib import page, write_page
from build_batch_jl_ca_for_nri_india import SLUG as CONSULT

SLUG = "nri-oci-agricultural-land-india-buy-inherit-sell-tax-fema-2026"
TITLE = "Can an NRI or OCI inherit agricultural land in India?"
DESC = "Check when an NRI or OCI can inherit or sell farmland, how to verify Gujarat land records and why tax relief alone cannot authorise a replacement purchase."
NDI = "https://rbi.org.in/Scripts/bs_viewcontent.aspx?Id=5083"
RBI = "https://www.rbi.org.in/commonman/english/scripts/FAQs.aspx?Id=1855"
ACT = "https://www.incometaxindia.gov.in/documents/d/guest/income_tax_act_2025_as_amended_by_fa_act_2026-pdf"
OLD = "https://www.incometaxindia.gov.in/w/capital-gain"
ANAND = "https://anand.nic.in/service/land-records/"
GUJARATI = "https://anand.nic.in/gu/service/%E0%AA%9C%E0%AA%AE%E0%AB%80%E0%AA%A8-%E0%AA%A8%E0%AB%8B%E0%AA%82%E0%AA%A7%E0%AB%8B/"
TASK = "Which records should an overseas heir gather?"
STEPS = [
    ("Trace ownership", "Collect the previous deed, death certificate, will or other succession evidence and each heir’s share. Record where the previous owner lived and how and when they acquired the land."),
    ("Identify the parcel", "Match the village, taluka, survey or block number and area to the land record. Obtain the mutation history, land use documents and evidence of cultivation. Resolve inconsistent names or boundaries before agreeing to sell."),
    ("Check the proposed transfer", "Establish the buyer’s residence under FEMA and eligibility under local land law. Keep the proposed deed, payment schedule, acquisition cost records and evidence of the relevant municipal boundaries."),
]
FAQS = [
    ("Can an OCI inherit agricultural land in India?", "Yes, subject to the inheritance conditions. Check who owned the land, the earlier acquisition, succession documents and state land restrictions."),
    ("Can a parent gift farmland to an NRI child?", "The ordinary FEMA gift route for an NRI or OCI excludes agricultural land, plantation property and farmhouses even when the donor is a parent."),
    ("Can an NRI sell inherited farmland to another NRI?", "The ordinary NRI-to-NRI transfer route excludes farmland. For a proposed resident buyer, check FEMA residence and state eligibility separately."),
    ("Does a 7/12 extract establish that the sale is free of capital gains tax?", "No. Check the agricultural character of the land, the relevant municipality or cantonment, census population and aerial distance. A revenue record alone cannot settle all these questions."),
]
RELATED = [
    (CONSULT, "Gujarat property records and NRI tax documents"),
    ("nri-inheritance-indian-property-tax-fema-2026", "Inheriting property in India"),
    ("inherit-money-property-from-india-living-in-uk-usa-canada-australia-2026", "Records for an overseas heir"),
    ("nri-sell-property-in-india-from-abroad-power-of-attorney-tds-repatriation-2026", "Selling from abroad"),
    ("nri-property-tds-ldc-calculator", "Withholding certificate and payment amounts"),
    ("repatriate-money-from-india-to-abroad-nro-usd-1-million-15ca-15cb-2026", "NRO remittances and tax documents"),
    ("inherited-property-india-rules-rights-sale-tax-nri-resident-2026", "Succession and sale records"),
    ("property-capital-gains-tax-calculator-india-indexation-12-5-vs-20-inherited-nri-2026", "Property gain calculation"),
    ("can-nri-buy-property-in-india-residential-commercial-fema-payment-home-loan-tds-2026", "Residential and commercial property"),
    ("nri-will-india-probate-not-mandatory-mumbai-chennai-kolkata-succession-legal-heir-certificate-2026", "Wills and probate"),
    ("agricultural-income-tax-india-2026-exempt-partial-integration-5000-calculation-farmland-sale", "Agricultural income"),
    ("fema-rules-for-nri-2026-savings-account-nro-property-agricultural-land-investment-repatriation-penalty", "FEMA and non-resident accounts"),
    ("tax-on-land-acquisition-compensation-india-government-nhai-rfctlarr-section-96-agricultural-land-exempt-interest-enhanced-compensation-2026", "Compulsory acquisition"),
    ("capital-gains-on-sale-of-agricultural-land-india-2026-urban-vs-rural-2-6-8-km-rule-reinvestment-exemption-old-54b-compulsory-acquisition", "Agricultural land and capital gains"),
    ("durgesh", "CA Durgesh Chavda, founder of Bharat Quantum Prospera"),
]


def build():
    checklist = "".join(f"<li><strong>{name}.</strong> {text}</li>" for name, text in STEPS)
    sections = [
        ("/ Family transfer", "Can a parent give the land to a child living abroad?",
         f'<p><a href="{NDI}">Rule 24 of the Foreign Exchange Management (Non-debt Instruments) Rules, 2019</a> treats a lifetime gift and an inheritance differently. Check the recipient’s status under the Foreign Exchange Management Act (FEMA) on the relevant date.</p>'
         '<ul><li><strong>Gift or purchase.</strong> Rules 24(a) and (b) exclude agricultural land, farmhouses and plantation property from the ordinary purchase and gift routes for an NRI or OCI. A family relationship does not remove the restriction.</li>'
         '<li><strong>Inheritance.</strong> An NRI or OCI may inherit from a person resident in India. If the previous owner lived abroad, check the earlier acquisition against the foreign exchange law applicable at that time and rule 24(c).</li>'
         '<li><strong>Later sale or gift.</strong> Rule 24(d) permits transfer to a person resident in India. Check state restrictions on the proposed recipient. Rule 24(e) excludes these properties from the ordinary transfer route to another NRI or OCI.</li></ul>'
         f'<p>See the <a href="{RBI}">RBI property FAQs, Part II, question 1</a>. Confirm the classification of each parcel if a deed includes both commercial and agricultural land.</p>'),
        ("/ Inheritance checklist", TASK, f"<ol>{checklist}</ol>"),
        ("/ Gujarat example", "How do I check inherited land in Anand from abroad?",
         '<p>Suppose two siblings inherit a field near Anand. The older deed names their parent and the current record still shows that name. Locate the village and survey number, obtain the record of rights and check whether the succession entry is pending or recorded.</p>'
         f'<p>Anand district explains how its taluka e-Dhara centres handle changes in land records. See <a href="{ANAND}">Anand land records in English</a> or <a lang="gu" href="{GUJARATI}">આણંદ જિલ્લો · જમીન નોંધો</a>. Keep the application reference and updated extract. Resolve any disputed ownership with local legal advice before signing.</p>'),
        ("/ Capital gains", "Is a sale outside city limits automatically exempt?",
         f'<p>No. For transfers from 1 April 2026, check <a href="{ACT}#page=5">section 2(22) of the Income-tax Act, 2025</a>. Agricultural land within a municipality or cantonment board with a population of at least 10,000 falls within the urban test. Outside those limits, measure the aerial distance from each relevant local boundary.</p>'
         '<ul><li>Population above 10,000 and up to 1 lakh — within 2 km.</li>'
         '<li>Above 1 lakh and up to 10 lakh — within 6 km.</li>'
         '<li>Above 10 lakh — within 8 km.</li></ul>'
         '<p>Use the last preceding census figures published before the tax year began. For example, a field 5 km by air from a municipality of 2 lakh people falls inside the 6 km band even if the road journey is 9 km. Agricultural land outside the statutory urban tests is excluded from the capital asset definition. Check separately if the seller holds land as trading stock.</p>'),
        ("/ Reinvestment", "Can I buy another farm to claim tax relief?",
         f'<p><strong>Check permission to buy first.</strong> The tax provision cannot authorise a purchase that FEMA restricts. An NRI or OCI should resolve the purchase restriction and state eligibility before committing to new farmland or including relief in a tax estimate.</p>'
         f'<p>For transfers from 1 April 2026, <a href="{ACT}#page=148">section 83</a> addresses qualifying gains of individuals and Hindu undivided families. It looks at agricultural use by the individual or a parent, or by the family as applicable, in the two years immediately before transfer and a purchase of other land for agricultural use within two years afterwards.</p>'
         f'<p>Relief depends on the qualifying cost. If you have unused gains for which you seek relief, section 83(2) requires a deposit under the notified scheme before filing and no later than the applicable section 263(1) due date. A deposit alone cannot resolve a purchase restriction. For earlier transfers, see the <a href="{OLD}">Department’s guidance on section 54B</a>.</p>'),
        ("/ Before payment", "What should the buyer and seller check?",
         f'<p>For a non-resident seller, review whether the payment includes a sum chargeable in India before the first credit or payment. See <a href="{ACT}#page=479">section 393(2), table entry 17</a>. If only part may be chargeable, the buyer can seek a determination under <a href="{ACT}#page=494">section 395(2)</a>. The seller’s application for lower or nil deduction under section 395(1) is separate.</p>'
         f'<p>Before sending proceeds abroad, ask the authorised dealer bank to confirm the applicable route, documents and any approval needed. Keep the inheritance evidence, sale deed, bank credits and tax records together. See <a href="{RBI}">RBI Part II, question 7</a>.</p>'),
    ]
    doc = page(slug=SLUG, title=TITLE, description=DESC,
        keywords="OCI agricultural land inheritance, NRI farmland sale, Gujarat land records, FEMA rule 24, section 83",
        hero_kicker="/ NRI and OCI property &middot; Updated 18 December 2026",
        hero_title_html="Can an NRI or OCI inherit <em>agricultural land in India?</em>",
        hero_lead="Yes, subject to the inheritance rules. The ordinary rules for buying farmland or receiving it as a gift are different. Before a sale, check the buyer’s eligibility and the land’s location. Tax relief for reinvestment does not give permission to buy another farm.",
        sections=sections, faqs=FAQS, related=[(slug+".html", "Related", label) for slug, label in RELATED],
        educational=True, cta_headline="", cta_body="",
        howto={"name": TASK, "description": DESC, "steps": [{"name": n, "text": t} for n, t in STEPS]})
    doc = doc.replace('href="insights.html" class="back"', 'href="all-guides.html" class="back"')
    doc = doc.replace("Prepared with AI assistance for general information.", "Prepared with AI assistance in research and drafting. General information only.")
    write_page(SLUG, doc, newline="\n")


if __name__ == "__main__":
    build()
