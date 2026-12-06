# -*- coding: utf-8 -*-
"""Batch YX (6 Dec 2026): GSTR-2A vs GSTR-2B - demand sweep ac361 (6 Dec, 'difference between' seeds) found 'difference between gstr 2a and
2b' (simple words, with examples, in Hindi / Marathi / Tamil / Malayalam) in all 7 markets; site had IMS, DRC-01C and ITC pages but no 2A vs 2B
explainer.
Verified (2+ sources): GSTR-2A is a dynamic, continuously updated view built from suppliers' filings; GSTR-2B is a static monthly ITC statement
generated on the 14th, now linked to the Invoice Management System (IMS) (Angel One; ClearTax; IndiaFilings; Taxscan; Tally; site IMS page);
since 1 January 2022 section 16(2)(aa) makes ITC available only where the supplier's invoice is communicated to the recipient, with GSTR-2B the
recognised basis (Circular 170/02/2022-GST cited by Taxscan / Paytm); provisional credit beyond GSTR-2B no longer allowed - some older articles
still mention a 5% provisional credit - attributed (TaxGuru vs ClearTax); section 16(4) time limit for FY 2025-26 credits - 30 November 2026 as
cited (Paytm / Notification 18/2022 reference) - stated as cited; 2A / 2B mismatches lead to DRC-01C / demand notices (Taxscan GSTAT / HC
rulings; site DRC-01C page). No fees."""
import advisory_lib as A
from advisory_lib import ul, table, call_box, sources
from build_lib import page, write_page

A.UPDATED = "Last updated: 6 December 2026."
SLUG = "gstr-2a-vs-gstr-2b-difference-2026-dynamic-vs-static-14th-itc-section-16-2-aa-ims-which-to-use-for-gstr-3b-reconciliation"

P = {
    "ims": "gst-invoice-management-system-ims-accept-reject-pending-gstr-2b-gstr-3b-deemed-acceptance-credit-notes-14th-recompute-2026.html",
    "drc": "gst-drc-01c-drc-01b-notice-reply-itc-mismatch-gstr-2b-3b-liability-mismatch-gstr-1-3b-rule-88c-88d-2026.html",
    "itc": "what-is-input-tax-credit-and-how-to-claim-india-gst.html",
    "gstr9": "gstr-9-gstr-9c-annual-return-india-2026.html",
}
def L(k, t):
    return f'<a href="{P[k]}">{t}</a>'

C = ("WhatsApp +91 78018 87130 or email info@bharatquantumprospera.com with your GSTIN state, monthly purchase volume, the size of any 2A / 2B / 3B "
     "mismatch and whether a notice has arrived. Or book a call directly.")
