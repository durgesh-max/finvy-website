# -*- coding: utf-8 -*-
"""Batch OD (29 Nov 2026): GST on furniture in India (2026) - most finished furniture (wooden, metal, office and home furniture
under HSN 9403 / 9401) taxed at 18% after GST 2.0; bamboo, cane and rattan furniture reported at a concessional rate (sources
conflict - flagged, not quoted as settled); mattresses not quoted; renting furniture taxed like the supply of the furniture itself
(leasing without transfer of title at the rate for like goods); repair and maintenance services generally 18%; input tax credit on
office furniture as capital goods, but blocked where fixtures become part of immovable property through works contract or own
construction (section 17(5)(c) and (d)); manufacturers, traders, interior contractors and rental firms.
Demand: sweep ac305 (29 Nov 2026), all 7 markets: 'gst on furniture', 'gst on furniture in india' (coverage 0.50), 'gst on
furniture items', 'gst on furniture and fixtures', 'gst on furniture manufacturing', 'gst on furniture rental', 'gst on furniture
repair', 'gst on furniture items in india' (0.33). No furniture page on the site. Furniture makers, traders, interior firms,
rental businesses and offices buying furniture need advice. User steer 26 Nov 2026.
Facts (verified by web search 29 Nov 2026 - Axis Bank, Bajaj Finserv, Razorpay, Tally, Zoho, Deccan Herald rate lists, Disytax,
CA Sahuja advisory): most finished wooden and metal furniture at 18% under GST 2.0, effective 22 September 2025 for supplies on or
after that date; bamboo / cane / rattan reported at 5% by most sources but one source says 18% - shown as 'check the entry';
mattress rate confirmed by one source only - not quoted. Leasing of goods at the rate for like goods (Notification 11/2017-CT(R)
entry 17(viii)), repair services at 18%, and section 17(5)(c)/(d) blocking credit for immovable property are standard rules stated
generally. No prices or fees, no portal menu paths. advisory_lib.contact() is not used."""
import advisory_lib as A
from advisory_lib import ul, table, call_box, sources
from build_lib import page, write_page

A.UPDATED = "Last updated: 29 November 2026."
SLUG = "gst-on-furniture-india-18-percent-wooden-metal-office-furniture-rental-repair-itc-fixtures-section-17-5-manufacturing-2026"

C = ("WhatsApp +91 78018 87130 or email info@bharatquantumprospera.com with whether you manufacture, trade, rent or install "
     "furniture or are buying it for an office, the materials and products involved, whether items are fixed to the building, "
     "how contracts are billed, and your GST registration. Or book a call directly.")
