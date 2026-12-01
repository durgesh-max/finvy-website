# -*- coding: utf-8 -*-
"""Batch TW (1 Dec 2026): Capital gains tax hub - one page linking the site's capital gains guides. Facts repeated only from site page titles /
slugs (each built from statute text or 2+ sources): LTCG at 12.5% (LTCG page); equity mutual funds LTCG 12.5% and STCG 20% (MF page);
debt mutual funds under section 50AA (debt MF page); section 54 now section 82 with INR 10 crore limit (section 54 page slug; mapping page
54 = 82); 54EC bonds now section 85 with INR 50 lakh limit (54EC page); Capital Gains Account Scheme 1988; set-off and carry forward of capital
losses for 8 years (losses page); land and building together (section 50 / 50C); overseas property; inherited property; housing society
redevelopment; ESOP and ESPP gains; NRI property sale. No new facts; no fees."""
import advisory_lib as A
from advisory_lib import ul, table, call_box, sources
from build_lib import page, write_page

A.UPDATED = "Last updated: 1 December 2026."
SLUG = "capital-gains-tax-hub-india-2026-ltcg-12-5-percent-stcg-property-section-54-now-82-54ec-now-85-mutual-funds-losses-nri"

P = {
    "ltcg": "ltcg-12-5-percent-new-capital-gains-india-2026.html",
    "mf": "mutual-fund-taxation-india-2026-equity-debt-hybrid-ltcg-12-5-stcg-20-examples.html",
    "debt": "debt-mutual-fund-taxation-india-after-budget-2025-section-50aa-specified-mutual-fund-65-percent-debt-units-before-april-2023-ltcg-12-5-2026.html",
    "54": "section-54-exemption-house-property-capital-gains-conditions-10-crore-limit-cgas-section-82-2026.html",
    "54ec": "54ec-bonds-section-85-capital-gains-bonds-lock-in-interest-rate-limit-nri-2026.html",
    "cgas": "capital-gains-account-scheme-cgas-1988-time-limit-account-a-b-withdrawal-closure-nri-2026.html",
    "loss": "set-off-and-carry-forward-of-capital-losses-india-short-term-long-term-8-years-file-by-due-date-new-regime-tax-loss-harvesting-2026.html",
    "landbldg": "capital-gain-on-sale-of-land-and-building-together-factory-india-section-50-depreciable-short-term-land-long-term-50c-54ec-54g-2026.html",
    "overseas": "capital-gains-tax-on-overseas-property-indian-resident-sell-foreign-house-flat-section-54-foreign-tax-credit-2026.html",
    "inh": "inherited-property-india-rules-rights-sale-tax-nri-resident-2026.html",
    "redev": "income-tax-on-housing-society-redevelopment-india-hardship-corpus-compensation-rent-from-builder-new-flat-capital-gains-section-54-2026.html",
    "esop": "esop-taxation-india-2026-perquisite-at-exercise-capital-gains-startup-deferral-foreign-esop-rsu.html",
    "nri": "best-ca-nri-property-sale-section-54-reinvestment.html",
    "map": "income-tax-act-2025-section-mapping-old-vs-new-54-is-82-80c-is-123-nri.html",
}
def L(k, t):
    return f'<a href="{P[k]}">{t}</a>'

C = ("WhatsApp +91 78018 87130 or email info@bharatquantumprospera.com with what you sold, purchase and sale dates and values, any "
     "reinvestment plan, and your residential status. Or book a call directly.")
