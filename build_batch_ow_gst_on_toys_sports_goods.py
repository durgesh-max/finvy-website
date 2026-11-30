# -*- coding: utf-8 -*-
"""Batch OW (30 Nov 2026): GST on toys and sports goods in India after 22 September 2025 - non-electronic toys (wooden, textile,
metal), tricycles, scooters and pedal cars (including parts and accessories) 12% -> 5%; sports goods including gloves, sports kits,
equipment for general physical exercise and fishing gear 12% -> 5%; playing cards and paper board games 12% -> 5%; electronic toys
and video game consoles not quoted (not verified); inverted duty for makers; retailers' transition; classification of toy vs
electronic item.
Demand: sweep ac310 (30 Nov 2026), all 7 markets: 'gst on toys', 'gst on toys in india', 'gst on toys hsn code', 'gst rate on
sports goods', 'new gst on sports goods', 'new gst on sports goods in india' (coverage 0.50). No toys or sports goods page on the
site. Toy and sports goods makers (Meerut, Jalandhar clusters not named - not verified), importers, wholesalers and retailers need
advice. User steer 26 Nov 2026.
Facts (verified by web search 30 Nov 2026 - All India Radio on GST reforms effective 22 September (sports goods, gloves, kits,
exercise equipment, fishing gear 12% -> 5%), Deccan Herald / Finance Ministry note on non-electronic toys, tricycles, scooters, pedal
cars 12% -> 5%, Zoho rate table (wooden, textile, metal toys 12% -> 5%), Tally): a 5paisa table showing 28% -> 12% treated as
outdated. Electronic toys and consoles omitted. Playing cards / board games from the paper page research. No prices or fees, no
portal menu paths. advisory_lib.contact() is not used."""
import advisory_lib as A
from advisory_lib import ul, table, call_box, sources
from build_lib import page, write_page

A.UPDATED = "Last updated: 30 November 2026."
SLUG = "gst-on-toys-sports-goods-india-22-september-2025-12-to-5-percent-non-electronic-toys-tricycles-sports-kits-exercise-equipment-2026"

C = ("WhatsApp +91 78018 87130 or email info@bharatquantumprospera.com with whether you make, import, wholesale or retail toys "
     "or sports goods, the product categories and HSN codes, whether items are electronic, your stock and credit position around "
     "22 September 2025, and your GST registration. Or book a call directly.")
