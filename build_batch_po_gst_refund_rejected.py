# -*- coding: utf-8 -*-
"""Batch PO (30 Nov 2026): GST refund rejected - what to do. Sequence: deficiency memo (RFD-03, rule 90(3)) only says the application
is incomplete - correct and file afresh within the time limit; before rejecting any part of a refund the officer must issue a show
cause notice (RFD-08, rule 92(3)) and give 15 days to reply (RFD-09) and an opportunity of hearing; the order sanctioning or
rejecting is RFD-06; courts and GSTAT have set aside rejections passed without RFD-08, with shorter reply windows, or without a
pre-decisional hearing (Delhi High Court December 2025, GSTAT Thane, Taxmann on inadequate reply time); where the rejected refund
was of credit debited from the electronic credit ledger, the amount can be re-credited (rule 93, PMT-03) subject to the appeal
rules; appeal against RFD-06 lies to the appellate authority (see the site's GST appeal page for time limits and pre-deposit); a
fresh application must still be within the two-year time limit from the relevant date.
Demand: sweep ac316 (30 Nov 2026), all 7 markets: 'gst refund rejection order', 'gst refund rejection section' (coverage 0.50). GST
registration rejection / suspension, GSTR-9C, late fee and appeal pages already exist; no page on refund rejection. Exporters and
inverted-duty businesses with rejected refunds hire CAs. User steer 26 Nov 2026.
Facts (verified by web search 30 Nov 2026 - ICMAI CGST presentations listing RFD forms and rules, SCC Online, LiveLaw on Credit
Agricole CIB, Delhi High Court judgment (December 2025), Taxmann on inadequate SCN reply time, LiveLaw on GSTAT holding an appellate
hearing cannot cure failure to issue RFD-08, Supreme Today on rule 92(3), TaxTMI, GSTZen, Taxguru). Appeal time limits and
pre-deposit are not restated here (linked to the appeal page). No portal menu paths. advisory_lib.contact() is not used."""
import advisory_lib as A
from advisory_lib import ul, table, call_box, sources
from build_lib import page, write_page

A.UPDATED = "Last updated: 30 November 2026."
SLUG = "gst-refund-rejected-what-to-do-rfd-08-show-cause-notice-reply-rfd-09-rule-92-3-rfd-06-rejection-order-pmt-03-recredit-appeal-2026"

C = ("WhatsApp +91 78018 87130 or email info@bharatquantumprospera.com with the refund application (type and period), any "
     "deficiency memo, show cause notice or rejection order received, your reply if filed, the dates of each, and the documents "
     "behind the claim (shipping bills, invoices, statements). Or book a call directly.")
