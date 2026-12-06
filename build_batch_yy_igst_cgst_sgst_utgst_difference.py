# -*- coding: utf-8 -*-
"""Batch YY (6 Dec 2026): difference between IGST, CGST, SGST and UTGST - demand sweep ac361 (6 Dec) found 'difference between igst cgst sgst
utgst', '... with example', '... in tabular form', '... in hindi', '... pdf' in all 7 markets; site had ITC, registration and return pages but no
plain explainer of the four taxes.
Verified (2+ sources): intra-state supplies attract CGST plus SGST, or CGST plus UTGST in union territories without their own legislature;
inter-state supplies and imports attract IGST, shared between the Centre and the destination state (ClearTax; TaxGuru; Razorpay; Tally; Masters
India); UTGST applies in Chandigarh, Lakshadweep, Daman and Diu, Dadra and Nagar Haveli, Andaman and Nicobar Islands (and Ladakh as commonly
listed - some lists omit it - attributed); Delhi and Puducherry levy SGST as they have legislatures; Jammu and Kashmir has its own GST law
(Razorpay; Tally; Unacademy; Lendingkart; PRS on the UTGST Bill 2017); ITC utilisation under Rule 88A - IGST credit first against IGST, then CGST
and SGST / UTGST in any order and proportion; CGST credit against CGST then IGST, never SGST; SGST / UTGST credit against its own tax then IGST,
never CGST; Circular 98/17/2019 (ClearTax; Taxmann; TaxGuru; CAclubindia) - one commentator questions the 'any order' reading - not stated as
dispute-free. Place of supply decides intra vs inter-state (site pages). No fees."""
import advisory_lib as A
from advisory_lib import ul, table, call_box, sources
from build_lib import page, write_page

A.UPDATED = "Last updated: 6 December 2026."
SLUG = "difference-between-igst-cgst-sgst-utgst-with-example-2026-intra-state-inter-state-union-territories-itc-utilisation-order-rule-88a"

P = {
    "itc": "what-is-input-tax-credit-and-how-to-claim-india-gst.html",
    "returns": "gst-return-filing-2026-due-dates-gstr-1-gstr-3b-qrmp-cmp-08-gstr-9-process-late-fee.html",
    "reg": "is-gst-registration-mandatory-for-startup-new-small-business-threshold-2026.html",
    "twob": "gstr-2a-vs-gstr-2b-difference-2026-dynamic-vs-static-14th-itc-section-16-2-aa-ims-which-to-use-for-gstr-3b-reconciliation.html",
}
def L(k, t):
    return f'<a href="{P[k]}">{t}</a>'

C = ("WhatsApp +91 78018 87130 or email info@bharatquantumprospera.com with the states you buy and sell in, whether you sell online or to "
     "other states, and any credit you think is stuck. Or book a call directly.")