PAGES = [dict(
    slug=SLUG,
    title="GST on Toys and Sports Goods in India (2026): Non-Electronic Toys and Sports Goods Cut From 12% to 5% From 22 September 2025, Tricycles, Exercise Equipment and Classification",
    em="most toys and sports goods are now at 5%.",
    kicker="/ Toy and sports goods makers, importers, wholesalers and retailers &middot; GST on toys &middot; Updated 2026-11-30",
    lead=("<strong>From 22 September 2025, non-electronic toys - wooden, textile and metal toys, tricycles, scooters and pedal cars, including parts and accessories - moved from 12% to 5% GST. "
          "Sports goods, including gloves, sports kits, equipment for general physical exercise and fishing gear, also moved from 12% to 5%. "
          "Playing cards and paper board games are at 5%. Electronic toys and video game consoles follow their own entries, so classification matters.</strong>"),
    sections=[
        ("/ Rates after 22 September 2025", "Toys and sports goods.",
         table(["Product", "GST position"], [
             ["Non-electronic toys (wooden, textile, metal)", "5% (earlier 12%)"],
             ["Tricycles, scooters, pedal cars and similar, with parts and accessories", "5% (earlier 12%)"],
             ["Sports goods - gloves, sports kits, sports equipment", "5% (earlier 12%)"],
             ["Equipment for general physical exercise", "5% (earlier 12%)"],
             ["Fishing gear", "5% (earlier 12%)"],
             ["Playing cards and paper board games", "5% (earlier 12%)"],
             ["Electronic toys and video game consoles", "Own entries - check before billing"]])
         + ul("<strong>Classification:</strong> whether an item is a toy, a sports good or an electronic product decides the rate; battery-operated and app-linked items need careful review.",
              "<strong>HSN codes:</strong> toys generally fall under chapter 95 entries; confirm the exact heading for each product line.")),
        ("/ Practical points", "For makers, importers and retailers.",
         ul("<strong>Inverted duty:</strong> with outputs at 5% and inputs such as plastics, packaging and components often at 18%, makers may accumulate credit; refund under the inverted duty rules covers inputs only and is subject to conditions.",
            "<strong>Importers:</strong> IGST at import follows the same 5% entry for covered items; check customs classification and any product standards before import.",
            "<strong>Retailers and e-commerce sellers:</strong> update item-level rates from 22 September 2025; mixed baskets of toys and electronic items need separate tax codes.",
            "<strong>Transition:</strong> credit on stock bought at 12% remains usable; update MRP labels and price lists.",
            "<strong>Gyms and fitness businesses:</strong> exercise equipment bought for a gym is now at 5%, but gym services carry 5% without credit - see our salon and gym page.",
            "<strong>Exports:</strong> toy and sports goods exports under LUT remain zero-rated, with refund of unutilised credit.")
         + call_box("GST for toy and sports goods businesses", ["Classification and rate mapping",
                                                                "Inverted duty refunds",
                                                                "Import and IGST review",
                                                                "Retail and e-commerce tax codes",
                                                                "Export refunds"],
                    "Role, products and HSN, electronic or not, stock and credit, registration.")
         + sources("Rate notifications effective 22 September 2025; Finance Ministry note on non-electronic toys; All India Radio on sports goods; Deccan Herald, Zoho and Tally rate summaries; site GST 2.0 rates, paper products, salon and gym, and inverted duty refund pages.")),
    ],
    faqs=[("What is the GST rate on toys?", "Non-electronic toys - wooden, textile and metal toys, tricycles, scooters and pedal cars, including parts and accessories - are taxed at 5% from 22 September 2025, down from 12%."),
          ("What is the GST on sports goods now?", "Sports goods including gloves, sports kits, equipment for general physical exercise and fishing gear moved from 12% to 5% from 22 September 2025."),
          ("What is the HSN code for toys?", "Toys generally fall under chapter 95 headings; confirm the exact heading for each product, as electronic toys and video game consoles follow different entries."),
          ("What is the GST on gym equipment?", "Equipment for general physical exercise is taxed at 5% from 22 September 2025, down from 12%."),
          ("Are electronic toys also at 5%?", "Not necessarily. Electronic toys and video game consoles follow their own entries; check the classification before billing."),
          ("What should I send to start?", "WhatsApp +91 78018 87130 or email info@bharatquantumprospera.com with your role, products and HSN codes, whether items are electronic, stock and credit position and GST registration. Or book a call directly.")],
    related=[("gst-2-0-new-gst-rates-22-september-2025-5-18-40-percent-cars-cement-medicines-insurance-gym-what-changed-for-businesses-2026.html", "GST 2.0 new rates"),
             ("gst-on-paper-notebooks-paper-packaging-india-22-september-2025-exercise-books-nil-cartons-boxes-5-percent-writing-paper-18-percent-2026.html", "GST on paper and board games"),
             ("gst-on-salon-spa-gym-yoga-services-india-5-percent-without-itc-22-september-2025-beauty-parlour-fitness-composition-registration-2026.html", "GST on gym services"),
             ("gst-inverted-duty-structure-refund-rule-89-5-formula-inputs-only-2-years-rfd-01-90-percent-provisional-2026.html", "Inverted duty structure refund")],
    cta_h="Making or selling toys or sports goods?", cta_b=C,
    keywords="gst on toys, gst on toys in india, gst on toys hsn code, gst rate on sports goods, new gst on sports goods, new gst on sports goods in india, gst on gym equipment, gst on tricycle, toys gst 5 percent, sports goods gst 12 to 5",
    desc="GST on toys and sports goods from 22 September 2025: non-electronic toys, tricycles, scooters and pedal cars 5% (earlier 12%); sports goods, gloves, kits, exercise equipment and fishing gear 5%; playing cards and board games 5%; electronic toys and consoles follow own entries.",
    howto={"name": "How to apply GST on toys and sports goods", "description": "Classify, rate, credit, systems.", "steps": [
        {"name": "Classify each product", "text": "Non-electronic toy, sports good, exercise equipment or electronic item."},
        {"name": "Apply the new rate", "text": "5% for non-electronic toys and sports goods from 22 September 2025."},
        {"name": "Review credit", "text": "Check accumulated credit and inverted duty refunds."},
        {"name": "Update systems", "text": "Item-level tax codes, labels and price lists."}]})]

for p in PAGES:
    html = page(slug=p["slug"], title=p["title"], description=p["desc"], keywords=p["keywords"], hero_kicker=p["kicker"],
                hero_title_html=f'{p["title"]}, <em>{p["em"]}</em>', hero_lead=p["lead"], sections=p["sections"], faqs=p["faqs"],
                related=[(h, "Related", t) for h, t in p["related"]], cta_headline=p["cta_h"], cta_body=p["cta_b"], howto=p["howto"])
    write_page(p["slug"], html)
print("Batch OW complete")
