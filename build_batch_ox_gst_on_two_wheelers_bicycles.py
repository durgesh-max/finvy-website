# -*- coding: utf-8 -*-
"""Batch OX (30 Nov 2026): GST on two-wheelers and bicycles in India after 22 September 2025 - motorcycles and scooters up to
350 cc 28% -> 18%; motorcycles above 350 cc reported at 40%; electric two-wheelers unchanged at 5%; auto parts at a uniform 18%
irrespective of HSN; bicycles and bicycle parts 12% -> 5%; service and repair of vehicles generally 18%; motor insurance remains
taxable (the September 2025 exemption covers individual life and health insurance only); dealers' transition; businesses and credit
on two-wheelers (blocked for motor vehicles with limited exceptions).
Demand: sweep ac310 (30 Nov 2026), all 7 markets: 'gst on two wheeler purchase', 'gst on two wheeler 125cc', 'gst on two wheeler
activa', 'gst on two wheeler spare parts' (0.40), 'gst on two wheeler service', 'gst on two wheeler insurance', 'gst on two
wheeler battery', 'gst on bicycle', 'gst on bicycle in india', 'gst rate on bicycle parts', 'current gst rate on bicycle' (coverage
0.50). No two-wheeler or bicycle page on the site (tyre page covers tyres). Dealers, service centres, bicycle makers and buyers need
advice. User steer 26 Nov 2026.
Facts (verified by web search 30 Nov 2026 - Autocar Pro on small cars and motorcycles 28% -> 18%, Rushlane, Business Today, Tally
rate summary (bicycles and parts 12% -> 5%), Goodreturns (EVs retain 5%), Lakshmikumaran and Sridharan on automotive sector (auto
parts uniform 18%), Angel One headline on bikes above 350 cc at 40%): compensation cess removal not confirmed - not quoted. Motor
insurance taxable and blocked credit on motor vehicles (section 17(5)(a)) stated generally. No prices or fees, no portal menu paths.
advisory_lib.contact() is not used."""
import advisory_lib as A
from advisory_lib import ul, table, call_box, sources
from build_lib import page, write_page

A.UPDATED = "Last updated: 30 November 2026."
SLUG = "gst-on-two-wheelers-bicycles-india-22-september-2025-bikes-up-to-350cc-18-percent-above-40-percent-ev-5-percent-spare-parts-service-2026"

C = ("WhatsApp +91 78018 87130 or email info@bharatquantumprospera.com with whether you deal in, service, finance or make "
     "two-wheelers or bicycles, the product categories (engine size, electric, parts, accessories), your stock and credit "
     "position around 22 September 2025, and your GST registration. Or book a call directly.")