PAGES = [dict(
    slug=SLUG,
    title="Difference Between IGST, CGST, SGST and UTGST (2026): Intra-State vs Inter-State With Examples, Which Union Territories Use UTGST, and the ITC Utilisation Order",
    em="the place of supply decides which tax you charge - and how your credits can be used.",
    kicker="/ New GST registrants, small businesses, online sellers, students and accountants &middot; GST basics &middot; Updated 2026-12-06",
    lead=("<strong>India's GST has four parts. A sale within the same state carries CGST (for the Centre) plus SGST (for the state) - or CGST plus UTGST in union territories without their own legislature, such as Chandigarh and Lakshadweep. "
          "A sale from one state to another, and imports, carry IGST, collected by the Centre and shared with the destination state. "
          "The rate is the same overall; only the split changes. "
          "Credits follow a fixed order: IGST credit is used first against IGST and then against CGST or SGST, while CGST credit can never pay SGST and SGST credit can never pay CGST. "
          "Charging the wrong type - CGST and SGST on what was really an inter-state sale - means paying again and claiming a refund, so place of supply matters.</strong>"),
    sections=[
        ("/ Which tax applies", "With simple examples.",
         table(["Situation", "Tax charged", "Example"], [
             ["Sale within one state", "CGST + SGST", "Seller in Gujarat to buyer in Gujarat: 9% CGST + 9% SGST on an 18% item"],
             ["Sale within a UT without legislature", "CGST + UTGST", "Seller in Chandigarh to buyer in Chandigarh"],
             ["Sale from one state to another", "IGST", "Seller in Gujarat to buyer in Maharashtra: 18% IGST"],
             ["Imports", "IGST (with customs duty)", "Goods imported into India"],
             ["Exports and SEZ supplies", "Zero-rated - IGST paid with refund, or under LUT", "Software services billed abroad"],
             ["Delhi, Puducherry", "SGST (they have legislatures)", "-"],
             ["Jammu and Kashmir", "Its own GST law", "-"]])
         + ul("<strong>UTGST territories:</strong> Chandigarh, Lakshadweep, Daman and Diu, Dadra and Nagar Haveli, Andaman and Nicobar Islands, and Ladakh as commonly listed.",
              "<strong>Do you need to register?</strong> see " + L("reg", "is GST registration mandatory") + ".",
              "<strong>Filing:</strong> see " + L("returns", "GST return due dates and process") + ".")),
        ("/ How credits can be used (Rule 88A)", "The utilisation order.",
         table(["Credit", "Use first against", "Then against", "Never against"], [
             ["IGST", "IGST", "CGST and SGST / UTGST, in any order and proportion", "-"],
             ["CGST", "CGST", "IGST", "SGST / UTGST"],
             ["SGST / UTGST", "SGST / UTGST", "IGST", "CGST"]])
         + ul("<strong>Why it matters:</strong> a business with lots of SGST credit but CGST liability may still pay CGST in cash.",
              "<strong>Wrong tax charged:</strong> paying IGST instead of CGST + SGST (or the reverse) usually needs payment of the right tax and a refund claim.",
              "<strong>Credit basis:</strong> see " + L("itc", "input tax credit explained") + " and " + L("twob", "GSTR-2A vs GSTR-2B") + ".",
              "<strong>Interpretation:</strong> one commentator questions how far the 'any order' wording goes - follow the portal and CBIC clarifications.")
         + call_box("GST basics for growing businesses", ["Place of supply and tax-type review",
                                                          "Registration in one or more states",
                                                          "ITC utilisation planning",
                                                          "Correcting wrong IGST / CGST-SGST",
                                                          "Monthly returns"],
                    "States, sales channels, stuck credits.")
         + sources("CGST, SGST, IGST and UTGST Acts 2017; CGST Rules 2017 Rule 88A; Circular 98/17/2019-GST; ClearTax; Taxmann; TaxGuru; CAclubindia; Razorpay; Tally; Masters India; PRS Legislative Research on the UTGST Bill 2017.")),
    ],
    faqs=[("What is the difference between IGST, CGST and SGST?", "CGST and SGST are charged together on sales within a state; IGST is charged on sales between states and on imports. The total rate is the same."),
          ("What is UTGST?", "The union territory counterpart of SGST, charged with CGST in union territories without their own legislature, such as Chandigarh and Lakshadweep."),
          ("Does Delhi charge UTGST?", "No - Delhi and Puducherry have legislatures and levy SGST; Jammu and Kashmir has its own GST law."),
          ("Can CGST credit be used to pay SGST?", "No - CGST credit pays CGST and then IGST; SGST credit pays SGST and then IGST; neither crosses to the other."),
          ("What if I charged CGST and SGST instead of IGST?", "Usually the correct tax must be paid and a refund claimed for the wrong one; get the place of supply checked."),
          ("What should I send to start?", "WhatsApp +91 78018 87130 or email info@bharatquantumprospera.com with the states you trade in. Or book a call directly.")],
    related=[(P["itc"], "Input tax credit explained"),
             (P["twob"], "GSTR-2A vs GSTR-2B"),
             (P["reg"], "Is GST registration mandatory"),
             (P["returns"], "GST return due dates and process")],
    cta_h="Not sure which GST to charge?", cta_b=C,
    keywords="difference between igst cgst sgst, difference between igst cgst sgst utgst, igst cgst sgst with example, what is utgst, utgst union territories, cgst sgst intra state igst inter state, itc utilisation order rule 88a, can cgst credit be used for sgst, wrong igst charged instead of cgst sgst, gst types india",
    desc="Difference between IGST, CGST, SGST and UTGST (2026): CGST + SGST (or UTGST in UTs without legislature) on intra-state sales, IGST on inter-state sales and imports; Delhi and Puducherry levy SGST; Rule 88A - IGST credit first, CGST and SGST credits never cross.",
    howto={"name": "How to decide between IGST and CGST + SGST", "description": "Locate, decide, invoice, credit.", "steps": [
        {"name": "Locate", "text": "Identify the supplier's location and the place of supply."},
        {"name": "Decide", "text": "Same state or UT: CGST + SGST / UTGST; different states or imports: IGST."},
        {"name": "Invoice", "text": "Show the right tax heads and rates on the invoice."},
        {"name": "Credit", "text": "Use credits in the Rule 88A order when paying tax."}]})]

for p in PAGES:
    html = page(slug=p["slug"], title=p["title"], description=p["desc"], keywords=p["keywords"], hero_kicker=p["kicker"],
                hero_title_html=f'{p["title"]}, <em>{p["em"]}</em>', hero_lead=p["lead"], sections=p["sections"], faqs=p["faqs"],
                related=[(h, "Related", t) for h, t in p["related"]], cta_headline=p["cta_h"], cta_body=p["cta_b"], howto=p["howto"])
    write_page(p["slug"], html)
print("Batch YY complete")
