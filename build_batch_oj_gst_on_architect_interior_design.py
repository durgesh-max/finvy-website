# -*- coding: utf-8 -*-
"""Batch OJ (29 Nov 2026): GST on architect and interior design services in India (2026) - architectural services (SAC 99832)
and interior design services at 18%; interior fit-out executed as a works contract (goods plus services, immovable property);
input tax credit on architect and interior designer fees for construction of one's own building blocked under section 17(5)(d)
(Gujarat advance rulings, capitalisation test), with the retrospective 2025 amendment to 'plant and machinery' after Safari
Retreats; place of supply for architectural services relating to immovable property is the location of the property (section
13(4) IGST Act) - design for a building in India is not an export even for a foreign client, while design for property abroad can
be; registration threshold.
Demand: sweep ac306 (29 Nov 2026), all 7 markets: 'gst on architect', 'gst on architecture', 'gst on architectural design
services', 'gst on architectural consultancy services', 'gst credit on architect fees', 'gst on interior design services', 'gst on
interior design work', 'gst percentage on interior design', 'gst input on interior design', 'new gst on interior design' (coverage
0.50). No architect or interior design page on the site. Architects, interior designers, fit-out contractors and businesses
building offices need advice. User steer 26 Nov 2026.
Facts (verified by web search 29 Nov 2026 - Gujarat AAR rulings published by the GST Council (architectural services SAC 99832 at
18%; credit on architect and interior decorator fees blocked under 17(5)(d)), appellate ruling relying on capitalisation reported
by TaxTMI, TaxGuru on ITC for construction projects): rate 18%; credit blocked where fees are capitalised into a building
constructed on own account; advance rulings bind only applicants. The retrospective amendment of section 17(5)(d) by the Finance
Act, 2025 ('plant or machinery' to 'plant and machinery' from 1 July 2017) following Safari Retreats (October 2024) and section
13(4) IGST Act are stated generally. No prices or fees, no portal menu paths. advisory_lib.contact() is not used."""
import advisory_lib as A
from advisory_lib import ul, table, call_box, sources
from build_lib import page, write_page

A.UPDATED = "Last updated: 29 November 2026."
SLUG = "gst-on-architect-interior-design-services-india-18-percent-sac-99832-itc-architect-fees-section-17-5-d-works-contract-export-2026"

C = ("WhatsApp +91 78018 87130 or email info@bharatquantumprospera.com with whether you are an architect, interior designer, "
     "fit-out contractor or a business paying their fees, whether the work is design only or design plus execution, where the "
     "property is located, who the client is, and your GST registration. Or book a call directly.")