PAGES = [dict(
    slug=SLUG,
    title="GST on Furniture in India (2026): 18% on Most Wooden, Metal and Office Furniture, Rental and Repair, Input Tax Credit and Built-In Fixtures",
    em="18% on most furniture, but credit depends on whether it is fixed.",
    kicker="/ Furniture makers, traders, interior contractors, rental firms and businesses fitting out offices &middot; GST on furniture &middot; Updated 2026-11-29",
    lead=("<strong>Most finished furniture - wooden, metal, office and home furniture - is taxed at 18% GST after the September 2025 rate changes, which apply to supplies made on or after 22 September 2025. "
          "Renting furniture is taxed at the same rate as selling it, and repair services are generally at 18%. "
          "Businesses can usually claim input tax credit on movable office furniture, but not on fixtures that become part of the building through a works contract or their own construction.</strong>"),
    sections=[
        ("/ Rates and supplies", "Furniture, rental and repair.",
         table(["Supply", "GST position"], [
             ["Finished wooden, metal, office and home furniture", "Generally 18%"],
             ["Bamboo, cane and rattan furniture", "Concessional rate reported - check the current entry"],
             ["Mattresses, bedding and lighting", "Own entries - check before billing"],
             ["Renting furniture (no transfer of ownership)", "Same rate as selling the furniture"],
             ["Repair and maintenance of furniture", "Generally 18%"],
             ["Built-in fixtures under a works contract", "Works contract rate - see the works contract page"]])
         + ul("<strong>Timing:</strong> the new rates apply to supplies made on or after 22 September 2025, irrespective of when the furniture was made.",
              "<strong>Classification:</strong> material and use (seating, office, kitchen, bedroom) decide the HSN entry - check each product line.")),
        ("/ Credit and practical points", "For buyers, makers and contractors.",
         ul("<strong>Office furniture credit:</strong> movable furniture bought for business use is a capital good and credit is generally available, subject to the usual conditions.",
            "<strong>Built-in fixtures:</strong> credit is blocked under section 17(5)(c) and (d) where furniture and fittings become part of immovable property through a works contract or own construction - modular kitchens, built-in wardrobes and fit-outs need case-by-case review.",
            "<strong>Interior contractors:</strong> decide whether a project is a supply of furniture or a works contract, invoice accordingly, and track state registrations for site work.",
            "<strong>Manufacturers:</strong> match input credit on timber, boards, hardware and finishes against output tax; check classification across product ranges.",
            "<strong>Rental businesses:</strong> charge GST at the rate for like goods on rental income and claim credit on furniture bought for renting.",
            "<strong>Second-hand furniture:</strong> sales of used business furniture follow the rules for disposal of capital goods (section 18(6)).")
         + call_box("GST for furniture businesses", ["Product classification and rates",
                                                     "Supply vs works contract for interiors",
                                                     "Credit on office fit-outs",
                                                     "Rental and repair billing",
                                                     "Disposal of used furniture"],
                    "Role, materials and products, fixed or movable, contract billing, registration.")
         + sources("Rate notifications effective 22 September 2025; Notification 11/2017-Central Tax (Rate) on leasing of goods; CGST Act, 2017 (sections 17(5) and 18(6)); Axis Bank, Bajaj Finserv, Razorpay, Tally, Zoho and Disytax notes; site GST 2.0 rates, works contract and blocked credit pages.")),
    ],
    faqs=[("What is the GST rate on furniture?", "Most finished furniture - wooden, metal, office and home furniture - is taxed at 18% GST. Bamboo, cane and rattan furniture is reported at a concessional rate; check the current entry for your product."),
          ("What is the GST on furniture rental?", "Renting furniture without transferring ownership is taxed at the same rate as selling the same furniture, so most furniture rentals carry 18%."),
          ("What is the GST on furniture repair?", "Repair and maintenance services for furniture are generally taxed at 18%."),
          ("Can a business claim input tax credit on office furniture?", "Generally yes for movable furniture bought for business use, treated as capital goods. Credit is blocked where furniture and fittings become part of the building through a works contract or own construction."),
          ("Is GST on built-in wardrobes and modular kitchens claimable?", "Often not, where they become part of immovable property through a works contract; credit is blocked under section 17(5)(c) and (d). Each fit-out needs review of how it is installed and billed."),
          ("What should I send to start?", "WhatsApp +91 78018 87130 or email info@bharatquantumprospera.com with your role, materials and products, whether items are fixed or movable, how contracts are billed and your GST registration. Or book a call directly.")],
    related=[("gst-2-0-new-gst-rates-22-september-2025-5-18-40-percent-cars-cement-medicines-insurance-gym-what-changed-for-businesses-2026.html", "GST 2.0 new rates"),
             ("gst-blocked-credits-section-17-5-itc-on-car-food-insurance-construction-csr-gifts-exceptions-2026.html", "Blocked credits under section 17(5)"),
             ("gst-on-works-contract-services-india-18-percent-government-works-12-to-18-22-september-2025-itc-section-17-5-construction-2026.html", "GST on works contracts"),
             ("gst-on-scrap-sale-india-metal-scrap-18-percent-rcm-unregistered-10-october-2024-2-percent-tds-fixed-assets-section-18-6-tcs-2026.html", "Selling old assets: section 18(6)")],
    cta_h="Making, selling or fitting furniture?", cta_b=C,
    keywords="gst on furniture, gst on furniture in india, gst rate on furniture, gst on furniture items, gst on furniture and fixtures, gst on furniture manufacturing, gst on furniture rental, gst on furniture repair, itc on office furniture, modular kitchen gst itc",
    desc="GST on furniture in India: most wooden, metal and office furniture 18%; bamboo / cane at a concessional rate (check entry); renting furniture at the rate for the goods; repair 18%; credit on movable office furniture, blocked for built-in fixtures under section 17(5)(c) and (d).",
    howto={"name": "How to apply GST on furniture", "description": "Classify, rate, credit, contracts.", "steps": [
        {"name": "Classify the product", "text": "Material and use decide the HSN entry; most finished furniture is 18%."},
        {"name": "Check rental and repair", "text": "Rental at the goods rate; repair generally 18%."},
        {"name": "Check credit", "text": "Movable office furniture: credit generally available; built-in fixtures: often blocked."},
        {"name": "Bill contracts correctly", "text": "Separate furniture supply from works contracts for interiors."}]})]

for p in PAGES:
    html = page(slug=p["slug"], title=p["title"], description=p["desc"], keywords=p["keywords"], hero_kicker=p["kicker"],
                hero_title_html=f'{p["title"]}, <em>{p["em"]}</em>', hero_lead=p["lead"], sections=p["sections"], faqs=p["faqs"],
                related=[(h, "Related", t) for h, t in p["related"]], cta_headline=p["cta_h"], cta_body=p["cta_b"], howto=p["howto"])
    write_page(p["slug"], html)
print("Batch OD complete")
