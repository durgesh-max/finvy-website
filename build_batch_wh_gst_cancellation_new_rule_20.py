# -*- coding: utf-8 -*-
"""Batch WH (2 Dec 2026): New rule 20 of the CGST Rules - cancellation of GST registration on request, from 1 November 2026. Verified from
2+ sources: Notification 05/2026-Central Tax dated 26 October 2026 (G.S.R. 919(E)) - Central Goods and Services Tax (Amendment) Rules
2026 - substitutes rule 20 with effect from 1 November 2026, as phase 1 of the registration cancellation reforms recommended at the 57th
GST Council (Taxscan; StaffNews gazette copy; SAG Infotech; A2Z Taxcorp; CalcGuru); application in FORM GST REG-16 within 30 days of the
event (SAG Infotech; A2Z Taxcorp); filing pending returns is a precondition to applying (SAG Infotech; A2Z Taxcorp); deficiency notice in
REG-03 with reply in REG-04, approval in REG-19 or rejection in REG-05 (SAG Infotech; commentary) - deemed rejection form REG-05A
reported by one source - attributed; sub-rules (14) to (20) effective 1 November 2026 but FORMS GST REG-34 to REG-37 from 1 April 2027
(SAG Infotech; A2Z Taxcorp); rule 21 (suo motu cancellation) also substituted from 1 November 2026 (commentary); amendments to REG-16 and
rule 44 from 1 December 2026 (A2Z Taxcorp; CalcGuru); CBIC FAQs describe which applications are processed automatically (Taxscan) -
thresholds reported differently across sources - NOT stated. Notification 08/2026 NOT stated (unverified). No fees."""
import advisory_lib as A
from advisory_lib import ul, table, call_box, sources
from build_lib import page, write_page

A.UPDATED = "Last updated: 2 December 2026."
SLUG = "gst-registration-cancellation-new-rule-20-from-1-november-2026-notification-05-2026-central-tax-reg-16-30-days-pending-returns-automatic-cancellation-reg-34-to-reg-37-april-2027"

P = {
    "cancel": "gst-registration-cancellation-reg-16-reg-19-gstr-10-revocation-reg-21-certificate-download-2026.html",
    "nov": "gst-changes-from-1-november-2026-57th-gst-council-cbic-circulars.html",
    "close": "business-closure-hub-india-2026-close-company-stk-2-llp-form-24-partnership-dissolution-sole-proprietorship-dormant-gst-cancellation.html",
    "bar": "gst-returns-barred-after-three-years-from-due-date-section-39-11-finance-act-2023-gstr-1-gstr-3b-gstr-9-gstn-advisory-2025-what-to-do.html",
    "hub": "gst-hub-small-business-india-2026-registration-composition-1-5-crore-rates-returns-gstr-1-3b-itc-17-5-e-invoice-cancellation-notices.html",
}
def L(k, t):
    return f'<a href="{P[k]}">{t}</a>'

C = ("WhatsApp +91 78018 87130 or email info@bharatquantumprospera.com with your GSTIN, the reason for cancellation, the date of the event, "
     "and your list of pending returns. Or book a call directly.")
