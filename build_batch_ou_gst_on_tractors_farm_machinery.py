# -*- coding: utf-8 -*-
"""Batch OU (30 Nov 2026): GST on tractors and farm machinery in India after 22 September 2025 - tractors (other than road
tractors for semi-trailers above 1800 cc) 12% -> 5%; road tractors above 1800 cc 28% -> 18%; specified tractor parts (axles,
gearboxes, radiators, clutches, brakes, hydraulic pumps) and tractor tyres and tubes 18% -> 5%; agricultural machinery for soil
preparation, cultivation, harvesting, threshing, balers, mowers, composters 12% -> 5%; dealers' stock and credit transition;
inverted duty for manufacturers; tractors for commercial use; farmers cannot claim credit; finance and insurance follow their own
rules.
Demand: sweep ac310 (30 Nov 2026), all 7 markets: 'gst rate on tractor purchase', 'gst on tractor spare parts', 'gst on tractor
for commercial use', 'is there gst on farm equipment' (coverage 0.50). No tractor or farm machinery page on the site (tyre page
covers tractor tyres only). Tractor dealers, manufacturers, spare-parts sellers, custom hiring centres and FPOs need advice. User
steer 26 Nov 2026.
Facts (verified by web search 30 Nov 2026 - PIB factsheets (September 2025), Autocar Pro on tractors and parts, Business Standard
on tractor makers, Outlook Business, Tractor Junction rate table, Bajaj Finserv (January 2026), All India Radio): tractors 12% -> 5%
except road tractors above 1800 cc (28% -> 18%); parts and tyres 18% -> 5%; farm machinery 12% -> 5%. Commercial-use rate is the
same as classification decides it - stated as such. No prices or fees, no portal menu paths. advisory_lib.contact() is not used."""
import advisory_lib as A
from advisory_lib import ul, table, call_box, sources
from build_lib import page, write_page

A.UPDATED = "Last updated: 30 November 2026."
SLUG = "gst-on-tractors-farm-machinery-india-12-to-5-percent-22-september-2025-tractor-spare-parts-tyres-harvesters-road-tractor-18-percent-2026"

C = ("WhatsApp +91 78018 87130 or email info@bharatquantumprospera.com with whether you manufacture, deal in or hire out "
     "tractors, farm machinery or spare parts, the product categories and HSN codes, your stock and credit position around 22 "
     "September 2025, and your GST registration. Or book a call directly.")
