# -*- coding: utf-8 -*-
"""Batch ZZZZC (8 Dec 2026): Do nonresidents pay US state income tax? - for NRIs, H-1B leavers and Indian owners of US LLCs and US rental property.
Priority sweep ac405 (8 Dec) found 'do non residents pay state taxes' in all 7 markets (coverage 0.40); no site page on US state returns for
nonresidents (user priority: US taxation).
Verified / sourced: states generally tax nonresidents on income sourced to the state (rental income from property in the state, wages for
work performed there, apportioned business income) and require a nonresident state return when the state filing threshold is met; net
rental losses generally produce no state tax; home state usually gives a credit for tax paid to the source state (California FTB rental
income page and Publication 1100; Greenback; Roofstock). People who move during the year generally file part-year resident returns. IRS -
some states do not honor US income tax treaties, and treaties do not cover state income taxes; states that start from federal AGI may not
reflect treaty exclusions (IRS tax treaties pages; IRS Publication 4011 / VITA). Nine states with no tax on wages for 2026: Alaska, Florida,
Nevada, New Hampshire, South Dakota, Tennessee, Texas, Washington (taxes certain capital gains) and Wyoming (TaxAct, Kiplinger 2026; New
Hampshire interest and dividends tax repealed from 2025). Federal nonresident alien status and state residency rules differ. No rates,
thresholds or fees stated."""
import advisory_lib as A
from advisory_lib import ul, table, call_box, sources
from build_lib import page, write_page

A.UPDATED = "Last updated: 8 December 2026."
SLUG = "do-nonresidents-pay-us-state-income-tax-2026-nri-h1b-leaving-mid-year-us-rental-property-llc-owner-nonresident-part-year-state-return-treaty-not-honored"

P = {
    "fica": "social-security-tax-refund-for-h1b-leaving-usa-india-2026-fica-no-totalization-agreement-40-credits-form-843-8316-f1-opt-wrongly-withheld.html",
    "h1b": "h1b-holders-returning-to-india-tax-rnor-401k-2026.html",
    "itin": "itin-for-non-residents-indian-founders-2026-form-w-7-who-needs-it-1040-nr-treaty-claims-spouse-certifying-acceptance-agent-ein-without-itin.html",
    "ca": "california-llc-annual-tax-ftb-3522-800-dollar-tax-due-date-first-year-exemption-ended-ftb-3536-llc-fee-foreign-llc-indian-founders-2026.html",
    "annual": "us-state-annual-reports-and-franchise-tax-for-indian-owned-llcs-and-corporations-2026-delaware-wyoming-texas-2-65-million-california-deadlines.html",
    "dual": "ca-for-nri-us-citizen-dual-tax-india-us-coordinated.html",
}
def L(k, t):
    return f'<a href="{P[k]}">{t}</a>'

C = ("WhatsApp +91 78018 87130 or email info@bharatquantumprospera.com with the US states involved, the type of income (wages, rent, LLC "
     "profit, sale), your move dates and last year's federal and state returns. Or book a call directly.")
