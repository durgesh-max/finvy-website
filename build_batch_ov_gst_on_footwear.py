# -*- coding: utf-8 -*-
"""Batch OV (30 Nov 2026): GST on footwear in India after 22 September 2025 - footwear with a sale value up to 2,500 per pair
at 5% (threshold raised from 1,000); above 2,500 per pair at 18%; parts of footwear (HSN 6406) reported at 18% regardless of value
(check entry); per-pair value test, discounts on invoice and MRP; inverted duty for makers of low-priced footwear buying
chemicals, adhesives and machinery at 18%; retailers and e-commerce sellers; transition and credit.
Demand: sweep ac310 (30 Nov 2026), all 7 markets: 'gst on footwear', 'gst on footwear in india', 'gst on footwear below 2500',
'gst on footwear below 500', 'gst on footwear above 1000', 'gst on footwear latest news' (coverage 0.50). No footwear page on the
site. Footwear makers, wholesalers, retailers and online sellers need advice. User steer 26 Nov 2026.
Facts (verified by web search 30 Nov 2026 - PIB briefing on GST rate changes (September 2025), Business Today on footwear and
apparel under 2,500 at 5%, CAclubindia on footwear rates from 22 September 2025, Council for Leather Exports note, TaxClue on
footwear (parts at 18%, inverted duty), Business Standard on footwear stocks, Retailers Association of India comment): up to 2,500
per pair 5%; above 2,500 per pair 18%; threshold earlier 1,000 per pair. Earlier rate above 1,000 reported inconsistently - not
quoted. The 2,500 figure is a per-pair tax threshold, kept under the user's 27 Nov rule. No prices or fees, no portal menu paths.
advisory_lib.contact() is not used."""
import advisory_lib as A
from advisory_lib import ul, table, call_box, sources
from build_lib import page, write_page

A.UPDATED = "Last updated: 30 November 2026."
SLUG = "gst-on-footwear-india-22-september-2025-up-to-2500-per-pair-5-percent-above-18-percent-parts-inverted-duty-retailers-2026"

C = ("WhatsApp +91 78018 87130 or email info@bharatquantumprospera.com with whether you make, wholesale, retail or sell "
     "footwear online, your typical price per pair, how discounts appear on invoices, your main inputs, accumulated credit, and "
     "your GST registration. Or book a call directly.")
