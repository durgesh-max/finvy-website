# -*- coding: utf-8 -*-
"""Batch OZ (30 Nov 2026): GST on cosmetics and personal care products in India after 22 September 2025 - hair oil, shampoo,
toothpaste, toothbrushes, toilet soap, shaving cream and lotion, talcum powder and face powder 18% -> 5%; tooth powder 12% -> 5%;
make-up, skin care, hair dye and detergents reported by analysts as not changed - treated as 'check the entry' (sources conflict
on 'cosmetics'); FMCG makers' inverted duty; distributors' transition; salons buying products (credit not available against the 5%
no-credit salon rate).
Demand: sweep ac310 (30 Nov 2026), all 7 markets: 'gst on cosmetics', 'gst on cosmetics in india' (coverage 0.50). No cosmetics
or personal care page on the site. FMCG and cosmetics makers, distributors, retailers, D2C brands and salons need advice. User
steer 26 Nov 2026.
Facts (verified by web search 30 Nov 2026 - All India Radio on rate cuts effective 22 September, Business Standard on FMCG items
at 5%, Tribune, Deccan Herald, Tally, Upstox (Nuvama: detergents, hair dye, household insecticides, skin care and cosmetics show no
change), Onmanorama (says cosmetics cut - conflicts)): personal care items listed cut to 5%; tooth powder 12% -> 5%; cosmetics /
skin care / hair dye unresolved - not quoted as cut. No prices or fees, no portal menu paths. advisory_lib.contact() is not used."""
import advisory_lib as A
from advisory_lib import ul, table, call_box, sources
from build_lib import page, write_page

A.UPDATED = "Last updated: 30 November 2026."
SLUG = "gst-on-cosmetics-personal-care-india-22-september-2025-shampoo-hair-oil-soap-toothpaste-5-percent-make-up-skin-care-check-entry-2026"

C = ("WhatsApp +91 78018 87130 or email info@bharatquantumprospera.com with whether you make, distribute, retail or sell "
     "personal care or cosmetic products online, the product list and HSN codes, your main inputs, your stock and credit "
     "position around 22 September 2025, and your GST registration. Or book a call directly.")
