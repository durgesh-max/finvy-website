# -*- coding: utf-8 -*-
"""Batch PG (30 Nov 2026): GST on aerated, carbonated and sugary drinks in India after 22 September 2025 - aerated waters with
added sugar or flavouring moved from 28% plus 12% compensation cess to 40% GST with no cess; carbonated fruit drinks, caffeinated
and energy drinks in the 40% slab; other non-alcoholic beverages reported moved from 18% to 40% where covered by the specified
entry; fruit pulp / fruit juice-based drinks, plant-based milk drinks, milk-based beverages, tender coconut water and packaged
drinking water at 5%; classification disputes (plant-based beverages) noted; makers' and distributors' transition and credit.
Demand: sweep ac311 (30 Nov 2026), all 7 markets: 'gst on aerated drinks', 'gst on soda drinks', 'gst on carbonated drinks in
india' (coverage 0.33). No beverages page on the site. Beverage makers, bottlers, distributors, restaurants and retailers need advice.
User steer 26 Nov 2026.
Facts (verified by web search 30 Nov 2026 - ClearTax on cold drinks and the 40% list, EY alert on FMCG, Taxscan on the 56th
Council, Oneindia, Deccan Herald on soft and energy drinks at 40%, Latestly on fruit juices cheaper, Bar and Bench on plant-based
milk beverages dispute, Tally, TaxGuru on cess framework): 40% with 12% cess removed for aerated / carbonated / caffeinated drinks;
fruit juice-based drinks 12% -> 5%; plant-based and milk-based drinks, packaged water at 5%; exact scope depends on HSN. No prices or
fees, no portal menu paths. advisory_lib.contact() is not used."""
import advisory_lib as A
from advisory_lib import ul, table, call_box, sources
from build_lib import page, write_page

A.UPDATED = "Last updated: 30 November 2026."
SLUG = "gst-on-aerated-carbonated-drinks-india-40-percent-22-september-2025-cess-removed-energy-drinks-fruit-juice-5-percent-plant-based-milk-2026"

C = ("WhatsApp +91 78018 87130 or email info@bharatquantumprospera.com with whether you make, bottle, distribute or sell "
     "beverages, the product list (soft drinks, energy drinks, juices, plant-based or milk-based drinks, water), ingredients "
     "relevant to classification, your stock and credit position around 22 September 2025, and your GST registration. Or book a call directly.")
