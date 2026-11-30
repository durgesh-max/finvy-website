# -*- coding: utf-8 -*-
"""Batch PW (30 Nov 2026): IGST on import of goods and claiming GST credit on imports - imports are inter-state supplies; IGST is
levied by customs under the Customs Tariff Act at the GST rate for the same goods; calculation: assessable value (CIF in rupees) ->
basic customs duty (BCD) on assessable value -> social welfare surcharge (SWS) at 10% of BCD (where applicable) -> IGST on assessable
value + BCD + SWS (worked example: 1,00,000 + 10% BCD 10,000 + SWS 1,000 = 1,11,000; IGST at 18% = 19,980); IGST paid on the bill of
entry is available as input tax credit to a registered importer using the goods in business (bill of entry is the document; import
data flows from customs to the GST credit statement); BCD, SWS, anti-dumping and safeguard duties are not creditable and form part of
cost; credit subject to the usual conditions and time limit; compensation cess no longer applies to most goods after GST 2.0 (22
September 2025); unregistered importers and personal imports cannot claim credit; high sea sales and bonded warehouse cases have
special rules (not detailed). Budget 2026 customs slab changes reported as planned - not asserted.
Demand: sweep ac321 (30 Nov 2026), all 7 markets: 'igst on import of goods calculation', 'igst on import of goods rate', 'igst on
import of goods section', 'can i claim gst on imported goods' (coverage 0.50). No import GST page on the site (only export, deemed
export and customs-adjacent pages). Importers, traders and manufacturers need advice. User steer 26 Nov 2026.
Facts (verified by web search 30 Nov 2026 - Cashfree on GST on imports, IndiaFilings on GST on imported goods, Busy on customs and
IGST, EximPe on customs duty and assessable value, BankBazaar customs duty guide, Commenda, DMI Finance, ICMAI CCIT slides). The
worked example uses illustrative tax figures, not prices or fees; GST credit statement table names and portal paths are not quoted.
advisory_lib.contact() is not used."""
import advisory_lib as A
from advisory_lib import ul, table, call_box, sources
from build_lib import page, write_page

A.UPDATED = "Last updated: 30 November 2026."
SLUG = "igst-on-import-of-goods-india-calculation-assessable-value-bcd-social-welfare-surcharge-can-i-claim-gst-credit-on-imports-bill-of-entry-2026"

C = ("WhatsApp +91 78018 87130 or email info@bharatquantumprospera.com with what you import (goods and HSN codes), sample bills of "
     "entry, your GST registration, how the goods are used (resale, manufacturing, capital goods), and any credit mismatch you "
     "see. Or book a call directly.")
