# -*- coding: utf-8 -*-
"""Batch ZZZO (7 Dec 2026): Inward remittance purpose codes (P codes) for Indian freelancers, consultants and service exporters - P0802 and the
common codes, why the code matters for GST export, FIRA / FIRC and FEMA - priority sweep ac398 (7 Dec) found 'p0802 purpose code description',
'p0802 purpose code details' in all 7 markets (coverage 0.50); site has an outward S-code list but no inward P-code list (user priority: startup
advisory, FEMA; freelancers with foreign clients).
Verified / sourced (bank and payment-provider tables reproducing RBI codes): P0802 software implementation / consultancy other than those covered
in the SOFTEX form; P0803 database and data processing charges; P0806 other information services; P1004 legal services; P1005 accounting,
auditing and bookkeeping (some banks add tax consulting); P1006 business and management consultancy and public relations services; P1007
advertising and trade fair services; P1301 inward remittance from Indian non-residents towards family maintenance and savings (retail, not
business); P0103 advance receipts against export contracts to be covered later by GR/PP/SOFTEX/SDF (UBS INR factsheet; BNP Paribas; JPMorgan;
Wise; Cashfree; Skydo; ESAF checklist). Codes are defined by RBI and applied by banks - confirm with the AD bank; banks may ask for invoices or
contracts for service codes (ESAF). FIRA / FIRC, GST LUT and EDF per site pages. No fees."""
import advisory_lib as A
from advisory_lib import ul, table, call_box, sources
from build_lib import page, write_page

A.UPDATED = "Last updated: 7 December 2026."
SLUG = "inward-remittance-purpose-codes-list-india-2026-p0802-software-consultancy-p0803-p1005-p1006-p1007-p1301-for-freelancers-and-service-exporters"

P = {
    "receive": "how-to-receive-payment-from-foreign-clients-in-india-purpose-code-fira-firc-gst-2026.html",
    "outward": "outward-remittance-purpose-code-list-india-2026-s1301-family-maintenance-s1302-gift-s0305-education-s1099-rbi-s-codes.html",
    "lut": "gst-on-export-of-services-lut-without-lut-invoice-format-refund-freelancer-startup-2026.html",
    "edf": "fema-services-export-edf-relief-freelancers-10-lakh-rbi-amendment-2-november-2026.html",
    "freelancer": "freelancer-consultant-tax-india-2026-complete.html",
    "contractor": "us-company-paying-indian-contractor-w-8ben-no-1099-gst-lut-pe-risk-2026.html",
    "wise": "wise-payoneer-paypal-revolut-balance-schedule-fa-freelancer-fast-ds.html",
}
def L(k, t):
    return f'<a href="{P[k]}">{t}</a>'

C = ("WhatsApp +91 78018 87130 or email info@bharatquantumprospera.com with the type of work you do for foreign clients, how they pay you (bank, "
     "Wise, Payoneer, PayPal), the purpose code your bank used, and whether you file GST under LUT. Or book a call directly.")
