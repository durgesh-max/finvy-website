# -*- coding: utf-8 -*-
"""Batch PE (30 Nov 2026): GST on coal in India after 22 September 2025 - coal, lignite and peat moved from 5% GST plus the flat
compensation cess of 400 per tonne to 18% GST with no cess; Ministry of Coal: average reduction for the power sector of about 260
per tonne and generation cost lower by 17-18 paise per kWh; the flat cess fell hardest on low-grade coal - tax incidence now more
uniform; inverted duty for coal companies (output 5%, input services 18%) largely removed; credit flows for buyers using coal in
taxable manufacturing; transition of cess credit; traders and e-way bills.
Demand: sweep ac311 (30 Nov 2026), all 7 markets: 'gst on coal', 'gst on coal in india' (coverage 0.50). No coal page on the site.
Coal traders, miners, power plants, steel / cement / brick makers and industrial buyers need advice. User steer 26 Nov 2026.
Facts (verified by web search 30 Nov 2026 - Ministry of Coal PIB release (September 2025), S&P Global, Business Standard on power
cost decline, ClearTax, Construction World, Angel One, Down To Earth): coal 5% + 400 per tonne cess -> 18% without cess; power
sector average reduction about 260 per tonne and 17-18 paise per kWh (Ministry estimates); uniform incidence; inverted duty removed.
The 400 per tonne cess and the 260 per tonne / paise figures are tax and official impact figures, not prices or fees (kept under the
user's 27 Nov rule). Treatment of unutilised cess credit not detailed (not verified). No portal menu paths. advisory_lib.contact()
is not used."""
import advisory_lib as A
from advisory_lib import ul, table, call_box, sources
from build_lib import page, write_page

A.UPDATED = "Last updated: 30 November 2026."
SLUG = "gst-on-coal-india-22-september-2025-5-to-18-percent-compensation-cess-400-per-tonne-removed-lignite-power-plants-traders-itc-2026"

C = ("WhatsApp +91 78018 87130 or email info@bharatquantumprospera.com with whether you mine, trade, transport or buy coal, "
     "the grades and volumes involved, how you use the coal (power, steel, cement, bricks, other), any cess credit carried "
     "forward, and your GST registration. Or book a call directly.")