PAGES = [dict(
    slug=SLUG,
    title="Do Nonresidents Pay US State Income Tax? (2026) - NRIs, H-1B Workers Leaving Mid-Year, US Rental Property and Indian-Owned LLCs",
    em="Yes, on income sourced to that state - living in India does not switch off state tax on US rent, wages or business profit.",
    kicker="/ NRIs, H-1B returnees, Indian landlords and LLC owners &middot; US taxation &middot; Updated 2026-12-08",
    lead=("<strong>Yes. A US state generally taxes nonresidents on income sourced to that state - rent from property located there, wages for work performed there and business income apportioned to it - and expects a nonresident state return once that state's filing threshold is met. Someone who moves into or out of a state during the year, such as an H-1B worker returning to India mid-year, generally files a part-year resident return for that state. "
          "Nine states have no tax on wages for 2026: Alaska, Florida, Nevada, New Hampshire, South Dakota, Tennessee, Texas, Washington (which taxes certain capital gains) and Wyoming. "
          "The IRS notes that US income tax treaties do not cover state income taxes and some states do not honor treaty provisions, so a federal treaty position under the India-US treaty may not carry over to the state return. State residency rules are also separate from federal resident or nonresident alien status. "
          "CA Durgesh Chavda's team prepares federal and state returns together for NRIs, H-1B returnees and Indian owners of US rental property and LLCs, and coordinates the India-side tax.</strong>"),
    sections=[
        ("/ Who files what", "General position - each state sets its own rules and thresholds.",
         table(["Situation", "State return usually needed", "Note"], [
             ["NRI with rental property in a state with income tax", "Nonresident return in the property state", "Net loss generally means no state tax"],
             ["H-1B worker leaving the US mid-year", "Part-year resident return", "Also the final federal return"],
             ["Worked remotely from India for a US employer", "Depends on the state's sourcing rules", "Check before payroll continues state withholding"],
             ["Indian-owned LLC with activity in a state", "Depends on entity type and state rules", "Separate from annual reports and franchise taxes"],
             ["Property or business only in a no-wage-tax state", "Usually no state income tax return", "Other state taxes may still apply"],
             ["Sale of US property by a nonresident", "Nonresident return in the property state", "Some states require withholding at sale"]])
         + ul("<strong>Federal side:</strong> Form 1040-NR and ITIN basics in " + L("itin", "ITIN and 1040-NR for non-residents") + ".",
              "<strong>Leaving the US:</strong> see " + L("h1b", "H-1B holders returning to India") + " and " + L("fica", "H-1B Social Security tax") + ".",
              "<strong>LLC state taxes:</strong> see " + L("ca", "California LLC annual tax") + " and " + L("annual", "US state annual reports and franchise tax") + ".")),
        ("/ Points that often go wrong", "Treaties, residency and credits.",
         ul("<strong>Treaty does not reach the state:</strong> the IRS says some states do not honor US tax treaties, and states that start from federal adjusted gross income may not reflect a treaty exclusion.",
            "<strong>Residency is decided by each state:</strong> a nonresident alien for federal tax can still be a resident of a state under that state's rules, and the reverse.",
            "<strong>Two states, one income:</strong> where two states tax the same income, the home state usually gives a credit for tax paid to the source state.",
            "<strong>Final pay and bonuses:</strong> amounts paid after you leave may still be sourced to the state where the work was done.",
            "<strong>US citizens and green card holders in India:</strong> state filing can continue if state ties remain - see " + L("dual", "NRI US citizens and dual tax") + ".",
            "<strong>India side:</strong> keep state returns and payment proof; whether US state tax can be credited in India depends on the treaty and Indian rules, so check before filing the Indian return.")
         + call_box("US state tax help", ["Nonresident and part-year state returns",
                                          "US rental property state filings",
                                          "LLC state tax and nexus checks",
                                          "Final returns for H-1B leavers",
                                          "India-side tax coordination"],
                    "States, income, move dates.")
         + sources("California Franchise Tax Board - rental income and Publication 1100 (nonresidents and part-year residents); IRS - tax treaties pages and Publication 4011 (states and treaties); TaxAct and Kiplinger on states without income tax (2026); Greenback and Roofstock on nonresident rental income; site guides on 1040-NR, H-1B returnees and US state compliance.")),
    ],
    faqs=[("Do nonresidents pay state income tax in the US?", "Yes, generally on income sourced to that state, such as rent from property located there, wages for work done there and apportioned business income."),
          ("Does an NRI living in India pay state tax on US rental income?", "Usually yes, if the property is in a state with an income tax and the state's filing threshold is met; a net loss generally means no state tax."),
          ("Which states have no income tax on wages?", "For 2026: Alaska, Florida, Nevada, New Hampshire, South Dakota, Tennessee, Texas, Washington (which taxes certain capital gains) and Wyoming."),
          ("Does the India-US tax treaty apply to state taxes?", "Not automatically. The IRS notes treaties do not cover state income taxes and some states do not honor treaty provisions."),
          ("What return does an H-1B worker leaving mid-year file?", "Generally a part-year resident return for the state, along with the final federal return."),
          ("What should I send to start?", "WhatsApp +91 78018 87130 or email info@bharatquantumprospera.com with the US states, type of income and move dates. Or book a call directly.")],
    related=[(P["itin"], "ITIN and 1040-NR for non-residents"),
             (P["h1b"], "H-1B holders returning to India"),
             (P["annual"], "US state annual reports and franchise tax"),
             (P["fica"], "H-1B Social Security tax refund")],
    cta_h="US state return question?", cta_b=C,
    keywords="do non residents pay state taxes, nonresident state income tax, nonresident state tax return, nri us rental income state tax, part year resident state return h1b, states with no income tax 2026, state tax treaty not honored, us state tax for nri, llc state income tax foreign owner, final state return leaving us",
    desc="Do nonresidents pay US state income tax? Yes, on state-sourced income (rent, wages, business). Nonresident and part-year returns, nine no-wage-tax states, treaties not always honored by states (2026).",
    howto={"name": "How to work out US state filing as a nonresident", "description": "Map, check, file, credit.", "steps": [
        {"name": "Map", "text": "List each state where you earned wages, own property or run business activity, and your move dates."},
        {"name": "Check", "text": "Check each state's sourcing rules, filing threshold and whether it honors treaties."},
        {"name": "File", "text": "File nonresident or part-year resident returns with the federal return."},
        {"name": "Credit", "text": "Claim home-state credits and keep proof of state tax for the India-side return."}]})]

for p in PAGES:
    html = page(slug=p["slug"], title=p["title"], description=p["desc"], keywords=p["keywords"], hero_kicker=p["kicker"],
                hero_title_html=f'{p["title"]}, <em>{p["em"]}</em>', hero_lead=p["lead"], sections=p["sections"], faqs=p["faqs"],
                related=[(h, "Related", t) for h, t in p["related"]], cta_headline=p["cta_h"], cta_body=p["cta_b"], howto=p["howto"])
    write_page(p["slug"], html)
print("Batch ZZZZC complete")
