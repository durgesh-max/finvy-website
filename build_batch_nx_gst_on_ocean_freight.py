# -*- coding: utf-8 -*-
"""Batch NX (29 Nov 2026): GST on ocean freight in India - imports on CIF terms (Supreme Court in Mohit Minerals, 19 May 2022,
held that IGST under reverse charge on ocean freight paid by the foreign seller to a foreign shipping line cannot be levied, as it
is part of the composite supply of goods; the reverse charge entry was removed with effect from 1 October 2023); imports on FOB
terms where the Indian importer contracts the freight; export ocean freight (exemption lapsed 30 September 2022, so Indian shipping
lines and forwarders billing exporters charge IGST since 1 October 2022, with place of supply under the proviso to section 12(8));
freight forwarders as principal vs agent; multimodal transport rates from 22 September 2025.
Demand: sweep ac304 (29 Nov 2026), all 7 markets: 'gst on ocean freight charges', 'is gst applicable on ocean freight' (coverage
0.25), 'gst on ocean freight', 'gst rate on ocean freight import' (0.33-0.40). No ocean freight page on the site. Importers,
exporters, freight forwarders and shipping agents need advice. User steer 26 Nov 2026.
Facts (verified by web search 29 Nov 2026 - KPMG flash news and BDO on Mohit Minerals, ClearTax and Tally on GST on ocean freight,
MANSA statement via Hellenic Shipping News on the exemption from 1 October 2023, Ocean Network Express advisory and Maritime Gateway /
TaxGuru on export freight from 1 October 2022, Thomson Reuters on GST 2.0 multimodal rates): SC 19 May 2022 struck down reverse
charge IGST on ocean freight in CIF imports (composite supply); reverse charge on CIF ocean freight removed from 1 October 2023;
export freight exemption ran to 30 September 2022 and was not extended - invoices from 1 October 2022 carry IGST, invoice date
controls; proviso to section 12(8) IGST Act treats place of supply as the foreign destination, levied as inter-state; multimodal
transport without an air leg 5% with credit restricted, with an air leg 18% with full credit, from 22 September 2025. The rate on
transport of goods by vessel after GST 2.0 is NOT quoted (sources conflict). Intermediary rule (section 13(8)(b)) omitted from 30
March 2026 - not relied on. No prices or fees, no portal menu paths. advisory_lib.contact() is not used."""
import advisory_lib as A
from advisory_lib import ul, table, call_box, sources
from build_lib import page, write_page

A.UPDATED = "Last updated: 29 November 2026."
SLUG = "gst-on-ocean-freight-india-import-cif-fob-reverse-charge-mohit-minerals-export-freight-igst-freight-forwarder-2026"

C = ("WhatsApp +91 78018 87130 or email info@bharatquantumprospera.com with whether you import, export or provide freight "
     "services, the Incoterms you use (CIF, FOB or others), who contracts and pays the shipping line, how your forwarder bills "
     "you, and your GST registration. Or book a call directly.")
