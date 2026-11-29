# -*- coding: utf-8 -*-
"""Batch NY (29 Nov 2026): GST on pharmaceutical products in India after 22 September 2025 - most medicines (formulations) moved
from 12% to 5%; 33 life-saving drugs from 12% to nil and 3 drugs for cancer, rare diseases and severe chronic conditions from 5% to
nil; diagnostic kits, reagents and many medical devices to 5% (from 12% or 18%); APIs / bulk drugs, excipients and packaging inputs
generally remain at 18%, widening the inverted duty structure for formulation makers - inverted duty refunds and the 90% provisional
refund; pharmacies in hospitals (medicines to in-patients as part of composite healthcare vs over-the-counter sales); transition on
stock and MRP.
Demand: sweep ac304 (29 Nov 2026), all 7 markets: 'gst on pharma', 'gst on pharma products', 'gst on pharma products in india',
'gst on pharma api', 'gst on pharma raw material', 'gst on pharma sector', 'gst on pharmaceuticals', 'gst on pharmacy', 'gst on
pharmacy in hospital', 'gst on pharmacy products'. The site's GST 2.0 hub mentions medicines in passing; the healthcare page covers
services. Pharma manufacturers, distributors, chemists and hospital pharmacies need advice. User steer 26 Nov 2026.
Facts (verified by web search 29 Nov 2026 - PIB factsheets of September 2025, EY alert on GST reduction on medicines and medical
devices, KPMG blog on the 56th GST Council meeting, Grant Thornton, Lakshmisri, TaxGuru, Pharmexcil circular, Business Standard,
Business Today): 33 life-saving drugs 12% -> nil (EY counts 36; 33 used as widely reported), 3 drugs 5% -> nil, most medicines 12%
-> 5%, diagnostic kits and reagents 12% -> 5%, medical devices such as glucometers and surgical gloves to 5% (from up to 18%), all
effective 22 September 2025; APIs, excipients and packaging at 18% (Pharmexcil seeks parity); 90% provisional refund for inverted
duty claims; refunds for input services and capital goods remain blocked. Medicines supplied to in-patients as part of composite
healthcare (Circular 32/06/2018-GST) stated generally. Specific HSN-wise rates for each API are not quoted. No prices or fees, no
portal menu paths. advisory_lib.contact() is not used."""
import advisory_lib as A
from advisory_lib import ul, table, call_box, sources
from build_lib import page, write_page

A.UPDATED = "Last updated: 29 November 2026."
SLUG = "gst-on-pharma-products-india-medicines-5-percent-life-saving-drugs-nil-api-18-percent-inverted-duty-refund-pharmacy-hospital-2026"

C = ("WhatsApp +91 78018 87130 or email info@bharatquantumprospera.com with whether you manufacture, distribute, run a chemist "
     "shop or a hospital pharmacy, the products and HSN codes, your main inputs (APIs, excipients, packaging), accumulated input "
     "tax credit, and your GST registration. Or book a call directly.")
