# -*- coding: utf-8 -*-
"""Batch WR (2 Dec 2026): Revised FORM GST REG-01 for new GST registration - GSTN Advisory No. 681 dated 1 November 2026. Verified from 2+
sources: advisory implements Notification 05/2026-Central Tax and Circular 257/03/2026-GST, both dated 26 October 2026 (TeamLease RegTech;
A2Z Taxcorp; taxo.online; Taxaj; CorpLawUpdates); REG-01 revised to add information requirements and standardise supporting documents
(same sources); One Person Company introduced as a separate category under constitution of business (Taxaj; CorpLawUpdates; TeamLease);
bank account details to be furnished wherever available at the REG-01 stage, with up to 10 bank accounts reportable (Taxaj; A2Z Taxcorp)
- stated as reported; new category 'Person eligible for composition levy under Section 10(2A)' in REG-01, CMP-02, CMP-04 and REG-14
(Taxscan; A2Z Taxcorp; CorpLawUpdates); existing registered taxpayers need not re-file because of the advisory (commentary) - attributed;
amendments continue in REG-14 (separate advisory). Effective date: portal update live; one source says most changes from 1 November 2026,
another that the advisory gives no start date - attributed. Full list of changes NOT itemised. No fees."""
import advisory_lib as A
from advisory_lib import ul, table, call_box, sources
from build_lib import page, write_page

A.UPDATED = "Last updated: 2 December 2026."
SLUG = "revised-gst-reg-01-2026-gstn-advisory-681-new-registration-one-person-company-category-bank-account-details-composition-10-2a-what-applicants-need"

P = {
    "q257": "gst-registration-query-reg-03-circular-257-03-2026-officers-cannot-ask-documents-outside-list-reply-reg-04-7-working-days-physical-verification-30-days.html",
    "bio": "gst-registration-biometric-aadhaar-authentication-gst-suvidha-kendra-rule-8-4a-appointment-documents-arn-home-state-directors-2026.html",
    "multi": "gst-multistate-registration-master-trn-one-pan-multiple-states-gstn-advisory-1-october-2026-common-registration-information-normal-taxpayers.html",
    "comp": "gst-composition-scheme-turnover-limit-1-5-crore-rates-service-providers-6-percent-rules-2026.html",
    "r19": "gst-registration-amendment-new-rule-19-from-1-november-2026-notification-05-2026-reg-14-15-days-deemed-rejection-reg-05a-principal-place-of-business.html",
}
def L(k, t):
    return f'<a href="{P[k]}">{t}</a>'

C = ("WhatsApp +91 78018 87130 or email info@bharatquantumprospera.com with your constitution of business, State, premises details and "
     "whether you plan to opt for composition. Or book a call directly.")
