# -*- coding: utf-8 -*-
"""Batch WB (1 Dec 2026): Biometric Aadhaar authentication for new GST registration. Verified from 2+ sources: under rule 8(4A) of the CGST
Rules as amended, applicants flagged on risk parameters receive either an OTP-based Aadhaar authentication link or an appointment link to
visit a GST Suvidha Kendra (GSK) for biometric Aadhaar authentication, photo capture and document verification (GSTN advisories - copies on
Maharashtra GST site; Taxscan; IndiaFilings; The Hans India); applicants must bring original Aadhaar and PAN and the documents uploaded;
ARN is generated only after successful verification (GSTN advisories; Taxscan); state-wise rollout from 15 December 2024 (Chhattisgarh,
Goa, Mizoram) through 2025 - Maharashtra and Lakshadweep 8 February 2025, Uttar Pradesh 15 March 2025, Assam 1 April 2025, Sikkim
1 May 2025 - now available in all states and UTs (GSTN advisories; TheTechOutlook; Taxscan); promoters and directors can complete
biometric authentication at a GSK in their home state (GSTN advisory 334; IndiaFilings); GSK days and hours per state administration.
Notification number for the rule 8(4A) amendment differs across sources - NOT stated. No fees."""
import advisory_lib as A
from advisory_lib import ul, table, call_box, sources
from build_lib import page, write_page

A.UPDATED = "Last updated: 1 December 2026."
SLUG = "gst-registration-biometric-aadhaar-authentication-gst-suvidha-kendra-rule-8-4a-appointment-documents-arn-home-state-directors-2026"

P = {
    "rej": "gst-registration-rejected-or-suspended-reg-03-reg-05-rule-21a-reg-31-what-to-do-2026.html",
    "prop": "sole-proprietorship-registration-india-documents-gst-udyam-shop-licence-online-2026.html",
    "amend": "gst-registration-amendment-core-non-core-fields-reg-14-15-days-change-address-add-place-of-business-2026.html",
    "nrtp": "gst-registration-non-resident-taxable-person-india-foreign-company-reg-09-gstr-5-2026.html",
    "hub": "gst-hub-small-business-india-2026-registration-composition-1-5-crore-rates-returns-gstr-1-3b-itc-17-5-e-invoice-cancellation-notices.html",
    "consult": "gst-consultant-online-india-registration-returns-lut-refund-notice-reply-gstr-9-near-me-2026.html",
}
def L(k, t):
    return f'<a href="{P[k]}">{t}</a>'

C = ("WhatsApp +91 78018 87130 or email info@bharatquantumprospera.com with your state, business type, the link or message received from "
     "the GST portal and any query or rejection notice. Or book a call directly.")
