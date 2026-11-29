# -*- coding: utf-8 -*-
"""Batch NZ (29 Nov 2026): GST on dairy and milk products in India after 22 September 2025 - fresh milk exempt; UHT milk and
pre-packaged paneer / chena moved from 5% to nil; butter, ghee, cheese, dairy spreads and condensed milk moved from 12% to 5%; ice
cream from 18% to 5%; beverages containing milk now 5%; credit reversal for dairies whose outputs became nil-rated; transition on
stock and MRP; dairy cooperatives, milk procurement from farmers and job work.
Demand: sweep ac304 (29 Nov 2026), all 7 markets: 'gst on dairy products', 'gst on dairy products after 22 september', 'gst on
dairy products in india', 'gst rate on dairy products', 'new gst on dairy products', 'gst on milk products', 'gst on milk products
after 22 september', 'gst on milk products in india', 'gst on milk products notification'. The site's GST 2.0 hub does not list
dairy items. Dairies, cooperatives, milk product makers, distributors and sweet shops need advice. User steer 26 Nov 2026.
Facts (verified by web search 29 Nov 2026 - Business Standard and Deccan Herald on the government statement on the dairy sector,
Tally, Krishi Jagran, WION, Mother Dairy price revision reports in India TV and Tribune, Outlook): from 22 September 2025 UHT milk
and pre-packaged paneer / chena 5% -> nil; butter, ghee, cheese, dairy spreads and condensed milk 12% -> 5% (one source lists butter
at 18% earlier - the widely reported 12% is used); ice cream 18% -> 5%; beverages containing milk now 5% (old rate reported
differently, so not quoted). Fresh milk exemption and the 5% rate on pre-packaged labelled curd, lassi and buttermilk (from July
2022) are long-standing positions stated generally; check current entries. No prices or fees, no portal menu paths.
advisory_lib.contact() is not used."""
import advisory_lib as A
from advisory_lib import ul, table, call_box, sources
from build_lib import page, write_page

A.UPDATED = "Last updated: 29 November 2026."
SLUG = "gst-on-dairy-milk-products-india-22-september-2025-uht-milk-paneer-nil-butter-ghee-cheese-5-percent-ice-cream-itc-reversal-2026"

C = ("WhatsApp +91 78018 87130 or email info@bharatquantumprospera.com with whether you run a dairy, cooperative, milk product "
     "plant, distributorship or sweet shop, the products you make or sell, whether they are packed and labelled, your main inputs "
     "and accumulated credit, and your GST registration. Or book a call directly.")
