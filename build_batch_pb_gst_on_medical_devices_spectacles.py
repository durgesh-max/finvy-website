# -*- coding: utf-8 -*-
"""Batch PB (30 Nov 2026): GST on medical devices and spectacles in India after 22 September 2025 - medical, dental and
veterinary instruments and devices 18% -> 5%; thermometers, medical oxygen and surgical instruments 12-18% -> 5%; diagnostic kits
and reagents 12% -> 5% and glucometers 5% (see pharma page); spectacles and corrective goggles to 5% (earlier rate reported
differently - not quoted); hearing aids and wheelchairs - disability aids with their own entries, reports conflict - check;
distributors' and hospitals' transition; inverted duty for device makers; repairs and AMC of devices at service rates.
Demand: sweep ac311 (30 Nov 2026), all 7 markets: 'gst rate on medical devices', 'new gst on medical devices', 'gst on
spectacles', 'gst rate on hearing aid', 'gst on wheelchair', 'gst on hearing aid accessories' (coverage 0.40-0.50). The pharma page
covers diagnostic kits and glucometers briefly; no device or optical page on the site. Device makers, importers, distributors,
opticians and hospitals need advice. User steer 26 Nov 2026.
Facts (verified by web search 30 Nov 2026 - PIB summary of rate changes (September 2025) listing medical, dental and veterinary
devices 18% -> 5%, thermometers / medical oxygen / surgical instruments 12-18% -> 5%, spectacles and corrective goggles to 5%;
Onmanorama, Business Today, Goodreturns, Tally): spectacles' earlier rate inconsistent (28% in one summary, 12% elsewhere) - only
the 5% rate is stated; wheelchairs and hearing aids conflicting (Deccan Herald pre-implementation report vs hospital blog) - stated
as 'check the entry'. No prices or fees, no portal menu paths. advisory_lib.contact() is not used."""
import advisory_lib as A
from advisory_lib import ul, table, call_box, sources
from build_lib import page, write_page

A.UPDATED = "Last updated: 30 November 2026."
SLUG = "gst-on-medical-devices-spectacles-india-22-september-2025-5-percent-surgical-instruments-thermometers-diagnostic-kits-hearing-aids-2026"

C = ("WhatsApp +91 78018 87130 or email info@bharatquantumprospera.com with whether you make, import, distribute or sell "
     "medical devices or optical products, or run a hospital or clinic, the product list and HSN codes, your stock and credit "
     "position around 22 September 2025, and your GST registration. Or book a call directly.")
