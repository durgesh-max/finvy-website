# -*- coding: utf-8 -*-
"""Batch PI (30 Nov 2026): Income tax on compensation received from the government for land acquisition in India - capital gains
on compulsory acquisition of urban agricultural land by an individual or HUF exempt under the old section 10(37) where the land was
used for agriculture in the two years before (by the owner or a parent / HUF); rural agricultural land is not a capital asset; section
96 of the RFCTLARR Act, 2013 bars income tax on awards and agreements under that Act (except section 46) and CBDT Circular 36/2016
clarified this; non-agricultural land - capital gains, with compensation taxed in the year first received and enhanced compensation in
the year received (old section 45(5)); interest on compensation / enhanced compensation taxed as income from other sources in the
year of receipt with a 50% deduction (old sections 56(2)(viii), 145B, 57(iv)) - but tribunals and a Gujarat High Court line hold that
interest under section 28 of the old Land Acquisition Act forms part of compensation (Supreme Court in Ghanshyam (HUF)) and is
exempt where the compensation is - the issue is litigated both ways; TDS on compensation for compulsory acquisition of immovable
property other than agricultural land (old section 194LA), not on exempt RFCTLARR awards; reinvestment relief for agricultural land
(old section 54B) and industrial undertakings (old section 54D) subject to conditions. Income-tax Act, 2025 in force from 1 April 2026 -
rules continue under new section numbers (not quoted).
Demand: sweep ac313 (30 Nov 2026), all 7 markets: 'tax on compensation received from government for land acquisition' (0.33),
'tax on compensation received from government' (0.50). No land acquisition page on the site. Landowners, farmers and NRIs with land
acquired for highways, railways and projects need advice. User steer 26 Nov 2026.
Facts (verified by web search 30 Nov 2026 - itatonline articles on section 10(37) issues and interest on enhanced compensation, BCAJ
on taxability of interest on enhanced compensation, Taxscan on interest forming part of compensation exempt under 10(37) and RFCTLARR,
Taxguru on NHAI acquisition interest and section 96 overriding 56(2)(viii), ITAT orders (itat.gov.in), Income Tax Department pages
on section 194LA, Indian Kanoon). No amounts, prices or fees, no portal menu paths. advisory_lib.contact() is not used."""
import advisory_lib as A
from advisory_lib import ul, table, call_box, sources
from build_lib import page, write_page

A.UPDATED = "Last updated: 30 November 2026."
SLUG = "tax-on-land-acquisition-compensation-india-government-nhai-rfctlarr-section-96-agricultural-land-exempt-interest-enhanced-compensation-2026"

C = ("WhatsApp +91 78018 87130 or email info@bharatquantumprospera.com with the acquisition notice and award, the type and location "
     "of the land (agricultural, urban or rural, non-agricultural), how long it was used for agriculture, the compensation, "
     "interest and enhanced compensation received with dates, any TDS, and whether you are resident or NRI. Or book a call directly.")
