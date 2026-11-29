# -*- coding: utf-8 -*-
"""Batch OF (29 Nov 2026): GST on steel in India (2026) - iron and steel products (bars, rods, TMT, pipes and tubes, sheets and
plates, structural sections, stainless steel) at 18%, unchanged by the September 2025 rate changes and with no compensation cess;
steel scrap reverse charge (link the scrap page); input tax credit on steel used for construction of own building blocked under
section 17(5)(d), but allowed for plant and machinery including foundations and structural supports; works contracts; e-way bills
and fake invoice risk in steel trading; income tax TDS on large purchases.
Demand: sweep ac305 (29 Nov 2026), all 7 markets: 'gst on steel' (coverage 0.50), 'gst on steel items', 'gst on steel pipes'
(0.33). No steel page on the site (scrap page covers metal scrap only). Steel traders, fabricators, builders and manufacturers need
advice. User steer 26 Nov 2026.
Facts (verified by web search 29 Nov 2026 - Tally steel / TMT guide, Busy rate tables, Razorpay, ClearTax, Aditya Birla Capital
HSN chapter 72, Vakilsearch, IndiaFilings): bars, rods and wires (HSN 7213-7215), pipes and tubes (7304), flat-rolled sheets and
plates, stainless steel bars and flat products at 18%; structure unchanged after 22 September 2025; no compensation cess. Section
17(5)(c)/(d) with the plant and machinery exception (foundation and structural supports) and income tax TDS on purchase of goods
(under the old Act's section 194Q, continued under the Income-tax Act, 2025 with new numbering - not quoted) are stated generally.
No prices or fees, no portal menu paths. advisory_lib.contact() is not used."""
import advisory_lib as A
from advisory_lib import ul, table, call_box, sources
from build_lib import page, write_page

A.UPDATED = "Last updated: 29 November 2026."
SLUG = "gst-on-steel-india-18-percent-tmt-bars-pipes-sheets-structural-steel-itc-construction-section-17-5-scrap-rcm-traders-2026"

C = ("WhatsApp +91 78018 87130 or email info@bharatquantumprospera.com with whether you trade, fabricate, manufacture or use "
     "steel in construction, the products involved, whether the steel goes into your own building, plant and machinery or a client "
     "project, how you verify suppliers, and your GST registration. Or book a call directly.")
