# -*- coding: utf-8 -*-
"""Batch PV (30 Nov 2026): Is LUT mandatory for export of goods under GST - exports are zero-rated; an exporter can either (a) export
without paying IGST under a Letter of Undertaking (LUT) or bond in Form GST RFD-11 and claim refund of unutilised input credit, or (b)
pay IGST and claim refund of the IGST paid; so an LUT is not compulsory to export, but it is required to export without paying IGST
(rule 96A); eligibility - registered persons other than those prosecuted for tax evasion of 2.5 crore or more (who must give a bond);
LUT is valid for one financial year and must be filed for each year before the first export without tax; conditions - goods must be
exported within three months of the invoice date (or extended period) and services payment received in convertible foreign exchange
within one year (or extended period), otherwise the IGST must be paid with interest (18% under section 50); supplies to SEZ units /
developers are also zero-rated and can be made under LUT; deemed exports (EOU, advance authorisation, merchant exporter at 0.1%) are
different - not zero-rated under LUT; documents - shipping bill, export invoice with LUT reference, bank realisation for services.
Demand: sweep ac320 (30 Nov 2026), all 7 markets: 'is lut mandatory for export of goods' (coverage 0.50). Site has export of services
LUT, exporter refund, starting an export business and deemed exports pages, but no goods-focused LUT page answering the 'mandatory?'
question. Goods exporters and SEZ suppliers need advice. User steer 26 Nov 2026.
Facts (verified by web search 30 Nov 2026 - GST portal tutorial FAQ on filing LUT (RFD-11), Tally Solutions on LUT meaning /
eligibility / annual filing, Taxscan on LUT filing and errors, ClearTax on LUT and rule 96 vs rule 89 refunds, IndiaFilings, Taxguru,
ICMAI CCIT presentations, Delhi trade tax note). The 2.5 crore prosecution threshold, three-month / one-year periods and 18% interest
are statutory figures (kept under the user's 27 Nov rule); no government fees, no portal menu paths. advisory_lib.contact() is not used."""
import advisory_lib as A
from advisory_lib import ul, table, call_box, sources
from build_lib import page, write_page

A.UPDATED = "Last updated: 30 November 2026."
SLUG = "is-lut-mandatory-for-export-of-goods-gst-rfd-11-rule-96a-export-without-igst-vs-igst-refund-3-months-sez-eligibility-2026"

C = ("WhatsApp +91 78018 87130 or email info@bharatquantumprospera.com with what you export (goods, services or SEZ supplies), "
     "whether you have filed an LUT this financial year, how you invoice exports today, any shipments delayed beyond three months, "
     "and your refund position. Or book a call directly.")
