# -*- coding: utf-8 -*-
"""Batch VY (1 Dec 2026): GST Invoice Management System (IMS) - accept, reject, pending and the effect on GSTR-2B / GSTR-3B. Verified from
2+ sources: accepted records go to the ITC available section of GSTR-2B and flow into GSTR-3B; rejected records go to ITC rejected and do
not reach GSTR-3B; pending records stay out of GSTR-2B and GSTR-3B for the period (Tally Solutions; Zoho Books; ClearTax); records with
no action are treated as accepted (Tally; ClearTax; legalraasta); draft GSTR-2B is generated around the 14th and actions after that need
re-computation of GSTR-2B (Tally; ClearTax) - '14th' stated as commonly reported; pending not allowed for certain credit notes / downward
corrections as reported (legalraasta; Cygnet) - attributed; whether acting on every record is mandatory in 2026 - sources conflict -
attributed; supplier corrections filed through GSTR-1A appear in IMS (one source) - stated briefly as reported. Site pages: DRC-01C
mismatch, return due dates, ITC basics, GST hub. No fees."""
import advisory_lib as A
from advisory_lib import ul, table, call_box, sources
from build_lib import page, write_page

A.UPDATED = "Last updated: 1 December 2026."
SLUG = "gst-invoice-management-system-ims-accept-reject-pending-gstr-2b-gstr-3b-deemed-acceptance-credit-notes-14th-recompute-2026"

P = {
    "drc": "gst-drc-01c-drc-01b-notice-reply-itc-mismatch-gstr-2b-3b-liability-mismatch-gstr-1-3b-rule-88c-88d-2026.html",
    "due": "gst-return-filing-2026-due-dates-gstr-1-gstr-3b-qrmp-cmp-08-gstr-9-process-late-fee.html",
    "itc": "what-is-input-tax-credit-and-how-to-claim-india-gst.html",
    "hub": "gst-hub-small-business-india-2026-registration-composition-1-5-crore-rates-returns-gstr-1-3b-itc-17-5-e-invoice-cancellation-notices.html",
    "nhub": "gst-notices-and-litigation-hub-india-2026-drc-01c-asmt-10-audit-summons-74a-drc-07-128a-appeal-apl-01-gstat-stage-by-stage-guide.html",
}
def L(k, t):
    return f'<a href="{P[k]}">{t}</a>'

C = ("WhatsApp +91 78018 87130 or email info@bharatquantumprospera.com with your GSTIN, the month in question, a screenshot or export of the "
     "IMS dashboard and any mismatch notice. Or book a call directly.")
