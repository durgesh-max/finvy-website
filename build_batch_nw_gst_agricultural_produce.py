# -*- coding: utf-8 -*-
"""Batch NW (29 Nov 2026): GST on agricultural produce in India - what counts as agricultural produce (products of cultivation or
animal rearing with no processing, or only processing that does not alter essential characteristics); exemption of services by
way of loading, unloading, packing, storage or warehousing of agricultural produce (entry 54(e) of Notification 12/2017-CT(R));
GTA transport of agricultural produce exempt (entry 21); processed items outside the definition (processed dry fruits, processed
cashew nuts, made tea); agriculturists not liable to register for supply of produce from cultivation (section 23(1)(b)); reverse
charge on certain produce from agriculturists; pre-packaged and labelled goods follow their own rate entries.
Demand: sweep ac304 (29 Nov 2026), all 7 markets: 'gst on warehousing of agricultural produce', 'gst on transportation of
agricultural produce', 'gst on agricultural products pdf' (coverage 0.25), 'gst on agricultural produce', 'gst on farm produce',
'gst on agricultural products' (0.33). The site's agriculture pages cover income tax, not GST. Traders, cold storages, warehouses,
FPOs and transporters need advice. User steer 26 Nov 2026.
Facts (verified by web search 29 Nov 2026 - GST Council consolidated circulars and advance rulings, Circular 16/16/2017-GST,
TaxGuru, TaxTMI): entry 54(e) of Notification 12/2017-CT(R) (and Sl. No. 24 of Notification 11/2017-CT(R)) covers loading,
unloading, packing, storage or warehousing of agricultural produce at nil rate; agricultural produce is defined in the
notifications as products of cultivation of plants and rearing of animals with no further processing, or processing usually done
by a cultivator or producer that does not alter essential characteristics but makes it marketable for the primary market; Circular
16/16/2017 treats processed dry fruits and processed cashew nuts as outside the definition and green tea leaves (not made tea) as
within it; cold storage of tamarind pulp was held not exempt; GTA transport of agricultural produce is exempt under Sl. No. 21 of
Notification 12/2017. Section 23(1)(b) (agriculturists not liable to register) and reverse charge on items such as cashew nuts
(not shelled or peeled) and tobacco leaves from agriculturists are long-standing provisions stated generally. Pre-packaged and
labelled goods rates (changed in July 2022 and September 2025) are not quoted. No fees, no portal menu paths.
advisory_lib.contact() is not used."""
import advisory_lib as A
from advisory_lib import ul, table, call_box, sources
from build_lib import page, write_page

A.UPDATED = "Last updated: 29 November 2026."
SLUG = "gst-on-agricultural-produce-india-farm-produce-exemption-warehousing-storage-transport-gta-definition-processing-agriculturist-2026"

C = ("WhatsApp +91 78018 87130 or email info@bharatquantumprospera.com with whether you are a farmer, FPO, trader, cold storage, "
     "warehouse or transporter, the produce involved and any processing done, whether goods are packed and labelled, who your "
     "customers are, and your GST registration. Or book a call directly.")