PAGES = [dict(
    slug=SLUG,
    title="GST on Pharma Products in India (2026): Medicines at 5%, Life-Saving Drugs at Nil, APIs at 18%, Inverted Duty Refunds and Hospital Pharmacies",
    em="lower rates on medicines, but credit piles up for manufacturers.",
    kicker="/ Pharma manufacturers, distributors, chemists and hospital pharmacies &middot; GST on medicines &middot; Updated 2026-11-29",
    lead=("<strong>From 22 September 2025, most medicines moved from 12% to 5% GST, 33 life-saving drugs from 12% to nil, and 3 drugs for cancer, rare diseases and severe chronic conditions from 5% to nil. "
          "Diagnostic kits, reagents and many medical devices are now at 5%. "
          "Active pharmaceutical ingredients (APIs), excipients and packaging generally stay at 18%, so formulation makers face a wider inverted duty structure and should plan refund claims.</strong>"),
    sections=[
        ("/ Rates after 22 September 2025", "Medicines, devices and inputs.",
         table(["Product", "GST position"], [
             ["Most medicines and formulations", "5% (earlier 12%)"],
             ["33 notified life-saving drugs", "Nil (earlier 12%)"],
             ["3 drugs for cancer, rare diseases and severe chronic conditions", "Nil (earlier 5%)"],
             ["Diagnostic kits and reagents", "5% (earlier 12%)"],
             ["Medical devices such as glucometers and surgical gloves", "5% (earlier up to 18%)"],
             ["APIs / bulk drugs, excipients, packaging inputs", "Generally 18% - check the HSN entry"]])
         + ul("<strong>Check each HSN:</strong> rates depend on the exact classification and notified lists - confirm each product before billing.",
              "<strong>Transition:</strong> stock invoiced from 22 September 2025 carries the new rate; align MRP labels and distributor price lists.")),
        ("/ Inverted duty, pharmacies and compliance", "What manufacturers, chemists and hospitals should check.",
         ul("<strong>Inverted duty structure:</strong> with outputs at 5% or nil and inputs at 18%, formulation makers accumulate credit; refund of unutilised credit on inputs is available under the inverted duty rules, with a 90% provisional refund to ease working capital.",
            "<strong>Limits on refunds:</strong> credit on input services and capital goods is not refundable under the inverted duty formula, so accumulated credit may remain.",
            "<strong>Nil-rated drugs:</strong> supplies at nil rate are treated like exempt supplies for credit purposes - reverse or apportion credit on inputs used for them.",
            "<strong>Hospital pharmacies:</strong> medicines given to in-patients as part of treatment form part of the composite healthcare service, which is generally exempt; medicines sold over the counter to out-patients or visitors are taxable at the product rate.",
            "<strong>Chemists and distributors:</strong> update rates in billing software, check credit on old stock bought at higher rates, and reconcile with supplier returns.",
            "<strong>Exporters:</strong> pharma exports under LUT remain zero-rated; refund of unutilised credit applies to exports separately.")
         + call_box("GST for pharma businesses", ["Product-wise rate mapping after 22 September 2025",
                                                  "Inverted duty refund claims",
                                                  "Credit reversal for nil-rated drugs",
                                                  "Hospital pharmacy GST",
                                                  "Distributor and chemist transition"],
                    "Role, products and HSN, main inputs, accumulated credit, registration.")
         + sources("Rate notifications effective 22 September 2025; PIB factsheets on the 56th GST Council meeting (September 2025); EY alert on GST reduction on medicines and medical devices; KPMG, Grant Thornton, Lakshmisri and TaxGuru notes; Pharmexcil circular on API and formulation rates; Circular 32/06/2018-GST on medicines supplied to in-patients; site GST 2.0 rates, healthcare GST and inverted duty refund pages.")),
    ],
    faqs=[("What is the GST rate on medicines after 22 September 2025?", "Most medicines are at 5% (earlier 12%). 33 notified life-saving drugs moved from 12% to nil, and 3 drugs for cancer, rare diseases and severe chronic conditions moved from 5% to nil."),
          ("What is the GST rate on pharma APIs and raw materials?", "APIs or bulk drugs, excipients and packaging inputs generally remain at 18%. Check the HSN entry for each input, as rates depend on classification."),
          ("Can pharma manufacturers get a refund of accumulated GST credit?", "Yes, refund of unutilised credit on inputs is available under the inverted duty structure rules, with a 90% provisional refund. Credit on input services and capital goods is not refundable under that formula."),
          ("Is GST charged on medicines in a hospital pharmacy?", "Medicines given to in-patients as part of treatment are part of the composite healthcare service, which is generally exempt. Medicines sold over the counter to out-patients or visitors are taxed at the product rate."),
          ("What is the GST rate on diagnostic kits and medical devices?", "Diagnostic kits and reagents moved from 12% to 5%, and many medical devices such as glucometers and surgical gloves are now at 5% (earlier up to 18%). Confirm the HSN entry for each device."),
          ("What should I send to start?", "WhatsApp +91 78018 87130 or email info@bharatquantumprospera.com with your role, products and HSN codes, main inputs, accumulated credit and GST registration. Or book a call directly.")],
    related=[("gst-2-0-new-gst-rates-22-september-2025-5-18-40-percent-cars-cement-medicines-insurance-gym-what-changed-for-businesses-2026.html", "GST 2.0 new rates"),
             ("gst-on-healthcare-services-india-doctors-clinics-hospitals-dentists-entry-74-exemption-cosmetic-surgery-room-rent-2026.html", "GST on healthcare services"),
             ("gst-inverted-duty-structure-refund-rule-89-5-formula-inputs-only-2-years-rfd-01-90-percent-provisional-2026.html", "Inverted duty structure refund"),
             ("gst-refund-for-exporters-igst-paid-or-lut-unused-itc-rfd-01-shipping-bill-time-limit-documents-2026.html", "GST refund for exporters")],
    cta_h="Making or selling medicines?", cta_b=C,
    keywords="gst on pharma products, gst on pharma, gst on pharmaceuticals, gst on medicines 5 percent, gst on life saving drugs nil, gst on pharma api, gst on pharma raw material, gst on pharmacy in hospital, gst on diagnostic kits, pharma inverted duty refund",
    desc="GST on pharma products in India after 22 September 2025: most medicines 5%; 33 life-saving drugs and 3 cancer / rare disease drugs nil; diagnostic kits and many devices 5%; APIs, excipients and packaging generally 18%; inverted duty refunds; hospital pharmacy treatment.",
    howto={"name": "How to apply GST on pharma products", "description": "Classify, rate, credit, refund.", "steps": [
        {"name": "Classify each product", "text": "Confirm HSN and whether it is on the nil-rate list."},
        {"name": "Apply the new rates", "text": "5% for most medicines, nil for notified drugs, 18% for most inputs."},
        {"name": "Manage credit", "text": "Apportion credit for nil-rated drugs and track accumulated credit."},
        {"name": "Claim refunds", "text": "File inverted duty refunds for unutilised input credit."}]})]

for p in PAGES:
    html = page(slug=p["slug"], title=p["title"], description=p["desc"], keywords=p["keywords"], hero_kicker=p["kicker"],
                hero_title_html=f'{p["title"]}, <em>{p["em"]}</em>', hero_lead=p["lead"], sections=p["sections"], faqs=p["faqs"],
                related=[(h, "Related", t) for h, t in p["related"]], cta_headline=p["cta_h"], cta_body=p["cta_b"], howto=p["howto"])
    write_page(p["slug"], html)
print("Batch NY complete")
