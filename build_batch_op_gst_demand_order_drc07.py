# -*- coding: utf-8 -*-
"""Batch OP (29 Nov 2026): GST demand order (DRC-07) - what to do: check limitation (section 73(10): three years from the due
date of the annual return; section 74(10): five years; section 74A for FY 2024-25 onwards: notice within 42 months and order within
12 months of the notice, extendable), courts quashing time-barred orders (Delhi HC, Deepak Sharma, May 2026; Telangana HC one-day
delay); unsigned orders (Telangana HC set aside unsigned summaries; Delhi HC in Kapil Raj Anand distinguished digitally signed
portal orders with annexures); rectification of errors apparent on record under section 161 (application within three months);
paying the demand and linking earlier DRC-03 payments with DRC-03A; appeal in APL-01 within three months with pre-deposit;
recovery risk if ignored.
Demand: sweep ac307 (29 Nov 2026), all 7 markets: 'time barred gst demand order', 'unsigned gst demand order validity', 'gst
payment against demand order', 'appeal against gst demand order' (coverage 0.40), 'gst demand order rectification' (0.50). The site
has appeal, notice and summons pages but no page on what to do after a demand order. Businesses receiving DRC-07 orders need urgent
advice. User steer 26 Nov 2026.
Facts (verified by web search 29 Nov 2026 - Delhi High Court judgment in Deepak Sharma (W.P.(C) 6449/2026, 12 May 2026) quashing a
section 74 order beyond section 74(10) along with DRC-07, section 74(2) six-month notice rule, Telangana HC on one-day delay and on
unsigned orders, Delhi HC in Kapil Raj Anand, StudyCafe and TaxGuru reports): limitation is jurisdictional; unsigned-order
position depends on facts. Section 73(10) / 74(10) periods, section 74A (Finance (No. 2) Act, 2024), section 161, DRC-03A and
section 107 appeal with pre-deposit of 10% of disputed tax are standard rules stated generally. No prices or fees, no portal menu
paths. advisory_lib.contact() is not used."""
import advisory_lib as A
from advisory_lib import ul, table, call_box, sources
from build_lib import page, write_page

A.UPDATED = "Last updated: 29 November 2026."
SLUG = "gst-demand-order-drc-07-what-to-do-time-barred-unsigned-order-rectification-section-161-payment-drc-03a-appeal-2026"

C = ("WhatsApp +91 78018 87130 or email info@bharatquantumprospera.com with a copy of the demand order (DRC-07) and the show "
     "cause notice, the financial year involved, the order and notice dates, whether you replied or attended a hearing, any "
     "payments already made, and the date you received the order. Or book a call directly.")