PAGES = [dict(
    slug=SLUG,
    title="GST on Cosmetics and Personal Care Products in India (2026): Shampoo, Hair Oil, Soap and Toothpaste Cut to 5%, Make-Up and Skin Care, and Credit After 22 September 2025",
    em="daily-use personal care dropped to 5%; check make-up and skin care by entry.",
    kicker="/ FMCG and cosmetics makers, distributors, retailers, D2C brands and salons &middot; GST on personal care &middot; Updated 2026-11-30",
    lead=("<strong>From 22 September 2025, hair oil, shampoo, toothpaste, toothbrushes, toilet soap, shaving cream and lotion, talcum powder and face powder moved from 18% to 5% GST, and tooth powder from 12% to 5%. "
          "For make-up, skin care, hair dye and similar cosmetics, reports conflict - analysts noted no change for several of these categories - so confirm the entry for each product before billing. "
          "Makers and distributors should update rates and review accumulated credit.</strong>"),
    sections=[
        ("/ Rates after 22 September 2025", "Personal care and cosmetics.",
         table(["Product", "GST position"], [
             ["Hair oil, shampoo", "5% (earlier 18%)"],
             ["Toothpaste, toothbrushes", "5% (earlier 18%)"],
             ["Toilet soap", "5% (earlier 18%)"],
             ["Shaving cream and lotion", "5% (earlier 18%)"],
             ["Talcum powder, face powder", "5% (earlier 18%)"],
             ["Tooth powder", "5% (earlier 12%)"],
             ["Make-up, skin care, hair dye, other cosmetics", "Reports conflict - check the entry for each product"]])
         + ul("<strong>Classification matters:</strong> the same brand may sell items in different entries - a face powder at 5% and a skin cream under a different entry; map each SKU to its HSN.",
              "<strong>Detergents and household products:</strong> analysts noted no change for detergents and household insecticides; check their entries separately.")),
        ("/ Credit and practical points", "For makers, distributors and salons.",
         ul("<strong>Inverted duty:</strong> with many personal care items at 5% and packaging, chemicals and fragrances often at 18%, makers may accumulate credit; refund under the inverted duty rules covers inputs only and is subject to conditions.",
            "<strong>Distributors and retailers:</strong> update item master rates and price lists from 22 September 2025; credit on stock bought at 18% remains usable.",
            "<strong>D2C and e-commerce brands:</strong> keep separate tax codes for 5% and other-rate SKUs; reconcile marketplace TCS and settlement reports with the new rates.",
            "<strong>Salons:</strong> products used in salon services carry GST as a cost because salon services are at 5% without credit; products sold over the counter are taxed at their own rates.",
            "<strong>Ayurvedic and herbal products:</strong> classification as medicament or cosmetic decides the rate - get it checked rather than assume.",
            "<strong>Exports:</strong> cosmetics and personal care exports under LUT remain zero-rated, with refund of unutilised credit.")
         + call_box("GST for personal care and cosmetics businesses", ["SKU-wise HSN and rate mapping",
                                                                       "Inverted duty refunds",
                                                                       "Distributor transition",
                                                                       "D2C and marketplace tax codes",
                                                                       "Salon product treatment"],
                    "Role, products and HSN, inputs, stock and credit, registration.")
         + sources("Rate notifications effective 22 September 2025; outcome of the 56th GST Council meeting; All India Radio, Business Standard, Tribune, Deccan Herald and Tally reports; Nuvama analysis reported by Upstox; site GST 2.0 rates, salon and gym, and inverted duty refund pages.")),
    ],
    faqs=[("What is the GST on cosmetics now?", "Daily-use personal care items - hair oil, shampoo, toothpaste, toothbrushes, toilet soap, shaving cream, talcum powder and face powder - are at 5% from 22 September 2025. For make-up, skin care and hair dye, reports conflict, so check the entry for each product."),
          ("What is the GST on shampoo and hair oil?", "5% from 22 September 2025, down from 18%."),
          ("What is the GST on soap and toothpaste?", "Toilet soap and toothpaste moved from 18% to 5% from 22 September 2025; tooth powder moved from 12% to 5%."),
          ("Is GST on make-up and skin care reduced?", "Reports conflict. Some analysts noted no change for skin care, hair dye and cosmetics, so confirm the HSN entry for each product before billing."),
          ("Can a salon claim credit on cosmetic products?", "Not for products used in salon services, because salon services are taxed at 5% without credit. Products sold separately are taxed at their own rates."),
          ("What should I send to start?", "WhatsApp +91 78018 87130 or email info@bharatquantumprospera.com with your role, product list and HSN codes, inputs, stock and credit position and GST registration. Or book a call directly.")],
    related=[("gst-2-0-new-gst-rates-22-september-2025-5-18-40-percent-cars-cement-medicines-insurance-gym-what-changed-for-businesses-2026.html", "GST 2.0 new rates"),
             ("gst-on-salon-spa-gym-yoga-services-india-5-percent-without-itc-22-september-2025-beauty-parlour-fitness-composition-registration-2026.html", "GST on salon and gym services"),
             ("gst-inverted-duty-structure-refund-rule-89-5-formula-inputs-only-2-years-rfd-01-90-percent-provisional-2026.html", "Inverted duty structure refund"),
             ("best-ca-d2c-ecommerce-india-2026.html", "CA for D2C and e-commerce brands")],
    cta_h="Making or selling personal care or cosmetics?", cta_b=C,
    keywords="gst on cosmetics, gst on cosmetics in india, gst on shampoo 5 percent, gst on hair oil, gst on soap, gst on toothpaste, gst on talcum powder, gst on face powder, gst on make up, gst on skin care products",
    desc="GST on cosmetics and personal care in India from 22 September 2025: hair oil, shampoo, toothpaste, toothbrushes, soap, shaving cream, talcum and face powder 5% (earlier 18%); tooth powder 5%; make-up, skin care and hair dye - check the entry; inverted duty and salon treatment.",
    howto={"name": "How to apply GST on personal care products", "description": "Map, rate, credit, systems.", "steps": [
        {"name": "Map each SKU", "text": "Assign the HSN for every product; brands often span several entries."},
        {"name": "Apply the rate", "text": "5% for listed personal care items; confirm make-up and skin care entries."},
        {"name": "Review credit", "text": "Check accumulated credit and inverted duty refunds."},
        {"name": "Update systems", "text": "Item masters, price lists and marketplace tax codes."}]})]

for p in PAGES:
    html = page(slug=p["slug"], title=p["title"], description=p["desc"], keywords=p["keywords"], hero_kicker=p["kicker"],
                hero_title_html=f'{p["title"]}, <em>{p["em"]}</em>', hero_lead=p["lead"], sections=p["sections"], faqs=p["faqs"],
                related=[(h, "Related", t) for h, t in p["related"]], cta_headline=p["cta_h"], cta_body=p["cta_b"], howto=p["howto"])
    write_page(p["slug"], html)
print("Batch OZ complete")
