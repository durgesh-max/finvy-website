# -*- coding: utf-8 -*-
"""Batch YA (6 Dec 2026): GST / GSTR-3B late fee waiver - demand sweep ac345 (6 Dec) found 'gst late fee waiver', '... amnesty scheme',
'... request letter format', '... notification' in all 7 markets; site had no page on the 57th GST Council late-fee recommendation.
Verified from 2+ sources: 57th GST Council recommended that no late fee be charged on a delayed GSTR-3B for taxpayers with aggregate turnover
up to INR 5 crore in the preceding financial year if filed by the end of the month in which it was due (Taxscan; TaxGuru; CAclubindia;
gstconsultancy); interest is NOT waived (Taxscan; gstconsultancy); effective only once notified - not notified as of 15 Oct 2026 per
gstconsultancy, and no later notification found in our searches - stated as recommended / check status. Current GSTR-3B late fee: INR 50 a day
(25 CGST + 25 SGST), INR 20 a day for nil returns, nil-return cap INR 500 per return (ClearTax; Bajaj Finserv); caps for returns with tax
depend on turnover band - sources conflict on amounts, NOT stated. One source says composition taxpayers are outside the waiver - attributed.
Officers cannot waive a late fee case by case; relief comes by government notification (past waivers 2017-2023 via notifications - Taxscan,
Business Standard). No professional fees."""
import advisory_lib as A
from advisory_lib import ul, table, call_box, sources
from build_lib import page, write_page

A.UPDATED = "Last updated: 6 December 2026."
SLUG = "gst-late-fee-waiver-2026-gstr-3b-small-taxpayers-5-crore-filed-by-end-of-month-57th-gst-council-not-yet-notified-current-late-fee-interest"

P = {
    "returns": "gst-return-filing-2026-due-dates-gstr-1-gstr-3b-qrmp-cmp-08-gstr-9-process-late-fee.html",
    "cancel": "gst-registration-cancellation-new-rule-20-from-1-november-2026-notification-05-2026-central-tax-reg-16-30-days-pending-returns-automatic-cancellation-reg-34-to-reg-37-april-2027.html",
    "council": "gst-changes-from-1-november-2026-57th-gst-council-cbic-circulars.html",
    "consult": "gst-consultant-online-india-registration-returns-lut-refund-notice-reply-gstr-9-near-me-2026.html",
}
def L(k, t):
    return f'<a href="{P[k]}">{t}</a>'

C = ("WhatsApp +91 78018 87130 or email info@bharatquantumprospera.com with your GSTIN state, the returns pending, the months involved and "
     "whether any notice has arrived. Or book a call directly.")