PAGES = [dict(
    slug=SLUG,
    title="Tax on Land Acquisition Compensation in India (2026): Government and NHAI Awards, RFCTLARR Section 96, Agricultural Land Exemption, Interest and Enhanced Compensation",
    em="much of it is exempt - but the interest and non-farm land need care.",
    kicker="/ Landowners, farmers and NRIs whose land is acquired for highways, railways and projects &middot; Land acquisition tax &middot; Updated 2026-11-30",
    lead=("<strong>Compensation for land compulsorily acquired by the government is often fully or partly exempt. "
          "Gains on urban agricultural land are exempt for individuals and HUFs where the land was farmed in the two years before, rural agricultural land is not a capital asset at all, and section 96 of the RFCTLARR Act, 2013 bars income tax on awards under that Act (CBDT Circular 36/2016). "
          "Non-agricultural land attracts capital gains, and interest on compensation or enhanced compensation is litigated both ways.</strong>"),
    sections=[
        ("/ How each receipt is treated", "Land type and award decide the tax.",
         table(["Situation", "Position"], [
             ["Urban agricultural land, individual or HUF, farmed for two years before", "Capital gains exempt on compulsory acquisition"],
             ["Rural agricultural land", "Not a capital asset - no capital gains"],
             ["Award or agreement under the RFCTLARR Act, 2013", "Income tax not levied under section 96 of that Act (except section 46 cases); CBDT Circular 36/2016"],
             ["Non-agricultural land", "Capital gains; compensation taxed in the year first received, enhanced compensation in the year received"],
             ["Interest on compensation or enhanced compensation", "Taxed as other income in the year of receipt with a 50% deduction - but many rulings treat it as part of exempt compensation"],
             ["TDS", "Deducted on compensation for compulsory acquisition of immovable property other than agricultural land; not on exempt RFCTLARR awards"]])
         + ul("<strong>Interest is litigated:</strong> the Supreme Court in Ghanshyam (HUF) held that interest on enhanced compensation under section 28 of the old Land Acquisition Act forms part of compensation; tribunals and a Gujarat High Court line have followed it, while other benches tax it as other income.",
              "<strong>Law in force:</strong> compensation received up to 31 March 2026 is under the Income-tax Act, 1961; from 1 April 2026 the same rules continue under new section numbers of the Income-tax Act, 2025.")),
        ("/ Practical points", "When you receive the award.",
         ul("<strong>Classify the land first:</strong> agricultural or not, urban or rural by the distance and population tests, and two years of agricultural use - records such as land revenue extracts and crop records matter.",
            "<strong>Check the statute behind the award:</strong> awards under the RFCTLARR Act, 2013 and agreements under it carry the section 96 bar; older Land Acquisition Act or special-law awards need separate review.",
            "<strong>Non-agricultural land:</strong> compute capital gains with cost and holding period; reinvestment relief is available in specified cases, such as agricultural land reinvested in agricultural land or industrial undertakings, subject to conditions.",
            "<strong>Interest and enhanced compensation:</strong> decide the position with an adviser, disclose it in the return and keep the court or award orders.",
            "<strong>TDS refunds:</strong> if TDS was deducted on an exempt award, claim it in the return.",
            "<strong>NRIs:</strong> TDS, NRO account credit, repatriation and reporting abroad add steps; see the NRI agricultural land page.")
         + call_box("Land acquisition tax help", ["Land classification and exemption check",
                                                  "RFCTLARR section 96 position",
                                                  "Capital gains and reinvestment relief",
                                                  "Interest and enhanced compensation position",
                                                  "TDS refund and notice support"],
                    "Notice, award, land type, use, receipts, TDS, residency.")
         + sources("Income-tax Act, 1961 and Income-tax Act, 2025; Right to Fair Compensation and Transparency in Land Acquisition, Rehabilitation and Resettlement Act, 2013, section 96; CBDT Circular 36/2016; Supreme Court in CIT v. Ghanshyam (HUF); ITAT orders (itat.gov.in); itatonline, BCAJ, Taxscan and Taxguru analyses; Income Tax Department pages on TDS on compensation; site agricultural income, NRI agricultural land and property sale pages.")),
    ],
    faqs=[("Is compensation received from the government for land acquisition taxable?", "Often not. Rural agricultural land is not a capital asset, urban agricultural land farmed for two years before is exempt for individuals and HUFs, and awards under the RFCTLARR Act, 2013 are not taxed under section 96 of that Act. Non-agricultural land attracts capital gains."),
          ("Is NHAI or highway compensation taxable?", "It depends on the land and the law under which the award is made. Agricultural land is usually exempt; for awards under the RFCTLARR Act, section 96 bars income tax. Non-agricultural land under other laws may attract capital gains."),
          ("Is interest on enhanced compensation taxable?", "The Income-tax Act taxes it as other income in the year of receipt with a 50% deduction, but the Supreme Court in Ghanshyam (HUF) treated such interest as part of compensation, and several rulings exempt it. The issue is litigated - take advice and disclose your position."),
          ("When is enhanced compensation taxed?", "For non-agricultural land, the original compensation is taxed in the year first received and enhanced compensation in the year it is received."),
          ("Is TDS deducted on land acquisition compensation?", "TDS applies to compensation for compulsory acquisition of immovable property other than agricultural land, and not to awards exempt under the RFCTLARR Act. TDS wrongly deducted can be claimed back in the return."),
          ("What should I send to start?", "WhatsApp +91 78018 87130 or email info@bharatquantumprospera.com with the notice, award, land type and use, receipts with dates, TDS and residency. Or book a call directly.")],
    related=[("agricultural-income-tax-india-2026-exempt-partial-integration-5000-calculation-farmland-sale.html", "Agricultural income and farmland sale"),
             ("nri-oci-agricultural-land-india-buy-inherit-sell-tax-fema-2026.html", "NRI agricultural land"),
             ("tax-on-property-sale-india-2026-residents-ltcg-12-5-or-20-indexation-calculation-tds-save-tax.html", "Tax on property sale"),
             ("capital-gains-account-scheme-cgas-1988-time-limit-account-a-b-withdrawal-closure-nri-2026.html", "Capital gains account scheme")],
    cta_h="Has your land been acquired?", cta_b=C,
    keywords="tax on compensation received from government for land acquisition, land acquisition compensation tax, nhai compensation income tax, rfctlarr section 96 income tax, section 10(37) agricultural land exemption, interest on enhanced compensation taxable, enhanced compensation tax year, tds on land acquisition compensation, cbdt circular 36 2016",
    desc="Tax on land acquisition compensation in India: urban agricultural land exempt for individuals and HUFs (two-year farming use); rural farmland not a capital asset; RFCTLARR section 96 bars tax on awards (CBDT Circular 36/2016); non-agricultural land capital gains; interest on enhanced compensation litigated.",
    howto={"name": "How to handle tax on land acquisition compensation", "description": "Classify, check award, compute, disclose.", "steps": [
        {"name": "Classify the land", "text": "Agricultural or not, urban or rural, and two years of farming use."},
        {"name": "Check the award", "text": "RFCTLARR Act awards carry the section 96 bar; review other laws separately."},
        {"name": "Compute any gains", "text": "Non-agricultural land: capital gains, timing and reinvestment relief."},
        {"name": "Decide on interest and disclose", "text": "Take a position on interest, claim TDS back and keep the orders."}]})]

for p in PAGES:
    html = page(slug=p["slug"], title=p["title"], description=p["desc"], keywords=p["keywords"], hero_kicker=p["kicker"],
                hero_title_html=f'{p["title"]}, <em>{p["em"]}</em>', hero_lead=p["lead"], sections=p["sections"], faqs=p["faqs"],
                related=[(h, "Related", t) for h, t in p["related"]], cta_headline=p["cta_h"], cta_body=p["cta_b"], howto=p["howto"])
    write_page(p["slug"], html)
print("Batch PI complete")
