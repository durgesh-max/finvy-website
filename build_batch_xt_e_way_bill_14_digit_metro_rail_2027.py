# -*- coding: utf-8 -*-
"""Batch XT (4 Dec 2026): e-way bill changes - GSTN Advisory 687 (4 November 2026): e-way bill numbers move from 12 to 14 digits and
consolidated e-way bill numbers from 10 to 11 digits from 1 January 2027 because the current series is nearly exhausted (TaxGuru; CalcGuru;
A2Z Taxcorp; TaxGst.in); ERP / transporter validations to be updated (TaxGst.in; A2Z). GSTN Advisory 689 (20 November 2026; one source says
21 November) adds Metro Rail as a mode of transport, following Notification 05/2026-Central Tax amending rule 138(2A) from 1 November 2026;
web live, API in sandbox; transport document number mandatory (TaxGuru; corplawupdates; Metro Rail News; taxpowergst). Advisory numbers as
reported. No fees."""
import advisory_lib as A
from advisory_lib import ul, table, call_box, sources
from build_lib import page, write_page

A.UPDATED = "Last updated: 4 December 2026."
SLUG = "e-way-bill-number-14-digits-from-1-january-2027-consolidated-11-digits-advisory-687-metro-rail-mode-advisory-689-erp-transporters"

P = {
    "blocked": "e-way-bill-blocked-gstr-3b-not-filed-rule-138e-gstr-1-blocked-rule-59-6-cmp-08-how-to-unblock-2026.html",
    "expired": "e-way-bill-expired-extension-goods-detained-section-129-mov-07-penalty-release-2026.html",
    "twofa": "e-way-bill-and-e-invoice-portal-two-factor-authentication-2fa-mandatory-april-2025-otp-nic-gst-shield-sub-users-transporters-2026.html",
    "rcm": "gst-e-invoicing-rcm-self-invoice-rcmdom-rcmimp-voluntary-15-december-2026-mandatory-1-january-2027-advisory-688-import-of-services.html",
}
def L(k, t):
    return f'<a href="{P[k]}">{t}</a>'

C = ("WhatsApp +91 78018 87130 or email info@bharatquantumprospera.com with your GSTIN, how you generate e-way bills (portal, API or "
     "ERP) and your transporters. Or book a call directly.")