PAGES = [dict(
    slug=SLUG,
    title="GST on Steel in India (2026): 18% on TMT Bars, Pipes, Sheets and Structural Steel, Input Tax Credit for Construction, Scrap and Compliance for Traders",
    em="one rate, but credit depends on where the steel ends up.",
    kicker="/ Steel traders, fabricators, manufacturers, builders and contractors &middot; GST on steel &middot; Updated 2026-11-29",
    lead=("<strong>Iron and steel products - TMT bars, rods, pipes and tubes, sheets and plates, structural sections and stainless steel - are taxed at 18% GST, and the September 2025 rate changes left this unchanged. "
          "Whether the buyer can claim credit depends on use: steel used to build your own office or factory building is blocked, but steel used for plant and machinery, including foundations and structural supports, is allowed. "
          "Steel trading also draws close scrutiny of invoices and movement.</strong>"),
    sections=[
        ("/ Rates and credit", "Products and use.",
         table(["Item or use", "GST position"], [
             ["TMT bars, rods and wires", "18%"],
             ["Pipes and tubes", "18%"],
             ["Sheets, plates and coils", "18%"],
             ["Structural sections and stainless steel", "18%"],
             ["Steel used to construct your own building", "Credit blocked - section 17(5)(d)"],
             ["Steel used for plant and machinery (including foundations and structural supports)", "Credit allowed"],
             ["Metal scrap bought from unregistered sellers", "Reverse charge - see the scrap page"]])
         + ul("<strong>No change in September 2025:</strong> rates on common steel products stayed at 18% after 22 September 2025, and no compensation cess applies.",
              "<strong>Classification:</strong> check the HSN for alloy, coated and specialty steel products before billing.")),
        ("/ Compliance for traders, fabricators and builders", "What to check.",
         ul("<strong>Construction credit:</strong> keep project-wise records showing whether steel went into a building (blocked) or plant and machinery (allowed); credit on steel used in works contracts for clients is available to the contractor.",
            "<strong>Fabricators:</strong> fabrication on steel supplied by a customer may be job work with its own rate; fabrication with your own steel is a supply of goods or works contract - document which applies.",
            "<strong>Fake invoice risk:</strong> steel trading has seen many fake invoice cases; verify supplier registration, filing status and actual movement before claiming credit.",
            "<strong>E-way bills:</strong> movement of steel above the threshold needs an e-way bill; vehicle, quantity and invoice must match.",
            "<strong>Scrap:</strong> steel scrap generated in fabrication follows separate rules, including reverse charge and GST TDS on metal scrap.",
            "<strong>Income tax TDS on purchases:</strong> large buyers deduct TDS on purchases of goods above the prescribed threshold under the income tax rules; reconcile with suppliers.")
         + call_box("GST for steel businesses", ["Credit review for construction projects",
                                                 "Job work vs supply for fabricators",
                                                 "Supplier verification and notice defence",
                                                 "E-way bill and stock reconciliation",
                                                 "Scrap and TDS compliance"],
                    "Role, products, end use of steel, supplier checks, registration.")
         + sources("GST rate schedule for iron and steel (Chapters 72 and 73); outcome of the 56th GST Council meeting (September 2025); CGST Act, 2017 (section 17(5)(c) and (d) and the definition of plant and machinery); Tally, Busy, Razorpay, ClearTax and Aditya Birla Capital notes; site scrap GST, blocked credit, works contract and GST notice pages.")),
    ],
    faqs=[("What is the GST rate on steel?", "Iron and steel products - TMT bars, rods, pipes, sheets, plates, structural sections and stainless steel - are taxed at 18%. The September 2025 rate changes did not alter this."),
          ("What is the GST on steel pipes?", "Steel pipes and tubes are taxed at 18%."),
          ("Can I claim input tax credit on steel used for construction?", "Not for construction of your own building - credit is blocked under section 17(5)(d). Credit is allowed where steel is used for plant and machinery, including foundations and structural supports, and for contractors executing works contracts for clients."),
          ("Did GST 2.0 change the rate on steel?", "No. Common steel products remained at 18% after 22 September 2025, and no compensation cess applies."),
          ("How should steel traders protect input tax credit?", "Verify supplier registration and return filing, keep proof of actual movement such as e-way bills and transport records, and match invoices with quantities received."),
          ("What should I send to start?", "WhatsApp +91 78018 87130 or email info@bharatquantumprospera.com with your role, products, end use of the steel, supplier checks and GST registration. Or book a call directly.")],
    related=[("gst-on-scrap-sale-india-metal-scrap-18-percent-rcm-unregistered-10-october-2024-2-percent-tds-fixed-assets-section-18-6-tcs-2026.html", "GST on scrap sale"),
             ("gst-blocked-credits-section-17-5-itc-on-car-food-insurance-construction-csr-gifts-exceptions-2026.html", "Blocked credits under section 17(5)"),
             ("gst-on-works-contract-services-india-18-percent-government-works-12-to-18-22-september-2025-itc-section-17-5-construction-2026.html", "GST on works contracts"),
             ("gst-2-0-new-gst-rates-22-september-2025-5-18-40-percent-cars-cement-medicines-insurance-gym-what-changed-for-businesses-2026.html", "GST 2.0 new rates")],
    cta_h="Trading, fabricating or building with steel?", cta_b=C,
    keywords="gst on steel, gst rate on steel, gst on steel items, gst on steel pipes, gst on tmt bars, gst on iron and steel 18 percent, itc on steel for construction, section 17(5)(d) steel, steel trader gst, gst on stainless steel",
    desc="GST on steel in India: TMT bars, rods, pipes, sheets, structural and stainless steel at 18% (unchanged in September 2025, no cess); credit blocked for own building under section 17(5)(d) but allowed for plant and machinery; scrap reverse charge; fake invoice and e-way bill checks.",
    howto={"name": "How to handle GST on steel", "description": "Rate, use, credit, compliance.", "steps": [
        {"name": "Apply 18%", "text": "Common steel products are at 18%; confirm the HSN for specialty steel."},
        {"name": "Track end use", "text": "Own building: credit blocked; plant and machinery: allowed."},
        {"name": "Verify suppliers", "text": "Check registration, filing and movement before claiming credit."},
        {"name": "Handle scrap and TDS", "text": "Apply scrap reverse charge and income tax TDS rules where relevant."}]})]

for p in PAGES:
    html = page(slug=p["slug"], title=p["title"], description=p["desc"], keywords=p["keywords"], hero_kicker=p["kicker"],
                hero_title_html=f'{p["title"]}, <em>{p["em"]}</em>', hero_lead=p["lead"], sections=p["sections"], faqs=p["faqs"],
                related=[(h, "Related", t) for h, t in p["related"]], cta_headline=p["cta_h"], cta_body=p["cta_b"], howto=p["howto"])
    write_page(p["slug"], html)
print("Batch OF complete")