PAGES = [dict(
    slug=SLUG,
    title="GST Registration Cancellation Under the New Rule 20 (From 1 November 2026): Notification 05/2026-Central Tax, REG-16 Within 30 Days, Pending Returns First, Automatic Processing and the REG-34 to REG-37 Forms From April 2027",
    em="the rules for closing a GSTIN changed on 1 November 2026 - file pending returns before you apply.",
    kicker="/ Businesses closing, merging or moving below the threshold &middot; GST registration &middot; Updated 2026-12-02",
    lead=("<strong>Notification 05/2026-Central Tax of 26 October 2026 replaced rule 20 of the CGST Rules with effect from 1 November 2026, as the first phase of the registration cancellation reforms recommended at the 57th GST Council. "
          "A registered person who wants to cancel must apply in FORM GST REG-16 within 30 days of the event, and all pending returns must be filed before the application can be submitted. "
          "The officer can raise a deficiency notice in REG-03, and then approves in REG-19 or rejects in REG-05. CBIC FAQs describe which applications are processed automatically. "
          "Some new sub-rules apply from 1 November 2026, but their forms, REG-34 to REG-37, start only on 1 April 2027, and changes to REG-16 and rule 44 apply from 1 December 2026.</strong>"),
    sections=[
        ("/ The new rule 20 at a glance", "What changed and when.",
         table(["Point", "Position"], [
             ["Legal basis", "Notification 05/2026-Central Tax, 26 October 2026 - rule 20 substituted"],
             ["Effective", "1 November 2026 (phase 1 of the 57th GST Council reforms)"],
             ["Application", "FORM GST REG-16 within 30 days of the event"],
             ["Precondition", "All pending returns filed before applying"],
             ["Officer action", "Deficiency notice REG-03 and reply REG-04; approval REG-19 or rejection REG-05"],
             ["Automatic processing", "CBIC FAQs explain which applications qualify - thresholds reported differently, check the FAQs"],
             ["REG-16 and rule 44 changes", "From 1 December 2026"],
             ["New forms REG-34 to REG-37", "From 1 April 2027 (linked sub-rules effective 1 November 2026)"],
             ["Suo motu cancellation", "Rule 21 also substituted from 1 November 2026"]])
         + ul("<strong>Full cancellation process:</strong> see " + L("cancel", "GST registration cancellation and revocation") + ".",
              "<strong>Other November changes:</strong> see " + L("nov", "GST changes from 1 November 2026") + ".",
              "<strong>Closing the whole business:</strong> see the " + L("close", "business closure hub") + ".")),
        ("/ How to cancel without getting stuck", "Practical points.",
         ul("<strong>Note the event date:</strong> the 30-day window runs from closure, transfer or the other triggering event.",
            "<strong>Clear returns first:</strong> file every pending GSTR-1 and GSTR-3B - old returns may be time-barred, see " + L("bar", "the three-year bar") + ".",
            "<strong>Stock and capital goods:</strong> work out the credit to be reversed on closing stock before applying.",
            "<strong>Reply on time:</strong> answer any REG-03 notice quickly to avoid rejection.",
            "<strong>Final return:</strong> plan the final return after cancellation is approved.",
            "<strong>GST basics:</strong> see the " + L("hub", "GST hub") + ".")
         + call_box("GST registration cancellation", ["Pending return clean-up",
                                                      "Credit reversal on closing stock",
                                                      "REG-16 application",
                                                      "Deficiency notice replies",
                                                      "Final return and closure"],
                    "GSTIN, reason, event date, pending returns.")
         + sources("Notification 05/2026-Central Tax dated 26 October 2026 (G.S.R. 919(E)), Central Goods and Services Tax (Amendment) Rules 2026; CBIC FAQs on cancellation of registration; Taxscan, SAG Infotech, A2Z Taxcorp, CalcGuru, StaffNews, Corpseed.")),
    ],
    faqs=[("What changed in GST registration cancellation from 1 November 2026?", "Rule 20 of the CGST Rules was substituted by Notification 05/2026-Central Tax: apply in REG-16 within 30 days of the event, after filing all pending returns."),
          ("Can I apply for GST cancellation with pending returns?", "No. Filing pending returns is a precondition to submitting the application under the new rule 20."),
          ("Is GST cancellation now automatic?", "CBIC FAQs describe automatic processing for certain applications; check whether yours qualifies, as thresholds are reported differently."),
          ("What are FORMS GST REG-34 to REG-37?", "New forms linked to sub-rules (14) to (20) of the new rule 20; the forms apply from 1 April 2027."),
          ("What happens after I apply?", "The officer may issue a deficiency notice in REG-03, then approve in REG-19 or reject in REG-05."),
          ("What should I send to start?", "WhatsApp +91 78018 87130 or email info@bharatquantumprospera.com with your GSTIN, reason and pending returns. Or book a call directly.")],
    related=[(P["cancel"], "GST cancellation and revocation"),
             (P["nov"], "GST changes from 1 November 2026"),
             (P["close"], "Business closure hub"),
             (P["bar"], "GST returns barred after three years")],
    cta_h="Closing your GST registration?", cta_b=C,
    keywords="gst cancellation new rule 20, notification 05/2026 central tax, gst registration cancellation 1 november 2026, reg-16 30 days, gst cancellation pending returns, automatic gst cancellation, reg-34 reg-37 april 2027, cgst amendment rules 2026 registration, rule 21 substituted, how to cancel gst registration 2026",
    desc="GST registration cancellation under the new rule 20 from 1 November 2026: Notification 05/2026-Central Tax; REG-16 within 30 days; pending returns must be filed first; REG-03 / REG-19 / REG-05; CBIC FAQs on automatic processing; REG-16 and rule 44 changes from 1 December 2026; REG-34 to REG-37 from 1 April 2027.",
    howto={"name": "How to cancel GST registration under the new rule 20", "description": "Date, clear, apply, close.", "steps": [
        {"name": "Date", "text": "Record the event date - the 30-day window starts there."},
        {"name": "Clear", "text": "File all pending returns and work out credit reversal."},
        {"name": "Apply", "text": "File REG-16 and answer any REG-03 notice."},
        {"name": "Close", "text": "File the final return after approval."}]})]

for p in PAGES:
    html = page(slug=p["slug"], title=p["title"], description=p["desc"], keywords=p["keywords"], hero_kicker=p["kicker"],
                hero_title_html=f'{p["title"]}, <em>{p["em"]}</em>', hero_lead=p["lead"], sections=p["sections"], faqs=p["faqs"],
                related=[(h, "Related", t) for h, t in p["related"]], cta_headline=p["cta_h"], cta_body=p["cta_b"], howto=p["howto"])
    write_page(p["slug"], html)
print("Batch WH complete")
