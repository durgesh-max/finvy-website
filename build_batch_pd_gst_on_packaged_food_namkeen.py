# -*- coding: utf-8 -*-
"""Batch PD (30 Nov 2026): GST on packaged food, namkeen and snacks in India after 22 September 2025 - namkeen, bhujia, mixtures,
instant noodles, chocolates, jams, ketchup and sauces, biscuits, pasta, cornflakes, malt and cocoa-based products moved to 5% (from
12% or 18% depending on the item - sources differ on old rates, so old rates are given as a range); packaged drinking water to 5%;
dairy items covered on the dairy page; aerated drinks / sin goods not quoted (not verified); FMCG makers' inverted duty; distributors'
and retailers' transition; MRP relabelling.
Demand: sweep ac311 (30 Nov 2026), all 7 markets: 'gst on namkeen items', 'gst on namkeen packet', 'gst on namkeen reduced', 'gst on
namkeen and biscuits', 'gst on namkeen snacks', 'gst on namkeen bhujia', 'gst on packaged food' (coverage 0.33). No packaged food
page on the site. Snack and FMCG makers, distributors, sweet shops, kirana wholesalers and D2C food brands need advice. User steer 26
Nov 2026.
Facts (verified by web search 30 Nov 2026 - Business Standard (namkeen, bhujia, instant noodles, chocolate, jams, ketchup, sauces
12% -> 5%), Tally (namkeen, jam, chocolates listed 18% -> 5%; packaged water 18% -> 5%), Krishi Jagran on processed foods, Paytm,
PIB summary): all these items now 5%; old rates differ by source - shown as 12-18%. Aerated drinks at 40% not confirmed - omitted.
No prices or fees, no portal menu paths. advisory_lib.contact() is not used."""
import advisory_lib as A
from advisory_lib import ul, table, call_box, sources
from build_lib import page, write_page

A.UPDATED = "Last updated: 30 November 2026."
SLUG = "gst-on-packaged-food-namkeen-snacks-india-22-september-2025-5-percent-biscuits-chocolates-sauces-pasta-packaged-water-fmcg-2026"

C = ("WhatsApp +91 78018 87130 or email info@bharatquantumprospera.com with whether you make, distribute or retail packaged "
     "food or snacks, the product list and HSN codes, packaging and inputs, your stock and credit position around 22 September "
     "2025, and your GST registration. Or book a call directly.")