PAGES = [dict(
    slug=SLUG,
    title="GST on Ocean Freight in India (2026): Imports on CIF and FOB Terms, Reverse Charge After Mohit Minerals, Export Freight IGST, and Freight Forwarders",
    em="the Incoterm and who pays the shipping line decide the answer.",
    kicker="/ Importers, exporters, freight forwarders and shipping agents &middot; GST on international freight &middot; Updated 2026-11-29",
    lead=("<strong>For imports on CIF terms, Indian importers no longer pay IGST under reverse charge on ocean freight: the Supreme Court held in Mohit Minerals (May 2022) that the freight is part of the composite supply of goods already taxed at customs, and the reverse charge entry was removed from 1 October 2023. "
          "Where the Indian importer contracts and pays a foreign shipping line itself, as on FOB terms, the freight is a service received from abroad and needs separate review. "
          "For exports, the exemption on ocean freight lapsed on 30 September 2022, so Indian shipping lines and forwarders billing Indian exporters charge IGST on invoices issued from 1 October 2022.</strong>"),
    sections=[
        ("/ Ocean freight by situation", "Imports, exports and who bills whom.",
         table(["Situation", "GST position"], [
             ["Import on CIF terms - foreign seller pays a foreign shipping line", "No IGST under reverse charge (Mohit Minerals, May 2022; entry removed from 1 October 2023)"],
             ["Import on FOB terms - Indian importer contracts a foreign shipping line", "Service received from outside India - reverse charge position to be reviewed on the contract"],
             ["Export freight billed to an Indian exporter by an Indian shipping line or forwarder", "IGST charged since 1 October 2022 (exemption lapsed 30 September 2022)"],
             ["Place of supply for transport to a destination outside India", "Foreign destination under the proviso to section 12(8) - levied as inter-state"],
             ["Multimodal transport without an air leg (from 22 September 2025)", "5% with credit restricted"],
             ["Multimodal transport with an air leg (from 22 September 2025)", "18% with full credit"]])
         + ul("<strong>Invoice date matters:</strong> for export freight, invoices issued on or after 1 October 2022 attract IGST even if the goods moved earlier.",
              "<strong>Rate on vessel freight:</strong> check the current rate entry for transport of goods by vessel after the September 2025 changes before invoicing - we do not quote it here.")),
        ("/ Practical points for importers, exporters and forwarders", "What to review.",
         ul("<strong>Importers with old demands:</strong> reverse charge IGST paid or demanded on CIF ocean freight before the change may be refundable or contestable in light of Mohit Minerals - check time limits.",
            "<strong>Incoterms drive tax:</strong> moving from CIF to FOB (or the reverse) changes who contracts the freight and therefore the GST treatment - align contracts, invoices and customs valuation.",
            "<strong>Freight forwarders - principal or agent:</strong> a forwarder that buys space and resells it as principal charges GST on its full value; one acting as a pure agent recovering actual costs charges GST on its service fee only - document the role.",
            "<strong>Credit for exporters:</strong> IGST charged on export freight is generally available as input tax credit to a registered exporter using it for zero-rated supplies, and may feed into refund claims.",
            "<strong>Local charges:</strong> terminal handling, documentation and other port charges billed in India are taxed separately from the freight itself.",
            "<strong>Reconcile with customs:</strong> freight included in the CIF value for customs duty should match the contract and the freight documents.")
         + call_box("GST on international freight", ["CIF vs FOB freight review",
                                                     "Old reverse charge demands on ocean freight",
                                                     "Export freight IGST and credit",
                                                     "Forwarder principal vs agent billing",
                                                     "Refunds for exporters"],
                    "Role, Incoterms, who pays the shipping line, forwarder billing, registration.")
         + sources("Union of India v. Mohit Minerals Pvt. Ltd. (Supreme Court, 19 May 2022); IGST rate notifications effective 1 October 2023 on ocean freight and the expiry of the export freight exemption on 30 September 2022; IGST Act, 2017 (section 12(8) proviso); rate changes effective 22 September 2025 for multimodal transport; KPMG, BDO, ClearTax, Tally, TaxGuru and Maritime Gateway notes; site export of services, exporter refund and reverse charge pages.")),
    ],
    faqs=[("Is GST applicable on ocean freight for imports?", "For imports on CIF terms, where the foreign seller pays the foreign shipping line, no IGST is payable under reverse charge: the Supreme Court held in Mohit Minerals (May 2022) that the freight is part of the composite supply of goods, and the reverse charge entry was removed from 1 October 2023."),
          ("What about imports on FOB terms?", "Where the Indian importer contracts and pays a foreign shipping line, the freight is a service received from outside India and its reverse charge treatment should be reviewed on the contract terms."),
          ("Is GST charged on ocean freight for exports?", "Yes. The exemption on export ocean freight lapsed on 30 September 2022, so Indian shipping lines and forwarders billing Indian exporters charge IGST on invoices issued from 1 October 2022. Place of supply is the foreign destination under the proviso to section 12(8)."),
          ("Can an exporter claim credit for GST on ocean freight?", "Generally yes, a registered exporter can claim input tax credit on IGST charged on export freight used for zero-rated supplies, subject to the usual conditions, and it may support refund claims."),
          ("How does a freight forwarder charge GST?", "A forwarder buying space and reselling it as principal charges GST on the full value; one acting as a pure agent recovering actual costs charges GST only on its own service fee. The contract and invoices should reflect the role."),
          ("What should I send to start?", "WhatsApp +91 78018 87130 or email info@bharatquantumprospera.com with your role, Incoterms, who pays the shipping line, how your forwarder bills you and your GST registration. Or book a call directly.")],
    related=[("india-iec-gst-customs-foreign-exporter-importer-2026.html", "IEC, GST and customs for importers and exporters"),
             ("gst-refund-for-exporters-igst-paid-or-lut-unused-itc-rfd-01-shipping-bill-time-limit-documents-2026.html", "GST refund for exporters"),
             ("gst-reverse-charge-import-of-services-india-rcm-self-invoice-itc-2026.html", "GST reverse charge on imports of services"),
             ("how-to-start-export-business-india-iec-gst-lut-rcmc-ad-code-documents-payment-realisation-2026.html", "Starting an export business")],
    cta_h="Importing or exporting by sea?", cta_b=C,
    keywords="gst on ocean freight, is gst applicable on ocean freight, gst on ocean freight charges, gst rate on ocean freight import, ocean freight reverse charge cif, mohit minerals ocean freight, gst on export ocean freight, ocean freight fob gst, freight forwarder gst, section 12(8) proviso",
    desc="GST on ocean freight in India: no reverse charge IGST on CIF import freight (Mohit Minerals, May 2022; entry removed from 1 October 2023); FOB imports need review; export freight IGST since 1 October 2022; place of supply under section 12(8); forwarders as principal or agent.",
    howto={"name": "How to check GST on ocean freight", "description": "Incoterm, payer, direction, billing.", "steps": [
        {"name": "Check the Incoterm", "text": "CIF imports: no reverse charge; FOB imports: review the freight contract."},
        {"name": "Check who pays", "text": "Identify who contracts and pays the shipping line."},
        {"name": "Check direction", "text": "Export freight billed in India carries IGST since 1 October 2022."},
        {"name": "Check forwarder billing", "text": "Principal billing or pure agent recovery changes the taxable value."}]})]

for p in PAGES:
    html = page(slug=p["slug"], title=p["title"], description=p["desc"], keywords=p["keywords"], hero_kicker=p["kicker"],
                hero_title_html=f'{p["title"]}, <em>{p["em"]}</em>', hero_lead=p["lead"], sections=p["sections"], faqs=p["faqs"],
                related=[(h, "Related", t) for h, t in p["related"]], cta_headline=p["cta_h"], cta_body=p["cta_b"], howto=p["howto"])
    write_page(p["slug"], html)
print("Batch NX complete")