PAGES = [dict(
    slug=SLUG,
    title="GST on Agricultural Produce in India (2026): Farm Produce Exemption, Warehousing and Storage, Transport by GTA, What Counts as Processing, and Registration for Agriculturists",
    em="unprocessed produce and its storage are largely exempt.",
    kicker="/ Farmers, FPOs, traders, cold storages, warehouses and transporters &middot; GST on agriculture &middot; Updated 2026-11-29",
    lead=("<strong>Agricultural produce - products of cultivation or animal rearing with no processing, or only the processing a farmer usually does to make it marketable without changing its essential character - is largely outside GST. "
          "Services of loading, unloading, packing, storage or warehousing of agricultural produce are exempt, and so is transport of agricultural produce by a goods transport agency. "
          "Processed items such as processed dry fruits, processed cashew nuts and made tea fall outside the definition, and pre-packaged, labelled goods follow their own rate entries.</strong>"),
    sections=[
        ("/ What is exempt", "Agricultural produce and related services.",
         table(["Item or service", "GST position"], [
             ["Agricultural produce (no processing or basic processing that keeps its essential character)", "Generally exempt"],
             ["Loading, unloading, packing, storage or warehousing of agricultural produce", "Exempt (entry 54(e), Notification 12/2017-CT(R))"],
             ["Transport of agricultural produce by a goods transport agency", "Exempt (entry 21)"],
             ["Processed dry fruits, processed cashew nuts, made tea", "Not agricultural produce - taxable at their own rates"],
             ["Cold storage of processed items (for example tamarind pulp)", "Not covered by the exemption"],
             ["Pre-packaged and labelled food items", "Follow their own entries - check the current rate"]])
         + ul("<strong>Green tea leaves vs tea:</strong> the government's circular treats green tea leaves, not made tea, as agricultural produce.",
              "<strong>Seeds:</strong> seeds for sowing have their own entries - do not assume grain concessions apply.")),
        ("/ Registration, reverse charge and practical points", "For farmers, FPOs and traders.",
         ul("<strong>Agriculturists:</strong> an agriculturist supplying produce out of cultivation of land is not required to register for GST for those supplies.",
            "<strong>Reverse charge:</strong> for certain produce bought from agriculturists - for example cashew nuts that are not shelled or peeled and tobacco leaves - the registered buyer pays GST under reverse charge.",
            "<strong>Warehouses and cold storages:</strong> mixed facilities storing both agricultural produce and other goods must separate exempt and taxable storage and apportion input tax credit.",
            "<strong>FPOs and traders:</strong> trading in exempt produce does not by itself require registration, but taxable items (processed or packaged goods, services) can trigger it.",
            "<strong>Packaging and labels:</strong> packing produce for retail under a brand or label can change the rate; check the entry before changing packaging.",
            "<strong>Rate changes:</strong> packaged food rates changed in July 2022 and again on 22 September 2025 - confirm the current entry for each product.")
         + call_box("GST for agri businesses", ["Exempt vs taxable produce mapping",
                                                "Warehouse and cold storage GST",
                                                "Reverse charge on purchases from farmers",
                                                "Registration for FPOs and traders",
                                                "Packaging and labelling rate review"],
                    "Role, produce and processing, packing and labels, customers, registration.")
         + sources("Notifications 11/2017 and 12/2017-Central Tax (Rate) and the definition of agricultural produce; Circular 16/16/2017-GST; GST Council advance rulings and consolidated circulars; CGST Act, 2017 (section 23); TaxGuru and TaxTMI notes; site agricultural income tax, GST 2.0 rates and reverse charge pages.")),
    ],
    faqs=[("Is GST applicable on agricultural produce?", "Unprocessed agricultural produce, or produce with only basic processing that keeps its essential character, is generally exempt. Processed items and pre-packaged, labelled goods follow their own rate entries."),
          ("Is GST charged on warehousing of agricultural produce?", "No. Services by way of loading, unloading, packing, storage or warehousing of agricultural produce are exempt under entry 54(e) of Notification 12/2017-Central Tax (Rate)."),
          ("Is GST charged on transportation of agricultural produce?", "Transport of agricultural produce by a goods transport agency is exempt under entry 21 of Notification 12/2017-Central Tax (Rate)."),
          ("What counts as processing that takes produce out of the exemption?", "Processing that changes the essential character of the produce - for example making tea from green leaves, or processing dry fruits and cashew nuts. Basic steps a farmer usually does to make produce marketable, such as cleaning and drying, keep it within the definition."),
          ("Does a farmer need GST registration?", "An agriculturist supplying produce out of cultivation of land is not required to register for those supplies. For certain produce bought from farmers, such as unshelled cashew nuts and tobacco leaves, the registered buyer pays GST under reverse charge."),
          ("What should I send to start?", "WhatsApp +91 78018 87130 or email info@bharatquantumprospera.com with your role, the produce and processing, packing and labelling, customers and registration. Or book a call directly.")],
    related=[("agricultural-income-tax-india-2026-exempt-partial-integration-5000-calculation-farmland-sale.html", "Agricultural income tax"),
             ("gst-2-0-new-gst-rates-22-september-2025-5-18-40-percent-cars-cement-medicines-insurance-gym-what-changed-for-businesses-2026.html", "GST 2.0 new rates"),
             ("gst-reverse-charge-import-of-services-india-rcm-self-invoice-itc-2026.html", "GST reverse charge"),
             ("agriculture.html", "Agriculture sector support")],
    cta_h="Trading, storing or transporting farm produce?", cta_b=C,
    keywords="gst on agricultural produce, gst on agricultural products, gst on farm produce, gst on warehousing of agricultural produce, gst on transportation of agricultural produce, agricultural produce definition gst, cold storage gst exemption, gta agricultural produce exempt, farmer gst registration, rcm cashew nuts tobacco leaves",
    desc="GST on agricultural produce in India: unprocessed farm produce generally exempt; storage, warehousing, loading, packing exempt (entry 54(e)); GTA transport of produce exempt; processed dry fruits, cashews and made tea taxable; agriculturists need not register; reverse charge on certain produce.",
    howto={"name": "How to check GST on farm produce", "description": "Define, process, service, register.", "steps": [
        {"name": "Check the definition", "text": "Is it produce of cultivation or animal rearing with only basic processing?"},
        {"name": "Check processing and packing", "text": "Processing that changes character or retail packing can make it taxable."},
        {"name": "Check related services", "text": "Storage, warehousing, packing and GTA transport of produce are exempt."},
        {"name": "Check registration and RCM", "text": "Agriculturists need not register; buyers pay RCM on specified produce."}]})]

for p in PAGES:
    html = page(slug=p["slug"], title=p["title"], description=p["desc"], keywords=p["keywords"], hero_kicker=p["kicker"],
                hero_title_html=f'{p["title"]}, <em>{p["em"]}</em>', hero_lead=p["lead"], sections=p["sections"], faqs=p["faqs"],
                related=[(h, "Related", t) for h, t in p["related"]], cta_headline=p["cta_h"], cta_body=p["cta_b"], howto=p["howto"])
    write_page(p["slug"], html)
print("Batch NW complete")