PAGES = [dict(
    slug=SLUG,
    title="GST Registration Biometric Aadhaar Authentication (2026): GST Suvidha Kendra Visit Under Rule 8(4A), Who Is Selected, Documents to Carry, ARN Timing and the Home-State Option for Directors",
    em="for many new applicants, GST registration now needs a visit to a GST Suvidha Kendra.",
    kicker="/ New GST applicants, founders, directors and foreign-owned companies &middot; GST registration &middot; Updated 2026-12-01",
    lead=("<strong>Under rule 8(4A) of the CGST Rules as amended, new GST registration applicants identified on risk parameters receive either an OTP-based Aadhaar authentication link or an appointment link to visit a GST Suvidha Kendra for biometric Aadhaar authentication, photo capture and document verification. "
          "The facility was rolled out state by state from 15 December 2024 and is now available in all states and union territories. "
          "Applicants must carry original Aadhaar and PAN and the documents uploaded, the ARN is generated only after verification is complete, and promoters and directors can complete biometric authentication at a Suvidha Kendra in their home state.</strong>"),
    sections=[
        ("/ The process at a glance", "What new applicants should expect.",
         table(["Step", "What happens"], [
             ["Apply in Part A", "Submit PAN, mobile and email details on the GST portal"],
             ["Risk check", "Applicants flagged on risk parameters get an appointment link; others an OTP-based Aadhaar link"],
             ["Book a slot", "Choose a GST Suvidha Kendra date and time from the link"],
             ["Visit the Kendra", "Biometric Aadhaar authentication, photo capture and document verification"],
             ["Carry", "Original Aadhaar and PAN, plus the documents uploaded with the application"],
             ["ARN", "Generated only after verification is complete"],
             ["Directors and promoters", "Can complete biometric authentication at a Kendra in their home state"],
             ["Rollout", "From 15 December 2024 in phases; now all states and UTs"]])
         + ul("<strong>Query or rejection:</strong> see " + L("rej", "GST registration rejected or suspended") + ".",
              "<strong>Changes after registration:</strong> see " + L("amend", "GST registration amendment") + ".",
              "<strong>Foreign businesses supplying in India:</strong> see " + L("nrtp", "non-resident taxable person registration") + ".")),
        ("/ How to get through smoothly", "Practical points.",
         ul("<strong>Keep documents consistent:</strong> names and addresses must match Aadhaar, PAN and the premises proof.",
            "<strong>Book early:</strong> slot availability and Kendra hours depend on your state administration.",
            "<strong>Every authorised person:</strong> check whether each promoter or director needs to authenticate.",
            "<strong>Premises proof:</strong> rent agreements and consent letters should be complete and signed.",
            "<strong>After ARN:</strong> respond quickly to any clarification notice.",
            "<strong>Getting help:</strong> see " + L("consult", "GST consultant services") + " and the " + L("hub", "GST hub") + ".")
         + call_box("GST registration", ["Document review before applying",
                                         "Application filing",
                                         "Suvidha Kendra appointment guidance",
                                         "Clarification and rejection replies",
                                         "Post-registration compliance setup"],
                    "State, business type, portal link or message, notices.")
         + sources("CGST Rules rule 8(4A) as amended; GSTN advisories on biometric-based Aadhaar authentication and document verification (state-wise) and home-state biometric option; Taxscan, IndiaFilings, The Hans India, TheTechOutlook, TaxGuru.")),
    ],
    faqs=[("Is biometric Aadhaar authentication mandatory for GST registration?", "For applicants identified on risk parameters, yes - they receive an appointment link to complete biometric authentication and document verification at a GST Suvidha Kendra; others may get an OTP-based Aadhaar link."),
          ("What documents should I carry to the GST Suvidha Kendra?", "Original Aadhaar and PAN, and the documents uploaded with the application."),
          ("When is the ARN generated?", "Only after biometric authentication and document verification are completed."),
          ("Can a director complete biometric authentication in another state?", "Yes. Promoters and directors can use a GST Suvidha Kendra in their home state."),
          ("Is the facility available in my state?", "It was rolled out in phases from 15 December 2024 and is now available in all states and union territories."),
          ("What should I send to start?", "WhatsApp +91 78018 87130 or email info@bharatquantumprospera.com with your state and the portal message. Or book a call directly.")],
    related=[(P["rej"], "GST registration rejected or suspended"),
             (P["prop"], "Proprietorship registration and GST"),
             (P["amend"], "GST registration amendment"),
             (P["hub"], "GST hub for small businesses")],
    cta_h="Got a GST Suvidha Kendra appointment link?", cta_b=C,
    keywords="gst registration biometric authentication, gst suvidha kendra appointment, rule 8(4a) gst, biometric aadhaar authentication gst, gst registration documents to carry, arn generated after biometric, gst biometric home state director, gst registration 2026 process, gsk slot booking gst, gst document verification",
    desc="GST registration biometric Aadhaar authentication 2026: under rule 8(4A) risk-flagged applicants get an appointment link to a GST Suvidha Kendra for biometric authentication, photo and document verification; carry original Aadhaar and PAN; ARN after verification; rolled out from 15 December 2024, now all states; home-state option for directors.",
    howto={"name": "How to complete GST biometric verification", "description": "Apply, book, visit, track.", "steps": [
        {"name": "Apply", "text": "Submit Part A and Part B of the application."},
        {"name": "Book", "text": "Use the appointment link to book a Suvidha Kendra slot."},
        {"name": "Visit", "text": "Carry original Aadhaar, PAN and uploaded documents."},
        {"name": "Track", "text": "Watch for the ARN and any clarification notice."}]})]

for p in PAGES:
    html = page(slug=p["slug"], title=p["title"], description=p["desc"], keywords=p["keywords"], hero_kicker=p["kicker"],
                hero_title_html=f'{p["title"]}, <em>{p["em"]}</em>', hero_lead=p["lead"], sections=p["sections"], faqs=p["faqs"],
                related=[(h, "Related", t) for h, t in p["related"]], cta_headline=p["cta_h"], cta_body=p["cta_b"], howto=p["howto"])
    write_page(p["slug"], html)
print("Batch WB complete")