PAGES = [dict(
    slug=SLUG,
    title="GST on Aerated, Carbonated and Energy Drinks in India (2026): 40% Slab With Cess Removed, Fruit Juices and Plant-Based Drinks at 5%, and Classification",
    em="soft and energy drinks went to 40%; juice-based drinks came down to 5%.",
    kicker="/ Beverage makers, bottlers, distributors, restaurants and retailers &middot; GST on beverages &middot; Updated 2026-11-30",
    lead=("<strong>From 22 September 2025, aerated waters with added sugar or flavouring moved from 28% GST plus 12% compensation cess to a single 40% GST with no cess, and carbonated fruit drinks, caffeinated and energy drinks are also in the 40% slab. "
          "Fruit pulp and fruit juice-based drinks, plant-based milk drinks, milk-based beverages and packaged drinking water are at 5%. "
          "The exact rate depends on the HSN entry, and plant-based beverages have already seen classification disputes.</strong>"),
    sections=[
        ("/ Rates after 22 September 2025", "Beverages by type.",
         table(["Beverage", "GST position"], [
             ["Aerated waters with added sugar or flavouring (soft drinks, soda drinks)", "40% (earlier 28% plus 12% compensation cess)"],
             ["Carbonated fruit drinks", "40%"],
             ["Caffeinated and energy drinks", "40%"],
             ["Fruit pulp or fruit juice-based drinks", "5% (earlier 12%)"],
             ["Plant-based milk drinks and milk-based beverages", "5%"],
             ["Packaged drinking water", "5%"]])
         + ul("<strong>No more cess:</strong> the compensation cess on these beverages ended on 22 September 2025, so the 40% is the full GST charge.",
              "<strong>Classification matters:</strong> whether a drink is carbonated, caffeinated, juice-based or milk-based decides the slab - recipes and labels should be reviewed against the entries.")),
        ("/ Practical points", "For makers, distributors and restaurants.",
         ul("<strong>Makers and bottlers:</strong> map every SKU to its HSN and slab; small recipe or label changes (carbonation, juice content, caffeine) can move a product between 5% and 40%.",
            "<strong>Distributors and retailers:</strong> update item rates from 22 September 2025; credit on stock bought with cess needs review under the transition rules.",
            "<strong>Restaurants and cafes:</strong> drinks served as part of restaurant service follow the restaurant service rate, not the goods rate; packaged drinks sold over the counter follow goods rates.",
            "<strong>Plant-based beverages:</strong> disputes over whether these qualify for the lower rate have arisen; document composition and take advice before claiming 5%.",
            "<strong>Credit:</strong> GST at 40% flows as credit for registered buyers using the drinks in taxable supplies, but credit on food and beverages for staff is generally blocked.",
            "<strong>Exports:</strong> beverage exports under LUT remain zero-rated, with refund of unutilised credit.")
         + call_box("GST for beverage businesses", ["SKU-wise classification and rate mapping",
                                                    "Cess credit transition",
                                                    "Recipe and label review for rates",
                                                    "Restaurant vs over-the-counter billing",
                                                    "Dispute and notice support"],
                    "Role, products, ingredients, stock and credit, registration.")
         + sources("Rate notifications effective 22 September 2025; outcome of the 56th GST Council meeting (3 September 2025); ClearTax, EY, Taxscan, Deccan Herald, Oneindia, Latestly, Tally and TaxGuru notes; Bar and Bench on plant-based milk beverages; site packaged food, tobacco, GST 2.0 rates and blocked credit pages.")),
    ],
    faqs=[("What is the GST on aerated drinks now?", "Aerated waters with added sugar or flavouring are taxed at 40% GST from 22 September 2025, replacing 28% GST plus 12% compensation cess."),
          ("What is the GST on soda and carbonated drinks?", "Soft drinks, soda drinks and carbonated fruit drinks are in the 40% slab from 22 September 2025, with no compensation cess."),
          ("What is the GST on energy drinks?", "Caffeinated and energy drinks are taxed at 40% from 22 September 2025."),
          ("What is the GST on fruit juice drinks?", "Fruit pulp or fruit juice-based drinks moved from 12% to 5% from 22 September 2025."),
          ("What is the GST on plant-based milk drinks?", "Plant-based milk drinks and milk-based beverages are at 5%, but classification disputes have arisen - document the composition before applying the lower rate."),
          ("What should I send to start?", "WhatsApp +91 78018 87130 or email info@bharatquantumprospera.com with your role, products, relevant ingredients, stock and credit position and GST registration. Or book a call directly.")],
    related=[("gst-on-packaged-food-namkeen-snacks-india-22-september-2025-5-percent-biscuits-chocolates-sauces-pasta-packaged-water-fmcg-2026.html", "GST on packaged food"),
             ("gst-on-tobacco-cigarettes-pan-masala-india-40-percent-1-february-2026-compensation-cess-replaced-health-security-cess-excise-bidi-18-percent.html", "GST on tobacco and pan masala"),
             ("gst-on-dairy-milk-products-india-22-september-2025-uht-milk-paneer-nil-butter-ghee-cheese-5-percent-ice-cream-itc-reversal-2026.html", "GST on dairy products"),
             ("gst-2-0-new-gst-rates-22-september-2025-5-18-40-percent-cars-cement-medicines-insurance-gym-what-changed-for-businesses-2026.html", "GST 2.0 new rates")],
    cta_h="Making or selling beverages?", cta_b=C,
    keywords="gst on aerated drinks, gst on soda drinks, gst on carbonated drinks in india, gst on cold drinks 40 percent, gst on energy drinks, gst on soft drinks, compensation cess removed beverages, gst on fruit juice drinks 5 percent, plant based milk gst, beverage gst classification",
    desc="GST on aerated, carbonated and energy drinks from 22 September 2025: 40% with the 12% compensation cess removed; fruit juice-based drinks 5% (earlier 12%); plant-based and milk-based drinks and packaged water 5%; classification and transition for beverage businesses.",
    howto={"name": "How to apply GST on beverages", "description": "Classify, rate, credit, bill.", "steps": [
        {"name": "Classify each drink", "text": "Aerated / carbonated, caffeinated, juice-based, milk-based or water."},
        {"name": "Apply the slab", "text": "40% for aerated, carbonated and energy drinks; 5% for juice, milk-based and water."},
        {"name": "Review cess credit", "text": "Check stock and cess credit at the 22 September 2025 changeover."},
        {"name": "Bill correctly", "text": "Restaurant service vs over-the-counter goods; update SKUs and labels."}]})]

for p in PAGES:
    html = page(slug=p["slug"], title=p["title"], description=p["desc"], keywords=p["keywords"], hero_kicker=p["kicker"],
                hero_title_html=f'{p["title"]}, <em>{p["em"]}</em>', hero_lead=p["lead"], sections=p["sections"], faqs=p["faqs"],
                related=[(h, "Related", t) for h, t in p["related"]], cta_headline=p["cta_h"], cta_body=p["cta_b"], howto=p["howto"])
    write_page(p["slug"], html)
print("Batch PG complete")
