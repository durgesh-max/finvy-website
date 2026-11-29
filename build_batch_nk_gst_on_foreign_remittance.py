# -*- coding: utf-8 -*-
"""Batch NK (29 Nov 2026): GST on foreign remittance in India - the three different situations people mix up: (1) GST charged by
banks and money changers on the currency conversion service (18% on a value worked out under rule 32(2)(a) of the CGST Rules -
RBI reference rate difference - or the optional slab method in rule 32(2)(b)); (2) reverse charge when a business pays a foreign
supplier for imported services; (3) zero-rated export of services when foreign money comes in - plus why TCS on LRS remittances is
not GST.
Demand: sweep ac297 (29 Nov 2026), all 7 markets: 'gst on outward remittance', 'gst on outward remittance from india', 'gst on
international remittance' (coverage 0.33), 'gst on foreign inward remittance', 'gst applicable on foreign remittance', 'gst charges
on foreign remittance', 'gst rcm on foreign remittance' (0.50). The site has separate RCM, export and TCS pages but nothing that
explains GST on remittances as such. NRIs, families, freelancers and businesses moving money across borders search this.
User steer 26 Nov 2026.
Facts (verified by web search 29 Nov 2026 - ICICI Bank, Axis Bank and Standard Chartered GST-on-forex disclosures, ClearTax,
TaxGuru, taxclue on rule 32(2)): GST at 18% applies to foreign currency exchange services; under rule 32(2)(a) the value is the
difference between the transaction rate and the RBI reference rate multiplied by the units of currency; under the optional
rule 32(2)(b) slab method (elected for a financial year) the value is 1% of the gross amount up to INR 1 lakh (minimum INR 250),
INR 1,000 plus 0.5% of the amount above INR 1 lakh up to INR 10 lakh, and INR 5,500 plus 0.1% above INR 10 lakh, with the value
capped at INR 60,000 - these are statutory valuation figures for a tax, not prices. Reverse charge on import of services and
zero-rating of exports are standard IGST rules linked to existing site pages. TCS under section 206C(1G) on LRS remittances is
an income tax collection, not GST. No bank charges or fees quoted, no portal menu paths. advisory_lib.contact() is not used."""
import advisory_lib as A
from advisory_lib import ul, table, call_box, sources
from build_lib import page, write_page

A.UPDATED = "Last updated: 29 November 2026."
SLUG = "gst-on-foreign-remittance-india-outward-inward-currency-conversion-rule-32-rcm-import-of-services-export-tcs-difference-2026"

C = ("WhatsApp +91 78018 87130 or email info@bharatquantumprospera.com with whether you are an individual, NRI, freelancer or "
     "business, the direction of the money (into or out of India), the purpose (family support, investment, payment for "
     "services, export receipts), the bank advice or invoice showing the GST, and your GST registration if any. Or book a call "
     "directly.")