PAGES = [dict(
    slug=SLUG,
    title="GST on Footwear in India (2026): 5% up to 2,500 per Pair, 18% Above, Footwear Parts, Discounts and Inverted Duty After 22 September 2025",
    em="the per-pair value decides the rate.",
    kicker="/ Footwear makers, wholesalers, retailers and online sellers &middot; GST on footwear &middot; Updated 2026-11-30",
    lead=("<strong>From 22 September 2025, footwear with a sale value up to 2,500 per pair is taxed at 5% GST - the threshold was raised from 1,000 - and footwear above 2,500 per pair is taxed at 18%. "
          "The test is the transaction value per pair, so invoice discounts and pricing near the threshold matter. "
          "Makers of lower-priced footwear often buy chemicals, adhesives and machinery at 18%, so credit can accumulate.</strong>"),
    sections=[
        ("/ Rates after 22 September 2025", "By value per pair.",
         table(["Item", "GST position"], [
             ["Footwear up to 2,500 per pair", "5% (threshold earlier 1,000)"],
             ["Footwear above 2,500 per pair", "18%"],
             ["Parts of footwear (uppers, soles and similar)", "Reported at 18% regardless of value - check the entry"],
             ["Footwear below 500 or below 1,000 per pair", "5% - within the 2,500 threshold"]])
         + ul("<strong>Per-pair test:</strong> the threshold applies to the value of each pair on the invoice; discounts shown on the invoice reduce the value, so prices close to 2,500 need care.",
              "<strong>Same logic as apparel:</strong> garments and made-ups follow a similar 2,500 per-piece test - see our textiles page.")),
        ("/ Credit and practical points", "For makers, wholesalers and retailers.",
         ul("<strong>Inverted duty:</strong> makers of footwear at 5% who buy chemicals, adhesives, components and machinery at 18% may accumulate credit; refund under the inverted duty rules covers inputs only and is subject to conditions.",
            "<strong>Retailers:</strong> set item-level tax codes by price per pair; the same model can fall in different slabs at different selling prices.",
            "<strong>E-commerce sellers:</strong> marketplace discounts funded by the seller and shown on the invoice affect the per-pair value; reconcile with TCS and settlement reports.",
            "<strong>Transition:</strong> invoices from 22 September 2025 carry the new rates; update MRP labels, price lists and billing software, and review credit on older stock.",
            "<strong>Manufacturers of parts:</strong> parts sold separately follow their own entry, even if the finished pair would be at 5%.",
            "<strong>Exports:</strong> footwear and leather product exports under LUT remain zero-rated, with refund of unutilised credit.")
         + call_box("GST for footwear businesses", ["Per-pair rate mapping",
                                                    "Discount and invoice structuring",
                                                    "Inverted duty refunds",
                                                    "Retail and e-commerce tax codes",
                                                    "Export refunds"],
                    "Role, price per pair, discounts, inputs, credit, registration.")
         + sources("Rate notifications effective 22 September 2025; PIB briefing on GST rate changes (September 2025); Business Today, CAclubindia, Council for Leather Exports, TaxClue and Business Standard reports; site textiles GST, GST 2.0 rates and inverted duty refund pages.")),
    ],
    faqs=[("What is the GST on footwear now?", "From 22 September 2025, footwear up to 2,500 per pair is taxed at 5% and footwear above 2,500 per pair at 18%."),
          ("What is the GST on footwear below 2,500?", "5%. The threshold for the lower rate was raised from 1,000 to 2,500 per pair."),
          ("What is the GST on footwear below 500 or 1,000?", "5%, as these fall within the 2,500 per pair threshold."),
          ("Do discounts affect the GST rate on footwear?", "Yes. The threshold applies to the transaction value per pair, so discounts shown on the invoice reduce the value and can bring a pair within the 5% slab."),
          ("What is the GST on footwear parts?", "Parts of footwear such as uppers and soles are reported at 18% regardless of value. Check the entry for each part."),
          ("What should I send to start?", "WhatsApp +91 78018 87130 or email info@bharatquantumprospera.com with your role, price per pair, discount practice, inputs, credit and GST registration. Or book a call directly.")],
    related=[("gst-on-textiles-garments-india-22-september-2025-mmf-fibre-yarn-5-percent-apparel-2500-per-piece-18-percent-inverted-duty-2026.html", "GST on textiles and garments"),
             ("gst-2-0-new-gst-rates-22-september-2025-5-18-40-percent-cars-cement-medicines-insurance-gym-what-changed-for-businesses-2026.html", "GST 2.0 new rates"),
             ("gst-inverted-duty-structure-refund-rule-89-5-formula-inputs-only-2-years-rfd-01-90-percent-provisional-2026.html", "Inverted duty structure refund"),
             ("ecommerce-seller-tax-tds-194o-0-1-percent-gst-tcs-section-52-0-5-percent-gstr-8-claim-credit-2026.html", "E-commerce seller TDS and TCS")],
    cta_h="Making or selling footwear?", cta_b=C,
    keywords="gst on footwear, gst on footwear in india, gst on footwear below 2500, gst on footwear below 500, gst on footwear above 1000, gst on footwear latest news, footwear gst 5 percent, footwear gst 18 percent, gst on shoes, footwear parts gst",
    desc="GST on footwear in India from 22 September 2025: up to 2,500 per pair 5% (threshold earlier 1,000), above 2,500 per pair 18%; parts reported at 18%; per-pair value and discounts; inverted duty refunds; retail and e-commerce tax codes.",
    howto={"name": "How to apply GST on footwear", "description": "Value, rate, credit, systems.", "steps": [
        {"name": "Check value per pair", "text": "Use the invoice value per pair after discounts."},
        {"name": "Apply the rate", "text": "5% up to 2,500 per pair, 18% above; parts follow their own entry."},
        {"name": "Review credit", "text": "Check accumulated credit and inverted duty refunds."},
        {"name": "Update systems", "text": "Item-level tax codes by price, labels and price lists."}]})]

for p in PAGES:
    html = page(slug=p["slug"], title=p["title"], description=p["desc"], keywords=p["keywords"], hero_kicker=p["kicker"],
                hero_title_html=f'{p["title"]}, <em>{p["em"]}</em>', hero_lead=p["lead"], sections=p["sections"], faqs=p["faqs"],
                related=[(h, "Related", t) for h, t in p["related"]], cta_headline=p["cta_h"], cta_body=p["cta_b"], howto=p["howto"])
    write_page(p["slug"], html)
print("Batch OV complete")