PAGES = [dict(
    slug=SLUG,
    title="Capital Gains Tax in India (2026): A Hub for LTCG at 12.5%, Mutual Funds, Property, Section 54 (Now 82), 54EC Bonds (Now 85), CGAS, Losses and NRIs",
    em="the rate is only half the answer - exemptions, timing and losses decide what you actually pay.",
    kicker="/ Investors, property sellers, employees with ESOPs and NRIs &middot; Income tax &middot; Updated 2026-12-01",
    lead=("<strong>Capital gains tax in India now centres on a 12.5% long-term rate, with separate rules for equity and debt mutual funds, property and shares. "
          "Property sellers can save tax by reinvesting - in a house under section 54 (now section 82, capped at INR 10 crore) or in 54EC bonds (now section 85, up to INR 50 lakh) - or by parking money in the Capital Gains Account Scheme. "
          "Losses can be carried forward for 8 years if you file on time. This hub links each topic to a detailed guide.</strong>"),
    sections=[
        ("/ Topic by topic", "Find your situation.",
         table(["Situation", "Key point (as on the linked guide)", "Guide"], [
             ["Long-term gains", "12.5% rate", L("ltcg", "LTCG 12.5%")],
             ["Equity and hybrid funds", "LTCG 12.5%, STCG 20%", L("mf", "Mutual fund tax")],
             ["Debt funds", "Section 50AA rules", L("debt", "Debt mutual funds")],
             ["Selling a house - reinvest", "Section 54, now 82; INR 10 crore cap", L("54", "Section 54")],
             ["Bonds instead of a house", "54EC, now section 85; INR 50 lakh", L("54ec", "54EC bonds")],
             ["Not reinvested by due date", "Capital Gains Account Scheme", L("cgas", "CGAS")],
             ["Losses", "Set-off and 8-year carry forward", L("loss", "Capital losses")],
             ["Land and building together", "Sections 50 and 50C", L("landbldg", "Land and building")],
             ["Foreign property", "Indian tax and foreign tax credit", L("overseas", "Overseas property")],
             ["Inherited property", "Holding period and cost rules", L("inh", "Inherited property")],
             ["Society redevelopment", "Compensation and new flat", L("redev", "Redevelopment")],
             ["ESOPs", "Capital gains on sale after exercise", L("esop", "ESOP tax")]])
         + ul("<strong>NRIs selling property:</strong> TDS and reinvestment planning - see " + L("nri", "NRI property sale") + ".",
              "<strong>New section numbers:</strong> see the " + L("map", "old vs new mapping") + ".")),
        ("/ Before you sell", "Checks that save tax.",
         ul("<strong>Holding period:</strong> decides short-term or long-term treatment.",
            "<strong>Stamp duty value:</strong> property sales below stamp value can be taxed on the higher figure.",
            "<strong>Reinvestment timing:</strong> exemptions have strict windows - plan before the sale.",
            "<strong>Use losses:</strong> set off losses and file on time to carry the rest forward.",
            "<strong>Advance tax:</strong> large gains mid-year can trigger instalment interest.",
            "<strong>Residential status:</strong> NRIs face TDS and treaty questions.")
         + call_box("capital gains", ["Gain computation",
                                      "Section 54 / 82 and 54EC / 85 planning",
                                      "CGAS and reinvestment timing",
                                      "Loss set-off and carry forward",
                                      "NRI TDS and repatriation"],
                    "Asset, dates, values, reinvestment plan, residential status.")
         + sources("Income-tax Act, 1961 and Income-tax Act, 2025 as summarised on the linked Bharat Quantum Prospera guides (each built from statute text, Department material or two or more sources).")),
    ],
    faqs=[("What is the long-term capital gains tax rate in India?", "12.5%, as the LTCG guide explains, with separate rules for some assets."),
          ("What is section 54 called under the Income-tax Act 2025?", "Section 82, with an INR 10 crore cap on the exemption."),
          ("What replaced section 54EC?", "Section 85, with investment in specified bonds up to INR 50 lakh."),
          ("What if I cannot reinvest before the return due date?", "Deposit the gain in the Capital Gains Account Scheme."),
          ("How long can capital losses be carried forward?", "Eight years, if the return is filed by the due date."),
          ("What should I send to start?", "WhatsApp +91 78018 87130 or email info@bharatquantumprospera.com with the asset, dates and values. Or book a call directly.")],
    related=[(P["ltcg"], "LTCG at 12.5%"),
             (P["54"], "Section 54 exemption"),
             (P["54ec"], "54EC bonds"),
             (P["loss"], "Set-off of capital losses")],
    cta_h="Selling property, shares or funds?", cta_b=C,
    keywords="capital gains tax india, ltcg 12.5 percent, stcg 20 percent, capital gains on property sale, section 54 section 82, 54ec bonds section 85, capital gains account scheme, capital loss carry forward, mutual fund capital gains, nri capital gains india",
    desc="Capital gains tax in India: hub for LTCG at 12.5%, equity and debt mutual funds, property, section 54 (now 82, INR 10 crore cap), 54EC bonds (now 85, INR 50 lakh), CGAS, loss set-off, land and building, overseas and inherited property, ESOPs and NRIs.",
    howto={"name": "How to plan capital gains tax", "description": "Classify, compute, exempt, file.", "steps": [
        {"name": "Classify", "text": "Short-term or long-term by holding period."},
        {"name": "Compute", "text": "Sale value, cost and any stamp-value adjustment."},
        {"name": "Exempt", "text": "Section 82 or 85 reinvestment, or CGAS deposit."},
        {"name": "File", "text": "Set off losses and file on time to carry forward."}]})]

for p in PAGES:
    html = page(slug=p["slug"], title=p["title"], description=p["desc"], keywords=p["keywords"], hero_kicker=p["kicker"],
                hero_title_html=f'{p["title"]}, <em>{p["em"]}</em>', hero_lead=p["lead"], sections=p["sections"], faqs=p["faqs"],
                related=[(h, "Related", t) for h, t in p["related"]], cta_headline=p["cta_h"], cta_body=p["cta_b"], howto=p["howto"])
    write_page(p["slug"], html)
print("Batch TW complete")