PAGES = [dict(
    slug=SLUG,
    title="GST on Medical Devices and Spectacles in India (2026): Devices, Surgical Instruments and Thermometers Cut to 5%, Spectacles at 5%, Hearing Aids and Wheelchairs",
    em="most medical devices are now at 5%.",
    kicker="/ Device makers, importers, distributors, opticians, hospitals and clinics &middot; GST on medical devices &middot; Updated 2026-11-30",
    lead=("<strong>From 22 September 2025, medical, dental and veterinary instruments and devices moved from 18% to 5% GST, and thermometers, medical oxygen and surgical instruments moved to 5% from 12-18%. "
          "Diagnostic kits and reagents and glucometers are also at 5%, and spectacles and corrective goggles are now at 5%. "
          "Hearing aids and wheelchairs are disability aids with their own entries - reports differ, so check the entry before billing.</strong>"),
    sections=[
        ("/ Rates after 22 September 2025", "Devices and optical products.",
         table(["Product", "GST position"], [
             ["Medical, dental and veterinary instruments and devices", "5% (earlier 18%)"],
             ["Thermometers, medical oxygen, surgical instruments", "5% (earlier 12-18%)"],
             ["Diagnostic kits and reagents, glucometers", "5%"],
             ["Spectacles and corrective goggles", "5%"],
             ["Hearing aids, wheelchairs and other disability aids", "Own entries - reports differ, check before billing"],
             ["Repair and maintenance of devices", "Service rates apply - check the entry"]])
         + ul("<strong>Classification:</strong> devices sold for medical use and look-alike consumer gadgets can fall in different entries; confirm the HSN for each product.",
              "<strong>Earlier rates:</strong> published summaries give different earlier rates for spectacles; rely on the current 5% rate and the item's HSN.")),
        ("/ Practical points", "For makers, distributors and hospitals.",
         ul("<strong>Inverted duty:</strong> device makers selling at 5% while buying components, electronics and packaging at 18% may accumulate credit; refund under the inverted duty rules covers inputs only and is subject to conditions.",
            "<strong>Importers:</strong> IGST at import follows the same entry; check customs classification and any device registration requirements before import.",
            "<strong>Distributors and opticians:</strong> update rates from 22 September 2025; credit on stock bought at higher rates remains usable; separate frames, lenses and accessories by entry.",
            "<strong>Hospitals and clinics:</strong> healthcare services are exempt, so GST paid on devices used for exempt services is a cost; devices sold separately follow their own rates.",
            "<strong>AMC and repairs:</strong> maintenance contracts and repairs of devices are services with their own rates, separate from the device rate.",
            "<strong>Exports:</strong> device exports under LUT remain zero-rated, with refund of unutilised credit.")
         + call_box("GST for medical device businesses", ["Product-wise HSN and rate mapping",
                                                          "Inverted duty refunds",
                                                          "Import and IGST review",
                                                          "Hospital and clinic credit position",
                                                          "Distributor transition"],
                    "Role, products and HSN, stock and credit position, registration.")
         + sources("Rate notifications effective 22 September 2025; PIB summary of rate changes (September 2025); Onmanorama, Business Today, Goodreturns and Tally reports; Deccan Herald on disability aids; site pharma GST, healthcare GST and inverted duty refund pages.")),
    ],
    faqs=[("What is the GST rate on medical devices now?", "Medical, dental and veterinary instruments and devices are taxed at 5% from 22 September 2025, down from 18%. Thermometers, medical oxygen and surgical instruments also moved to 5%."),
          ("What is the GST on spectacles?", "Spectacles and corrective goggles are taxed at 5% from 22 September 2025."),
          ("What is the GST on hearing aids and wheelchairs?", "They are disability aids with their own entries, and reports differ on their treatment; check the current entry before billing."),
          ("What is the GST on diagnostic kits and glucometers?", "Diagnostic kits and reagents and glucometers are taxed at 5% from 22 September 2025."),
          ("Can hospitals claim GST credit on medical devices?", "Generally not for devices used in exempt healthcare services, because credit is not available for exempt supplies. Devices sold separately follow their own rates."),
          ("What should I send to start?", "WhatsApp +91 78018 87130 or email info@bharatquantumprospera.com with your role, product list and HSN codes, stock and credit position and GST registration. Or book a call directly.")],
    related=[("gst-on-pharma-products-india-medicines-5-percent-life-saving-drugs-nil-api-18-percent-inverted-duty-refund-pharmacy-hospital-2026.html", "GST on pharma products"),
             ("gst-on-healthcare-services-india-doctors-clinics-hospitals-dentists-entry-74-exemption-cosmetic-surgery-room-rent-2026.html", "GST on healthcare services"),
             ("gst-inverted-duty-structure-refund-rule-89-5-formula-inputs-only-2-years-rfd-01-90-percent-provisional-2026.html", "Inverted duty structure refund"),
             ("gst-2-0-new-gst-rates-22-september-2025-5-18-40-percent-cars-cement-medicines-insurance-gym-what-changed-for-businesses-2026.html", "GST 2.0 new rates")],
    cta_h="Making or selling medical devices or spectacles?", cta_b=C,
    keywords="gst rate on medical devices, new gst on medical devices, gst on medical devices, gst on spectacles, gst on surgical instruments, gst on thermometer, gst on hearing aid, gst on wheelchair, medical devices gst 5 percent, optical gst rate",
    desc="GST on medical devices and spectacles from 22 September 2025: medical, dental and veterinary devices 5% (earlier 18%); thermometers, medical oxygen, surgical instruments 5%; diagnostic kits and glucometers 5%; spectacles 5%; hearing aids and wheelchairs - check entry.",
    howto={"name": "How to apply GST on medical devices", "description": "Classify, rate, credit, systems.", "steps": [
        {"name": "Classify each product", "text": "Medical device, surgical instrument, diagnostic product, optical item or disability aid."},
        {"name": "Apply the rate", "text": "5% for listed devices and spectacles; check disability aids separately."},
        {"name": "Review credit", "text": "Makers check inverted duty refunds; hospitals note credit limits for exempt services."},
        {"name": "Update systems", "text": "Item masters and price lists from 22 September 2025."}]})]

for p in PAGES:
    html = page(slug=p["slug"], title=p["title"], description=p["desc"], keywords=p["keywords"], hero_kicker=p["kicker"],
                hero_title_html=f'{p["title"]}, <em>{p["em"]}</em>', hero_lead=p["lead"], sections=p["sections"], faqs=p["faqs"],
                related=[(h, "Related", t) for h, t in p["related"]], cta_headline=p["cta_h"], cta_body=p["cta_b"], howto=p["howto"])
    write_page(p["slug"], html)
print("Batch PB complete")
