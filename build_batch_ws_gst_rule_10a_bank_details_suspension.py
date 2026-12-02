# -*- coding: utf-8 -*-
"""Batch WS (2 Dec 2026): GST registration suspended for missing bank account details - rule 10A. Verified from 2+ sources: rule 10A requires
registered persons other than TCS / TDS registrants and suo motu registrations to furnish bank account details within 30 days of the grant
of registration or before filing GSTR-1 / IFF, whichever is earlier (GSTN advisory 383 copy on Maharashtra GST site, 20 November 2025;
Taxmann; CAclubindia); GSTN advisory of December 2025 says the system automatically suspends registration where bank details are not
furnished within the time (Taxmann 'auto-suspension'; CAclubindia; TaxGuru; Free Press Journal); suspension intimation in FORM GST REG-31
and registration may be taken up for cancellation if details are still not furnished within 30 days of REG-31, per earlier advisory (TeamLease
2024 advisory note; Taxmann) - attributed; suspension lifted once valid bank details are added and validated, as reported (vendor sources) -
attributed, timing NOT stated; revised REG-01 (Advisory 681, 1 November 2026) asks for bank details wherever available at application stage
(site page). No fees."""
import advisory_lib as A
from advisory_lib import ul, table, call_box, sources
from build_lib import page, write_page

A.UPDATED = "Last updated: 2 December 2026."
SLUG = "gst-registration-suspended-bank-account-details-rule-10a-30-days-gstr-1-auto-suspension-reg-31-how-to-restore-2026"

P = {
    "rej": "gst-registration-rejected-or-suspended-reg-03-reg-05-rule-21a-reg-31-what-to-do-2026.html",
    "reg01": "revised-gst-reg-01-2026-gstn-advisory-681-new-registration-one-person-company-category-bank-account-details-composition-10-2a-what-applicants-need.html",
    "r19": "gst-registration-amendment-new-rule-19-from-1-november-2026-notification-05-2026-reg-14-15-days-deemed-rejection-reg-05a-principal-place-of-business.html",
    "hub": "gst-hub-small-business-india-2026-registration-composition-1-5-crore-rates-returns-gstr-1-3b-itc-17-5-e-invoice-cancellation-notices.html",
}
def L(k, t):
    return f'<a href="{P[k]}">{t}</a>'

C = ("WhatsApp +91 78018 87130 or email info@bharatquantumprospera.com with your GSTIN, the registration date, whether you have received "
     "REG-31 and the bank account you want to add. Or book a call directly.")
