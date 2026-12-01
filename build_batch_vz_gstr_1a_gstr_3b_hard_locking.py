# -*- coding: utf-8 -*-
"""Batch VZ (1 Dec 2026): GSTR-1A and GSTR-3B hard locking. Verified: GSTR-1A reintroduced from the July 2024 tax period by Notification
12/2024-Central Tax (dated 10 July 2024) as an optional amendment return between GSTR-1 and GSTR-3B; Notification text amends rules 21,
21A and 36 to refer to GSTR-1 'as amended in FORM GSTR-1A if any' (GST Council PDF; CalcGuru; ClearTax); GSTR-1A can be filed only until
the GSTR-3B for that period is filed (CalcGuru; ClearTax); auto-populated output liability in GSTR-3B (from GSTR-1 / 1A / IFF) hard-locked
- non-editable - from the July 2025 tax period per GSTN advisory of 7 June 2025, as most sources report (ClearTax; IndiaFilings;
Lakshmikumaran & Sridharan; CAclubindia); separate advisories on system-locked Table 3.2 (inter-state supplies to unregistered persons /
composition / UIN) with differing start dates (April 2025; November 2025 tax period per a 5 December 2025 advisory) (Taxscan; StudyCafe;
Maharashtra GST copy of GSTN advisory 386) - attributed as differing; corrections go through GSTR-1A or later GSTR-1 amendments. Rule
59(4A) not stated. Three-year time bar on returns NOT stated (not verified this round). No fees."""
import advisory_lib as A
from advisory_lib import ul, table, call_box, sources
from build_lib import page, write_page

A.UPDATED = "Last updated: 1 December 2026."
SLUG = "gstr-1a-amendment-return-and-gstr-3b-hard-locking-2026-notification-12-2024-july-2025-non-editable-liability-table-3-2-how-to-correct-errors"

P = {
    "ims": "gst-invoice-management-system-ims-accept-reject-pending-gstr-2b-gstr-3b-deemed-acceptance-credit-notes-14th-recompute-2026.html",
    "due": "gst-return-filing-2026-due-dates-gstr-1-gstr-3b-qrmp-cmp-08-gstr-9-process-late-fee.html",
    "drc": "gst-drc-01c-drc-01b-notice-reply-itc-mismatch-gstr-2b-3b-liability-mismatch-gstr-1-3b-rule-88c-88d-2026.html",
    "einv": "gst-e-invoicing-applicability-5-crore-30-day-reporting-limit-irn-exemptions-cancellation-2026.html",
    "hub": "gst-hub-small-business-india-2026-registration-composition-1-5-crore-rates-returns-gstr-1-3b-itc-17-5-e-invoice-cancellation-notices.html",
    "nhub": "gst-notices-and-litigation-hub-india-2026-drc-01c-asmt-10-audit-summons-74a-drc-07-128a-appeal-apl-01-gstat-stage-by-stage-guide.html",
}
def L(k, t):
    return f'<a href="{P[k]}">{t}</a>'

C = ("WhatsApp +91 78018 87130 or email info@bharatquantumprospera.com with your GSTIN, the period, what went wrong in GSTR-1 or GSTR-3B, "
     "and any notice. Or book a call directly.")