PAGES = [dict(
    slug=SLUG,
    title="GST Invoice Management System (IMS) in 2026: Accept, Reject or Pending - How Each Action Changes GSTR-2B and GSTR-3B, Deemed Acceptance, Credit Notes and the Mid-Month Cut-Off",
    em="what you accept, reject or park in IMS decides the credit you can claim this month.",
    kicker="/ GST-registered businesses, accountants and finance teams &middot; GST input tax credit &middot; Updated 2026-12-01",
    lead=("<strong>The GST Invoice Management System (IMS) lets a buyer act on each invoice, debit note and credit note uploaded by suppliers before GSTR-2B is generated. "
          "Accepted records flow into the ITC available section of GSTR-2B and then into GSTR-3B; rejected records go to ITC rejected and do not reach GSTR-3B; records marked pending stay out of both for that period; and records with no action are treated as accepted. "
          "Sources commonly describe a draft GSTR-2B around the 14th, with later actions needing re-computation, report that pending is not allowed for certain credit notes, and disagree on whether acting on every record is now mandatory.</strong>"),
    sections=[
        ("/ The actions at a glance", "Accept, reject, pending, no action.",
         table(["Action in IMS", "Effect"], [
             ["Accept", "Goes to ITC available in GSTR-2B and flows into GSTR-3B"],
             ["Reject", "Goes to ITC rejected; not added to GSTR-3B"],
             ["Pending", "Kept out of GSTR-2B and GSTR-3B for the period; can be acted on later"],
             ["No action", "Treated as accepted"],
             ["Timing", "Draft GSTR-2B around the 14th as commonly reported; later actions need re-computation"],
             ["Credit notes", "Pending reportedly not allowed for certain credit notes - accept or reject"],
             ["Supplier corrections", "Corrections filed through GSTR-1A appear in IMS, as reported"],
             ["Is action mandatory?", "Sources differ for 2026 - check the portal advisories for your period"]])
         + ul("<strong>Mismatch notices:</strong> see " + L("drc", "DRC-01C and GSTR-2B / 3B mismatches") + ".",
              "<strong>Due dates:</strong> see " + L("due", "GST return due dates") + ".",
              "<strong>ITC basics:</strong> see " + L("itc", "input tax credit") + ".")),
        ("/ What businesses should do", "Practical points.",
         ul("<strong>Review IMS every month before the cut-off:</strong> match each record with your purchase register.",
            "<strong>Reject only what is wrong:</strong> rejected invoices drop out of your credit; tell the supplier so they correct it.",
            "<strong>Use pending carefully:</strong> parked records stay out of the period - track them so credit is not lost.",
            "<strong>Credit notes:</strong> decide promptly; accepting a credit note reduces your credit.",
            "<strong>Keep evidence:</strong> save IMS exports with your GSTR-3B working papers.",
            "<strong>Notices:</strong> see the " + L("nhub", "GST notices hub") + ".")
         + call_box("IMS and ITC", ["Monthly IMS review",
                                    "Purchase register reconciliation",
                                    "Supplier follow-up on rejected invoices",
                                    "GSTR-3B preparation",
                                    "Mismatch notice replies"],
                    "GSTIN, month, IMS export, purchase register, notices.")
         + sources("GST portal Invoice Management System; CGST Act 2017 and Rules (GSTR-2B / GSTR-3B); Tally Solutions, Zoho Books, ClearTax, legalraasta, Cygnet, TaxGuru, TaxTMI.")),
    ],
    faqs=[("What happens when I accept an invoice in IMS?", "It goes to the ITC available section of GSTR-2B and flows into GSTR-3B."),
          ("What happens if I reject an invoice in IMS?", "It moves to ITC rejected and is not added to GSTR-3B; the supplier needs to correct it."),
          ("What does pending mean in IMS?", "The record stays out of GSTR-2B and GSTR-3B for that period and can be acted on later."),
          ("What if I take no action in IMS?", "Records with no action are treated as accepted."),
          ("Is acting on IMS mandatory in 2026?", "Sources differ - check the latest GST portal advisories for your filing period."),
          ("What should I send to start?", "WhatsApp +91 78018 87130 or email info@bharatquantumprospera.com with your GSTIN and an IMS export. Or book a call directly.")],
    related=[(P["drc"], "DRC-01C and ITC mismatches"),
             (P["due"], "GST return due dates"),
             (P["itc"], "Input tax credit"),
             (P["hub"], "GST hub for small businesses")],
    cta_h="Confused by the IMS dashboard?", cta_b=C,
    keywords="gst invoice management system, ims gst portal, ims accept reject pending, ims gstr 2b, ims gstr 3b, deemed acceptance ims, ims credit note pending, ims 14th cut off, gstr-1a ims, is ims mandatory 2026",
    desc="GST Invoice Management System (IMS) 2026: accept sends records to ITC available in GSTR-2B and GSTR-3B, reject to ITC rejected, pending keeps them out for the period, no action is deemed acceptance; draft GSTR-2B around the 14th with re-computation; credit note limits and mandatory status reported differently.",
    howto={"name": "How to use IMS each month", "description": "Download, match, act, file.", "steps": [
        {"name": "Download", "text": "Open IMS and export inward records for the month."},
        {"name": "Match", "text": "Compare with your purchase register."},
        {"name": "Act", "text": "Accept, reject or keep pending before the cut-off."},
        {"name": "File", "text": "Check GSTR-2B and file GSTR-3B."}]})]

for p in PAGES:
    html = page(slug=p["slug"], title=p["title"], description=p["desc"], keywords=p["keywords"], hero_kicker=p["kicker"],
                hero_title_html=f'{p["title"]}, <em>{p["em"]}</em>', hero_lead=p["lead"], sections=p["sections"], faqs=p["faqs"],
                related=[(h, "Related", t) for h, t in p["related"]], cta_headline=p["cta_h"], cta_body=p["cta_b"], howto=p["howto"])
    write_page(p["slug"], html)
print("Batch VY complete")