PAGES = [dict(
    slug=SLUG,
    title="GST Demand Order (DRC-07) Received? What to Do: Time-Barred and Unsigned Orders, Rectification Under Section 161, Paying the Demand, and Appeal",
    em="check the dates first - a late order can be void.",
    kicker="/ Businesses that have received a GST demand order &middot; GST disputes &middot; Updated 2026-11-29",
    lead=("<strong>A GST demand order (DRC-07) confirms tax, interest and penalty after a show cause notice. Before paying or appealing, check whether it was passed within the time limit - courts have quashed orders passed even one day late - and whether it was properly signed. "
          "Errors apparent on the record can be corrected through rectification under section 161, applied for within three months. "
          "Otherwise, file an appeal in APL-01 within three months with the required pre-deposit, or pay the demand and link any earlier payments - ignoring the order leads to recovery action.</strong>"),
    sections=[
        ("/ First checks on the order", "Limitation, signature and errors.",
         table(["Check", "What to look for"], [
             ["Section 73 cases (no fraud)", "Order within three years from the due date of the annual return for that year"],
             ["Section 74 cases (fraud or suppression alleged)", "Order within five years from the due date of the annual return"],
             ["FY 2024-25 onwards (section 74A)", "Notice within 42 months of the annual return due date; order within 12 months of the notice (extendable)"],
             ["Signature", "Unsigned orders have been set aside in some cases; digitally signed portal orders with annexures have been upheld"],
             ["Errors apparent on record", "Rectification under section 161 - apply within three months of the order"],
             ["Reply and hearing", "Order passed without considering your reply or giving a hearing can be challenged"]])
         + ul("<strong>Time-barred orders:</strong> the Delhi High Court (Deepak Sharma, May 2026) quashed a section 74 order and DRC-07 passed beyond the section 74(10) limit, holding that the officer loses jurisdiction once the period expires; the Telangana High Court treated an order issued one day late as time-barred.",
              "<strong>Notice timing:</strong> under section 74(2), the notice must be issued at least six months before the order time limit - check this too.")),
        ("/ Your options and next steps", "Pay, rectify, appeal or challenge.",
         ul("<strong>Rectification:</strong> for calculation errors, credit already paid but not considered, or wrong period - apply under section 161 within three months; it is quicker than an appeal for clear errors.",
            "<strong>Appeal:</strong> file APL-01 before the appellate authority within three months of the order (a further month may be condoned), with pre-deposit of 10% of the disputed tax and full payment of admitted amounts.",
            "<strong>Paying the demand:</strong> pay against the demand, and link any amounts paid earlier through DRC-03 using DRC-03A so the demand is reduced and recovery is not started for already-paid sums.",
            "<strong>Writ petition:</strong> where the order is time-barred, unsigned or passed without a hearing, a writ before the High Court may be appropriate - take advice quickly.",
            "<strong>Recovery risk:</strong> unpaid and unappealed demands can lead to attachment of bank accounts and adjustment against refunds.",
            "<strong>Keep a timeline:</strong> record the dates of notice, reply, hearing, order and receipt - most defences depend on them.")
         + call_box("GST demand order help", ["Limitation and signature review",
                                              "Rectification under section 161",
                                              "Appeal in APL-01 with pre-deposit",
                                              "DRC-03A linking of earlier payments",
                                              "Writ petitions for void orders"],
                    "Order and notice copies, dates, replies, payments, receipt date.")
         + sources("CGST Act, 2017 (sections 73, 74, 74A, 107 and 161); Finance (No. 2) Act, 2024 (section 74A); Delhi High Court in Deepak Sharma (W.P.(C) 6449/2026, 12 May 2026) and Kapil Raj Anand; Telangana High Court rulings on delayed and unsigned orders; StudyCafe and TaxGuru reports; site GST appeal, GST notice reply and summons pages.")),
    ],
    faqs=[("What should I do after receiving a GST demand order?", "Check whether the order was passed within the time limit and properly signed, look for errors apparent on record, and then decide between rectification under section 161, an appeal in APL-01 within three months, a writ for void orders, or payment."),
          ("Is a time-barred GST demand order valid?", "No. Courts have held that once the limitation period expires the officer loses jurisdiction - the Delhi High Court quashed a section 74 order and DRC-07 passed beyond the time limit in May 2026."),
          ("Is an unsigned GST demand order valid?", "It depends on the facts. The Telangana High Court has set aside unsigned orders, while the Delhi High Court upheld a digitally signed portal order with an annexure. Get the order reviewed."),
          ("Can a GST demand order be rectified?", "Yes, errors apparent on the record can be rectified under section 161 on an application made within three months of the order."),
          ("How do I appeal against a GST demand order?", "File APL-01 before the appellate authority within three months of the order, with pre-deposit of 10% of the disputed tax and payment of admitted amounts."),
          ("What should I send to start?", "WhatsApp +91 78018 87130 or email info@bharatquantumprospera.com with the order and notice, the financial year, all relevant dates, your replies and any payments made. Or book a call directly.")],
    related=[("gst-appeal-apl-01-section-107-time-limit-pre-deposit-format-appellate-authority-2026.html", "GST appeal in APL-01"),
             ("gst-notice-response-india-asmt-drc-gstr.html", "GST notice response"),
             ("gst-summons-section-70-inspection-search-section-67-drc-07-gstr-3a-what-to-do-2026.html", "GST summons and inspection"),
             ("itc-blocked-rule-86a-gst-electronic-credit-ledger-blocked-how-to-unblock-2026.html", "Credit blocked under rule 86A")],
    cta_h="Received a GST demand order?", cta_b=C,
    keywords="gst demand order, drc-07 what to do, time barred gst demand order, unsigned gst demand order validity, gst demand order rectification, section 161 rectification gst, gst payment against demand order, drc-03a, appeal against gst demand order, section 74a time limit",
    desc="GST demand order (DRC-07) - what to do: check limitation under sections 73, 74 and 74A (courts quash late orders), unsigned orders, rectification under section 161 within three months, payment and DRC-03A linking, appeal in APL-01 with pre-deposit.",
    howto={"name": "How to respond to a GST demand order", "description": "Check, rectify, appeal or pay.", "steps": [
        {"name": "Check limitation and signature", "text": "Compare order date with the section 73, 74 or 74A time limit; check signatures."},
        {"name": "Look for errors", "text": "Apply for rectification under section 161 within three months for clear errors."},
        {"name": "Appeal or challenge", "text": "File APL-01 within three months with pre-deposit, or a writ for void orders."},
        {"name": "Pay and link", "text": "Pay admitted amounts and link earlier DRC-03 payments with DRC-03A."}]})]

for p in PAGES:
    html = page(slug=p["slug"], title=p["title"], description=p["desc"], keywords=p["keywords"], hero_kicker=p["kicker"],
                hero_title_html=f'{p["title"]}, <em>{p["em"]}</em>', hero_lead=p["lead"], sections=p["sections"], faqs=p["faqs"],
                related=[(h, "Related", t) for h, t in p["related"]], cta_headline=p["cta_h"], cta_body=p["cta_b"], howto=p["howto"])
    write_page(p["slug"], html)
print("Batch OP complete")