PAGES = [dict(
    slug=SLUG,
    title="GST on Foreign Remittance in India (2026): GST on Currency Conversion (Rule 32), Outward and Inward Remittances, Reverse Charge on Import of Services, Export of Services and Why TCS Is Not GST",
    em="three different taxes people call 'GST on remittance'.",
    kicker="/ NRIs, families, freelancers and businesses sending or receiving money across borders &middot; GST and remittances &middot; Updated 2026-11-29",
    lead=("<strong>There is no GST on the money you send or receive itself. "
          "What attracts GST is the bank's currency conversion service: 18% on a small deemed value - either the gap between the transaction rate and the RBI reference rate, or a slab value that starts at 1% of the amount (minimum INR 250) and is capped at INR 60,000. "
          "Separately, a business paying a foreign supplier for services usually pays GST under reverse charge, while foreign money received for exported services is zero-rated. "
          "The tax collected at source on LRS remittances is income tax, not GST.</strong>"),
    sections=[
        ("/ GST on currency conversion by banks", "Rule 32(2) of the CGST Rules.",
         table(["Method", "Value on which 18% GST is charged"], [
             ["Rule 32(2)(a) - RBI reference rate", "Difference between the transaction rate and the RBI reference rate, multiplied by the units of currency"],
             ["Rule 32(2)(b) - slab (optional, chosen for the year)", "Up to INR 1 lakh: 1% of the amount, minimum INR 250"],
             ["", "INR 1 lakh to INR 10 lakh: INR 1,000 plus 0.5% of the amount above INR 1 lakh"],
             ["", "Above INR 10 lakh: INR 5,500 plus 0.1% of the amount above INR 10 lakh, value capped at INR 60,000"]])
         + ul("<strong>Applies both ways:</strong> the conversion GST appears on outward remittances (rupees to foreign currency) and on inward remittances converted to rupees, as shown in the bank's advice.",
              "<strong>Not on the principal:</strong> the amount remitted itself is not taxed under GST; only the conversion service is.",
              "<strong>Businesses:</strong> a GST-registered business can generally claim input tax credit of this GST if the remittance is for business and the bank's invoice carries its GSTIN.")),
        ("/ Reverse charge, exports and TCS", "Don't confuse these with the bank's GST.",
         ul("<strong>Paying a foreign supplier for services:</strong> a business in India importing services generally pays IGST under reverse charge on the value of the service, issues a self-invoice and can usually claim credit - this is separate from the bank's conversion GST.",
            "<strong>Receiving money for exported services:</strong> services exported under the export conditions are zero-rated - supplied under LUT without tax, or with IGST paid and refunded; the inward remittance itself does not create a GST charge beyond the bank's conversion service.",
            "<strong>Family remittances and gifts:</strong> money sent to or received from family is not a supply, so no GST arises on the amount; only the conversion service is taxed.",
            "<strong>TCS on LRS is not GST:</strong> tax collected at source by banks on certain outward remittances under the Liberalised Remittance Scheme is an income tax collection that can be credited in your return - see the TCS page.",
            "<strong>Documents:</strong> keep the bank advice showing the conversion GST, purpose codes and, for business payments, Form 15CA / 15CB and the supplier invoice.")
         + call_box("GST and remittance questions", ["Explaining bank GST and conversion charges",
                                                     "Reverse charge on imported services",
                                                     "Export of services, LUT and refunds",
                                                     "TCS credit on LRS remittances",
                                                     "Form 15CA / 15CB for foreign payments"],
                    "Who you are, direction and purpose of the money, bank advice or invoice, GST registration.")
         + sources("CGST Rules, 2017 (rule 32(2)); IGST Act, 2017 (import of services under reverse charge, zero-rated exports); Income-tax Act provisions on TCS on LRS remittances; ICICI Bank, Axis Bank and Standard Chartered disclosures on GST on foreign exchange; ClearTax and TaxGuru explainers; site RCM, export of services, TCS and Form 15CA / 15CB pages.")),
    ],
    faqs=[("Is GST charged on foreign remittance in India?", "Not on the amount remitted. GST at 18% is charged on the bank's currency conversion service, on a deemed value - either the gap between the transaction rate and the RBI reference rate, or a slab value starting at 1% of the amount (minimum INR 250) and capped at INR 60,000."),
          ("Is GST charged on inward remittance from abroad?", "The money received is not taxed under GST. If the bank converts it into rupees, GST applies to the conversion service on the same deemed value. Payments received for exported services are zero-rated."),
          ("What is RCM on foreign remittance?", "When a business in India pays a foreign supplier for services, it usually pays IGST under reverse charge on the value of the imported service, issues a self-invoice and can generally claim credit. This is separate from the bank's GST on currency conversion."),
          ("How is GST on currency conversion calculated?", "Under rule 32(2)(b), the value is 1% of the amount up to INR 1 lakh (minimum INR 250), INR 1,000 plus 0.5% between INR 1 lakh and INR 10 lakh, and INR 5,500 plus 0.1% above INR 10 lakh, capped at INR 60,000; GST at 18% applies to that value. Banks may instead use the RBI reference rate method in rule 32(2)(a)."),
          ("Is TCS on foreign remittance the same as GST?", "No. TCS on Liberalised Remittance Scheme remittances is an income tax collected at source that can be credited against your tax liability or refunded through your return. GST is charged only on the conversion service."),
          ("What should I send to start?", "WhatsApp +91 78018 87130 or email info@bharatquantumprospera.com with who you are, the direction and purpose of the money, the bank advice or invoice and your GST registration if any. Or book a call directly.")],
    related=[("gst-reverse-charge-import-of-services-india-rcm-self-invoice-itc-2026.html", "GST reverse charge on import of services"),
             ("gst-on-export-of-services-lut-without-lut-invoice-format-refund-freelancer-startup-2026.html", "GST on export of services and LUT"),
             ("tcs-20-foreign-remittance-lrs-india-2026.html", "TCS on foreign remittance under LRS"),
             ("form-15ca-15cb-foreign-remittance-india.html", "Form 15CA and 15CB")],
    cta_h="Confused by GST on a foreign transfer?", cta_b=C,
    keywords="gst on foreign remittance, gst on outward remittance, gst on outward remittance from india, gst on inward remittance, gst on international remittance, gst charges on foreign remittance, gst rcm on foreign remittance, gst on currency conversion rule 32, gst on foreign exchange 18 percent, tcs vs gst remittance",
    desc="GST on foreign remittance in India: no GST on the amount itself; 18% GST on the bank's currency conversion value under rule 32 (RBI rate method or slabs from 1%, minimum INR 250, value cap INR 60,000); reverse charge on imported services; zero-rated exports; TCS on LRS is not GST.",
    howto={"name": "How to work out GST on a foreign remittance", "description": "Identify which tax applies.", "steps": [
        {"name": "Separate the amount from the service", "text": "The remitted amount is not taxed; the bank's conversion service is."},
        {"name": "Check the bank's method", "text": "RBI reference rate difference or the rule 32(2)(b) slabs, with 18% GST on the value."},
        {"name": "Check business payments", "text": "Imported services: reverse charge; exported services: zero-rated."},
        {"name": "Keep TCS separate", "text": "TCS on LRS is income tax, credited in your return."}]})]

for p in PAGES:
    html = page(slug=p["slug"], title=p["title"], description=p["desc"], keywords=p["keywords"], hero_kicker=p["kicker"],
                hero_title_html=f'{p["title"]}, <em>{p["em"]}</em>', hero_lead=p["lead"], sections=p["sections"], faqs=p["faqs"],
                related=[(h, "Related", t) for h, t in p["related"]], cta_headline=p["cta_h"], cta_body=p["cta_b"], howto=p["howto"])
    write_page(p["slug"], html)
print("Batch NK complete")
