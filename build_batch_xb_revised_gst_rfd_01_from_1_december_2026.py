# -*- coding: utf-8 -*-
"""Batch XB (2 Dec 2026): revised Form GST RFD-01 from 1 December 2026 under the CGST (Amendment) Rules 2026 (Notification 05/2026-Central
Tax dated 26 October 2026). Verified from 2+ sources: Form GST RFD-01 substituted, with effect from 1 December 2026, together with the
rule 89(2) amendment (Corpseed; a2ztaxcorp / search summaries; Tally) - one summary lists the RFD-01 revision under 1 November 2026
(CalcGuru) - attributed; the revised form asks for different information depending on the refund category, capturing invoice details,
inward and outward supplies, ITC and export documents in structured form (Corpseed; Tally; AngelOne "stricter validation"); aim of
system-based processing of refund claims (Tally; AngelOne) - stated as aim; 1.5 times valuation restriction for zero-rated goods in rule
89(4) removed (EY; Corpseed); provisional refund of 90% on system-based risk evaluation within 3 working days of acknowledgement for
eligible claims (EY; Corpseed - 3 working days; site inverted-duty page); acknowledgement / deficiency period reported cut from 15 to 10
days with deemed acknowledgement (Corpseed) - single source, attributed as reported; Declaration A still asks inverted-duty claimants to
declare input-service credit not availed (EY) - attributed; deficiencies need a fresh RFD-01 (rule 90(3); search summaries). Notification
05/2026 also amended rule 19 (registration) - see existing page. No fees."""
import advisory_lib as A
from advisory_lib import ul, table, call_box, sources
from build_lib import page, write_page

A.UPDATED = "Last updated: 2 December 2026."
SLUG = "revised-gst-refund-form-rfd-01-from-1-december-2026-notification-05-2026-rule-89-2-structured-invoice-details-1-5-times-cap-removed-90-percent-provisional-refund"

P = {
    "exp": "gst-refund-for-exporters-igst-paid-or-lut-unused-itc-rfd-01-shipping-bill-time-limit-documents-2026.html",
    "inv": "gst-inverted-duty-structure-refund-rule-89-5-formula-inputs-only-2-years-rfd-01-90-percent-provisional-2026.html",
    "rej": "gst-refund-rejected-what-to-do-rfd-08-show-cause-notice-reply-rfd-09-rule-92-3-rfd-06-rejection-order-pmt-03-recredit-appeal-2026.html",
    "courier": "gst-refund-for-courier-and-postal-exporters-from-1-november-2026-rs-1000-minimum-removed-section-54-14-igst-paid-exports-etsy-amazon-global-small-exporters.html",
}
def L(k, t):
    return f'<a href="{P[k]}">{t}</a>'

C = ("WhatsApp +91 78018 87130 or email info@bharatquantumprospera.com with your GSTIN, the refund category (export with IGST, LUT "
     "export, inverted duty, excess cash or other), the period and any deficiency memo or pending claim. Or book a call directly.")
