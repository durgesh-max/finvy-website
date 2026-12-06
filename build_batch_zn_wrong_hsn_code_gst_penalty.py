# -*- coding: utf-8 -*-
"""Batch ZN (6 Dec 2026): penalty for wrong HSN code under GST - demand sweep ac371b (6 Dec, penalty seeds) found 'penalty for wrong hsn code'
in all 7 markets; site mentions HSN only inside product rate pages.
Verified (2+ sources): Notification 78/2020-Central Tax (15 October 2020) amended Rule 46 to require HSN / SAC on tax invoices from 1 April 2021 -
4 digits for aggregate turnover up to Rs 5 crore (B2B; optional for B2C), 6 digits above Rs 5 crore (notification text; TaxGuru; BIS circular
summary); a wrong or missing HSN with no other specific penalty falls under section 125 general penalty up to Rs 25,000 under the CGST Act, with a
matching amount under the State Act (ClearTax; Kanakkupillai; Tally) - one forum answer splits it differently - attributed as 'up to Rs 25,000
under each Act'; where wrong HSN causes short payment of tax, the demand, interest and penalty provisions apply instead (ClearTax; Tally; site
GST notices hub - section 74A for periods from FY 2024-25 per site hub); Circular 64/38/2018-GST (14 September 2018): minor e-way bill errors
including an error in the 4 or 6 digit level of HSN where the first two digits and the rate are correct do not justify detention under section
129 - penalty Rs 500 each under CGST and SGST (Rs 1,000 IGST) under section 125 in DRC-07 per consignment (circular text; TaxGuru; StudyCafe).
GSTR-1 HSN table specifics NOT stated. No fees."""
import advisory_lib as A
from advisory_lib import ul, table, call_box, sources
from build_lib import page, write_page

A.UPDATED = "Last updated: 6 December 2026."
SLUG = "penalty-for-wrong-hsn-code-gst-india-2026-section-125-25000-4-or-6-digits-5-crore-e-way-bill-500-circular-64-wrong-rate-demand"

P = {
    "hub": "gst-notices-and-litigation-hub-india-2026-drc-01c-asmt-10-audit-summons-74a-drc-07-128a-appeal-apl-01-gstat-stage-by-stage-guide.html",
    "interest": "gst-interest-on-late-payment-section-50-18-percent-net-cash-liability-wrong-itc-rule-88b-2026.html",
    "rates": "gst-2-0-new-gst-rates-22-september-2025-5-18-40-percent-cars-cement-medicines-insurance-gym-what-changed-for-businesses-2026.html",
    "jobwork": "gst-job-work-section-143-itc-04-due-date-1-year-3-year-return-deemed-supply-challan-2026.html",
}
def L(k, t):
    return f'<a href="{P[k]}">{t}</a>'

C = ("WhatsApp +91 78018 87130 or email info@bharatquantumprospera.com with your product or service list, the HSN / SAC codes you use, your "
     "turnover band, the periods affected and any notice, e-way bill detention or DRC-07 received. Or book a call directly.")
