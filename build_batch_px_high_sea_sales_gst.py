# -*- coding: utf-8 -*-
"""Batch PX (30 Nov 2026): High sea sales under GST - a high sea sale is the transfer of title to imported goods by endorsing the
shipping documents after dispatch from the foreign port and before the goods are cleared at the Indian customs frontier; CBEC Circular
33/2017-Customs (1 August 2017) clarified that IGST on high sea sale transactions, one or many, is levied and collected only once, at
customs clearance, from the final buyer who files the bill of entry, on the value including the high sea sale premium; the CGST
(Amendment) Act, 2018 added entries to Schedule III from 1 February 2019 treating supply of goods by the consignee to another person
after dispatch and before clearance for home consumption (high sea sales), and supply of warehoused goods before clearance, as neither
supply of goods nor services (sources cite paragraph 8 - exact clause numbering varies; advance rulings call them non-taxable); the
final buyer claims input tax credit of IGST on the bill of entry; the seller's reporting as a non-GST / non-taxable outward supply in
returns and the question of reversing common input credit are areas needing care (credit reversal for warehoused-goods sales was
addressed by the 2023 amendment; position for high sea sales debated - take advice); documents: high sea sale agreement, endorsed bill
of lading, invoice, bill of entry in the buyer's name.
Demand: sweep ac321 (30 Nov 2026), all 7 markets: 'high sea sales gst circular', 'high sea sales in gstr 1', 'high sea sales in gst
return', 'high sea sales in gstr 9' (coverage 0.40). No high sea sales page on the site. Importers, traders and indenting agents need
advice. User steer 26 Nov 2026.
Facts (verified by web search 30 Nov 2026 - Business Standard (August 2017) on IGST on high sea sales levied only at customs
clearance, CBEC Circular 33/2017-Customs via Chemexcil / Council for Leather Exports, Lakshmikumaran and Sridharan on high sea sales
not liable to IGST, ClearTax, IndiaFilings, Taxscan, Taxguru, TaxTMI, StudyCafe, ELP article on goods not in India). Return table
numbers and portal paths are not quoted; no prices or fees. advisory_lib.contact() is not used."""
import advisory_lib as A
from advisory_lib import ul, table, call_box, sources
from build_lib import page, write_page

A.UPDATED = "Last updated: 30 November 2026."
SLUG = "high-sea-sales-under-gst-india-igst-only-at-customs-circular-33-2017-schedule-iii-non-supply-final-buyer-itc-reporting-gstr-1-gstr-9-2026"

C = ("WhatsApp +91 78018 87130 or email info@bharatquantumprospera.com with whether you sell or buy on high seas, a sample high sea "
     "sale agreement and invoice, the bill of lading endorsement, the bill of entry, how you report these sales in returns today, "
     "and any credit reversal question. Or book a call directly.")