PAGES = [dict(
    slug=SLUG,
    title="Revised GST Refund Form RFD-01 From 1 December 2026: Structured Invoice Details, Rule 89(2), 1.5 Times Cap Removed and 90% Provisional Refunds",
    em="refund claims filed now need cleaner, invoice-level data.",
    kicker="/ Exporters, SEZ suppliers, inverted-duty manufacturers &middot; GST refunds &middot; Updated 2026-12-02",
    lead=("<strong>The CGST (Amendment) Rules 2026, notified by Notification 05/2026-Central Tax, substitute Form GST RFD-01 and amend rule 89(2) - reported as effective from 1 December 2026 (one summary lists the form change under 1 November). "
          "The revised form asks for different information depending on the refund category and captures invoice details, inward and outward supplies, input tax credit and export documents in structured form, with the stated aim of system-based processing. "
          "Alongside, the 1.5 times valuation cap for zero-rated goods in rule 89(4) has been removed, and eligible claims can get a 90% provisional refund on system-based risk evaluation within three working days of acknowledgement. "
          "If your refund data is messy, claims filed from now on are more likely to hit a deficiency memo.</strong>"),
    sections=[
        ("/ The changes at a glance", "What applies to refund claims now.",
         table(["Point", "Position"], [
             ["Legal basis", "CGST (Amendment) Rules 2026 - Notification 05/2026-Central Tax, 26 October 2026"],
             ["Form RFD-01", "Substituted; reported effective 1 December 2026 (one summary says 1 November)"],
             ["Rule 89(2)", "Amended alongside the form - supporting statements reworked"],
             ["Structure", "Information varies by refund category; invoice, supply, ITC and export details in structured form"],
             ["Zero-rated goods", "1.5 times valuation cap in rule 89(4) removed"],
             ["Provisional refund", "90% on system-based risk evaluation, within 3 working days of acknowledgement, for eligible claims"],
             ["Acknowledgement", "One commentary reports the period cut from 15 to 10 days, with deemed acknowledgement"],
             ["Inverted duty", "Declaration A still asks claimants to declare input-service credit not availed, as one firm notes"]])
         + ul("<strong>Exporters:</strong> see " + L("exp", "GST refund for exporters") + ".",
              "<strong>Inverted duty:</strong> see " + L("inv", "inverted duty structure refund") + ".",
              "<strong>Small parcels:</strong> see " + L("courier", "courier and postal export refunds") + ".")),
        ("/ What claimants should do now", "Practical points.",
         ul("<strong>Clean the data first:</strong> reconcile invoices, shipping bills, GSTR-1, GSTR-3B and GSTR-2B before filing.",
            "<strong>Use the right category:</strong> the form now changes by refund type - a wrong category means a wrong data set.",
            "<strong>Check pending drafts:</strong> claims prepared on the old format may need to be re-done in the new one.",
            "<strong>Expect deficiency memos:</strong> a deficiency needs a fresh RFD-01, so getting it right first time saves weeks.",
            "<strong>Refund rejected or cut:</strong> see " + L("rej", "GST refund rejected - what to do") + ".",
            "<strong>Keep records:</strong> keep invoice-level working papers for every claim.")
         + call_box("GST refund claims", ["Refund data reconciliation",
                                          "RFD-01 preparation in the new format",
                                          "Deficiency memo replies",
                                          "Provisional refund follow-up",
                                          "Rejection appeals"],
                    "GSTIN, refund type, period, memos.")
         + sources("CGST (Amendment) Rules 2026 (Notification 05/2026-Central Tax dated 26 October 2026); CGST Rules 89, 90, 91; EY tax alert (October 2026), Corpseed, Tally, AngelOne, a2ztaxcorp, CalcGuru.")),
    ],
    faqs=[("Has Form GST RFD-01 changed?", "Yes. The CGST (Amendment) Rules 2026 substitute Form RFD-01, reported as effective from 1 December 2026."),
          ("What is different in the new RFD-01?", "It asks for different information by refund category and captures invoice, supply, ITC and export details in structured form."),
          ("Is the 1.5 times cap for zero-rated goods removed?", "Yes. The 1.5 times valuation restriction in rule 89(4) has been removed."),
          ("How fast is the provisional refund?", "Eligible claims can get 90% provisionally on system-based risk evaluation within three working days of acknowledgement."),
          ("What if my refund application has a deficiency?", "A deficiency needs a fresh RFD-01 application with the corrections."),
          ("What should I send to start?", "WhatsApp +91 78018 87130 or email info@bharatquantumprospera.com with your GSTIN and refund type. Or book a call directly.")],
    related=[(P["exp"], "GST refund for exporters"),
             (P["inv"], "Inverted duty structure refund"),
             (P["rej"], "GST refund rejected - what to do"),
             (P["courier"], "Courier and postal export refunds")],
    cta_h="Filing a GST refund in the new RFD-01?", cta_b=C,
    keywords="revised rfd-01 december 2026, new gst refund form 2026, rfd-01 changes, rule 89(2) amendment 2026, notification 05/2026 central tax refund, 1.5 times cap removed zero rated, 90 percent provisional refund gst, gst refund structured invoice details, cgst amendment rules 2026 refund, rfd-01 deficiency memo",
    desc="Revised GST refund form RFD-01 from 1 December 2026: CGST (Amendment) Rules 2026 (Notification 05/2026-CT) substitute RFD-01 and amend rule 89(2); category-wise structured invoice, supply, ITC and export details; 1.5 times cap removed; 90% provisional refund within three working days.",
    howto={"name": "How to file a GST refund in the revised RFD-01", "description": "Reconcile, categorise, file, follow up.", "steps": [
        {"name": "Reconcile", "text": "Match invoices, shipping bills and returns."},
        {"name": "Categorise", "text": "Pick the correct refund category."},
        {"name": "File", "text": "File the revised RFD-01 with structured details."},
        {"name": "Follow up", "text": "Track acknowledgement, provisional refund and any memo."}]})]

for p in PAGES:
    html = page(slug=p["slug"], title=p["title"], description=p["desc"], keywords=p["keywords"], hero_kicker=p["kicker"],
                hero_title_html=f'{p["title"]}, <em>{p["em"]}</em>', hero_lead=p["lead"], sections=p["sections"], faqs=p["faqs"],
                related=[(h, "Related", t) for h, t in p["related"]], cta_headline=p["cta_h"], cta_body=p["cta_b"], howto=p["howto"])
    write_page(p["slug"], html)
print("Batch XB complete")