PAGES = [dict(
    slug=SLUG,
    title="GSTR-2A vs GSTR-2B (2026): The Difference in Simple Words, Which One Decides Your Input Tax Credit, IMS and the 14th, and How to Reconcile Before GSTR-3B",
    em="2A keeps moving; 2B is the fixed monthly statement your credit is matched against.",
    kicker="/ GST-registered businesses, accountants, finance teams &middot; Input tax credit &middot; Updated 2026-12-06",
    lead=("<strong>GSTR-2A is a live, constantly changing view of purchases built from what your suppliers file; GSTR-2B is a fixed monthly statement of input tax credit generated on the 14th, now tied to the Invoice Management System (IMS) where you accept, reject or keep invoices pending. "
          "Since 1 January 2022, credit is available only where the supplier's invoice is reported and communicated to you, so GSTR-2B is the statement your GSTR-3B claim is tested against - some older articles still mention a 5% provisional credit, which is no longer available. "
          "Claiming more than GSTR-2B supports, or missing the time limit for a year's credit, is a common trigger for mismatch notices.</strong>"),
    sections=[
        ("/ The difference at a glance", "As commonly described.",
         table(["Point", "GSTR-2A", "GSTR-2B"], [
             ["Nature", "Dynamic - updates whenever suppliers file", "Static monthly statement"],
             ["When", "Any time", "Generated on the 14th"],
             ["Link to IMS", "Not the claim basis", "Built after IMS actions; can be recomputed"],
             ["Use for ITC", "Tracking and follow-up with suppliers", "Basis for the GSTR-3B credit claim"],
             ["Provisional credit", "-", "Not available beyond what 2B shows"],
             ["Typical use", "Chasing suppliers who have not filed", "Monthly reconciliation before GSTR-3B"]])
         + ul("<strong>IMS - accept, reject, pending:</strong> see " + L("ims", "the Invoice Management System and GSTR-2B") + ".",
              "<strong>Credit rules:</strong> see " + L("itc", "what input tax credit is and how to claim it") + ".",
              "<strong>Mismatch notice?</strong> see " + L("drc", "DRC-01C and ITC mismatch notices") + ".")),
        ("/ Reconciling the right way", "Practical monthly routine.",
         ul("<strong>Match purchase register to GSTR-2B:</strong> invoice by invoice, before filing GSTR-3B.",
            "<strong>Act in IMS by the cut-off:</strong> accept valid invoices, reject wrong ones, keep disputed ones pending.",
            "<strong>Chase missing suppliers:</strong> invoices absent from 2B cannot be claimed until reported.",
            "<strong>Watch the time limit:</strong> credit for a year must be taken within the statutory window - the limit for 2025-26 credits is cited as 30 November 2026.",
            "<strong>Annual return:</strong> 2A / 2B differences surface again in GSTR-9 - see " + L("gstr9", "GSTR-9 and GSTR-9C") + ".",
            "<strong>Keep proof:</strong> invoices, payment to suppliers within the allowed period and receipt of goods or services.")
         + call_box("ITC reconciliation", ["Monthly 2B vs books reconciliation",
                                           "IMS actions and supplier follow-up",
                                           "GSTR-3B preparation",
                                           "DRC-01C and mismatch notice replies",
                                           "Annual return reconciliation"],
                    "GSTIN state, purchase volume, mismatch size.")
         + sources("CGST Act 2017 section 16(2)(aa) and 16(4); Circular 170/02/2022-GST; GST portal IMS and GSTR-2B advisories; Angel One; ClearTax; IndiaFilings; Taxscan; Tally; Paytm; TaxGuru.")),
    ],
    faqs=[("What is the difference between GSTR-2A and GSTR-2B?", "GSTR-2A is a dynamic view that changes whenever suppliers file; GSTR-2B is a static monthly ITC statement generated on the 14th and linked to IMS."),
          ("Which one should I use to claim input tax credit?", "GSTR-2B - since 1 January 2022 credit is available only for invoices reported and communicated to you, and 2B is the recognised basis."),
          ("Can I claim 5% provisional ITC over GSTR-2B?", "No - provisional credit beyond what GSTR-2B shows is no longer allowed, although some older articles still mention it."),
          ("When is GSTR-2B generated?", "On the 14th of the following month, after IMS actions, with an option to recompute."),
          ("What happens if my GSTR-3B credit exceeds GSTR-2B?", "It can trigger a DRC-01C intimation or a demand notice; reconcile and explain or reverse the excess."),
          ("What should I send to start?", "WhatsApp +91 78018 87130 or email info@bharatquantumprospera.com with purchase volume and mismatch size. Or book a call directly.")],
    related=[(P["ims"], "Invoice Management System and GSTR-2B"),
             (P["drc"], "DRC-01C and ITC mismatch notices"),
             (P["itc"], "What input tax credit is and how to claim it"),
             (P["gstr9"], "GSTR-9 and GSTR-9C")],
    cta_h="ITC not matching GSTR-2B?", cta_b=C,
    keywords="gstr 2a vs gstr 2b, difference between gstr 2a and 2b, gstr 2b itc claim, gstr 2a dynamic gstr 2b static, gstr 2b 14th, ims gstr 2b, section 16(2)(aa) itc, 5 percent provisional itc removed, gstr 2b reconciliation, itc mismatch gstr 3b",
    desc="GSTR-2A vs GSTR-2B (2026): 2A is dynamic and changes as suppliers file; 2B is a static monthly ITC statement generated on the 14th and linked to IMS; since 1 January 2022 ITC follows invoices communicated in 2B - no provisional credit; reconcile before GSTR-3B to avoid mismatch notices.",
    howto={"name": "How to reconcile GSTR-2B before GSTR-3B", "description": "Match, act, chase, claim.", "steps": [
        {"name": "Match", "text": "Match the purchase register with GSTR-2B invoice by invoice."},
        {"name": "Act", "text": "Accept, reject or keep invoices pending in IMS before the cut-off."},
        {"name": "Chase", "text": "Follow up with suppliers whose invoices are missing."},
        {"name": "Claim", "text": "Claim in GSTR-3B only the credit GSTR-2B supports, within the time limit."}]})]

for p in PAGES:
    html = page(slug=p["slug"], title=p["title"], description=p["desc"], keywords=p["keywords"], hero_kicker=p["kicker"],
                hero_title_html=f'{p["title"]}, <em>{p["em"]}</em>', hero_lead=p["lead"], sections=p["sections"], faqs=p["faqs"],
                related=[(h, "Related", t) for h, t in p["related"]], cta_headline=p["cta_h"], cta_body=p["cta_b"], howto=p["howto"])
    write_page(p["slug"], html)
print("Batch YX complete")
