# -*- coding: utf-8 -*-
"""Batch OA (29 Nov 2026): GST on textiles and garments in India after 22 September 2025 - man-made fibres 18% -> 5% and man-made
yarns 12% -> 5% to correct the inverted duty structure in the MMF chain; readymade garments and made-ups up to 2,500 per piece at 5%
(threshold raised from 1,000); above 2,500 per piece at 18% (earlier 12%); carpets and floor coverings 12% -> 5%; inverted duty
refunds for accumulated credit before the change; price-per-piece tests, discounts and MRP; job work and exports.
Demand: sweep ac304 (29 Nov 2026), all 7 markets: 'gst on textiles', 'gst rate on textiles', 'gst on textiles and garments', 'gst
rates on textiles and garments', 'gst on textile above 2500', 'gst reduction on textiles', 'new gst on textiles', 'gst on textiles
latest news', 'gst on textiles in india'. The site has a Surat textile CA page but no textile GST page. Textile mills, weavers,
traders, garment makers and retailers need advice. User steer 26 Nov 2026.
Facts (verified by web search 29 Nov 2026 - PIB factsheet on GST reforms for textiles (September 2025), Ministry of Textiles
summary, Lok Sabha answer of 15 December 2025, All India Radio, Tribune on MATEXIL and the 56th GST Council meeting, TaxGuru):
man-made fibres 18% -> 5%, man-made yarns 12% -> 5% to fix the inverted duty structure; garments and made-ups up to 2,500 per
piece 5% (threshold earlier 1,000), above 2,500 per piece 18% (earlier 12%); carpets and floor coverings 12% -> 5%; effective 22
September 2025 after the 56th GST Council meeting on 3 September 2025. Fabric rates and textile job work rates are stated only as
'check the entry'. The 2,500 threshold is a per-piece tax threshold, kept under the user's 27 Nov rule (tax thresholds stay). No
prices or fees, no portal menu paths. advisory_lib.contact() is not used."""
import advisory_lib as A
from advisory_lib import ul, table, call_box, sources
from build_lib import page, write_page

A.UPDATED = "Last updated: 29 November 2026."
SLUG = "gst-on-textiles-garments-india-22-september-2025-mmf-fibre-yarn-5-percent-apparel-2500-per-piece-18-percent-inverted-duty-2026"

C = ("WhatsApp +91 78018 87130 or email info@bharatquantumprospera.com with where you sit in the textile chain (fibre, yarn, "
     "fabric, garments, made-ups, retail or export), your products and HSN codes, typical price per piece, accumulated input "
     "tax credit, and your GST registration. Or book a call directly.")