PAGES = [dict(
    slug=SLUG,
    title="Revised GST REG-01 for New Registration (2026): GSTN Advisory 681 of 1 November 2026, One Person Company Category, Bank Account Details, Composition Under Section 10(2A) and What Applicants Should Prepare",
    em="the new-registration form asks for more up front - prepare before you start.",
    kicker="/ New GST applicants, founders, OPCs and foreign-owned companies &middot; GST registration &middot; Updated 2026-12-02",
    lead=("<strong>GSTN Advisory No. 681 of 1 November 2026 revised FORM GST REG-01, the application for new GST registration, to implement Notification 05/2026-Central Tax and Circular 257/03/2026-GST. "
          "The form now asks for more information and standardises supporting documents. One Person Companies have their own category, bank account details are to be given wherever available (up to 10 accounts, as reported), and there is a new composition category for persons eligible under section 10(2A). "
          "Businesses already registered do not need to re-file because of the advisory, and changes to an existing registration still go through REG-14.</strong>"),
    sections=[
        ("/ What changed in REG-01", "The key points reported.",
         table(["Point", "Position"], [
             ["Advisory", "GSTN Advisory No. 681, 1 November 2026"],
             ["Implements", "Notification 05/2026-Central Tax and Circular 257/03/2026-GST"],
             ["Overall", "More information requirements and standardised supporting documents"],
             ["Constitution of business", "One Person Company now a separate category"],
             ["Bank accounts", "To be given wherever available; up to 10 accounts, as reported"],
             ["Composition", "New category for persons eligible under section 10(2A)"],
             ["Existing taxpayers", "No re-filing needed because of the advisory, as commentary notes"],
             ["Start date", "Portal update live; sources differ on whether the advisory states a date"]])
         + ul("<strong>Queries after applying:</strong> see " + L("q257", "GST registration queries after Circular 257") + ".",
              "<strong>Suvidha Kendra visits:</strong> see " + L("bio", "biometric Aadhaar authentication") + ".",
              "<strong>Several States at once:</strong> see " + L("multi", "GST multistate registration") + ".")),
        ("/ What to prepare before applying", "Practical points.",
         ul("<strong>Pick the right constitution:</strong> OPCs should now select their own category rather than private company.",
            "<strong>Bank details:</strong> keep account details ready, or note that they will follow if not yet opened.",
            "<strong>Premises documents:</strong> rent agreements, consent letters and utility bills should match the application.",
            "<strong>Composition choice:</strong> service providers should check eligibility under section 10(2A) - see " + L("comp", "GST composition scheme") + ".",
            "<strong>Already registered?</strong> Use REG-14 for changes - see " + L("r19", "amendment under the new rule 19") + ".",
            "<strong>Authorised signatories:</strong> confirm who will complete Aadhaar authentication.")
         + call_box("new GST registration", ["Document readiness check",
                                             "REG-01 filing",
                                             "Composition eligibility review",
                                             "Query and verification support",
                                             "Post-registration setup"],
                    "Constitution, State, premises, composition plan.")
         + sources("GSTN Advisory No. 681 dated 1 November 2026; Notification 05/2026-Central Tax and Circular 257/03/2026-GST dated 26 October 2026; TeamLease RegTech, A2Z Taxcorp, taxo.online, Taxaj, CorpLawUpdates, Taxscan.")),
    ],
    faqs=[("What changed in GST REG-01 in November 2026?", "GSTN Advisory 681 of 1 November 2026 revised REG-01 to add information requirements and standardise documents, including a separate One Person Company category and bank account details."),
          ("Do I need to give bank details when applying for GST?", "Yes, wherever available, as reported - up to 10 accounts can be reported."),
          ("Is there a separate category for One Person Companies?", "Yes. OPC is now a separate category under constitution of business."),
          ("Can service providers opt for composition in REG-01?", "There is a new category for persons eligible under section 10(2A) in REG-01, CMP-02, CMP-04 and REG-14."),
          ("Do existing taxpayers need to re-file REG-01?", "No, as commentary notes; changes to an existing registration go through REG-14."),
          ("What should I send to start?", "WhatsApp +91 78018 87130 or email info@bharatquantumprospera.com with your business details. Or book a call directly.")],
    related=[(P["q257"], "GST registration queries"),
             (P["bio"], "GST biometric Aadhaar authentication"),
             (P["comp"], "GST composition scheme"),
             (P["r19"], "GST amendment under rule 19")],
    cta_h="Applying for GST registration now?", cta_b=C,
    keywords="revised gst reg-01 2026, gstn advisory 681, new gst registration form changes, opc category gst registration, bank account details gst registration, composition 10(2a) reg-01, gst registration documents 2026, gst reg-01 november 2026, new gst application what changed, one person company gst",
    desc="Revised GST REG-01 2026: GSTN Advisory 681 (1 November 2026) implements Notification 05/2026 and Circular 257/03/2026 - more information and standard documents, One Person Company category, bank details wherever available (up to 10 as reported), composition under section 10(2A); existing taxpayers need not re-file.",
    howto={"name": "How to prepare for the revised GST REG-01", "description": "Classify, gather, choose, file.", "steps": [
        {"name": "Classify", "text": "Choose the correct constitution, including OPC."},
        {"name": "Gather", "text": "Collect bank and premises documents."},
        {"name": "Choose", "text": "Decide on regular or composition registration."},
        {"name": "File", "text": "Submit REG-01 and complete Aadhaar authentication."}]})]

for p in PAGES:
    html = page(slug=p["slug"], title=p["title"], description=p["desc"], keywords=p["keywords"], hero_kicker=p["kicker"],
                hero_title_html=f'{p["title"]}, <em>{p["em"]}</em>', hero_lead=p["lead"], sections=p["sections"], faqs=p["faqs"],
                related=[(h, "Related", t) for h, t in p["related"]], cta_headline=p["cta_h"], cta_body=p["cta_b"], howto=p["howto"])
    write_page(p["slug"], html)
print("Batch WR complete")