PAGES = [dict(
    slug=SLUG,
    title="GST on Coal in India (2026): Rate Raised From 5% to 18% With the 400 per Tonne Compensation Cess Removed, Lignite, Power Plants, Traders and Credit",
    em="a higher rate, but no cess - and credit now flows.",
    kicker="/ Coal traders, miners, transporters, power plants and industrial buyers &middot; GST on coal &middot; Updated 2026-11-30",
    lead=("<strong>From 22 September 2025, coal, lignite and peat moved from 5% GST plus a flat compensation cess of 400 per tonne to 18% GST with no cess. "
          "The Ministry of Coal estimated an average reduction of about 260 per tonne for the power sector, lowering generation cost by 17-18 paise per kWh. "
          "The flat cess had fallen hardest on low-grade coal; incidence is now more uniform, and coal companies no longer face an inverted duty structure.</strong>"),
    sections=[
        ("/ What changed on 22 September 2025", "Rate, cess and impact.",
         table(["Item", "Position"], [
             ["Coal, lignite, peat - GST rate", "18% (earlier 5%)"],
             ["Compensation cess of 400 per tonne", "Removed"],
             ["Power sector impact (Ministry estimate)", "Average reduction about 260 per tonne; 17-18 paise per kWh lower generation cost"],
             ["Low-grade coal", "Flat cess no longer weighs disproportionately"],
             ["Coal companies' credit", "Inverted duty (5% output vs 18% input services) largely removed"]])
         + ul("<strong>Credit for buyers:</strong> registered buyers using coal in taxable manufacturing - steel, cement, bricks and others - claim credit on the 18% GST, unlike the cess, which carried its own credit rules.",
              "<strong>Estimates:</strong> the per-tonne and per-kWh figures are official averages; actual impact varies by grade and mine.")),
        ("/ Practical points", "For traders, miners and buyers.",
         ul("<strong>Traders:</strong> bill at 18% from 22 September 2025; reconcile opening stock bought with cess and keep records of credit carried forward.",
            "<strong>Unutilised cess credit:</strong> treatment of cess credit balances after the change needs review against the transition rules - take advice before using or writing them off.",
            "<strong>Power plants:</strong> electricity is exempt, so GST on coal used for generating electricity sold is generally a cost; captive use for taxable manufacturing differs.",
            "<strong>Transport and e-way bills:</strong> coal movement above the threshold needs e-way bills; quantities, grades and vehicles must match invoices, and scrutiny of fake invoicing in bulk commodities is high.",
            "<strong>Contracts:</strong> long-term supply contracts priced with tax and cess built in may need revision to reflect 18% GST without cess.",
            "<strong>Royalty and mining charges:</strong> royalty and other charges for mining rights have their own GST treatment - review separately.")
         + call_box("GST for coal businesses", ["Rate and cess transition",
                                                "Cess credit balances",
                                                "Buyer credit position",
                                                "Contract price revision",
                                                "E-way bill and invoice compliance"],
                    "Role, grades and volumes, use of coal, cess credit, registration.")
         + sources("Rate notifications effective 22 September 2025; Ministry of Coal PIB release (September 2025); S&P Global, Business Standard, ClearTax, Construction World, Angel One and Down To Earth reports; site steel, scrap and GST 2.0 rates pages.")),
    ],
    faqs=[("What is the GST rate on coal now?", "Coal, lignite and peat are taxed at 18% GST from 22 September 2025, up from 5%. The compensation cess of 400 per tonne was removed at the same time."),
          ("Is compensation cess still payable on coal?", "No. The flat compensation cess of 400 per tonne on coal was removed from 22 September 2025."),
          ("Did GST 2.0 make coal costlier for power plants?", "The Ministry of Coal estimated the opposite: an average reduction of about 260 per tonne for the power sector, lowering generation cost by 17-18 paise per kWh, because the cess removal outweighs the rate increase for most grades."),
          ("Can industrial buyers claim credit on GST paid on coal?", "Yes, registered buyers using coal in taxable manufacturing can claim credit on the 18% GST, subject to the usual conditions."),
          ("What happens to unutilised cess credit on coal?", "It depends on the transition rules; review the balance with an adviser before using or writing it off."),
          ("What should I send to start?", "WhatsApp +91 78018 87130 or email info@bharatquantumprospera.com with your role, grades and volumes, use of coal, cess credit and GST registration. Or book a call directly.")],
    related=[("gst-on-steel-india-18-percent-tmt-bars-pipes-sheets-structural-steel-itc-construction-section-17-5-scrap-rcm-traders-2026.html", "GST on steel"),
             ("gst-on-scrap-sale-india-metal-scrap-18-percent-rcm-unregistered-10-october-2024-2-percent-tds-fixed-assets-section-18-6-tcs-2026.html", "GST on scrap sale"),
             ("gst-on-petrol-diesel-alcohol-india-outside-gst-section-9-2-article-366-12a-atf-natural-gas-no-itc-fuel-bars-restaurants-2026.html", "Petrol, diesel and alcohol outside GST"),
             ("gst-2-0-new-gst-rates-22-september-2025-5-18-40-percent-cars-cement-medicines-insurance-gym-what-changed-for-businesses-2026.html", "GST 2.0 new rates")],
    cta_h="Trading, mining or buying coal?", cta_b=C,
    keywords="gst on coal, gst on coal in india, coal gst 18 percent, coal compensation cess removed, gst on lignite, coal cess 400 per tonne, gst on coal power plants, coal trader gst, gst 2.0 coal, itc on coal",
    desc="GST on coal in India from 22 September 2025: coal, lignite and peat 18% (earlier 5%) with the 400 per tonne compensation cess removed; power sector cost lower on average (Ministry of Coal); inverted duty removed; buyer credit; cess credit and contract transition.",
    howto={"name": "How to handle GST on coal after GST 2.0", "description": "Rate, cess, credit, contracts.", "steps": [
        {"name": "Apply 18%", "text": "Bill coal, lignite and peat at 18% from 22 September 2025, without cess."},
        {"name": "Review cess balances", "text": "Check unutilised cess credit against the transition rules."},
        {"name": "Claim buyer credit", "text": "Registered manufacturing buyers claim credit on the 18% GST."},
        {"name": "Revise contracts", "text": "Update long-term contracts priced with the old tax and cess."}]})]

for p in PAGES:
    html = page(slug=p["slug"], title=p["title"], description=p["desc"], keywords=p["keywords"], hero_kicker=p["kicker"],
                hero_title_html=f'{p["title"]}, <em>{p["em"]}</em>', hero_lead=p["lead"], sections=p["sections"], faqs=p["faqs"],
                related=[(h, "Related", t) for h, t in p["related"]], cta_headline=p["cta_h"], cta_body=p["cta_b"], howto=p["howto"])
    write_page(p["slug"], html)
print("Batch PE complete")