PAGES = [dict(
    slug=SLUG,
    title="GST on Packaged Food, Namkeen and Snacks in India (2026): Namkeen, Biscuits, Chocolates, Sauces and Pasta Cut to 5%, Packaged Water, and FMCG Transition",
    em="most packaged snacks and processed foods are now at 5%.",
    kicker="/ Snack and FMCG makers, distributors, sweet shops, wholesalers and D2C food brands &middot; GST on packaged food &middot; Updated 2026-11-30",
    lead=("<strong>From 22 September 2025, namkeen, bhujia and mixtures, instant noodles, chocolates, jams, ketchup and sauces, biscuits, pasta, cornflakes and cocoa-based products moved to 5% GST - from 12% or 18% depending on the item. "
          "Packaged drinking water is also at 5%. "
          "Makers should check the entry for each product, update MRP labels and billing, and review credit that may build up on packaging and other inputs.</strong>"),
    sections=[
        ("/ Rates after 22 September 2025", "Packaged food and snacks.",
         table(["Product", "GST position"], [
             ["Namkeen, bhujia, mixtures", "5% (earlier 12-18% by item)"],
             ["Instant noodles, pasta, cornflakes", "5% (earlier 12-18% by item)"],
             ["Biscuits, chocolates and cocoa-based products", "5% (earlier 12-18% by item)"],
             ["Jams, ketchup and sauces", "5% (earlier 12-18% by item)"],
             ["Packaged drinking water", "5%"],
             ["Milk products, ghee, butter, paneer, ice cream", "See our dairy page"]])
         + ul("<strong>Old rates differ by source:</strong> published summaries give different earlier rates for some items; the current rate is 5% - rely on the HSN entry for each product.",
              "<strong>Other drinks and sin goods:</strong> beverages such as aerated drinks follow their own entries - check before billing.")),
        ("/ Practical points", "For makers, distributors and retailers.",
         ul("<strong>Inverted duty:</strong> with outputs at 5% and packaging, oils, flavourings and machinery often at higher rates, makers may accumulate credit; refund under the inverted duty rules covers inputs only and is subject to conditions.",
            "<strong>Distributors and wholesalers:</strong> update rates from 22 September 2025; credit on stock bought at higher rates remains usable; pass on price changes as required.",
            "<strong>MRP and labels:</strong> revise MRP labels and price lists; keep records of stock on hand at the change date.",
            "<strong>Sweet shops and restaurants:</strong> sweets and namkeen sold over the counter follow goods rates, while restaurant service follows its own entry - keep the two separate.",
            "<strong>D2C and e-commerce food brands:</strong> set item-level tax codes and reconcile marketplace TCS with the new rates.",
            "<strong>Exports:</strong> packaged food exports under LUT remain zero-rated, with refund of unutilised credit.")
         + call_box("GST for packaged food businesses", ["Product-wise HSN and rate mapping",
                                                         "Inverted duty refunds",
                                                         "Distributor and MRP transition",
                                                         "Sweet shop and restaurant split",
                                                         "D2C and marketplace tax codes"],
                    "Role, products and HSN, inputs, stock and credit, registration.")
         + sources("Rate notifications effective 22 September 2025; PIB summary of rate changes (September 2025); Business Standard, Tally, Krishi Jagran and Paytm reports; site dairy, agricultural produce, GST 2.0 rates and inverted duty refund pages.")),
    ],
    faqs=[("What is the GST on namkeen now?", "Namkeen, bhujia and mixtures are taxed at 5% from 22 September 2025, down from 12% or 18% depending on the item."),
          ("What is the GST on biscuits and chocolates?", "Biscuits, chocolates and cocoa-based products are taxed at 5% from 22 September 2025."),
          ("Has GST on packaged food been reduced?", "Yes. Many processed and packaged foods - namkeen, instant noodles, pasta, cornflakes, biscuits, chocolates, jams, ketchup and sauces - moved to 5% from 22 September 2025."),
          ("What is the GST on packaged drinking water?", "Packaged drinking water is taxed at 5% from 22 September 2025."),
          ("Can snack makers get a refund of accumulated GST credit?", "Where output tax at 5% is lower than tax on inputs, accumulated input credit may be refundable under the inverted duty rules, subject to conditions."),
          ("What should I send to start?", "WhatsApp +91 78018 87130 or email info@bharatquantumprospera.com with your role, product list and HSN codes, inputs, stock and credit position and GST registration. Or book a call directly.")],
    related=[("gst-on-dairy-milk-products-india-22-september-2025-uht-milk-paneer-nil-butter-ghee-cheese-5-percent-ice-cream-itc-reversal-2026.html", "GST on dairy and milk products"),
             ("gst-on-agricultural-produce-india-farm-produce-exemption-warehousing-storage-transport-gta-definition-processing-agriculturist-2026.html", "GST on agricultural produce"),
             ("gst-2-0-new-gst-rates-22-september-2025-5-18-40-percent-cars-cement-medicines-insurance-gym-what-changed-for-businesses-2026.html", "GST 2.0 new rates"),
             ("gst-inverted-duty-structure-refund-rule-89-5-formula-inputs-only-2-years-rfd-01-90-percent-provisional-2026.html", "Inverted duty structure refund")],
    cta_h="Making or selling packaged food?", cta_b=C,
    keywords="gst on namkeen items, gst on namkeen packet, gst on namkeen reduced, gst on namkeen and biscuits, gst on namkeen snacks, gst on packaged food, gst on biscuits 5 percent, gst on chocolates, gst on sauces, gst on packaged drinking water",
    desc="GST on packaged food, namkeen and snacks from 22 September 2025: namkeen, bhujia, instant noodles, pasta, cornflakes, biscuits, chocolates, jams, ketchup and sauces 5% (earlier 12-18%); packaged drinking water 5%; inverted duty refunds; distributor and MRP transition.",
    howto={"name": "How to apply GST on packaged food", "description": "Map, rate, credit, labels.", "steps": [
        {"name": "Map each product", "text": "Confirm the HSN for every SKU."},
        {"name": "Apply 5%", "text": "Namkeen, biscuits, chocolates, sauces, pasta and similar items at 5% from 22 September 2025."},
        {"name": "Review credit", "text": "Check accumulated credit and inverted duty refunds."},
        {"name": "Update labels and systems", "text": "MRP labels, price lists, billing and marketplace tax codes."}]})]

for p in PAGES:
    html = page(slug=p["slug"], title=p["title"], description=p["desc"], keywords=p["keywords"], hero_kicker=p["kicker"],
                hero_title_html=f'{p["title"]}, <em>{p["em"]}</em>', hero_lead=p["lead"], sections=p["sections"], faqs=p["faqs"],
                related=[(h, "Related", t) for h, t in p["related"]], cta_headline=p["cta_h"], cta_body=p["cta_b"], howto=p["howto"])
    write_page(p["slug"], html)
print("Batch PD complete")