PAGES = [dict(
    slug=SLUG,
    title="GST Late Fee Waiver 2026: GSTR-3B Relief for Small Taxpayers Filing by Month-End (57th GST Council), Status, Current Late Fee and Interest",
    em="the relief is a recommendation until it is notified - file on time and keep paying interest on late tax.",
    kicker="/ Small businesses, freelancers and startups registered under GST &middot; GST returns &middot; Updated 2026-12-06",
    lead=("<strong>The 57th GST Council recommended that taxpayers with aggregate turnover up to INR 5 crore in the preceding financial year pay no late fee on a delayed GSTR-3B if they file it by the end of the month in which it was due. "
          "Interest on tax paid late is not waived. "
          "The relief takes effect only once the government notifies it - reports as of mid-October 2026 said it had not been notified, and we found no later notification, so check the current status before relying on it. "
          "Until then the existing late fee applies: INR 50 a day for GSTR-3B (INR 25 CGST and INR 25 SGST), or INR 20 a day for a nil return, capped at INR 500 per nil return.</strong>"),
    sections=[
        ("/ The recommendation versus the current rule", "What changes, and what does not.",
         table(["Point", "Position"], [
             ["Who the recommendation covers", "Taxpayers with aggregate turnover up to INR 5 crore in the preceding financial year"],
             ["Condition", "Delayed GSTR-3B filed by the end of the month in which it was due"],
             ["Late fee under the recommendation", "Nil, once notified"],
             ["Interest on late tax", "Still payable - not part of the relief"],
             ["Status", "Recommended; check for a CBIC notification before relying on it"],
             ["Current GSTR-3B late fee", "INR 50 a day (INR 25 CGST + INR 25 SGST); INR 20 a day for nil returns"],
             ["Nil-return cap", "INR 500 per return; caps for other returns depend on turnover band"],
             ["Composition taxpayers", "One source says they are outside this relief, as it is tied to GSTR-3B"]])
         + ul("<strong>All due dates and the filing process:</strong> see " + L("returns", "GST return filing due dates and late fees") + ".",
              "<strong>Other 57th Council changes:</strong> see " + L("council", "GST changes from 1 November 2026") + ".",
              "<strong>Months of returns pending?</strong> registration can now be cancelled automatically - see " + L("cancel", "the new GST cancellation rule") + ".")),
        ("/ Can a GST late fee be waived on request?", "What actually works.",
         ul("<strong>No case-by-case waiver:</strong> an officer cannot cancel a late fee on a request letter; relief comes only through a government notification.",
            "<strong>Past relief came by notification:</strong> earlier waivers and caps for GSTR-3B and annual returns were all issued as notifications for a set period.",
            "<strong>Clear the backlog first:</strong> pending returns block e-way bills and can lead to registration cancellation.",
            "<strong>Interest keeps running:</strong> pay the tax as early as possible even if the return is late.",
            "<strong>Watch for a notification:</strong> if the month-end relief is notified, check whether it applies to your period.",
            "<strong>Already received a notice?</strong> reply on time - see " + L("consult", "GST help for returns and notices") + ".")
         + call_box("late GST returns", ["Catch-up filing of pending GSTR-3B and GSTR-1",
                                         "Late fee and interest computation",
                                         "Checking whether a notified waiver applies",
                                         "Registration cancellation and revocation",
                                         "GST notice replies"],
                    "GSTIN state, pending months, any notice.")
         + sources("57th GST Council recommendations (October 2026); CGST Act 2017 provisions on late fee and interest; CBIC notifications on GSTR-3B late fee; Taxscan; TaxGuru; CAclubindia; ClearTax; Bajaj Finserv; gstconsultancy (status as of 15 October 2026).")),
    ],
    faqs=[("Is the GST late fee waived for small taxpayers now?", "The 57th GST Council recommended no late fee on a delayed GSTR-3B for turnover up to INR 5 crore if filed by the end of the due month, but it applies only once notified - check the current status."),
          ("Is interest also waived?", "No - interest on tax paid late is still payable under the recommendation."),
          ("What is the current late fee for GSTR-3B?", "INR 50 a day (INR 25 CGST and INR 25 SGST), or INR 20 a day for a nil return, capped at INR 500 per nil return."),
          ("Can I write to the GST officer to waive the late fee?", "No - officers cannot waive a late fee case by case; relief comes only through a government notification."),
          ("Does the relief cover composition taxpayers?", "One source says no, because the recommendation is tied to GSTR-3B; check the notification once issued."),
          ("What should I send to start?", "WhatsApp +91 78018 87130 or email info@bharatquantumprospera.com with the pending months and any notice. Or book a call directly.")],
    related=[(P["returns"], "GST return due dates and late fees"),
             (P["cancel"], "New GST registration cancellation rule"),
             (P["council"], "GST changes from 1 November 2026"),
             (P["consult"], "GST help for returns and notices")],
    cta_h="Behind on GST returns?", cta_b=C,
    keywords="gst late fee waiver, gst late fee waiver 2026, gstr 3b late fee waiver small taxpayers, gst late fee waiver 57th gst council, gst late fee waiver request letter, gst amnesty scheme late fee, gstr 3b late fee per day, gst late fee nil return 500, gst late fee interest 2026, gst late fee waiver notification",
    desc="GST late fee waiver 2026: the 57th GST Council recommended no GSTR-3B late fee for turnover up to INR 5 crore if filed by the end of the due month - effective only once notified, interest not waived; current late fee INR 50 a day (INR 20 nil, capped INR 500).",
    howto={"name": "How to handle a late GSTR-3B", "description": "Pay tax, file, check relief, clear backlog.", "steps": [
        {"name": "Pay tax", "text": "Pay the tax due as early as possible to limit interest."},
        {"name": "File", "text": "File the delayed GSTR-3B, ideally within the same month."},
        {"name": "Check relief", "text": "Check whether the month-end late fee relief has been notified for your period."},
        {"name": "Clear backlog", "text": "File all pending returns to avoid blocks and cancellation."}]})]

for p in PAGES:
    html = page(slug=p["slug"], title=p["title"], description=p["desc"], keywords=p["keywords"], hero_kicker=p["kicker"],
                hero_title_html=f'{p["title"]}, <em>{p["em"]}</em>', hero_lead=p["lead"], sections=p["sections"], faqs=p["faqs"],
                related=[(h, "Related", t) for h, t in p["related"]], cta_headline=p["cta_h"], cta_body=p["cta_b"], howto=p["howto"])
    write_page(p["slug"], html)
print("Batch YA complete")