PAGES = [dict(
    slug=SLUG,
    title="GSTR-1A and GSTR-3B Hard Locking (2026): Fix GSTR-1 Errors Before GSTR-3B, Non-Editable Auto-Populated Liability From July 2025, Table 3.2 Locking and What to Do",
    em="GSTR-3B liability can no longer be edited - fix mistakes through GSTR-1A before you file.",
    kicker="/ GST-registered businesses and accountants &middot; GST returns &middot; Updated 2026-12-01",
    lead=("<strong>GSTR-1A is an optional amendment return, brought back from the July 2024 tax period by Notification 12/2024-Central Tax, that lets a supplier correct or add details reported in GSTR-1 for the same period - but only until the GSTR-3B for that period is filed. "
          "That matters because, as most sources report from a GSTN advisory of 7 June 2025, the output liability auto-populated in GSTR-3B from GSTR-1, GSTR-1A and IFF is hard-locked and cannot be edited from the July 2025 tax period. "
          "Separate advisories also lock Table 3.2, with sources giving different start dates, so errors now have to be fixed at source before GSTR-3B.</strong>"),
    sections=[
        ("/ The rules at a glance", "GSTR-1A and the lock.",
         table(["Point", "Position"], [
             ["GSTR-1A", "Optional amendment return for the same period's GSTR-1"],
             ["Legal basis", "Notification 12/2024-Central Tax, from the July 2024 tax period"],
             ["Deadline", "Only until GSTR-3B for that period is filed"],
             ["GSTR-3B liability", "Auto-populated from GSTR-1 / 1A / IFF and non-editable from the July 2025 tax period, as most sources report"],
             ["Table 3.2", "System-locked under separate advisories - start dates reported differently"],
             ["How to correct", "Use GSTR-1A before filing GSTR-3B, or later GSTR-1 amendments"],
             ["Buyer side", "Corrections flow to the buyer through IMS"]])
         + ul("<strong>Buyer view:</strong> see the " + L("ims", "Invoice Management System") + ".",
              "<strong>Due dates:</strong> see " + L("due", "GST return due dates") + ".",
              "<strong>Mismatch notices:</strong> see " + L("drc", "DRC-01C and GSTR-1 / 3B mismatches") + ".")),
        ("/ What businesses should do", "Practical points.",
         ul("<strong>Check GSTR-1 before the 3B deadline:</strong> review the auto-populated GSTR-3B draft as soon as GSTR-1 is filed.",
            "<strong>Use GSTR-1A quickly:</strong> once GSTR-3B is filed, the window for that period closes.",
            "<strong>Fix invoices at source:</strong> e-invoices and GSTR-1 data drive the liability - see " + L("einv", "e-invoicing rules") + ".",
            "<strong>Table 3.2:</strong> check place-of-supply details for unregistered and composition buyers before filing.",
            "<strong>Keep a trail:</strong> note what was corrected and why, for future notices - see the " + L("nhub", "GST notices hub") + ".",
            "<strong>GST basics:</strong> see the " + L("hub", "GST hub for small businesses") + ".")
         + call_box("GST return corrections", ["GSTR-1 and GSTR-1A review",
                                               "GSTR-3B preparation",
                                               "Error correction planning",
                                               "Reconciliation with books",
                                               "Notice replies"],
                    "GSTIN, period, error details, notices.")
         + sources("Notification 12/2024-Central Tax; GSTN advisories on GSTR-3B (7 June 2025) and Table 3.2; GST Council; ClearTax, IndiaFilings, Lakshmikumaran & Sridharan, CAclubindia, CalcGuru, Taxscan, StudyCafe.")),
    ],
    faqs=[("What is GSTR-1A?", "An optional amendment return, from the July 2024 tax period under Notification 12/2024-Central Tax, to correct or add GSTR-1 details for the same period."),
          ("When can GSTR-1A be filed?", "After GSTR-1 and only until the GSTR-3B for that period is filed."),
          ("Can I edit liability in GSTR-3B now?", "No. Auto-populated output liability is hard-locked from the July 2025 tax period, as most sources report."),
          ("What is the Table 3.2 lock?", "Separate advisories system-lock Table 3.2 of GSTR-3B; sources give different start dates."),
          ("How do I fix a GSTR-1 mistake after the lock?", "File GSTR-1A before GSTR-3B for that period, or amend in a later GSTR-1."),
          ("What should I send to start?", "WhatsApp +91 78018 87130 or email info@bharatquantumprospera.com with your GSTIN, period and error details. Or book a call directly.")],
    related=[(P["ims"], "GST Invoice Management System"),
             (P["due"], "GST return due dates"),
             (P["drc"], "DRC-01C and mismatches"),
             (P["hub"], "GST hub for small businesses")],
    cta_h="Stuck with a locked GSTR-3B?", cta_b=C,
    keywords="gstr-1a, gstr 1a amendment return, notification 12/2024 gstr-1a, gstr-3b hard locking, gstr 3b non editable july 2025, gstr-3b table 3.2 locked, how to correct gstr-1 error, gstr-1a due date before gstr-3b, gst return changes 2025, gstr 3b locked liability",
    desc="GSTR-1A and GSTR-3B hard locking 2026: GSTR-1A optional amendment return from July 2024 (Notification 12/2024-CT), only until GSTR-3B is filed; auto-populated GSTR-3B liability non-editable from July 2025 tax period as most sources report; Table 3.2 lock dates differ; fix errors at source.",
    howto={"name": "How to correct GSTR-1 errors under the lock", "description": "File, review, amend, file.", "steps": [
        {"name": "File", "text": "File GSTR-1 for the period."},
        {"name": "Review", "text": "Check the auto-populated GSTR-3B draft."},
        {"name": "Amend", "text": "File GSTR-1A to fix errors before GSTR-3B."},
        {"name": "File", "text": "File GSTR-3B once liability is correct."}]})]

for p in PAGES:
    html = page(slug=p["slug"], title=p["title"], description=p["desc"], keywords=p["keywords"], hero_kicker=p["kicker"],
                hero_title_html=f'{p["title"]}, <em>{p["em"]}</em>', hero_lead=p["lead"], sections=p["sections"], faqs=p["faqs"],
                related=[(h, "Related", t) for h, t in p["related"]], cta_headline=p["cta_h"], cta_body=p["cta_b"], howto=p["howto"])
    write_page(p["slug"], html)
print("Batch VZ complete")
