# -*- coding: utf-8 -*-
"""Batch ST (1 Dec 2026): GST show cause notices under section 74A of the CGST Act (inserted by the Finance (No. 2) Act, 2024, No. 15
of 2024 dated 16 August 2024) - read from the CBIC statute text, with TaxGuru, TaxTMI, TaxClue, VJM Global and ICAI branch commentary
agreeing on timelines. Applies to tax for FY 2024-25 onwards (sub-section 12); sections 73 and 74 continue for earlier years (implied).
No notice if the amount for a financial year is below 1,000. Notice within 42 months from the due date of the annual return for that year
(or 42 months from an erroneous refund) - e.g. FY 2024-25 notices can run to around mid-2029 (commentary example). Order within 12 months
of the notice, extendable by up to six months by the Commissioner or an authorised officer not below Joint Commissioner, before expiry,
with reasons. Penalty: non-fraud - 10% of tax or 10,000, whichever higher; fraud / wilful misstatement / suppression - equal to tax.
Non-fraud: pay tax and interest before notice (inform in writing) - no notice / penalty; pay within 60 days of notice - no penalty and
proceedings concluded. Fraud: pay tax, interest and 15% penalty before notice; 25% within 60 days of notice; 50% within 60 days of the
order. Sub-section 11: the 10% penalty still applies where self-assessed tax is not paid within 30 days of the due date. Statement for
other periods on the same grounds is deemed a notice (sub-sections 3-4). Penalties quoted are statutory (from the Act text). No fees."""
import advisory_lib as A
from advisory_lib import ul, table, call_box, sources
from build_lib import page, write_page

A.UPDATED = "Last updated: 1 December 2026."
SLUG = "gst-section-74a-show-cause-notice-fy-2024-25-onwards-42-months-order-12-months-penalty-10-percent-fraud-15-25-50-percent-pay-within-60-days"

C = ("WhatsApp +91 78018 87130 or email info@bharatquantumprospera.com with the show cause notice or intimation, the tax period, your "
     "GSTR-1, GSTR-3B and annual return for that year, and any reply already filed. Or book a call directly.")