PAGES = [dict(
    slug=SLUG,
    title="GST Refund Rejected? What to Do (2026): RFD-08 Show Cause Notice, Reply in RFD-09, Rule 92(3) Hearing, RFD-06 Rejection Order, Re-credit and Appeal",
    em="a rejection without notice and hearing usually does not stand.",
    kicker="/ Exporters, inverted-duty businesses and refund claimants &middot; GST refund disputes &middot; Updated 2026-11-30",
    lead=("<strong>Before rejecting any part of a GST refund, the officer must issue a show cause notice in RFD-08, allow 15 days for a reply in RFD-09 and give a hearing (rule 92(3)); only then can the rejection order in RFD-06 be passed. "
          "Courts and the GST Appellate Tribunal have set aside rejections made without this. "
          "A deficiency memo is different - it only means the application is incomplete. After a rejection, the options are re-credit of debited credit, appeal, or a fresh claim within the time limit.</strong>"),
    sections=[
        ("/ The refund rejection sequence", "Know which stage you are at.",
         table(["Stage", "What it means and what to do"], [
             ["Deficiency memo (RFD-03)", "Application incomplete - fix the deficiency and file afresh within the time limit; not a rejection on merits"],
             ["Show cause notice (RFD-08)", "Officer proposes to reject all or part - reply within 15 days with documents"],
             ["Reply (RFD-09) and hearing", "Answer each ground; ask for and attend the personal hearing"],
             ["Order (RFD-06)", "Sanction or rejection - read the grounds against your reply"],
             ["Re-credit (PMT-03)", "Where the claim debited your credit ledger, the rejected amount can be re-credited, subject to appeal rules"],
             ["Appeal", "Against RFD-06 to the appellate authority, within the time limit - see the GST appeal page"]])
         + ul("<strong>Natural justice:</strong> rejections without RFD-08, with a shorter reply window than allowed, or without a hearing before the decision have been set aside by the Delhi High Court and GSTAT.",
              "<strong>Time limit:</strong> any fresh application must still fall within two years from the relevant date.")),
        ("/ Practical points", "Reply and appeal well.",
         ul("<strong>Common grounds:</strong> mismatch between returns and shipping bills or invoices, wrong refund formula, ineligible credit, missing statements, time-bar, and unexplained supplier credit.",
            "<strong>Reply point by point:</strong> address every ground in RFD-08 with reconciliations and documents; a vague reply invites rejection.",
            "<strong>Ask for the hearing in writing:</strong> keep proof; a rejection without hearing is a strong appeal ground.",
            "<strong>Check the order:</strong> an RFD-06 that ignores your reply or adds new grounds not in the notice can be challenged.",
            "<strong>Appeal or fresh claim:</strong> decide quickly - appeal limits run from the order date, and fresh claims face the two-year limit.",
            "<strong>Writ in extreme cases:</strong> where there is a clear breach of natural justice, High Courts have intervened directly.")
         + call_box("GST refund rejection help", ["Reply to RFD-08 show cause notice",
                                                  "Personal hearing representation",
                                                  "Review of RFD-06 order",
                                                  "Appeal drafting and filing",
                                                  "Re-credit and fresh claim planning"],
                    "Refund type and period, notices, orders, dates, documents.")
         + sources("CGST Act, 2017, sections 54 and 107; CGST Rules 90, 92 and 93; ICMAI CGST presentations; Delhi High Court judgment (December 2025); GSTAT Thane via LiveLaw; Taxmann, SCC Online, TaxTMI, GSTZen, Taxguru and Supreme Today reports; site GST refund for exporters, inverted duty refund and GST appeal pages.")),
    ],
    faqs=[("What happens before a GST refund is rejected?", "The officer must issue a show cause notice in RFD-08, allow 15 days for your reply in RFD-09 and give a hearing (rule 92(3)). Only then can a rejection order in RFD-06 be passed."),
          ("Is a deficiency memo the same as a refund rejection?", "No. A deficiency memo (RFD-03) only says the application is incomplete. Fix the deficiency and file a fresh application within the time limit."),
          ("Can a GST refund be rejected without a hearing?", "Rule 92(3) requires a notice and hearing. Courts and GSTAT have set aside rejections passed without RFD-08, with a shorter reply window, or without a pre-decisional hearing."),
          ("What happens to my credit if the refund is rejected?", "Where the refund was of credit debited from the electronic credit ledger, the rejected amount can be re-credited through PMT-03, subject to the appeal rules."),
          ("How do I appeal against a GST refund rejection order?", "File an appeal against the RFD-06 order with the appellate authority within the time limit. See our GST appeal page for the time limit and pre-deposit."),
          ("What should I send to start?", "WhatsApp +91 78018 87130 or email info@bharatquantumprospera.com with the refund application, notices and orders with dates, your reply and the supporting documents. Or book a call directly.")],
    related=[("gst-refund-for-exporters-igst-paid-or-lut-unused-itc-rfd-01-shipping-bill-time-limit-documents-2026.html", "GST refund for exporters"),
             ("gst-inverted-duty-structure-refund-rule-89-5-formula-inputs-only-2-years-rfd-01-90-percent-provisional-2026.html", "Inverted duty refund"),
             ("gst-appeal-apl-01-section-107-time-limit-pre-deposit-format-appellate-authority-2026.html", "GST appeal APL-01"),
             ("gst-registration-rejected-or-suspended-reg-03-reg-05-rule-21a-reg-31-what-to-do-2026.html", "GST registration rejected or suspended")],
    cta_h="GST refund rejected or notice received?", cta_b=C,
    keywords="gst refund rejected, gst refund rejection order, gst refund rejection section, rfd-08 show cause notice reply, rfd-09, rule 92(3), rfd-06 rejection order, gst refund deficiency memo rfd-03, pmt-03 re-credit, appeal against gst refund rejection",
    desc="GST refund rejected: officer must issue RFD-08, allow 15 days for reply in RFD-09 and give a hearing (rule 92(3)) before an RFD-06 rejection order; deficiency memo is different; re-credit through PMT-03; appeal or fresh claim within the time limit.",
    howto={"name": "How to respond to a GST refund rejection", "description": "Identify stage, reply, hear, appeal.", "steps": [
        {"name": "Identify the stage", "text": "Deficiency memo, show cause notice or rejection order."},
        {"name": "Reply to RFD-08", "text": "Answer every ground within 15 days with reconciliations and documents."},
        {"name": "Attend the hearing", "text": "Ask for the hearing in writing and attend it."},
        {"name": "Act on the order", "text": "Seek re-credit, appeal within the limit, or file afresh within two years."}]})]

for p in PAGES:
    html = page(slug=p["slug"], title=p["title"], description=p["desc"], keywords=p["keywords"], hero_kicker=p["kicker"],
                hero_title_html=f'{p["title"]}, <em>{p["em"]}</em>', hero_lead=p["lead"], sections=p["sections"], faqs=p["faqs"],
                related=[(h, "Related", t) for h, t in p["related"]], cta_headline=p["cta_h"], cta_body=p["cta_b"], howto=p["howto"])
    write_page(p["slug"], html)
print("Batch PO complete")
