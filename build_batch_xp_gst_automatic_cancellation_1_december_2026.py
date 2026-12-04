# -*- coding: utf-8 -*-
"""Batch XP (4 Dec 2026): automatic GST registration cancellation from 1 December 2026 - Notification 08/2026-Central Tax (G.S.R. 1006(E),
25 November 2026), Central Goods and Services Tax (Second Amendment) Rules 2026, substituting sub-rules (5) and (6) of rule 20 of the CGST
Rules. Verified from 2+ sources: notification listed on CBIC tax information portal (Amendment in CGST Rules, 25 November 2026); effective
1 December 2026 (TaxGuru; Taxscan; CAclubindia; A2Z Taxcorp; Setindiabiz; cacult); automatic cancellation extended to all eligible applicants
- the INR 2.5 lakh monthly output tax ceiling and the alternative early GSTR-10 condition removed (Taxscan; TaxGuru; A2Z Taxcorp); final return
GSTR-10 under section 45 still required where applicable (TaxGuru); applications with pending returns or unpaid dues go to the proper officer
(cacult; TaxGuru); suo motu cancellation under section 29(2) outside the amendment (TaxGuru) - attributed. Form used to communicate the order
differs across sources (REG-38 vs REG-19) - NOT stated. Notification 05/2026 new rule 20 from 1 November 2026 - existing site page linked.
No fees."""
import advisory_lib as A
from advisory_lib import ul, table, call_box, sources
from build_lib import page, write_page

A.UPDATED = "Last updated: 4 December 2026."
SLUG = "automatic-gst-registration-cancellation-from-1-december-2026-notification-08-2026-central-tax-rule-20-2-5-lakh-limit-removed-gstr-10"

P = {
    "rule20": "gst-registration-cancellation-new-rule-20-from-1-november-2026-notification-05-2026-central-tax-reg-16-30-days-pending-returns-automatic-cancellation-reg-34-to-reg-37-april-2027.html",
    "cancel": "gst-registration-cancellation-reg-16-reg-19-gstr-10-revocation-reg-21-certificate-download-2026.html",
    "prop": "how-to-close-sole-proprietorship-india-gst-cancellation-reg-16-gstr-10-stock-itc-29-5-shop-licence-udyam-final-itr-bank-account-checklist-2026.html",
    "llp": "how-to-close-llp-india-strike-off-form-24-rule-37-not-carrying-business-one-year-pending-form-8-form-11-c-pace-2026.html",
}
def L(k, t):
    return f'<a href="{P[k]}">{t}</a>'

C = ("WhatsApp +91 78018 87130 or email info@bharatquantumprospera.com with your GSTIN, the reason for closing, whether all returns are filed "
     "and any dues or notices pending. Or book a call directly.")
