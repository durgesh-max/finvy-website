# -*- coding: utf-8 -*-
"""Batch ZD (6 Dec 2026): capital gains on sale of agricultural land - urban vs rural - demand sweep ac363 (6 Dec, capital-gains seeds) found
'capital gain on sale of agricultural land in urban areas', 'capital gains on compulsory acquisition of urban agricultural land', 'do you pay
capital gains tax on agricultural land' in all 7 markets; site had NRI agricultural land and land-acquisition compensation pages but no general
urban-vs-rural capital gains page.
Verified (2+ sources): rural agricultural land is not a capital asset, so its sale gives no capital gains; urban agricultural land is land within
2 km of a municipality with population above 10,000 up to 1 lakh, 6 km for 1 to 10 lakh, 8 km above 10 lakh (Income Tax Department pages;
ClearTax; Upstox; NoBroker; TaxGuru); distance measured aerially under the law since 2013 - one source cites older rulings on road distance -
attributed; reinvestment relief for agricultural land - individual or HUF, land used for agriculture by the assessee or a parent for two years
before transfer, new agricultural land bought within two years, exemption the lower of gain and investment, three-year holding for the new land
(Income Tax Department section pages; ClearTax; housing.com; ICAI study material) - old section number 54B named as old reference only;
compulsory acquisition of urban agricultural land - full exemption for individual / HUF where used for agriculture for two years and compensation
approved by the Central Government or RBI (Income Tax Department; ClearTax) - old 10(37) as old reference; new-Act section numbers NOT stated.
LTCG rate per site pages. No fees."""
import advisory_lib as A
from advisory_lib import ul, table, call_box, sources
from build_lib import page, write_page

A.UPDATED = "Last updated: 6 December 2026."
SLUG = "capital-gains-on-sale-of-agricultural-land-india-2026-urban-vs-rural-2-6-8-km-rule-reinvestment-exemption-old-54b-compulsory-acquisition"

P = {
    "nri": "nri-oci-agricultural-land-india-buy-inherit-sell-tax-fema-2026.html",
    "acq": "tax-on-land-acquisition-compensation-india-government-nhai-rfctlarr-section-96-agricultural-land-exempt-interest-enhanced-compensation-2026.html",
    "s54": "section-54-exemption-house-property-capital-gains-conditions-10-crore-limit-cgas-section-82-2026.html",
    "calc": "property-capital-gains-tax-calculator-india-indexation-12-5-vs-20-inherited-nri-2026.html",
    "loss": "set-off-and-carry-forward-of-capital-losses-india-short-term-long-term-8-years-file-by-due-date-new-regime-tax-loss-harvesting-2026.html",
}
def L(k, t):
    return f'<a href="{P[k]}">{t}</a>'

C = ("WhatsApp +91 78018 87130 or email info@bharatquantumprospera.com with the land location (nearest municipality and distance), how long it "
     "was held, whether it was farmed in the last two years, the sale or compensation amount band and your plans to reinvest. Or book a call directly.")