PAGES = [dict(
    slug=SLUG,
    title="E-Way Bill Numbers Go to 14 Digits From 1 January 2027 (Consolidated 11 Digits) and Metro Rail Added as a Transport Mode - GSTN Advisories 687 and 689",
    em="a small format change that can break ERP and transporter systems on New Year's Day.",
    kicker="/ Manufacturers, traders, transporters, e-commerce sellers, ERP teams &middot; GST e-way bill &middot; Updated 2026-12-04",
    lead=("<strong>GSTN Advisory 687 dated 4 November 2026 announces that e-way bill numbers will move from 12 to 14 digits, and consolidated e-way bill numbers from 10 to 11 digits, from 1 January 2027, because the current series is close to exhausted. "
          "ERP systems, transporter software and any validation hard-coded to 12 digits need updating before the new year. "
          "Separately, Advisory 689 (reported as 20 November 2026) adds Metro Rail as a mode of transport on the e-way bill system, following the amendment to rule 138(2A) by Notification 05/2026-Central Tax from 1 November 2026; the transport document number is mandatory for this mode. "
          "Both changes sit alongside e-invoicing of RCM self-invoices from the same date.</strong>"),
    sections=[
        ("/ The changes at a glance", "What applies and when.",
         table(["Point", "Position"], [
             ["E-way bill number", "12 digits to 14 digits from 1 January 2027 (Advisory 687, 4 November 2026)"],
             ["Consolidated e-way bill", "10 digits to 11 digits from 1 January 2027"],
             ["Reason", "Current numbering series close to exhausted, as GSTN states"],
             ["Who must act", "ERP vendors, transporters, API users, anyone storing or validating e-way bill numbers"],
             ["Metro Rail", "Added as a transport mode (Advisory 689); web live, API in sandbox as reported"],
             ["Legal basis", "Rule 138(2A) amended by Notification 05/2026-Central Tax from 1 November 2026"],
             ["Metro Rail document", "Transport document number mandatory"]])
         + ul("<strong>Blocked e-way bills:</strong> see " + L("blocked", "e-way bill blocked for non-filing") + ".",
              "<strong>Expired bills and detention:</strong> see " + L("expired", "e-way bill expiry and section 129") + ".",
              "<strong>Same date, another change:</strong> see " + L("rcm", "e-invoicing for RCM self-invoices") + ".")),
        ("/ What to fix before 1 January 2027", "Practical points.",
         ul("<strong>Database fields:</strong> widen any e-way bill number field to at least 14 characters.",
            "<strong>Validation rules:</strong> remove 12-digit checks in ERP, WMS and invoicing tools.",
            "<strong>Print formats:</strong> update invoice and delivery challan templates that print the number.",
            "<strong>Transporters:</strong> confirm their apps and tracking systems accept 14-digit numbers.",
            "<strong>Metro Rail movements:</strong> capture the transport document number for each consignment.",
            "<strong>Portal access:</strong> see " + L("twofa", "e-way bill portal two-factor authentication") + ".")
         + call_box("e-way bill compliance", ["ERP and template readiness review",
                                              "Transporter coordination",
                                              "E-way bill blocking and unblocking",
                                              "Detention and penalty support",
                                              "GST compliance health check"],
                    "GSTIN, e-way bill method, transporters.")
         + sources("CGST Rules 2017 rule 138 and rule 138(2A) as amended by Notification 05/2026-Central Tax; GSTN Advisory 687 (4 November 2026) and Advisory 689 (November 2026); TaxGuru, CalcGuru, A2Z Taxcorp, TaxGst.in, corplawupdates, Metro Rail News, taxpowergst.")),
    ],
    faqs=[("When do e-way bill numbers become 14 digits?", "From 1 January 2027, under GSTN Advisory 687 dated 4 November 2026."),
          ("What about consolidated e-way bills?", "Their numbers move from 10 to 11 digits from the same date."),
          ("Why is the format changing?", "GSTN says the current numbering series is close to exhausted."),
          ("What should businesses update?", "ERP fields, validation rules, print templates and transporter systems that assume 12-digit numbers."),
          ("Can goods moved by metro rail be covered by an e-way bill?", "Yes - Advisory 689 adds Metro Rail as a transport mode after rule 138(2A) was amended from 1 November 2026; the transport document number is mandatory."),
          ("What should I send to start?", "WhatsApp +91 78018 87130 or email info@bharatquantumprospera.com with your GSTIN and how you generate e-way bills. Or book a call directly.")],
    related=[(P["blocked"], "E-way bill blocked"),
             (P["expired"], "E-way bill expired and detention"),
             (P["twofa"], "E-way bill portal 2FA"),
             (P["rcm"], "RCM self-invoice e-invoicing")],
    cta_h="Is your ERP ready for 14-digit e-way bills?", cta_b=C,
    keywords="e-way bill 14 digit number, e-way bill number change january 2027, consolidated e-way bill 11 digits, gstn advisory 687, metro rail e-way bill, gstn advisory 689, rule 138(2a) metro rail, e-way bill erp change 2027, e-way bill format change, transporter e-way bill update",
    desc="E-way bill numbers move from 12 to 14 digits and consolidated e-way bill numbers from 10 to 11 digits from 1 January 2027 (GSTN Advisory 687, 4 November 2026); Metro Rail added as a transport mode under amended rule 138(2A) (Advisory 689) with transport document number mandatory.",
    howto={"name": "How to prepare for 14-digit e-way bill numbers", "description": "Audit, update, test, confirm.", "steps": [
        {"name": "Audit", "text": "Find every system that stores or validates e-way bill numbers."},
        {"name": "Update", "text": "Widen fields and remove 12-digit validation."},
        {"name": "Test", "text": "Test with 14-digit and 11-digit sample numbers."},
        {"name": "Confirm", "text": "Confirm transporters are ready before 1 January 2027."}]})]

for p in PAGES:
    html = page(slug=p["slug"], title=p["title"], description=p["desc"], keywords=p["keywords"], hero_kicker=p["kicker"],
                hero_title_html=f'{p["title"]}, <em>{p["em"]}</em>', hero_lead=p["lead"], sections=p["sections"], faqs=p["faqs"],
                related=[(h, "Related", t) for h, t in p["related"]], cta_headline=p["cta_h"], cta_body=p["cta_b"], howto=p["howto"])
    write_page(p["slug"], html)
print("Batch XT complete")