PAGES = [dict(
    slug=SLUG,
    title="Penalty for Wrong HSN Code under GST (2026): Up to Rs 25,000 under Section 125, 4 or 6 Digits by Turnover, Rs 500 for E-way Bill Slips, and Demands When the Rate Is Wrong",
    em="a wrong code alone is a small penalty - a wrong code that changes the tax rate is a demand.",
    kicker="/ Manufacturers, traders, exporters, e-commerce sellers and service providers &middot; GST &middot; Updated 2026-12-06",
    lead=("<strong>Since 1 April 2021, tax invoices must carry the HSN (or SAC) code - 4 digits if your aggregate turnover is up to Rs 5 crore (mandatory on B2B invoices, optional on B2C) and 6 digits above Rs 5 crore, under Notification 78/2020-Central Tax. "
          "A wrong or missing code, where no other penalty applies, falls under the general penalty in section 125 - up to Rs 25,000 under the CGST Act, with a matching amount under the State Act. "
          "For an e-way bill with a minor HSN slip (first two digits and the tax rate correct), Circular 64/38/2018-GST bars detention and limits the penalty to Rs 500 each under CGST and SGST. "
          "The real exposure comes when the wrong code means the wrong rate: then the short-paid tax is demanded with interest and penalty under the demand provisions.</strong>"),
    sections=[
        ("/ What a wrong HSN can cost", "As commonly applied.",
         table(["Situation", "Consequence"], [
             ["Wrong or missing HSN on invoice, tax rate correct", "General penalty up to Rs 25,000 under CGST plus matching State amount (section 125)"],
             ["Fewer digits than required for your turnover", "Same general penalty risk; correct the invoice format"],
             ["E-way bill with minor HSN error, first two digits and rate correct", "No detention; Rs 500 CGST + Rs 500 SGST (Rs 1,000 IGST) per consignment"],
             ["Wrong HSN leading to a lower rate", "Demand of short-paid tax with interest and penalty under the demand provisions"],
             ["Wrong HSN leading to a higher rate", "Excess tax paid; refund or adjustment questions and buyer ITC issues"],
             ["Mismatch between invoice, e-way bill and return HSN summary", "Scrutiny and notice risk"]])
         + ul("<strong>Notices and demands:</strong> see the " + L("hub", "GST notices and litigation hub") + ".",
              "<strong>Interest on short payment:</strong> see " + L("interest", "GST interest on late payment") + ".",
              "<strong>Rates after the 2025 rate changes:</strong> see " + L("rates", "GST rate changes for businesses") + ".")),
        ("/ How to correct and prevent it", "Practical steps.",
         ul("<strong>Map your products:</strong> keep a master list of products and services with HSN / SAC at the digit level your turnover needs.",
            "<strong>Check the rate behind the code:</strong> confirm the rate entry matches the code, especially after rate changes.",
            "<strong>Correct past invoices:</strong> use credit or debit notes and amend return details within the time allowed.",
            "<strong>Short-paid tax:</strong> pay the difference with interest before a notice to reduce penalty exposure.",
            "<strong>E-way bill slips:</strong> if goods are stopped for a minor HSN error, rely on Circular 64/38/2018 and the Rs 500 limit.",
            "<strong>Job work and special returns:</strong> HSN also appears in job-work returns - see " + L("jobwork", "ITC-04 for job work") + ".")
         + call_box("HSN classification and GST notices", ["HSN / SAC classification review",
                                                          "Invoice and e-way bill format check",
                                                          "Short-payment computation and voluntary payment",
                                                          "Replies to classification notices",
                                                          "Appeals on detention and penalty"],
                    "Products, codes, turnover band, notices.")
         + sources("Notification 78/2020-Central Tax dated 15 October 2020 (Rule 46 HSN digits); CGST Act section 125; CBIC Circular 64/38/2018-GST dated 14 September 2018 on minor e-way bill discrepancies; ClearTax, TaxGuru, Kanakkupillai, Tally and StudyCafe commentary; site GST notices hub.")),
    ],
    faqs=[("What is the penalty for wrong HSN code in GST?", "Where no specific penalty applies, the general penalty under section 125 - up to Rs 25,000 under the CGST Act plus a matching amount under the State Act."),
          ("How many HSN digits must be on a GST invoice?", "4 digits for aggregate turnover up to Rs 5 crore (B2B mandatory, B2C optional) and 6 digits above Rs 5 crore, from 1 April 2021."),
          ("Can goods be detained for a wrong HSN in the e-way bill?", "Not for a minor error where the first two digits and the rate are correct; Circular 64/38/2018 limits the penalty to Rs 500 each under CGST and SGST."),
          ("What if the wrong HSN meant I charged a lower GST rate?", "The short-paid tax is demanded with interest and penalty under the demand provisions; paying before a notice reduces exposure."),
          ("How do I correct a wrong HSN on past invoices?", "Issue credit or debit notes as needed, amend return details within the time allowed, and pay any short tax with interest."),
          ("What should I send to start?", "WhatsApp +91 78018 87130 or email info@bharatquantumprospera.com with your product list and codes. Or book a call directly.")],
    related=[(P["hub"], "GST notices and litigation hub"),
             (P["interest"], "GST interest on late payment"),
             (P["rates"], "GST rate changes for businesses"),
             (P["jobwork"], "ITC-04 and job work")],
    cta_h="Unsure your HSN codes are right?", cta_b=C,
    keywords="penalty for wrong hsn code, wrong hsn code in gst invoice penalty, hsn code digits 5 crore, notification 78/2020 hsn, section 125 gst penalty 25000, wrong hsn in e-way bill penalty 500, circular 64/38/2018, hsn misclassification gst demand, how to correct wrong hsn code, hsn code mandatory invoice",
    desc="Penalty for wrong HSN code under GST (2026): up to Rs 25,000 under section 125 plus State amount; 4 digits up to Rs 5 crore turnover, 6 above; Rs 500 each for minor e-way bill HSN errors (Circular 64/38/2018); demands with interest if the rate was wrong.",
    howto={"name": "How to fix wrong HSN codes under GST", "description": "Map, check, correct, pay.", "steps": [
        {"name": "Map", "text": "List products and services with HSN / SAC at the required digit level."},
        {"name": "Check", "text": "Confirm the GST rate linked to each code."},
        {"name": "Correct", "text": "Issue credit or debit notes and amend return details within time."},
        {"name": "Pay", "text": "Pay any short tax with interest before a notice is issued."}]})]

for p in PAGES:
    html = page(slug=p["slug"], title=p["title"], description=p["desc"], keywords=p["keywords"], hero_kicker=p["kicker"],
                hero_title_html=f'{p["title"]}, <em>{p["em"]}</em>', hero_lead=p["lead"], sections=p["sections"], faqs=p["faqs"],
                related=[(h, "Related", t) for h, t in p["related"]], cta_headline=p["cta_h"], cta_body=p["cta_b"], howto=p["howto"])
    write_page(p["slug"], html)
print("Batch ZN complete")