PAGES = [dict(
    slug=SLUG,
    title="Capital Gains on Sale of Agricultural Land in India (2026): Urban vs Rural Land, the 2-6-8 km Rule, Reinvestment Exemption, and Compulsory Acquisition",
    em="rural farmland is outside capital gains altogether - urban farmland is taxed unless an exemption fits.",
    kicker="/ Farmers, landowning families, NRIs and investors selling farmland &middot; Capital gains &middot; Updated 2026-12-06",
    lead=("<strong>Whether selling agricultural land is taxed depends first on where it is. Rural agricultural land is not a capital asset, so its sale gives no capital gains at all. "
          "Urban agricultural land - within 2 km of a municipality with population above 10,000 up to 1 lakh, 6 km for 1 to 10 lakh, or 8 km above 10 lakh, measured aerially under the current law - is a capital asset, and gains are taxed. "
          "Individuals and HUFs can reduce that tax by buying other agricultural land within two years if the land sold was farmed by them or a parent for the two years before sale (the relief known as section 54B under the old Act), and compulsory acquisition of urban agricultural land by the government is fully exempt on similar conditions. "
          "Getting the distance, the farming record and the reinvestment timeline right decides the outcome.</strong>"),
    sections=[
        ("/ Urban or rural - and what follows", "As commonly applied.",
         table(["Situation", "Tax position"], [
             ["Rural agricultural land", "Not a capital asset - no capital gains"],
             ["Urban: within 2 km, municipality population above 10,000 up to 1 lakh", "Capital asset - gains taxable"],
             ["Urban: within 6 km, population 1 to 10 lakh", "Capital asset - gains taxable"],
             ["Urban: within 8 km, population above 10 lakh", "Capital asset - gains taxable"],
             ["Reinvest in agricultural land within two years", "Exemption up to the lower of gain and amount invested, if conditions are met"],
             ["Compulsory acquisition of urban agricultural land", "Fully exempt for individuals / HUFs if farmed for two years and compensation approved"],
             ["Distance measurement", "Aerially under the law since 2013; older rulings discussed road distance"]])
         + ul("<strong>NRIs and OCIs with farmland:</strong> see " + L("nri", "NRI and OCI agricultural land rules") + ".",
              "<strong>Government acquisition and compensation:</strong> see " + L("acq", "tax on land acquisition compensation") + ".",
              "<strong>Rates and indexation:</strong> see " + L("calc", "property capital gains calculator") + ".")),
        ("/ Using the reinvestment exemption", "Conditions to meet.",
         ul("<strong>Who:</strong> individuals and HUFs only - not firms or companies.",
            "<strong>Farming record:</strong> the land sold must have been used for agriculture by you or a parent in the two years before sale.",
            "<strong>Timeline:</strong> buy new agricultural land within two years of the sale.",
            "<strong>Holding:</strong> keep the new land for three years, or the exemption can be withdrawn.",
            "<strong>Not ready to buy before the return?</strong> the capital gains account scheme is used for unspent amounts - see " + L("s54", "reinvestment and CGAS rules") + ".",
            "<strong>Losses elsewhere:</strong> capital losses can reduce the gain - see " + L("loss", "set-off of capital losses") + ".")
         + call_box("farmland sales", ["Urban vs rural classification",
                                       "Capital gains computation",
                                       "Reinvestment exemption and CGAS",
                                       "Compulsory acquisition and compensation",
                                       "NRI sale, TDS and repatriation"],
                    "Location, holding period, farming record, amount band.")
         + sources("Income Tax Department pages on capital gains and agricultural land exemptions; Income-tax Act 1961 provisions as carried into the Income-tax Act 2025; ClearTax; Upstox; NoBroker; TaxGuru; housing.com; Bajaj Finserv; ICAI study material.")),
    ],
    faqs=[("Is capital gains tax payable on sale of agricultural land?", "Not on rural agricultural land, which is not a capital asset; gains on urban agricultural land are taxable unless an exemption applies."),
          ("What counts as urban agricultural land?", "Land within 2 km of a municipality with population above 10,000 up to 1 lakh, 6 km for 1 to 10 lakh, or 8 km above 10 lakh, measured aerially."),
          ("How can I save tax on selling urban agricultural land?", "Individuals and HUFs can buy other agricultural land within two years if the land sold was farmed by them or a parent for the previous two years."),
          ("Is compensation for compulsory acquisition of agricultural land taxable?", "Compulsory acquisition of urban agricultural land is fully exempt for individuals and HUFs where it was farmed for two years and the compensation is approved by the Central Government or RBI."),
          ("Does the new land have to be held for some time?", "Yes - generally three years, or the exemption can be withdrawn."),
          ("What should I send to start?", "WhatsApp +91 78018 87130 or email info@bharatquantumprospera.com with the land location and holding period. Or book a call directly.")],
    related=[(P["nri"], "NRI and OCI agricultural land"),
             (P["acq"], "Tax on land acquisition compensation"),
             (P["calc"], "Property capital gains calculator"),
             (P["s54"], "Reinvestment exemption and CGAS")],
    cta_h="Selling farmland?", cta_b=C,
    keywords="capital gains on sale of agricultural land, capital gain on agricultural land in urban areas, rural agricultural land capital asset, urban agricultural land definition 2 6 8 km, section 54b exemption agricultural land, compulsory acquisition agricultural land exemption, tax on sale of farmland india, agricultural land capital gains nri, agricultural land sale tax 2026, capital gains agricultural land reinvestment",
    desc="Capital gains on sale of agricultural land (2026): rural agricultural land is not a capital asset; urban land within 2 / 6 / 8 km of municipalities by population is taxed; reinvest in agricultural land within two years (old 54B) or claim full exemption on compulsory acquisition if conditions are met.",
    howto={"name": "How to work out tax on selling agricultural land", "description": "Classify, compute, exempt, report.", "steps": [
        {"name": "Classify", "text": "Check the nearest municipality, its population and the aerial distance to decide urban or rural."},
        {"name": "Compute", "text": "If urban, compute the capital gain for the holding period."},
        {"name": "Exempt", "text": "Check reinvestment in agricultural land or compulsory acquisition exemption conditions."},
        {"name": "Report", "text": "Report the sale and any exemption correctly in the income-tax return."}]})]

for p in PAGES:
    html = page(slug=p["slug"], title=p["title"], description=p["desc"], keywords=p["keywords"], hero_kicker=p["kicker"],
                hero_title_html=f'{p["title"]}, <em>{p["em"]}</em>', hero_lead=p["lead"], sections=p["sections"], faqs=p["faqs"],
                related=[(h, "Related", t) for h, t in p["related"]], cta_headline=p["cta_h"], cta_body=p["cta_b"], howto=p["howto"])
    write_page(p["slug"], html)
print("Batch ZD complete")