PAGES = [dict(
    slug=SLUG,
    title="GST Show Cause Notice under Section 74A (FY 2024-25 Onwards): 42-Month Notice Limit, 12-Month Order, 10% or 100% Penalty, Pay within 60 Days",
    em="one provision for all demands - and the 60-day window decides the penalty.",
    kicker="/ Businesses receiving GST notices for FY 2024-25 and later &middot; GST litigation &middot; Updated 2026-12-01",
    lead=("<strong>From FY 2024-25, GST demands for unpaid or short-paid tax, wrong refunds and wrong input tax credit are raised under a single provision - section 74A of the CGST Act - instead of sections 73 and 74. "
          "The notice must come within 42 months of the annual return due date, and the order within 12 months of the notice (extendable by six months). "
          "Penalty is 10% of tax or 10,000 in ordinary cases and equal to the tax in fraud or suppression cases - but paying within 60 days of the notice removes or sharply cuts it.</strong>"),
    sections=[
        ("/ The rules", "Section 74A at a glance.",
         table(["Point", "Position (CGST Act section 74A)"], [
             ["Applies to", "Tax for FY 2024-25 onwards (sections 73 / 74 for earlier years)"],
             ["Minimum amount", "No notice if below 1,000 for the year"],
             ["Notice deadline", "42 months from the annual return due date (or from an erroneous refund)"],
             ["Order deadline", "12 months from the notice, extendable by up to six months"],
             ["Penalty - ordinary cases", "10% of tax or 10,000, whichever is higher"],
             ["Penalty - fraud or suppression", "Equal to the tax"]])
         + table(["When you pay tax and interest", "Ordinary case", "Fraud or suppression case"], [
             ["Before the notice", "No notice, no penalty (inform the officer)", "Plus 15% penalty"],
             ["Within 60 days of the notice", "No penalty; proceedings closed", "Plus 25% penalty"],
             ["Within 60 days of the order", "-", "Plus 50% penalty"]])
         + ul("<strong>Exception:</strong> where self-assessed tax or tax collected was not paid within 30 days of its due date, the 10% penalty applies even if you pay early.",
              "<strong>Other periods:</strong> a statement for other periods on the same grounds is treated as a notice.",
              "<strong>Older years:</strong> notices for FY 2023-24 and earlier still run under sections 73 and 74.")),
        ("/ What to do", "Handling a section 74A notice.",
         ul("<strong>Check the basics:</strong> the year, the 42-month limit, the amount and whether fraud or suppression is alleged.",
            "<strong>Reconcile quickly:</strong> GSTR-1, GSTR-3B, GSTR-2B and the annual return for the period.",
            "<strong>Decide in 60 days:</strong> pay the undisputed part with interest to remove or cut penalty; contest the rest.",
            "<strong>Reply with evidence:</strong> invoices, e-way bills, payment proof and reconciliations.",
            "<strong>Watch the order date:</strong> an order after 12 months (plus any valid extension) may be time-barred.",
            "<strong>Appeal route:</strong> first appeal, then the GST Appellate Tribunal - see the linked guides.")
         + call_box("a GST section 74A notice", ["Limitation and scope check",
                                                 "Reconciliation and reply",
                                                 "60-day payment decision",
                                                 "Personal hearing",
                                                 "Appeal planning"],
                    "Notice, tax period, returns, reconciliations, earlier replies.")
         + sources("CGST Act, 2017 section 74A (inserted by the Finance (No. 2) Act, 2024) as published by CBIC; TaxGuru, TaxTMI, TaxClue, VJM Global and ICAI branch commentary; site GST notice, DRC-07 demand order, appeal and GSTAT pages.")),
    ],
    faqs=[("Which GST notices fall under section 74A?", "Demands for tax not paid, short paid, erroneously refunded or wrongly availed credit for FY 2024-25 onwards."),
          ("What is the time limit for a section 74A notice?", "42 months from the due date of the annual return for that year, or from the date of an erroneous refund."),
          ("How long does the officer have to pass the order?", "12 months from the notice, extendable by up to six months by a senior officer before it expires."),
          ("What is the penalty under section 74A?", "10% of tax or 10,000, whichever is higher, in ordinary cases; equal to the tax in fraud or suppression cases."),
          ("Can I avoid penalty by paying early?", "In ordinary cases, paying tax and interest within 60 days of the notice means no penalty; in fraud cases the penalty drops to 25%."),
          ("What should I send to start?", "WhatsApp +91 78018 87130 or email info@bharatquantumprospera.com with the notice, period, returns and any reply. Or book a call directly.")],
    related=[("gst-demand-order-drc-07-what-to-do-time-barred-unsigned-order-rectification-section-161-payment-drc-03a-appeal-2026.html", "GST demand order (DRC-07) - what to do"),
             ("gst-appellate-tribunal-gstat-2026-appeal-time-limit-three-months-30-june-2026-backlog-pre-deposit-10-percent-benches-e-courts-portal.html", "GST Appellate Tribunal 2026"),
             ("gst-appeal-apl-01-section-107-time-limit-pre-deposit-format-appellate-authority-2026.html", "GST first appeal (APL-01)"),
             ("gst-notice-response-india-asmt-drc-gstr.html", "GST notice response")],
    cta_h="Received a GST show cause notice?", cta_b=C,
    keywords="section 74a gst, gst show cause notice fy 2024-25, section 74a time limit 42 months, section 74a penalty, gst notice 60 days no penalty, section 74a fraud penalty 15 25 50, section 73 74 replaced 74a, gst demand notice 2026, cgst 74a order 12 months, gst scn reply",
    desc="GST show cause notice under section 74A (FY 2024-25 onwards): notice within 42 months of the annual return due date, order within 12 months (+6), penalty 10% or 10,000 (ordinary) or equal to tax (fraud), no penalty if paid within 60 days in ordinary cases, 15% / 25% / 50% in fraud cases.",
    howto={"name": "How to handle a GST section 74A notice", "description": "Check, reconcile, decide, reply.", "steps": [
        {"name": "Check limits", "text": "Year, 42-month notice limit, amount, fraud allegation."},
        {"name": "Reconcile", "text": "GSTR-1, 3B, 2B and annual return."},
        {"name": "Decide in 60 days", "text": "Pay undisputed tax with interest; contest the rest."},
        {"name": "Reply and track", "text": "File evidence; watch the 12-month order limit."}]})]

for p in PAGES:
    html = page(slug=p["slug"], title=p["title"], description=p["desc"], keywords=p["keywords"], hero_kicker=p["kicker"],
                hero_title_html=f'{p["title"]}, <em>{p["em"]}</em>', hero_lead=p["lead"], sections=p["sections"], faqs=p["faqs"],
                related=[(h, "Related", t) for h, t in p["related"]], cta_headline=p["cta_h"], cta_body=p["cta_b"], howto=p["howto"])
    write_page(p["slug"], html)
print("Batch ST complete")