PAGES = [dict(
    slug=SLUG,
    title="GST on Tractors and Farm Machinery in India (2026): Tractors Cut From 12% to 5%, Spare Parts and Tyres at 5%, Harvesters at 5%, and Road Tractors at 18%",
    em="most farm equipment is now at 5%.",
    kicker="/ Tractor and farm machinery manufacturers, dealers, spare-parts sellers and custom hiring centres &middot; GST on farm equipment &middot; Updated 2026-11-30",
    lead=("<strong>From 22 September 2025, tractors moved from 12% to 5% GST, except road tractors for semi-trailers with engines above 1800 cc, which moved from 28% to 18%. "
          "Specified tractor parts - axles, gearboxes, radiators, clutches, brakes and hydraulic pumps - and tractor tyres and tubes moved from 18% to 5%. "
          "Agricultural machinery for soil preparation, cultivation, harvesting and threshing, balers, mowers and composters moved from 12% to 5%.</strong>"),
    sections=[
        ("/ Rates after 22 September 2025", "Tractors, parts and machinery.",
         table(["Product", "GST position"], [
             ["Tractors (other than road tractors above 1800 cc)", "5% (earlier 12%)"],
             ["Road tractors for semi-trailers above 1800 cc", "18% (earlier 28%)"],
             ["Specified tractor parts (axles, gearboxes, radiators, clutches, brakes, hydraulic pumps)", "5% (earlier 18%)"],
             ["Tractor tyres and tubes", "5% (earlier 18%)"],
             ["Soil preparation, cultivation, harvesting and threshing machinery", "5% (earlier 12%)"],
             ["Balers, mowers, composters", "5% (earlier 12%)"]])
         + ul("<strong>Commercial use:</strong> the rate follows the classification of the tractor, not who buys it or how it is used; a tractor used for commercial hauling carries the same rate as one used on a farm, unless it is a road tractor above 1800 cc.",
              "<strong>Parts not listed:</strong> general-purpose parts not specified for tractors follow their own entries - check each part's HSN.")),
        ("/ Practical points", "For manufacturers, dealers and buyers.",
         ul("<strong>Dealers:</strong> invoices from 22 September 2025 carry the new rates; credit on stock bought at higher rates remains usable, but may accumulate - refunds under the inverted duty rules are limited to inputs and subject to conditions.",
            "<strong>Manufacturers:</strong> with tractors at 5% and many inputs such as steel at 18%, credit can build up; plan inverted duty refund claims.",
            "<strong>Spare-parts sellers:</strong> separate tractor-specific parts at 5% from general parts at higher rates in billing systems.",
            "<strong>Farmers and FPOs:</strong> farmers who are not registered cannot claim credit; registered FPOs and custom hiring centres making taxable supplies may claim it.",
            "<strong>Custom hiring:</strong> renting tractors and machinery to farmers may fall under agricultural support service exemptions - check the entry for your arrangement.",
            "<strong>Finance and insurance:</strong> loan interest and insurance on tractors follow their own GST rules, separate from the vehicle rate.")
         + call_box("GST for tractor and farm machinery businesses", ["Rate mapping for tractors, parts and machinery",
                                                                      "Stock and credit transition",
                                                                      "Inverted duty refunds",
                                                                      "Custom hiring and FPO treatment",
                                                                      "Billing system set-up"],
                    "Role, products and HSN, stock and credit position, registration.")
         + sources("Rate notifications effective 22 September 2025; PIB factsheets on GST reforms for agriculture (September 2025); Autocar Pro, Business Standard, Outlook Business, Tractor Junction and Bajaj Finserv reports; site GST on tyres, fertilisers, agricultural produce and inverted duty refund pages.")),
    ],
    faqs=[("What is the GST rate on tractors?", "Tractors are taxed at 5% from 22 September 2025, down from 12%. Road tractors for semi-trailers with engines above 1800 cc are taxed at 18%, down from 28%."),
          ("What is the GST on tractor spare parts?", "Specified tractor parts such as axles, gearboxes, radiators, clutches, brakes and hydraulic pumps, and tractor tyres and tubes, moved from 18% to 5%. Other parts follow their own entries."),
          ("Is the GST rate different for tractors used commercially?", "No. The rate depends on the tractor's classification, not its use. Only road tractors for semi-trailers above 1800 cc carry 18%."),
          ("Is there GST on farm equipment?", "Yes. Machinery for soil preparation, cultivation, harvesting and threshing, and balers, mowers and composters, are taxed at 5% from 22 September 2025, down from 12%."),
          ("Can a farmer claim GST credit on a tractor?", "Not if unregistered. Registered FPOs and custom hiring centres making taxable supplies may claim credit, subject to the usual conditions."),
          ("What should I send to start?", "WhatsApp +91 78018 87130 or email info@bharatquantumprospera.com with your role, products and HSN codes, stock and credit position and GST registration. Or book a call directly.")],
    related=[("gst-on-tyres-india-28-to-18-percent-22-september-2025-tractor-tyres-5-percent-retreading-18-percent-tubes-dealers-itc-2026.html", "GST on tyres"),
             ("gst-on-fertilisers-pesticides-agro-chemicals-india-5-percent-ammonia-sulphuric-acid-bio-pesticides-pesticides-18-percent-subsidy-2026.html", "GST on fertilisers and pesticides"),
             ("gst-on-agricultural-produce-india-farm-produce-exemption-warehousing-storage-transport-gta-definition-processing-agriculturist-2026.html", "GST on agricultural produce"),
             ("gst-inverted-duty-structure-refund-rule-89-5-formula-inputs-only-2-years-rfd-01-90-percent-provisional-2026.html", "Inverted duty structure refund")],
    cta_h="Selling tractors or farm machinery?", cta_b=C,
    keywords="gst rate on tractor purchase, gst on tractor, gst on tractor spare parts, gst on tractor for commercial use, is there gst on farm equipment, gst on farm machinery 5 percent, gst on harvester, gst on tractor tyres, road tractor gst 18 percent, tractor gst 22 september 2025",
    desc="GST on tractors and farm machinery from 22 September 2025: tractors 5% (earlier 12%); road tractors above 1800 cc 18% (earlier 28%); specified tractor parts and tyres 5% (earlier 18%); harvesters, threshers, balers, mowers 5% (earlier 12%); dealer transition and refunds.",
    howto={"name": "How to apply GST on tractors and farm machinery", "description": "Classify, rate, transition, credit.", "steps": [
        {"name": "Classify the item", "text": "Tractor, road tractor, specified part, tyre or farm machine."},
        {"name": "Apply the new rate", "text": "5% for tractors, specified parts, tyres and farm machinery; 18% for road tractors above 1800 cc."},
        {"name": "Handle stock", "text": "Bill at the new rate from 22 September 2025; keep credit records."},
        {"name": "Review refunds", "text": "Check accumulated credit and inverted duty refunds."}]})]

for p in PAGES:
    html = page(slug=p["slug"], title=p["title"], description=p["desc"], keywords=p["keywords"], hero_kicker=p["kicker"],
                hero_title_html=f'{p["title"]}, <em>{p["em"]}</em>', hero_lead=p["lead"], sections=p["sections"], faqs=p["faqs"],
                related=[(h, "Related", t) for h, t in p["related"]], cta_headline=p["cta_h"], cta_body=p["cta_b"], howto=p["howto"])
    write_page(p["slug"], html)
print("Batch OU complete")