PAGES = [dict(
    slug=SLUG,
    title="GST on Two-Wheelers and Bicycles in India (2026): Bikes up to 350 cc at 18%, Above 350 cc at 40%, Electric Two-Wheelers at 5%, Spare Parts, Service and Bicycles at 5%",
    em="the engine size decides the slab.",
    kicker="/ Two-wheeler and bicycle dealers, service centres, makers and buyers &middot; GST on vehicles &middot; Updated 2026-11-30",
    lead=("<strong>From 22 September 2025, motorcycles and scooters with engines up to 350 cc moved from 28% to 18% GST, while those above 350 cc are reported at 40%. "
          "Electric two-wheelers stay at 5%, and auto parts moved to a uniform 18%. "
          "Bicycles and bicycle parts moved from 12% to 5%. Servicing and repairs are generally taxed at 18%, and motor insurance remains taxable.</strong>"),
    sections=[
        ("/ Rates after 22 September 2025", "Two-wheelers, parts and bicycles.",
         table(["Item", "GST position"], [
             ["Motorcycles and scooters up to 350 cc (including 125 cc models)", "18% (earlier 28%)"],
             ["Motorcycles above 350 cc", "Reported at 40%"],
             ["Electric two-wheelers", "5% - unchanged"],
             ["Auto parts and accessories", "Uniform 18%"],
             ["Bicycles and bicycle parts", "5% (earlier 12%)"],
             ["Service and repair of two-wheelers", "Generally 18%"],
             ["Two-wheeler insurance", "Taxable - not covered by the individual life and health insurance exemption"]])
         + ul("<strong>Engine capacity:</strong> the 350 cc line decides the slab for petrol two-wheelers; check the registration and homologation documents for the exact capacity.",
              "<strong>Tyres and batteries:</strong> tyres follow their own entry (see our tyre page); batteries and other parts fall under the uniform auto parts rate where classified as parts.")),
        ("/ Practical points", "For dealers, service centres and buyers.",
         ul("<strong>Dealers:</strong> invoices from 22 September 2025 carry the new rates; credit on stock bought at higher rates remains usable but may build up - refunds under the inverted duty rules cover inputs only.",
            "<strong>Service centres:</strong> parts and labour billed together or separately need correct classification; parts at 18% and services at 18% keep billing simpler after the change.",
            "<strong>Businesses buying two-wheelers:</strong> credit on motor vehicles is generally blocked under section 17(5)(a), with exceptions such as vehicles used for further supply or for transport of goods; delivery fleets need case-by-case review.",
            "<strong>Bicycle makers:</strong> with bicycles at 5% and many inputs at 18%, credit may accumulate; plan inverted duty refunds.",
            "<strong>Electric two-wheelers:</strong> 5% on the vehicle, but chargers, accessories and services may carry different rates.",
            "<strong>Used two-wheelers:</strong> dealers in used vehicles may use the margin scheme where conditions are met - see our used car page for the approach.")
         + call_box("GST for two-wheeler and bicycle businesses", ["Rate mapping by engine size and product",
                                                                   "Dealer stock and credit transition",
                                                                   "Service billing structure",
                                                                   "Fleet and business credit review",
                                                                   "Inverted duty refunds"],
                    "Role, products, engine size, stock and credit position, registration.")
         + sources("Rate notifications effective 22 September 2025; outcome of the 56th GST Council meeting; Autocar Pro, Rushlane, Business Today, Goodreturns, Angel One and Tally reports; Lakshmikumaran and Sridharan on the automotive sector; CGST Act, 2017 (section 17(5)(a)); site GST on tyres, GST 2.0 rates and used car margin scheme pages.")),
    ],
    faqs=[("What is the GST on two-wheelers now?", "Motorcycles and scooters up to 350 cc are taxed at 18% from 22 September 2025 (earlier 28%); those above 350 cc are reported at 40%; electric two-wheelers remain at 5%."),
          ("What is the GST on a 125 cc bike or scooter?", "18%, as it falls within the up-to-350 cc slab from 22 September 2025."),
          ("What is the GST on two-wheeler spare parts?", "Auto parts moved to a uniform 18% rate irrespective of HSN code. Tyres follow their own entry."),
          ("What is the GST on bicycles?", "Bicycles and bicycle parts moved from 12% to 5% from 22 September 2025."),
          ("Is GST charged on two-wheeler insurance and service?", "Yes. Motor insurance remains taxable - the September 2025 exemption covers individual life and health insurance only - and servicing and repairs are generally taxed at 18%."),
          ("What should I send to start?", "WhatsApp +91 78018 87130 or email info@bharatquantumprospera.com with your role, products and engine sizes, stock and credit position and GST registration. Or book a call directly.")],
    related=[("gst-on-tyres-india-28-to-18-percent-22-september-2025-tractor-tyres-5-percent-retreading-18-percent-tubes-dealers-itc-2026.html", "GST on tyres"),
             ("gst-2-0-new-gst-rates-22-september-2025-5-18-40-percent-cars-cement-medicines-insurance-gym-what-changed-for-businesses-2026.html", "GST 2.0 new rates"),
             ("gst-on-sale-of-used-car-by-company-registered-person-margin-scheme-18-percent-depreciated-value-notification-8-2018-2026.html", "Used vehicles and the margin scheme"),
             ("gst-blocked-credits-section-17-5-itc-on-car-food-insurance-construction-csr-gifts-exceptions-2026.html", "Blocked credits under section 17(5)")],
    cta_h="Selling or servicing two-wheelers or bicycles?", cta_b=C,
    keywords="gst on two wheeler purchase, gst on two wheeler 125cc, gst on two wheeler spare parts, gst on two wheeler service, gst on two wheeler insurance, gst on bicycle, gst rate on bicycle parts, current gst rate on bicycle, bike gst 350cc 18 percent, electric scooter gst 5 percent",
    desc="GST on two-wheelers and bicycles from 22 September 2025: bikes and scooters up to 350 cc 18% (earlier 28%); above 350 cc reported at 40%; electric two-wheelers 5%; auto parts 18%; bicycles and parts 5% (earlier 12%); service 18%; motor insurance taxable.",
    howto={"name": "How to apply GST on two-wheelers and bicycles", "description": "Classify, rate, transition, credit.", "steps": [
        {"name": "Classify the vehicle", "text": "Petrol up to 350 cc, above 350 cc, electric, or bicycle."},
        {"name": "Apply the rate", "text": "18%, 40% (reported), 5% for EVs and bicycles; 18% for parts and service."},
        {"name": "Handle stock", "text": "Bill at the new rate from 22 September 2025; keep credit records."},
        {"name": "Check credit", "text": "Business purchases of two-wheelers are generally blocked credits."}]})]

for p in PAGES:
    html = page(slug=p["slug"], title=p["title"], description=p["desc"], keywords=p["keywords"], hero_kicker=p["kicker"],
                hero_title_html=f'{p["title"]}, <em>{p["em"]}</em>', hero_lead=p["lead"], sections=p["sections"], faqs=p["faqs"],
                related=[(h, "Related", t) for h, t in p["related"]], cta_headline=p["cta_h"], cta_body=p["cta_b"], howto=p["howto"])
    write_page(p["slug"], html)
print("Batch OX complete")