PAGES = [dict(
    slug=SLUG,
    title="High Sea Sales Under GST (2026): IGST Only at Customs, Circular 33/2017, Schedule III Non-Supply, Final Buyer's Credit and Return Reporting",
    em="taxed once, at customs, in the final buyer's hands.",
    kicker="/ Importers, traders and indenting agents &middot; GST on imports &middot; Updated 2026-11-30",
    lead=("<strong>A high sea sale transfers title to imported goods by endorsing the shipping documents before the goods are cleared at Indian customs. "
          "IGST on high sea sales, whether one sale or a chain, is collected only once - at customs clearance, from the final buyer who files the bill of entry, on a value that includes the high sea sale premium (Circular 33/2017-Customs). "
          "Since 1 February 2019, Schedule III treats such sales as neither a supply of goods nor services, so the seller charges no GST; the final buyer claims credit of the IGST paid at customs.</strong>"),
    sections=[
        ("/ How high sea sales are taxed", "Who pays, when and on what.",
         table(["Point", "Position"], [
             ["What it is", "Sale of imported goods after dispatch from the foreign port and before clearance at Indian customs, by endorsing documents"],
             ["GST on the high sea sale itself", "None - treated as neither supply of goods nor services under Schedule III from 1 February 2019"],
             ["When IGST is paid", "Once, at customs clearance (Circular 33/2017-Customs)"],
             ["Who pays", "The final buyer who files the bill of entry"],
             ["Value for IGST", "Includes the high sea sale premium in the chain"],
             ["Credit", "Final buyer claims IGST on the bill of entry as input tax credit"]])
         + ul("<strong>Warehoused goods:</strong> sale of goods in a customs bonded warehouse before clearance for home consumption is treated the same way under Schedule III.",
              "<strong>Customs duties:</strong> basic customs duty and the surcharge are paid by the final buyer at clearance and are not creditable - see the IGST on imports page.")),
        ("/ Practical points", "Documents, reporting and credit.",
         ul("<strong>Documents:</strong> high sea sale agreement, invoice, endorsed bill of lading and the bill of entry in the final buyer's name - keep them together.",
            "<strong>Seller's returns:</strong> report the sale as a non-GST / non-taxable outward supply as per current return guidance; do not charge GST on the invoice.",
            "<strong>Credit reversal:</strong> whether the seller must reverse common input credit for high sea sales has been debated - the 2023 amendment addressed warehoused-goods sales; take advice for high sea sales.",
            "<strong>Annual return:</strong> keep high sea sales consistent between monthly returns and the annual return.",
            "<strong>Transfer pricing and customs valuation:</strong> related-party chains need valuation support at customs.",
            "<strong>Indenting agents:</strong> commission earned by agents is a separate taxable service.")
         + call_box("High sea sales help", ["Structuring high sea sale chains",
                                           "Return reporting for sellers",
                                           "Credit reversal review",
                                           "Bill of entry and buyer credit",
                                           "Customs valuation support"],
                    "Role, agreement, invoice, endorsement, bill of entry, reporting.")
         + sources("CGST Act, 2017, Schedule III as amended by the CGST (Amendment) Act, 2018 (from 1 February 2019); CBEC Circular 33/2017-Customs (1 August 2017); Business Standard (August 2017); Lakshmikumaran and Sridharan, ClearTax, IndiaFilings, Taxscan, Taxguru, TaxTMI, StudyCafe and ELP notes; site IGST on imports and export LUT pages.")),
    ],
    faqs=[("Is GST payable on high sea sales?", "Not on the high sea sale itself. Since 1 February 2019 it is treated as neither a supply of goods nor services. IGST is collected once at customs clearance from the final buyer."),
          ("Who pays IGST in a high sea sale?", "The final buyer who files the bill of entry, on a value that includes the high sea sale premium (Circular 33/2017-Customs)."),
          ("Can the buyer claim credit on a high sea purchase?", "Yes. The final buyer claims the IGST paid on the bill of entry as input tax credit, subject to the usual conditions."),
          ("How should high sea sales be shown in GST returns?", "The seller reports them as non-GST / non-taxable outward supplies as per current return guidance, consistently in monthly and annual returns."),
          ("Does the seller have to reverse input credit for high sea sales?", "This has been debated. The 2023 amendment addressed sales of warehoused goods; for high sea sales take advice on your facts."),
          ("What should I send to start?", "WhatsApp +91 78018 87130 or email info@bharatquantumprospera.com with your role, agreement, invoice, endorsement, bill of entry and current reporting. Or book a call directly.")],
    related=[("igst-on-import-of-goods-india-calculation-assessable-value-bcd-social-welfare-surcharge-can-i-claim-gst-credit-on-imports-bill-of-entry-2026.html", "IGST on import of goods"),
             ("is-lut-mandatory-for-export-of-goods-gst-rfd-11-rule-96a-export-without-igst-vs-igst-refund-3-months-sez-eligibility-2026.html", "LUT for export of goods"),
             ("deemed-exports-under-gst-notification-48-2017-refund-advance-authorisation-eou-epcg-0-1-percent-merchant-export-2026.html", "Deemed exports"),
             ("gst-on-commission-agents-india-insurance-agent-lic-rcm-mutual-fund-distributor-18-percent-agriculture-commission-section-24-2026.html", "GST on commission agents")],
    cta_h="Buying or selling on high seas?", cta_b=C,
    keywords="high sea sales gst, high sea sales gst circular, high sea sales in gstr 1, high sea sales in gstr 9, high sea sales igst, circular 33/2017 customs, schedule iii high sea sales, high sea sale itc, high sea sales reporting, bonded warehouse sale gst",
    desc="High sea sales under GST: IGST collected once at customs from the final buyer on value including the high sea premium (Circular 33/2017-Customs); since 1 February 2019 a Schedule III non-supply; final buyer's credit; seller's reporting and credit reversal questions.",
    howto={"name": "How to handle a high sea sale under GST", "description": "Agree, endorse, clear, report.", "steps": [
        {"name": "Sign the agreement", "text": "High sea sale agreement and invoice before goods reach customs."},
        {"name": "Endorse the documents", "text": "Endorse the bill of lading to the buyer."},
        {"name": "Clear at customs", "text": "Final buyer files the bill of entry and pays IGST on value including the premium."},
        {"name": "Report and claim", "text": "Seller reports a non-GST supply; buyer claims IGST credit."}]})]

for p in PAGES:
    html = page(slug=p["slug"], title=p["title"], description=p["desc"], keywords=p["keywords"], hero_kicker=p["kicker"],
                hero_title_html=f'{p["title"]}, <em>{p["em"]}</em>', hero_lead=p["lead"], sections=p["sections"], faqs=p["faqs"],
                related=[(h, "Related", t) for h, t in p["related"]], cta_headline=p["cta_h"], cta_body=p["cta_b"], howto=p["howto"])
    write_page(p["slug"], html)
print("Batch PX complete")