PAGES = [dict(
    slug=SLUG,
    title="Is LUT Mandatory for Export of Goods? (2026): GST RFD-11, Export Without IGST vs IGST Refund Route, the Three-Month Rule and SEZ Supplies",
    em="not compulsory to export - but compulsory to export without paying IGST.",
    kicker="/ Goods exporters, merchant exporters and SEZ suppliers &middot; GST on exports &middot; Updated 2026-11-30",
    lead=("<strong>Exports are zero-rated under GST, and there are two routes: export without paying IGST under a Letter of Undertaking (LUT) in Form RFD-11 and claim a refund of input credit, or pay IGST and claim that IGST back. "
          "So an LUT is not compulsory to export - but it is required if you want to export without paying IGST. "
          "It is valid for one financial year, and goods must be exported within three months of the invoice, or IGST becomes payable with interest.</strong>"),
    sections=[
        ("/ The two routes and the rules", "LUT or IGST refund.",
         table(["Point", "Position"], [
             ["Route 1 - under LUT", "Export without IGST; claim refund of unutilised input credit"],
             ["Route 2 - with IGST", "Pay IGST on export; claim refund of the IGST paid"],
             ["Who can file an LUT", "Registered persons, except those prosecuted for tax evasion of 2.5 crore or more (they furnish a bond)"],
             ["Validity", "One financial year - file again for each year before the first export without tax"],
             ["Goods condition", "Export within three months of the invoice date (or extended period), else pay IGST with interest at 18%"],
             ["Services condition", "Payment in convertible foreign exchange within one year (or extended period), else pay IGST with interest"],
             ["SEZ supplies", "Zero-rated; can be made under LUT"]])
         + ul("<strong>Deemed exports differ:</strong> supplies to EOUs, against advance authorisation or to merchant exporters at the concessional rate are not zero-rated exports under LUT - see the deemed exports page.",
              "<strong>Invoice:</strong> export invoices under LUT should carry the supply-meant-for-export-under-LUT declaration and the LUT reference.")),
        ("/ Practical points", "Choosing and running the route.",
         ul("<strong>Cash flow:</strong> the LUT route avoids blocking cash in IGST; the IGST route can suit exporters who mainly have accumulated credit and want automated refunds through shipping bills.",
            "<strong>File early:</strong> file the LUT at the start of each financial year, before the first export - exports made before filing must follow the IGST route.",
            "<strong>Track the three months:</strong> monitor shipments against invoice dates; seek extension where shipment is genuinely delayed.",
            "<strong>Refund documents:</strong> shipping bills, export general manifest, bank realisation and invoice data must match for refunds.",
            "<strong>Merchant exporters:</strong> buying at the concessional rate and exporting has its own conditions and timelines.",
            "<strong>Services exporters:</strong> see the export of services LUT page for invoicing and foreign exchange receipt rules.")
         + call_box("Export GST help", ["LUT filing for the year",
                                        "Choosing LUT vs IGST route",
                                        "Three-month and realisation tracking",
                                        "Export refund claims",
                                        "SEZ and deemed export review"],
                    "What you export, LUT status, invoicing, delays, refunds.")
         + sources("CGST Rules 89 and 96A; IGST Act section 16; CGST Act section 50; GST portal FAQ on filing LUT (RFD-11); Tally Solutions, Taxscan, ClearTax, IndiaFilings, Taxguru and ICMAI notes; site export of services LUT, exporter refund, export business and deemed exports pages.")),
    ],
    faqs=[("Is LUT mandatory for export of goods?", "Not to export. Exports are zero-rated and can also be made by paying IGST and claiming a refund. But an LUT in Form RFD-11 is required if you want to export without paying IGST."),
          ("Who can file an LUT under GST?", "Any registered person, except those prosecuted for tax evasion of 2.5 crore or more, who must furnish a bond instead."),
          ("How long is an LUT valid?", "For one financial year. File a fresh LUT for each year before making exports without paying IGST."),
          ("What happens if goods are not exported within three months?", "The IGST on the supply becomes payable with interest at 18%, unless the period is extended."),
          ("Can supplies to an SEZ be made under LUT?", "Yes. Supplies to SEZ units and developers are zero-rated and can be made under LUT."),
          ("What should I send to start?", "WhatsApp +91 78018 87130 or email info@bharatquantumprospera.com with what you export, LUT status, invoicing, any delays and your refund position. Or book a call directly.")],
    related=[("gst-on-export-of-services-lut-without-lut-invoice-format-refund-freelancer-startup-2026.html", "GST on export of services and LUT"),
             ("gst-refund-for-exporters-igst-paid-or-lut-unused-itc-rfd-01-shipping-bill-time-limit-documents-2026.html", "GST refund for exporters"),
             ("how-to-start-export-business-india-iec-gst-lut-rcmc-ad-code-documents-payment-realisation-2026.html", "How to start an export business"),
             ("deemed-exports-under-gst-notification-48-2017-refund-advance-authorisation-eou-epcg-0-1-percent-merchant-export-2026.html", "Deemed exports under GST")],
    cta_h="Exporting goods?", cta_b=C,
    keywords="is lut mandatory for export of goods, lut for export of goods, gst lut rfd-11, export without payment of igst, lut vs igst refund, rule 96a, lut validity financial year, export within three months gst, lut eligibility 2.5 crore, sez supply under lut",
    desc="Is LUT mandatory for export of goods? Not to export - IGST can be paid and refunded - but an LUT in RFD-11 is required to export without IGST; valid one financial year; goods within three months of invoice or IGST with 18% interest; SEZ supplies under LUT.",
    howto={"name": "How to export goods without paying IGST", "description": "File, invoice, ship, refund.", "steps": [
        {"name": "File the LUT", "text": "File RFD-11 for the financial year before the first export."},
        {"name": "Invoice under LUT", "text": "Mention export under LUT and the LUT reference on the invoice."},
        {"name": "Ship within three months", "text": "Export within three months of the invoice date or seek extension."},
        {"name": "Claim the refund", "text": "Claim refund of unutilised input credit with matching export documents."}]})]

for p in PAGES:
    html = page(slug=p["slug"], title=p["title"], description=p["desc"], keywords=p["keywords"], hero_kicker=p["kicker"],
                hero_title_html=f'{p["title"]}, <em>{p["em"]}</em>', hero_lead=p["lead"], sections=p["sections"], faqs=p["faqs"],
                related=[(h, "Related", t) for h, t in p["related"]], cta_headline=p["cta_h"], cta_body=p["cta_b"], howto=p["howto"])
    write_page(p["slug"], html)
print("Batch PV complete")