PAGES = [dict(
    slug=SLUG,
    title="GST Registration Suspended for Missing Bank Details (2026): Rule 10A 30-Day Deadline, Automatic Suspension, REG-31, Cancellation Risk and How to Restore Your GSTIN",
    em="a new GSTIN without bank details can be suspended automatically - add them within 30 days.",
    kicker="/ New GST registrants, start-ups and foreign-owned companies &middot; GST registration &middot; Updated 2026-12-02",
    lead=("<strong>Under rule 10A of the CGST Rules, a newly registered person - other than TCS and TDS registrants and suo motu registrations - must furnish bank account details within 30 days of registration or before filing the first GSTR-1 or IFF, whichever is earlier. "
          "GSTN advisories from late 2025 say the portal now suspends registration automatically where the details are not furnished in time, and earlier guidance warned that a registration still without bank details 30 days after the REG-31 intimation can be taken up for cancellation. "
          "The fix is to add a valid account in the business name; the revised REG-01 now asks for bank details wherever available at the application stage.</strong>"),
    sections=[
        ("/ Rule 10A at a glance", "Who, when and what happens.",
         table(["Point", "Position"], [
             ["Who", "Registered persons other than TCS / TDS registrants and suo motu registrations"],
             ["Deadline", "30 days from registration or before the first GSTR-1 / IFF, whichever is earlier"],
             ["If missed", "Automatic suspension on the portal, per GSTN advisories of late 2025"],
             ["Intimation", "Suspension communicated in FORM GST REG-31"],
             ["Cancellation risk", "Registration may be taken up for cancellation if details are still not furnished, as earlier guidance warned"],
             ["Restoring", "Add valid bank details in the business name; suspension lifted after validation, as reported"],
             ["New applicants", "Revised REG-01 asks for bank details wherever available"]])
         + ul("<strong>Other suspension reasons:</strong> see " + L("rej", "GST registration rejected or suspended") + ".",
              "<strong>New registration form:</strong> see " + L("reg01", "the revised GST REG-01") + ".",
              "<strong>Changing details later:</strong> see " + L("r19", "amendment under the new rule 19") + ".")),
        ("/ How to avoid or fix a suspension", "Practical points.",
         ul("<strong>Open the account early:</strong> current accounts for new companies can take time - start before applying.",
            "<strong>Name match:</strong> the account should be in the name of the registered business, with PAN matching.",
            "<strong>Before the first return:</strong> add the account before filing GSTR-1 or IFF, even within 30 days.",
            "<strong>Check REG-31:</strong> if a suspension intimation arrives, add the details and respond promptly.",
            "<strong>Foreign-owned companies:</strong> plan the Indian bank account alongside GST - delays here are common.",
            "<strong>GST basics:</strong> see the " + L("hub", "GST hub") + ".")
         + call_box("GST bank details and suspension", ["Bank detail check",
                                                        "Suspension restoration",
                                                        "REG-31 replies",
                                                        "Cancellation prevention",
                                                        "Post-registration compliance setup"],
                    "GSTIN, registration date, REG-31, bank account.")
         + sources("CGST Rules rules 10A and 21A; GSTN advisories on furnishing bank account details under rule 10A (November and December 2025; Maharashtra GST copy); GSTN Advisory 681 (1 November 2026); Taxmann, CAclubindia, TaxGuru, TeamLease RegTech, Free Press Journal, LiveLaw.")),
    ],
    faqs=[("Why was my GST registration suspended for bank details?", "Rule 10A requires bank details within 30 days of registration or before the first GSTR-1 / IFF; the portal now suspends registration automatically if they are missing."),
          ("Who is exempt from rule 10A?", "TCS and TDS registrants and registrations granted suo motu."),
          ("How do I restore a GST registration suspended under rule 10A?", "Add valid bank account details in the business name on the portal; the suspension is lifted after validation, as reported."),
          ("Can the registration be cancelled?", "Earlier guidance warned that a registration still without bank details 30 days after REG-31 may be taken up for cancellation."),
          ("Do new applicants give bank details at the start now?", "Yes. The revised REG-01 asks for bank details wherever available."),
          ("What should I send to start?", "WhatsApp +91 78018 87130 or email info@bharatquantumprospera.com with your GSTIN and REG-31 status. Or book a call directly.")],
    related=[(P["rej"], "GST registration rejected or suspended"),
             (P["reg01"], "Revised GST REG-01"),
             (P["r19"], "GST amendment under rule 19"),
             (P["hub"], "GST hub")],
    cta_h="GSTIN suspended for bank details?", cta_b=C,
    keywords="gst rule 10a bank account details, gst registration suspended bank details, 30 days bank account gst, gst auto suspension bank account, reg-31 bank details, how to revoke gst suspension bank account, add bank account gst portal, gst registration suspended new company, rule 10a gstr-1 iff, gst bank account validation",
    desc="GST registration suspended for missing bank details 2026: rule 10A requires bank details within 30 days of registration or before the first GSTR-1 / IFF; GSTN advisories say the portal suspends automatically; REG-31; cancellation risk; add a valid business account to restore; revised REG-01 asks upfront.",
    howto={"name": "How to restore a GSTIN suspended under rule 10A", "description": "Check, add, validate, confirm.", "steps": [
        {"name": "Check", "text": "Confirm the suspension reason in REG-31 or on the portal."},
        {"name": "Add", "text": "Add a bank account in the business name."},
        {"name": "Validate", "text": "Wait for the account to be validated on the portal."},
        {"name": "Confirm", "text": "Check the registration status is active before filing returns."}]})]

for p in PAGES:
    html = page(slug=p["slug"], title=p["title"], description=p["desc"], keywords=p["keywords"], hero_kicker=p["kicker"],
                hero_title_html=f'{p["title"]}, <em>{p["em"]}</em>', hero_lead=p["lead"], sections=p["sections"], faqs=p["faqs"],
                related=[(h, "Related", t) for h, t in p["related"]], cta_headline=p["cta_h"], cta_body=p["cta_b"], howto=p["howto"])
    write_page(p["slug"], html)
print("Batch WS complete")