PAGES = [dict(
    slug=SLUG,
    title="Automatic GST Registration Cancellation From 1 December 2026: Notification 08/2026-Central Tax, Rule 20 Amended, 2.5 Lakh Limit Removed",
    em="closing a GSTIN is now quicker - if your returns and dues are clean.",
    kicker="/ Businesses closing or restructuring, proprietors, LLPs, companies &middot; GST registration &middot; Updated 2026-12-04",
    lead=("<strong>Notification 08/2026-Central Tax dated 25 November 2026 - the CGST (Second Amendment) Rules 2026 - substitutes sub-rules (5) and (6) of rule 20 with effect from 1 December 2026. "
          "Commentary reports that automatic cancellation of GST registration on application now extends to all eligible applicants: the earlier ceiling of INR 2.5 lakh monthly output tax and the alternative condition of filing GSTR-10 early are removed. "
          "Applications with pending returns or unpaid dues still go to the proper officer, and the final return in GSTR-10 is still required where applicable. "
          "This is the second change to rule 20 this year, after the new rule 20 under Notification 05/2026 from 1 November 2026.</strong>"),
    sections=[
        ("/ The change at a glance", "What applies from 1 December 2026.",
         table(["Point", "Position"], [
             ["Notification", "08/2026-Central Tax, 25 November 2026 (CGST Second Amendment Rules 2026)"],
             ["Effective", "1 December 2026"],
             ["Rule", "Sub-rules (5) and (6) of rule 20, CGST Rules 2017, substituted"],
             ["Automatic cancellation", "Extended to all eligible applicants, as commentary reports"],
             ["Removed", "INR 2.5 lakh monthly output tax ceiling and the alternative early GSTR-10 condition"],
             ["Still needed", "Returns filed and dues paid; final return GSTR-10 where applicable"],
             ["Not covered", "Officer-initiated (suo motu) cancellation under section 29(2), as commentary notes"],
             ["Portal", "GSTN Advisory 693 (1 December 2026): electronic processing irrespective of output tax liability; invoice-wise stock and capital goods details through the portal link"],
             ["Earlier change", "New rule 20 under Notification 05/2026 from 1 November 2026"]])
         + ul("<strong>The November change:</strong> see " + L("rule20", "the new rule 20 from 1 November 2026") + ".",
              "<strong>Full cancellation process:</strong> see " + L("cancel", "REG-16, REG-19, GSTR-10 and revocation") + ".",
              "<strong>Closing a proprietorship:</strong> see " + L("prop", "how to close a sole proprietorship") + ".")),
        ("/ Before you apply", "Practical points.",
         ul("<strong>File every pending return:</strong> applications with returns pending are not processed automatically.",
            "<strong>Clear all dues:</strong> pay tax, interest and late fees before applying.",
            "<strong>Stock and capital goods:</strong> work out the input tax credit to be reversed on closing stock under section 29(5).",
            "<strong>Plan GSTR-10:</strong> the final return is still required after cancellation where applicable.",
            "<strong>Check the order:</strong> confirm the cancellation order and effective date on the portal.",
            "<strong>Closing an LLP or company too?</strong> see " + L("llp", "how to close an LLP") + ".")
         + call_box("GST cancellation", ["Pending return and dues review",
                                         "Closing stock ITC reversal",
                                         "Cancellation application",
                                         "GSTR-10 final return",
                                         "Revocation if cancelled by the officer"],
                    "GSTIN, reason, returns status, dues.")
         + sources("CGST Rules 2017 rule 20 as amended by Notification 08/2026-Central Tax (G.S.R. 1006(E), 25 November 2026); Notification 05/2026-Central Tax; CGST Act sections 29 and 45; CBIC tax information portal; TaxGuru, Taxscan, CAclubindia, A2Z Taxcorp, Setindiabiz.")),
    ],
    faqs=[("Is GST registration cancellation automatic from 1 December 2026?", "For eligible applicants, yes - Notification 08/2026-Central Tax extended automatic cancellation on application from 1 December 2026, as commentary reports."),
          ("What limit was removed?", "The INR 2.5 lakh monthly output tax ceiling, and the alternative condition of filing GSTR-10 early, are reported as removed."),
          ("What if I have pending returns?", "Applications with pending returns or unpaid dues still go to the proper officer - file and pay first."),
          ("Do I still need to file GSTR-10?", "Yes, the final return in GSTR-10 is still required where applicable."),
          ("Does this cover cancellation by the officer?", "No - officer-initiated cancellation under section 29(2) is outside this change, as commentary notes."),
          ("What should I send to start?", "WhatsApp +91 78018 87130 or email info@bharatquantumprospera.com with your GSTIN and returns status. Or book a call directly.")],
    related=[(P["rule20"], "New rule 20 from 1 November 2026"),
             (P["cancel"], "GST cancellation, GSTR-10 and revocation"),
             (P["prop"], "Close a sole proprietorship"),
             (P["llp"], "Close an LLP")],
    cta_h="Closing your GST registration?", cta_b=C,
    keywords="automatic gst cancellation 1 december 2026, notification 08/2026 central tax, rule 20 amendment december 2026, gst cancellation 2.5 lakh limit removed, cgst second amendment rules 2026, how to cancel gst registration 2026, gst cancellation pending returns, gstr-10 after cancellation, gst registration cancellation automatic approval, close gstin 2026",
    desc="Automatic GST registration cancellation from 1 December 2026: Notification 08/2026-Central Tax (25 November 2026) substitutes rule 20(5)-(6); the INR 2.5 lakh monthly output tax limit and early GSTR-10 condition are reported removed; pending returns go to the officer; GSTR-10 still due.",
    howto={"name": "How to get GST registration cancelled automatically", "description": "File, pay, apply, close.", "steps": [
        {"name": "File", "text": "File every pending GST return."},
        {"name": "Pay", "text": "Clear tax, interest, late fees and closing stock ITC reversal."},
        {"name": "Apply", "text": "Apply for cancellation on the GST portal."},
        {"name": "Close", "text": "Check the order and file GSTR-10 where applicable."}]})]

for p in PAGES:
    html = page(slug=p["slug"], title=p["title"], description=p["desc"], keywords=p["keywords"], hero_kicker=p["kicker"],
                hero_title_html=f'{p["title"]}, <em>{p["em"]}</em>', hero_lead=p["lead"], sections=p["sections"], faqs=p["faqs"],
                related=[(h, "Related", t) for h, t in p["related"]], cta_headline=p["cta_h"], cta_body=p["cta_b"], howto=p["howto"])
    write_page(p["slug"], html)
print("Batch XP complete")