PAGES = [dict(
    slug=SLUG,
    title="Inward Remittance Purpose Codes in India (2026): P0802 and the Common P Codes for Freelancers and Service Exporters - What Each Means and Why the Right Code Matters for GST, FIRA and FEMA",
    em="the purpose code on a foreign payment tells your bank - and later the tax officer - what the money was for.",
    kicker="/ Indian freelancers, consultants, agencies and service exporters paid from abroad; NRIs sending money home &middot; FEMA and tax &middot; Updated 2026-12-07",
    lead=("<strong>Every foreign payment received in India carries an RBI purpose code, recorded by the bank when it credits the money. For service exporters the common 'P' codes include P0802 (software implementation or consultancy, other than items covered by the SOFTEX form), P0803 (database and data processing), P0806 (other information services), P1004 (legal services), P1005 (accounting, auditing and bookkeeping), P1006 (business and management consultancy and public relations) and P1007 (advertising and trade fair services); P0103 covers advance receipts against export contracts, and P1301 is for family maintenance from non-resident Indians - a personal, not business, code. "
          "The right code matters: it supports treating the receipt as export of services for GST, matches the bank advice (FIRA / FIRC) you keep as proof, and keeps your FEMA export records consistent. Banks may ask for an invoice or contract for service codes. "
          "CA Durgesh Chavda's team reviews purpose codes, GST LUT filings and foreign-income tax for freelancers and service exporters.</strong>"),
    sections=[
        ("/ Common inward purpose codes", "As reproduced in bank and payment-provider tables of RBI codes - confirm with your bank.",
         table(["Code", "Used for"], [
             ["P0802", "Software implementation / consultancy (other than SOFTEX-covered items)"],
             ["P0803", "Database and data processing charges"],
             ["P0806", "Other information services"],
             ["P1004", "Legal services"],
             ["P1005", "Accounting, auditing and bookkeeping"],
             ["P1006", "Business and management consultancy and public relations"],
             ["P1007", "Advertising and trade fair services"],
             ["P0103", "Advance receipts against export contracts"],
             ["P1301", "Family maintenance and savings from non-resident Indians (personal)"]])
         + ul("<strong>Receiving foreign payments step by step:</strong> see " + L("receive", "how to receive payment from foreign clients") + ".",
              "<strong>Sending money out:</strong> see the " + L("outward", "outward remittance purpose code list") + ".")),
        ("/ Why the code matters", "GST, proof of export and FEMA.",
         ul("<strong>GST export of services:</strong> the code and FIRA support zero-rated export under LUT - see " + L("lut", "GST on export of services") + ".",
            "<strong>Wrong code:</strong> a personal code such as P1301 on business income can cause mismatches - ask the bank to correct it promptly.",
            "<strong>Export declarations:</strong> the 2026 services export changes affect small freelancers - see " + L("edf", "EDF relief for freelancers") + ".",
            "<strong>Platforms:</strong> Wise, Payoneer and similar accounts have their own reporting points - see " + L("wise", "Wise, Payoneer and PayPal balances") + ".",
            "<strong>US clients:</strong> see " + L("contractor", "US company paying an Indian contractor") + "; income tax side - see " + L("freelancer", "freelancer and consultant tax") + ".")
         + call_box("Foreign client payments", ["Purpose code review with your bank",
                                                 "FIRA / FIRC records",
                                                 "GST LUT and export invoicing",
                                                 "Export declaration compliance",
                                                 "Income tax on foreign income"],
                    "Work type, payment channel, code, GST status.")
         + sources("UBS INR purpose of payment factsheet; BNP Paribas, JPMorgan, Nordea and DBS India purpose code lists; Wise, Cashfree and Skydo guides; ESAF Bank inward purpose code checklist; site guides on receiving foreign payments, GST export and FEMA.")),
    ],
    faqs=[("What is purpose code P0802?", "Software implementation or consultancy services, other than those covered by the SOFTEX form - commonly used by Indian software freelancers and IT service exporters."),
          ("Which purpose code should a consultant use?", "Business and management consultancy is P1006; accounting and bookkeeping P1005; legal services P1004 - confirm the best fit with your bank."),
          ("Why does the purpose code matter?", "It supports export-of-services treatment for GST, matches your FIRA / FIRC proof and keeps FEMA records consistent."),
          ("What if my bank used the wrong code?", "Ask the bank to correct it promptly, especially if business income was coded as a personal remittance such as P1301."),
          ("Will the bank ask for documents?", "Often yes for service codes - typically an invoice or contract showing the service."),
          ("What should I send to start?", "WhatsApp +91 78018 87130 or email info@bharatquantumprospera.com with your work type and payment details. Or book a call directly.")],
    related=[(P["receive"], "Receiving payment from foreign clients"),
             (P["outward"], "Outward remittance purpose codes"),
             (P["lut"], "GST on export of services"),
             (P["freelancer"], "Freelancer and consultant tax")],
    cta_h="Paid by foreign clients?", cta_b=C,
    keywords="p0802 purpose code description, p0802 purpose code details, inward remittance purpose code list india, purpose code for freelancers india, purpose code for software services export, p1006 consultancy purpose code, p1005 accounting purpose code, firc for freelancers, rbi purpose codes inward, purpose code export of services gst",
    desc="Inward remittance purpose codes in India (2026): P0802 software consultancy, P0803, P0806, P1004, P1005, P1006, P1007, P0103 and P1301 explained, and why the right code matters for GST export, FIRA / FIRC proof and FEMA - for freelancers and service exporters.",
    howto={"name": "How to get the purpose code right on foreign payments", "description": "Identify, tell, check, keep.", "steps": [
        {"name": "Identify", "text": "Identify the code that fits your service, such as P0802 for software consultancy."},
        {"name": "Tell", "text": "Tell your bank or platform the code and provide an invoice or contract if asked."},
        {"name": "Check", "text": "Check the FIRA / bank advice shows the right code and ask for corrections quickly."},
        {"name": "Keep", "text": "Keep FIRAs with invoices for GST LUT, FEMA and income tax records."}]})]

for p in PAGES:
    html = page(slug=p["slug"], title=p["title"], description=p["desc"], keywords=p["keywords"], hero_kicker=p["kicker"],
                hero_title_html=f'{p["title"]}, <em>{p["em"]}</em>', hero_lead=p["lead"], sections=p["sections"], faqs=p["faqs"],
                related=[(h, "Related", t) for h, t in p["related"]], cta_headline=p["cta_h"], cta_body=p["cta_b"], howto=p["howto"])
    write_page(p["slug"], html)
print("Batch ZZZO complete")