PAGES = [dict(
    slug=SLUG,
    title="GST on Dairy and Milk Products in India (2026): UHT Milk and Paneer at Nil, Butter, Ghee and Cheese at 5%, Ice Cream at 5%, and Input Tax Credit After 22 September 2025",
    em="most dairy items are now nil or 5%.",
    kicker="/ Dairies, cooperatives, milk product makers, distributors and sweet shops &middot; GST on dairy &middot; Updated 2026-11-29",
    lead=("<strong>From 22 September 2025, UHT milk and pre-packaged paneer or chena moved from 5% to nil GST, while butter, ghee, cheese, dairy spreads and condensed milk moved from 12% to 5%, and ice cream from 18% to 5%. "
          "Fresh milk remains exempt. "
          "Dairies whose products became nil-rated must reverse or apportion input tax credit, and businesses with products now at 5% should check whether credit is building up.</strong>"),
    sections=[
        ("/ Rates after 22 September 2025", "Common dairy products.",
         table(["Product", "GST position"], [
             ["Fresh milk", "Exempt"],
             ["UHT milk", "Nil (earlier 5%)"],
             ["Pre-packaged paneer / chena", "Nil (earlier 5%)"],
             ["Butter, ghee, dairy spreads, cheese", "5% (earlier 12%)"],
             ["Condensed milk", "5% (earlier 12%)"],
             ["Ice cream", "5% (earlier 18%)"],
             ["Beverages containing milk", "5% - check the entry for your product"]])
         + ul("<strong>Curd, lassi and buttermilk:</strong> loose products are exempt, while pre-packaged and labelled versions have been taxed at 5% since July 2022 - check the current entry.",
              "<strong>Classification matters:</strong> flavoured milk, milk-based drinks and dairy desserts can fall under different entries; confirm the HSN before billing.")),
        ("/ Credit, transition and practical points", "For dairies, cooperatives and distributors.",
         ul("<strong>Nil-rated outputs:</strong> credit on inputs, packaging and services used for UHT milk and paneer now has to be reversed or apportioned, as for exempt supplies.",
            "<strong>Products at 5%:</strong> with packaging and many services at 18%, credit can accumulate; refund under the inverted duty rules may be available for inputs, subject to conditions.",
            "<strong>Transition:</strong> invoices from 22 September 2025 carry the new rates; update MRP, distributor price lists and billing software, and review credit on stock bought before the change.",
            "<strong>Milk procurement:</strong> buying fresh milk from farmers is an exempt purchase with no GST credit; keep procurement records for reconciliation.",
            "<strong>Job work and co-packing:</strong> job work charges for dairy processing and co-packing arrangements have their own rate entries - check them separately.",
            "<strong>Sweet shops and restaurants:</strong> sweets made from milk and restaurant service follow their own entries, not the dairy product rates.")
         + call_box("GST for dairy businesses", ["Product-wise rate mapping after 22 September 2025",
                                                 "Credit reversal for nil-rated products",
                                                 "Inverted duty refund review",
                                                 "Transition of stock and MRP",
                                                 "Cooperative and procurement records"],
                    "Role, products, packing and labels, inputs and credit, registration.")
         + sources("Rate notifications effective 22 September 2025; government statement on GST cuts for the dairy sector (September 2025, reported by Business Standard and Deccan Herald); Tally, Krishi Jagran and WION rate lists; Mother Dairy price revision reports; site GST 2.0 rates, agricultural produce and inverted duty refund pages.")),
    ],
    faqs=[("What is the GST on dairy products after 22 September 2025?", "UHT milk and pre-packaged paneer or chena are at nil (earlier 5%); butter, ghee, cheese, dairy spreads and condensed milk are at 5% (earlier 12%); ice cream is at 5% (earlier 18%). Fresh milk remains exempt."),
          ("Is GST charged on milk?", "Fresh milk is exempt, and UHT milk moved to nil from 22 September 2025. Beverages containing milk are at 5%, depending on classification."),
          ("What is the GST on ghee and butter now?", "Ghee, butter and dairy spreads moved from 12% to 5% from 22 September 2025."),
          ("Is GST charged on paneer?", "Pre-packaged paneer or chena moved from 5% to nil from 22 September 2025."),
          ("What happens to input tax credit for dairies?", "Credit on inputs used for nil-rated products such as UHT milk and paneer must be reversed or apportioned. Where products are at 5% and inputs at 18%, accumulated input credit may be refundable under the inverted duty rules, subject to conditions."),
          ("What should I send to start?", "WhatsApp +91 78018 87130 or email info@bharatquantumprospera.com with your role, products, packing and labelling, inputs and accumulated credit, and GST registration. Or book a call directly.")],
    related=[("gst-2-0-new-gst-rates-22-september-2025-5-18-40-percent-cars-cement-medicines-insurance-gym-what-changed-for-businesses-2026.html", "GST 2.0 new rates"),
             ("gst-on-agricultural-produce-india-farm-produce-exemption-warehousing-storage-transport-gta-definition-processing-agriculturist-2026.html", "GST on agricultural produce"),
             ("gst-inverted-duty-structure-refund-rule-89-5-formula-inputs-only-2-years-rfd-01-90-percent-provisional-2026.html", "Inverted duty structure refund"),
             ("agriculture.html", "Agriculture sector support")],
    cta_h="Making or selling dairy products?", cta_b=C,
    keywords="gst on dairy products, gst on dairy products after 22 september, gst rate on dairy products, gst on milk products, gst on milk products after 22 september, gst on ghee 5 percent, gst on paneer nil, gst on uht milk, gst on butter cheese, gst on ice cream 5 percent",
    desc="GST on dairy and milk products in India from 22 September 2025: UHT milk and pre-packaged paneer nil (earlier 5%); butter, ghee, cheese, spreads and condensed milk 5% (earlier 12%); ice cream 5% (earlier 18%); fresh milk exempt; credit reversal and inverted duty refunds.",
    howto={"name": "How to apply GST on dairy products", "description": "Classify, rate, credit, transition.", "steps": [
        {"name": "Classify each product", "text": "Confirm the HSN, and whether it is packed and labelled."},
        {"name": "Apply the new rates", "text": "Nil for UHT milk and packed paneer; 5% for butter, ghee, cheese and ice cream."},
        {"name": "Fix credit", "text": "Reverse credit for nil-rated items; review refunds for 5% items."},
        {"name": "Complete transition", "text": "Update MRP, price lists and billing from 22 September 2025."}]})]

for p in PAGES:
    html = page(slug=p["slug"], title=p["title"], description=p["desc"], keywords=p["keywords"], hero_kicker=p["kicker"],
                hero_title_html=f'{p["title"]}, <em>{p["em"]}</em>', hero_lead=p["lead"], sections=p["sections"], faqs=p["faqs"],
                related=[(h, "Related", t) for h, t in p["related"]], cta_headline=p["cta_h"], cta_body=p["cta_b"], howto=p["howto"])
    write_page(p["slug"], html)
print("Batch NZ complete")
