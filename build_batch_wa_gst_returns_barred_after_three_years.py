# -*- coding: utf-8 -*-
"""Batch WA (1 Dec 2026): GST returns barred after three years from the due date. Verified: Finance Act 2023 inserted a bar on furnishing a
return after three years from its due date - section 39(11) for GSTR-3B (CBIC tax repository section 39 text; TaxGuru), with parallel
provisions for GSTR-1 (section 37), GSTR-9 (section 44) and GSTR-8 (section 52) (Taxmann; Business Standard; BDO; Tally); effective
date 1 October 2023 as reported (one commentary; CBIC text) - stated as reported; portal enforcement under GSTN advisories (Maharashtra
GST copies of advisories 290, 353, 370, 379; Taxmann; Upstox) - enforcement start reported differently (July 2025 / September 2025 /
October 2025 tax periods) - attributed; filing beyond three years only through a conditional officer-approved process, as reported
(one source) - attributed; section 16(4) ITC time limit is separate (Tally) - stated. No fees, no late fee amounts."""
import advisory_lib as A
from advisory_lib import ul, table, call_box, sources
from build_lib import page, write_page

A.UPDATED = "Last updated: 1 December 2026."
SLUG = "gst-returns-barred-after-three-years-from-due-date-section-39-11-finance-act-2023-gstr-1-gstr-3b-gstr-9-gstn-advisory-2025-what-to-do"

P = {
    "due": "gst-return-filing-2026-due-dates-gstr-1-gstr-3b-qrmp-cmp-08-gstr-9-process-late-fee.html",
    "cancel": "gst-registration-cancellation-reg-16-reg-19-gstr-10-revocation-reg-21-certificate-download-2026.html",
    "drc07": "gst-demand-order-drc-07-what-to-do-time-barred-unsigned-order-rectification-section-161-payment-drc-03a-appeal-2026.html",
    "itc": "what-is-input-tax-credit-and-how-to-claim-india-gst.html",
    "lock": "gstr-1a-amendment-return-and-gstr-3b-hard-locking-2026-notification-12-2024-july-2025-non-editable-liability-table-3-2-how-to-correct-errors.html",
    "nhub": "gst-notices-and-litigation-hub-india-2026-drc-01c-asmt-10-audit-summons-74a-drc-07-128a-appeal-apl-01-gstat-stage-by-stage-guide.html",
}
def L(k, t):
    return f'<a href="{P[k]}">{t}</a>'

C = ("WhatsApp +91 78018 87130 or email info@bharatquantumprospera.com with your GSTIN, the list of pending returns and periods, any notices "
     "and the registration status. Or book a call directly.")