PAGES = [dict(
    slug=SLUG,
    title="GST on Architect and Interior Design Services in India (2026): 18% Rate, Input Tax Credit on Architect Fees, Fit-Out Works Contracts and Foreign Clients",
    em="18% on the fee; credit depends on what gets built.",
    kicker="/ Architects, interior designers, fit-out contractors and businesses building offices or factories &middot; GST on design services &middot; Updated 2026-11-29",
    lead=("<strong>Architectural services and interior design services are taxed at 18% GST. "
          "Businesses paying architect or interior designer fees for constructing their own office or factory building generally cannot claim input tax credit - advance rulings have held such credit blocked under section 17(5)(d) where the fees are capitalised into the building. "
          "Design for a building in India is taxed in India even when the client is abroad, because the place of supply is where the property is located.</strong>"),
    sections=[
        ("/ How GST applies", "Rate, credit and place of supply.",
         table(["Situation", "GST position"], [
             ["Architectural design and consultancy (SAC 99832)", "18%"],
             ["Interior design services (design only)", "18%"],
             ["Interior fit-out with materials (design plus execution)", "Usually a works contract - see the works contract page"],
             ["Client claiming credit on fees for its own building", "Generally blocked under section 17(5)(d) when capitalised"],
             ["Fees for plant and machinery or movable items", "Credit may be available - review case by case"],
             ["Design for property located in India, foreign client", "Taxable in India - place of supply is the property's location"],
             ["Design for property located outside India", "Place of supply outside India - export if other conditions are met"]])
         + ul("<strong>Advance rulings:</strong> rulings blocking credit on architect and interior designer fees bind only the applicants, but they show how authorities view capitalised fees.",
              "<strong>2025 amendment:</strong> after the Supreme Court's Safari Retreats ruling (October 2024), section 17(5)(d) was amended retrospectively by the Finance Act, 2025 to read 'plant and machinery', narrowing the route to credit for buildings; the retrospective effect has been challenged in court, so track developments.")),
        ("/ Practical points for architects, designers and clients", "Billing, registration and credit.",
         ul("<strong>Separate design from execution:</strong> where you only design, bill design services at 18%; where you also execute with materials, the contract is usually a works contract with different consequences for the client's credit.",
            "<strong>Clients' credit:</strong> fees expensed in the profit and loss account rather than capitalised have been argued as eligible; document the accounting treatment and the nature of the work.",
            "<strong>Foreign clients:</strong> check the property location first; design of an Indian building for a foreign client is not an export, while design of a building abroad can be zero-rated under LUT.",
            "<strong>Registration:</strong> architects and designers must register above the services threshold (20 lakh, or 10 lakh in special category states), or earlier for certain inter-state supplies.",
            "<strong>Multi-state projects:</strong> place of supply follows the property's location, so the tax type (CGST + SGST or IGST) depends on the site.",
            "<strong>Furniture and fixtures:</strong> movable furniture supplied separately follows goods rates; built-in fixtures usually form part of the works contract.")
         + call_box("GST for architects and designers", ["Design vs works contract structuring",
                                                         "Place of supply for property projects",
                                                         "Export of design services under LUT",
                                                         "Client credit review on fees",
                                                         "Registration and multi-state billing"],
                    "Role, design or execution, property location, client, registration.")
         + sources("CGST Act, 2017 (section 17(5)(c) and (d), as amended retrospectively by the Finance Act, 2025); IGST Act, 2017 (section 13(4)); Gujarat AAR rulings on architectural services and on credit for architect and interior decorator fees; Supreme Court in Safari Retreats (October 2024); TaxTMI and TaxGuru notes; site works contract, furniture, blocked credit and export of services pages.")),
    ],
    faqs=[("What is the GST rate on architect services?", "Architectural design and consultancy services are taxed at 18% GST (SAC 99832)."),
          ("What is the GST on interior design services?", "Interior design services are taxed at 18%. Where the designer also executes the fit-out with materials, the contract is usually a works contract."),
          ("Can a business claim input tax credit on architect fees?", "Generally not for constructing its own building - advance rulings have held such credit blocked under section 17(5)(d) where the fees are capitalised. Fees for plant and machinery or for expensed work need case-by-case review."),
          ("Is design work for a foreign client an export?", "Only if the property is located outside India. For services relating to immovable property, the place of supply is the property's location, so design of an Indian building is taxable in India even for a foreign client."),
          ("Did the 2025 amendment change credit on buildings?", "Yes. After the Supreme Court's Safari Retreats ruling, section 17(5)(d) was amended retrospectively by the Finance Act, 2025 to refer to 'plant and machinery', narrowing the scope for credit on buildings."),
          ("What should I send to start?", "WhatsApp +91 78018 87130 or email info@bharatquantumprospera.com with your role, whether the work is design or execution, the property location, the client and your GST registration. Or book a call directly.")],
    related=[("gst-on-works-contract-services-india-18-percent-government-works-12-to-18-22-september-2025-itc-section-17-5-construction-2026.html", "GST on works contracts"),
             ("gst-on-furniture-india-18-percent-wooden-metal-office-furniture-rental-repair-itc-fixtures-section-17-5-manufacturing-2026.html", "GST on furniture and fixtures"),
             ("gst-blocked-credits-section-17-5-itc-on-car-food-insurance-construction-csr-gifts-exceptions-2026.html", "Blocked credits under section 17(5)"),
             ("gst-on-export-of-services-lut-without-lut-invoice-format-refund-freelancer-startup-2026.html", "GST on export of services")],
    cta_h="Designing or building a space?", cta_b=C,
    keywords="gst on architect, gst on architecture, gst on architectural design services, gst on architectural consultancy services, gst credit on architect fees, gst on interior design services, gst on interior design work, gst percentage on interior design, gst input on interior design, sac 99832 gst rate",
    desc="GST on architect and interior design services in India: 18% (SAC 99832); credit on architect and interior designer fees for own building generally blocked under section 17(5)(d); fit-outs as works contracts; place of supply at the property's location for foreign clients; 2025 amendment.",
    howto={"name": "How to handle GST on design services", "description": "Classify, locate, bill, credit.", "steps": [
        {"name": "Classify the work", "text": "Design only (18% service) or design plus execution (works contract)."},
        {"name": "Locate the property", "text": "Place of supply is where the property is - decides IGST, CGST + SGST or export."},
        {"name": "Bill correctly", "text": "Charge 18% on design fees; use LUT only for property outside India."},
        {"name": "Advise clients on credit", "text": "Capitalised fees for own buildings: credit generally blocked."}]})]

for p in PAGES:
    html = page(slug=p["slug"], title=p["title"], description=p["desc"], keywords=p["keywords"], hero_kicker=p["kicker"],
                hero_title_html=f'{p["title"]}, <em>{p["em"]}</em>', hero_lead=p["lead"], sections=p["sections"], faqs=p["faqs"],
                related=[(h, "Related", t) for h, t in p["related"]], cta_headline=p["cta_h"], cta_body=p["cta_b"], howto=p["howto"])
    write_page(p["slug"], html)
print("Batch OJ complete")
