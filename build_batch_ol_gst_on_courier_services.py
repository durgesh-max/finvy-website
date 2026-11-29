# -*- coding: utf-8 -*-
"""Batch OL (29 Nov 2026): GST on courier services in India (2026) - courier services (SAC 996812) at 18% with input tax credit,
unchanged by GST 2.0 (22 September 2025), same rate for air, road and surface; goods transport by courier companies may fall under
other entries; courier or delivery charges added by a seller to a sales invoice form part of the value of the goods (section 15
incidental expenses / composite supply with goods as principal supply); international courier and place of supply needing review;
courier imports and exports clear customs under the courier regulations with IGST collected at import; e-commerce sellers and
shipping charges; credit for businesses.
Demand: sweep ac306 (29 Nov 2026), all 7 markets: 'gst on courier', 'gst on courier charges in invoice', 'gst on courier services
outside india', 'gst on courier in india' (coverage 0.50). No courier page on the site. E-commerce sellers, exporters, courier
franchisees and businesses billing delivery charges need advice. User steer 26 Nov 2026.
Facts (verified by web search 29 Nov 2026 - ClearTax on postal and courier services (SAC 9968), IndiaFilings on courier and goods
transport, Busy SAC 996812 and courier rate pages, Taxclue, GimBooks): courier services SAC 996812 at 18%, unchanged after 22
September 2025, same across modes; some courier business activities may fall under goods transport entries. Section 15(2)(c)
(incidental expenses charged by the supplier included in value) and the composite supply illustration in section 2(30) are standard
rules stated generally. Place of supply for international courier, courier import duty-free limits and values are not quoted. No
prices or fees, no portal menu paths. advisory_lib.contact() is not used."""
import advisory_lib as A
from advisory_lib import ul, table, call_box, sources
from build_lib import page, write_page

A.UPDATED = "Last updated: 29 November 2026."
SLUG = "gst-on-courier-services-india-18-percent-sac-996812-courier-charges-in-invoice-composite-supply-international-courier-imports-2026"

C = ("WhatsApp +91 78018 87130 or email info@bharatquantumprospera.com with whether you run a courier business or franchise, "
     "sell goods with delivery charges, or export or import by courier, how delivery charges appear on your invoices, the "
     "destinations involved, and your GST registration. Or book a call directly.")