PAGES = [dict(
    slug=SLUG,
    title="GST on Textiles and Garments in India (2026): Man-Made Fibre and Yarn at 5%, Apparel up to 2,500 per Piece at 5% and Above at 18%, Carpets, and the Inverted Duty Fix",
    em="the MMF chain is fixed, but the per-piece test now cuts both ways.",
    kicker="/ Textile mills, weavers, traders, garment makers, retailers and exporters &middot; GST on textiles &middot; Updated 2026-11-29",
    lead=("<strong>From 22 September 2025, man-made fibres moved from 18% to 5% GST and man-made yarns from 12% to 5%, correcting the inverted duty structure in the MMF chain. "
          "Readymade garments and made-ups priced up to 2,500 per piece are taxed at 5% (the threshold was 1,000), while those above 2,500 per piece moved from 12% to 18%. "
          "Carpets and floor coverings moved from 12% to 5%.</strong>"),
    sections=[
        ("/ Rates after 22 September 2025", "Across the textile chain.",
         table(["Product", "GST position"], [
             ["Man-made fibres", "5% (earlier 18%)"],
             ["Man-made yarns", "5% (earlier 12%)"],
             ["Garments and made-ups up to 2,500 per piece", "5% (threshold earlier 1,000)"],
             ["Garments and made-ups above 2,500 per piece", "18% (earlier 12%)"],
             ["Carpets and floor coverings", "5% (earlier 12%)"],
             ["Fabrics and textile job work", "Check the current entry for your product or service"]])
         + ul("<strong>Per-piece test:</strong> the 2,500 threshold applies to the sale value of each piece; discounts shown on the invoice reduce the value, so price points near the threshold need care.",
              "<strong>Sets and combos:</strong> how a set or combo pack is priced and classified can change the rate - check before billing.")),
        ("/ Credit, refunds and practical points", "For mills, traders, garment makers and retailers.",
         ul("<strong>Inverted duty fix:</strong> with fibre, yarn and many fabrics now at the same 5% rate, credit accumulation in the MMF chain should fall; claims for credit accumulated before the change follow the inverted duty refund rules.",
            "<strong>Premium apparel:</strong> garments above 2,500 per piece now carry 18%, so brands should review pricing, credit on inputs and the effect on retail prices.",
            "<strong>Transition:</strong> invoices from 22 September 2025 carry the new rates; update billing software, price tags and distributor price lists.",
            "<strong>Retailers and e-commerce sellers:</strong> the rate can differ within one category depending on price per piece; set up item-level tax codes.",
            "<strong>Exporters:</strong> textile and garment exports under LUT remain zero-rated, with refund of unutilised credit available.",
            "<strong>Job workers and weavers:</strong> job work charges and registration thresholds follow their own rules - confirm the applicable entry.")
         + call_box("GST for textile businesses", ["Rate mapping across fibre, yarn, fabric and garments",
                                                   "Per-piece pricing and the 2,500 threshold",
                                                   "Inverted duty refund claims",
                                                   "Retail and e-commerce tax codes",
                                                   "Export refunds"],
                    "Position in the chain, products and HSN, price per piece, credit, registration.")
         + sources("Rate notifications effective 22 September 2025; PIB factsheet on GST reforms for the textile sector (September 2025); Ministry of Textiles summary; Lok Sabha answer of 15 December 2025; All India Radio and Tribune reports on the 56th GST Council meeting; TaxGuru notes; site GST 2.0 rates, inverted duty refund and export refund pages.")),
    ],
    faqs=[("What is the GST rate on textiles after 22 September 2025?", "Man-made fibres are at 5% (earlier 18%), man-made yarns at 5% (earlier 12%), and carpets and floor coverings at 5% (earlier 12%). Garments and made-ups are at 5% up to 2,500 per piece and 18% above it."),
          ("What is the GST on garments above 2,500?", "Readymade garments and made-ups priced above 2,500 per piece are taxed at 18% from 22 September 2025, up from 12%."),
          ("What is the GST on garments up to 2,500?", "Garments and made-ups up to 2,500 per piece are taxed at 5%. The threshold for the lower rate was raised from 1,000 to 2,500."),
          ("Has the inverted duty structure in textiles been fixed?", "Largely, for the man-made fibre chain: fibres moved from 18% to 5% and yarns from 12% to 5%, aligning them with fabric. Credit accumulated before the change can be claimed under the inverted duty refund rules, subject to conditions."),
          ("Do discounts affect the 2,500 threshold?", "The threshold applies to the sale value per piece, so discounts shown on the invoice reduce the value. Price points close to the threshold should be checked carefully."),
          ("What should I send to start?", "WhatsApp +91 78018 87130 or email info@bharatquantumprospera.com with your position in the chain, products and HSN codes, price per piece, accumulated credit and GST registration. Or book a call directly.")],
    related=[("gst-2-0-new-gst-rates-22-september-2025-5-18-40-percent-cars-cement-medicines-insurance-gym-what-changed-for-businesses-2026.html", "GST 2.0 new rates"),
             ("gst-inverted-duty-structure-refund-rule-89-5-formula-inputs-only-2-years-rfd-01-90-percent-provisional-2026.html", "Inverted duty structure refund"),
             ("gst-refund-for-exporters-igst-paid-or-lut-unused-itc-rfd-01-shipping-bill-time-limit-documents-2026.html", "GST refund for exporters"),
             ("best-ca-firm-surat-diamond-textile-export.html", "CA support for Surat textile and export businesses")],
    cta_h="Making or selling textiles or garments?", cta_b=C,
    keywords="gst on textiles, gst rate on textiles, gst on textiles and garments, gst on textile above 2500, gst on garments above 2500 18 percent, gst reduction on textiles, new gst on textiles, mmf fibre yarn gst 5 percent, gst on carpets 5 percent, textile inverted duty",
    desc="GST on textiles and garments in India from 22 September 2025: man-made fibre 5% (earlier 18%), yarn 5% (earlier 12%); apparel and made-ups up to 2,500 per piece 5%, above 2,500 18%; carpets 5%; inverted duty fix and refunds.",
    howto={"name": "How to apply GST on textiles", "description": "Classify, price, credit, transition.", "steps": [
        {"name": "Classify each product", "text": "Fibre, yarn, fabric, garment, made-up or carpet - confirm the HSN."},
        {"name": "Apply the per-piece test", "text": "Garments and made-ups: 5% up to 2,500 per piece, 18% above."},
        {"name": "Review credit", "text": "Claim inverted duty refunds for credit accumulated before the change."},
        {"name": "Update systems", "text": "Item-level tax codes, price tags and price lists from 22 September 2025."}]})]

for p in PAGES:
    html = page(slug=p["slug"], title=p["title"], description=p["desc"], keywords=p["keywords"], hero_kicker=p["kicker"],
                hero_title_html=f'{p["title"]}, <em>{p["em"]}</em>', hero_lead=p["lead"], sections=p["sections"], faqs=p["faqs"],
                related=[(h, "Related", t) for h, t in p["related"]], cta_headline=p["cta_h"], cta_body=p["cta_b"], howto=p["howto"])
    write_page(p["slug"], html)
print("Batch OA complete")