PAGES = [dict(
    slug=SLUG,
    title="IGST on Import of Goods in India (2026): How It Is Calculated, Assessable Value, Customs Duty and Surcharge, and Whether You Can Claim GST Credit on Imports",
    em="IGST on imports is creditable - customs duty is not.",
    kicker="/ Importers, traders and manufacturers &middot; GST on imports &middot; Updated 2026-11-30",
    lead=("<strong>Imports of goods attract IGST, collected by customs at the same rate as GST on those goods, calculated on the assessable value plus basic customs duty and the social welfare surcharge. "
          "A registered importer using the goods in business can claim the IGST paid on the bill of entry as input tax credit. "
          "Basic customs duty, the surcharge and anti-dumping or safeguard duties are not creditable - they become part of the cost of the goods.</strong>"),
    sections=[
        ("/ How IGST on imports is calculated", "Step by step, with an example.",
         table(["Step", "Example"], [
             ["1. Assessable value (CIF value in rupees)", "1,00,000"],
             ["2. Basic customs duty (say 10%)", "10,000"],
             ["3. Social welfare surcharge (10% of BCD, where applicable)", "1,000"],
             ["4. Value for IGST (1 + 2 + 3)", "1,11,000"],
             ["5. IGST at the GST rate (say 18%)", "19,980"],
             ["Creditable", "IGST of 19,980 for a registered importer; BCD and surcharge are cost"]])
         + ul("<strong>IGST rate:</strong> the same as the GST rate on the same goods supplied within India; compensation cess no longer applies to most goods after GST 2.0.",
              "<strong>Customs duty rates:</strong> BCD and any exemption depend on the tariff entry and notifications - check the HSN and any trade agreement benefit.")),
        ("/ Claiming GST credit on imports", "Conditions and common issues.",
         ul("<strong>Document:</strong> the bill of entry is the document for credit; import data flows from customs to your GST credit statement - match each bill of entry.",
            "<strong>GSTIN on the bill of entry:</strong> the importer's correct GSTIN must be on the bill of entry, or the credit will not reflect.",
            "<strong>Use in business:</strong> credit is available only for goods used in taxable business; blocked items stay blocked.",
            "<strong>Time limit:</strong> claim credit within the GST time limit for the financial year.",
            "<strong>Unregistered or personal imports:</strong> no credit - IGST is a cost.",
            "<strong>Special cases:</strong> high sea sales, bonded warehouses, SEZ and advance authorisation imports have their own rules - take advice.")
         + call_box("Import GST help", ["IGST and duty computation review",
                                        "Credit matching for bills of entry",
                                        "Fixing GSTIN and data mismatches",
                                        "Duty exemption and scheme review",
                                        "High sea sales and warehouse cases"],
                    "Goods and HSN, bills of entry, GSTIN, use of goods, mismatches.")
         + sources("Customs Act, 1962; Customs Tariff Act, 1975; IGST Act, 2017; Cashfree, IndiaFilings, Busy, EximPe, BankBazaar, Commenda, DMI Finance and ICMAI notes; site export business, deemed exports, GST 2.0 rates and GST refund pages.")),
    ],
    faqs=[("How is IGST on import of goods calculated?", "IGST is charged on the assessable value (CIF value in rupees) plus basic customs duty plus the social welfare surcharge, at the GST rate for those goods."),
          ("Can I claim GST credit on imported goods?", "Yes, a registered importer can claim the IGST paid on the bill of entry as input tax credit for goods used in taxable business. Basic customs duty and the surcharge are not creditable."),
          ("What is the IGST rate on imports?", "The same as the GST rate on the same goods supplied within India."),
          ("Why is my import IGST not showing in my credit statement?", "Common causes are a wrong or missing GSTIN on the bill of entry or a data mismatch from customs. Check each bill of entry and get it corrected."),
          ("Is customs duty part of the cost of goods?", "Yes. Basic customs duty, the social welfare surcharge, anti-dumping and safeguard duties are not creditable and form part of the cost."),
          ("What should I send to start?", "WhatsApp +91 78018 87130 or email info@bharatquantumprospera.com with goods and HSN codes, bills of entry, GSTIN, use of goods and any mismatch. Or book a call directly.")],
    related=[("how-to-start-export-business-india-iec-gst-lut-rcmc-ad-code-documents-payment-realisation-2026.html", "How to start an export business"),
             ("deemed-exports-under-gst-notification-48-2017-refund-advance-authorisation-eou-epcg-0-1-percent-merchant-export-2026.html", "Deemed exports, EPCG and advance authorisation"),
             ("gst-2-0-new-gst-rates-22-september-2025-5-18-40-percent-cars-cement-medicines-insurance-gym-what-changed-for-businesses-2026.html", "GST 2.0 new rates"),
             ("is-lut-mandatory-for-export-of-goods-gst-rfd-11-rule-96a-export-without-igst-vs-igst-refund-3-months-sez-eligibility-2026.html", "LUT for export of goods")],
    cta_h="Importing goods?", cta_b=C,
    keywords="igst on import of goods, igst on import of goods calculation, igst on import of goods rate, can i claim gst on imported goods, gst credit on imports, customs duty calculation india, social welfare surcharge, assessable value customs, bill of entry itc, import gst mismatch",
    desc="IGST on import of goods in India: charged on assessable value plus basic customs duty and social welfare surcharge, at the GST rate; registered importers claim IGST on the bill of entry as credit; customs duty and surcharge are cost; fixing credit mismatches.",
    howto={"name": "How to handle IGST on imports", "description": "Compute, pay, match, claim.", "steps": [
        {"name": "Compute the duty", "text": "Assessable value, basic customs duty, surcharge, then IGST at the GST rate."},
        {"name": "Check the bill of entry", "text": "Correct GSTIN and values on each bill of entry."},
        {"name": "Match the credit", "text": "Match bills of entry with the GST credit statement."},
        {"name": "Claim within time", "text": "Claim IGST credit for business use within the GST time limit."}]})]

for p in PAGES:
    html = page(slug=p["slug"], title=p["title"], description=p["desc"], keywords=p["keywords"], hero_kicker=p["kicker"],
                hero_title_html=f'{p["title"]}, <em>{p["em"]}</em>', hero_lead=p["lead"], sections=p["sections"], faqs=p["faqs"],
                related=[(h, "Related", t) for h, t in p["related"]], cta_headline=p["cta_h"], cta_body=p["cta_b"], howto=p["howto"])
    write_page(p["slug"], html)
print("Batch PW complete")