PAGES = [dict(
    slug=SLUG,
    title="GST on Courier Services in India (2026): 18% Rate, Courier Charges in Sales Invoices, International Courier, Courier Imports and E-Commerce Shipping",
    em="18% for couriers; for sellers, delivery follows the goods.",
    kicker="/ Courier companies and franchisees, e-commerce sellers, exporters and businesses billing delivery &middot; GST on courier &middot; Updated 2026-11-29",
    lead=("<strong>Courier services are taxed at 18% GST (SAC 996812), and the September 2025 rate changes did not alter this; the rate is the same for air, road and surface delivery. "
          "When a seller adds courier or delivery charges to a sales invoice, those charges form part of the value of the goods and take the goods' GST rate. "
          "International courier shipments raise place of supply and customs questions that need case-by-case review.</strong>"),
    sections=[
        ("/ How GST applies", "Courier companies and sellers.",
         table(["Situation", "GST position"], [
             ["Courier services by a courier company (SAC 996812)", "18% with input tax credit"],
             ["GST 2.0 (22 September 2025)", "No change for courier services"],
             ["Seller's delivery or courier charges on a sales invoice", "Part of the value of the goods - goods rate applies"],
             ["Goods transport by a courier business (not courier service)", "May fall under goods transport entries - check classification"],
             ["Courier imports into India", "Customs clearance under courier regulations; IGST collected at import"],
             ["International outbound courier", "Place of supply and export status need review"]])
         + ul("<strong>Why seller charges follow the goods:</strong> incidental expenses charged by the supplier before or at delivery are included in the value of supply, and goods sold with delivery form a composite supply with the goods as the principal supply.",
              "<strong>Same rate across modes:</strong> courier services carry 18% whether shipped by air, road or surface, regardless of distance or value.")),
        ("/ Practical points", "For couriers, sellers and exporters.",
         ul("<strong>Sellers:</strong> do not charge 18% separately on delivery charges for goods taxed at 5% or 12%; include them in the goods' value and apply the goods rate.",
            "<strong>Credit for sellers:</strong> GST paid to courier companies on outward shipments is generally available as credit for registered sellers making taxable supplies.",
            "<strong>Courier franchisees:</strong> franchise and commission arrangements with the main courier company carry GST on the franchisee's service; check registration and whether you act as agent or principal.",
            "<strong>E-commerce sellers:</strong> shipping fees charged by marketplaces carry GST on the marketplace's invoice; reconcile them with TCS and settlement reports.",
            "<strong>Exporters using courier:</strong> exports by courier still need proper customs documentation and an LUT or IGST payment route to claim refunds.",
            "<strong>Importers using courier:</strong> IGST paid at import is available as credit to registered importers when the bill of entry shows their GSTIN.")
         + call_box("GST for courier and shipping", ["Delivery charge billing for sellers",
                                                     "Courier business classification",
                                                     "Franchise and agent arrangements",
                                                     "Courier exports and refunds",
                                                     "Courier import credit"],
                    "Role, invoicing of delivery charges, destinations, registration.")
         + sources("CGST Act, 2017 (sections 2(30) and 15); rate notifications for services (SAC 996812); outcome of the 56th GST Council meeting (September 2025); Courier Imports and Exports (Electronic Declaration and Processing) Regulations, 2010; ClearTax, IndiaFilings, Busy, Taxclue and GimBooks notes; site e-commerce seller, export refund and import pages.")),
    ],
    faqs=[("What is the GST rate on courier services?", "Courier services are taxed at 18% GST under SAC 996812. The September 2025 rate changes did not change this, and the rate is the same for air, road and surface delivery."),
          ("Is GST charged on courier charges in a sales invoice?", "Yes, but at the goods' rate. Courier or delivery charges added by the seller form part of the value of the goods, so they take the same GST rate as the goods."),
          ("Can a business claim input tax credit on courier charges?", "Generally yes. GST paid to a courier company for business shipments is available as credit to a registered business making taxable supplies."),
          ("Is GST charged on international courier?", "International courier shipments raise place of supply and export questions under the IGST Act, and imports by courier attract IGST at customs. Each arrangement needs review."),
          ("Did GST 2.0 change the rate on courier services?", "No. Courier services remained at 18% after 22 September 2025."),
          ("What should I send to start?", "WhatsApp +91 78018 87130 or email info@bharatquantumprospera.com with your role, how delivery charges appear on invoices, the destinations involved and your GST registration. Or book a call directly.")],
    related=[("ecommerce-seller-tax-tds-194o-0-1-percent-gst-tcs-section-52-0-5-percent-gstr-8-claim-credit-2026.html", "E-commerce seller TDS and TCS"),
             ("gst-refund-for-exporters-igst-paid-or-lut-unused-itc-rfd-01-shipping-bill-time-limit-documents-2026.html", "GST refund for exporters"),
             ("india-iec-gst-customs-foreign-exporter-importer-2026.html", "IEC, GST and customs"),
             ("gst-on-ocean-freight-india-import-cif-fob-reverse-charge-mohit-minerals-export-freight-igst-freight-forwarder-2026.html", "GST on ocean freight")],
    cta_h="Shipping goods or running a courier business?", cta_b=C,
    keywords="gst on courier, gst on courier charges in invoice, gst on courier services outside india, gst on courier in india, gst rate on courier services, sac 996812 gst, delivery charges gst sales invoice, composite supply delivery charges, courier import igst, courier franchise gst",
    desc="GST on courier services in India: 18% (SAC 996812), unchanged by GST 2.0; seller's courier charges on sales invoices take the goods' rate; credit for businesses; international courier and courier imports; e-commerce shipping fees.",
    howto={"name": "How to handle GST on courier", "description": "Classify, bill, credit, cross-border.", "steps": [
        {"name": "Classify the service", "text": "Courier service at 18%, or goods transport under its own entry."},
        {"name": "Bill delivery correctly", "text": "Sellers include delivery charges in the goods' value at the goods' rate."},
        {"name": "Claim credit", "text": "Claim GST paid to couriers on business shipments."},
        {"name": "Review cross-border shipments", "text": "Check place of supply, LUT or IGST for exports, and IGST credit on imports."}]})]

for p in PAGES:
    html = page(slug=p["slug"], title=p["title"], description=p["desc"], keywords=p["keywords"], hero_kicker=p["kicker"],
                hero_title_html=f'{p["title"]}, <em>{p["em"]}</em>', hero_lead=p["lead"], sections=p["sections"], faqs=p["faqs"],
                related=[(h, "Related", t) for h, t in p["related"]], cta_headline=p["cta_h"], cta_body=p["cta_b"], howto=p["howto"])
    write_page(p["slug"], html)
print("Batch OL complete")