PAGES = [dict(
    slug=SLUG,
    title="GST Returns Barred After Three Years (2026): Section 39(11) and the Finance Act 2023 Time Limit, Which Returns Are Covered, Portal Blocking and What to Do About Old Pending Returns",
    em="miss the three-year window and the portal will not let you file that return.",
    kicker="/ GST-registered businesses with old pending returns &middot; GST compliance &middot; Updated 2026-12-01",
    lead=("<strong>The Finance Act 2023 introduced a hard limit: a GST return cannot be furnished after three years from its due date. The bar sits in section 39(11) for GSTR-3B, with parallel provisions for GSTR-1, the annual return GSTR-9 and GSTR-8, and is reported to apply from 1 October 2023. "
          "GSTN has issued advisories enforcing it on the portal, though sources give different start points (July, September or October 2025 tax periods). "
          "Businesses with old pending returns should file them before they cross the three-year mark; reports suggest later filing needs an officer-approved unbarring process, and the separate section 16(4) deadline for claiming input tax credit still applies.</strong>"),
    sections=[
        ("/ The rule at a glance", "Which returns, from when.",
         table(["Point", "Position"], [
             ["Rule", "No return can be filed after three years from its due date"],
             ["Law", "Finance Act 2023 - section 39(11) for GSTR-3B; parallel provisions for GSTR-1 (s.37), GSTR-9 (s.44), GSTR-8 (s.52)"],
             ["Effective in law", "1 October 2023, as reported"],
             ["Portal enforcement", "Under GSTN advisories - start reported as July, September or October 2025 tax periods"],
             ["After the bar", "Filing only through a conditional, officer-approved process, as reported"],
             ["Input tax credit", "Section 16(4) time limit is separate and may already have expired"]])
         + ul("<strong>Due dates:</strong> see " + L("due", "GST return due dates") + ".",
              "<strong>Cancelled registrations:</strong> pending returns matter for revocation - see " + L("cancel", "GST registration cancellation and revocation") + ".",
              "<strong>Credit timing:</strong> see " + L("itc", "input tax credit") + ".")),
        ("/ What businesses should do", "Practical points.",
         ul("<strong>List pending returns:</strong> check the portal for unfiled GSTR-1, GSTR-3B and GSTR-9 by period.",
            "<strong>File the oldest first:</strong> periods closest to three years from their due date are at most risk.",
            "<strong>Expect late fees and interest:</strong> they still apply to late returns.",
            "<strong>Check liability before filing:</strong> GSTR-3B liability is now auto-populated and locked - see " + L("lock", "GSTR-3B hard locking") + ".",
            "<strong>Already barred?</strong> Take advice on the unbarring process and any demand - see " + L("drc07", "demand orders") + ".",
            "<strong>Notices:</strong> see the " + L("nhub", "GST notices hub") + ".")
         + call_box("old pending GST returns", ["Pending return review",
                                                "Priority filing plan",
                                                "Liability and credit reconciliation",
                                                "Revocation support",
                                                "Notice and demand replies"],
                    "GSTIN, pending return list, notices, registration status.")
         + sources("CGST Act 2017 sections 37, 39(11), 44 and 52 as amended by Finance Act 2023; CBIC tax information repository; GSTN advisories on barring of returns after three years; Taxmann, Business Standard, BDO, Tally Solutions, TaxGuru, Upstox, CAclubindia.")),
    ],
    faqs=[("Can I file a GST return after three years?", "No. Since the Finance Act 2023 amendment, a return cannot be furnished after three years from its due date; reports suggest only an officer-approved unbarring process remains."),
          ("Which GST returns does the three-year bar cover?", "GSTR-3B (section 39(11)), GSTR-1 (section 37), GSTR-9 (section 44) and GSTR-8 (section 52)."),
          ("When did the three-year bar start?", "It is reported to apply in law from 1 October 2023; portal enforcement started under 2025 GSTN advisories, with sources giving different tax periods."),
          ("Does filing within three years protect my input tax credit?", "Not necessarily - the separate section 16(4) time limit for claiming credit may already have passed."),
          ("Do late fees still apply to old returns?", "Yes, late fees and interest continue to apply to returns filed late."),
          ("What should I send to start?", "WhatsApp +91 78018 87130 or email info@bharatquantumprospera.com with your GSTIN and pending return list. Or book a call directly.")],
    related=[(P["due"], "GST return due dates"),
             (P["lock"], "GSTR-1A and GSTR-3B hard locking"),
             (P["cancel"], "GST cancellation and revocation"),
             (P["nhub"], "GST notices hub")],
    cta_h="Old GST returns still pending?", cta_b=C,
    keywords="gst return three year time limit, section 39(11) gst, gst return cannot be filed after 3 years, gstn advisory three years return barred, finance act 2023 gst return time limit, gstr-3b time barred, gstr-1 three years, gstr-9 time limit three years, pending gst returns file before expiry, gst return unbarring",
    desc="GST returns barred after three years (2026): Finance Act 2023 section 39(11) and parallel provisions for GSTR-1, GSTR-9 and GSTR-8 bar filing after three years from due date (reported effective 1 October 2023); portal enforcement under 2025 GSTN advisories with differing start dates; officer-approved unbarring as reported; section 16(4) separate.",
    howto={"name": "How to deal with old pending GST returns", "description": "List, prioritise, reconcile, file.", "steps": [
        {"name": "List", "text": "Identify all pending returns and their due dates."},
        {"name": "Prioritise", "text": "File those nearest the three-year mark first."},
        {"name": "Reconcile", "text": "Match liability and credit with books."},
        {"name": "File", "text": "File returns and pay late fees and interest."}]})]

for p in PAGES:
    html = page(slug=p["slug"], title=p["title"], description=p["desc"], keywords=p["keywords"], hero_kicker=p["kicker"],
                hero_title_html=f'{p["title"]}, <em>{p["em"]}</em>', hero_lead=p["lead"], sections=p["sections"], faqs=p["faqs"],
                related=[(h, "Related", t) for h, t in p["related"]], cta_headline=p["cta_h"], cta_body=p["cta_b"], howto=p["howto"])
    write_page(p["slug"], html)
print("Batch WA complete")
