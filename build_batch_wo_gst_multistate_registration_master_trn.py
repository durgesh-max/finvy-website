# -*- coding: utf-8 -*-
"""Batch WO (2 Dec 2026): GST multistate registration facility (Master TRN) on the GST portal. Verified from 2+ sources: GSTN advisory dated
1 October 2026 introduced a 'Multistate Registration' facility letting a person with one PAN start GST registration applications in several
States / UTs together (caalley copy of the advisory; taxo.online; A2Z Taxcorp; TeamLease RegTech; Corpseed; thetaxcorp; Mundhra
Consulting); a Master TRN is generated after selecting the States / UTs, and Common Registration Information is entered once, auto-populated
into each State application and remains editable there (A2Z Taxcorp; thetaxcorp; taxo.online); available only to Normal Taxpayers at present
(TeamLease; Corpseed; A2Z Taxcorp); each State approves separately and issues its own GSTIN (thetaxcorp; commentary); commentary notes rule 8
does not expressly mention a Master TRN and the advisory's Master TRN validity differs from the rule time frames, and that the advisory does
not change when registration is required (TaxGuru; thetaxcorp) - attributed. Master TRN validity days NOT stated. No fees."""
import advisory_lib as A
from advisory_lib import ul, table, call_box, sources
from build_lib import page, write_page

A.UPDATED = "Last updated: 2 December 2026."
SLUG = "gst-multistate-registration-master-trn-one-pan-multiple-states-gstn-advisory-1-october-2026-common-registration-information-normal-taxpayers"

P = {
    "q257": "gst-registration-query-reg-03-circular-257-03-2026-officers-cannot-ask-documents-outside-list-reply-reg-04-7-working-days-physical-verification-30-days.html",
    "bio": "gst-registration-biometric-aadhaar-authentication-gst-suvidha-kendra-rule-8-4a-appointment-documents-arn-home-state-directors-2026.html",
    "cross": "gst-cross-charge-head-office-branch-circular-199-2023-isd-mandatory-1-april-2025-distinct-persons-2026.html",
    "hub": "gst-hub-small-business-india-2026-registration-composition-1-5-crore-rates-returns-gstr-1-3b-itc-17-5-e-invoice-cancellation-notices.html",
    "dbg": "doing-business-in-india-2026-guide-for-foreign-companies-entity-tax-fdi-compliance-repatriation.html",
}
def L(k, t):
    return f'<a href="{P[k]}">{t}</a>'

C = ("WhatsApp +91 78018 87130 or email info@bharatquantumprospera.com with your PAN type, the States or UTs where you need GST, the "
     "place of business in each and the expected start date. Or book a call directly.")
PAGES = [dict(
    slug=SLUG,
    title="GST Multistate Registration Through One Master TRN (2026): GSTN Advisory of 1 October 2026, One PAN in Several States, Common Registration Information, Normal Taxpayers Only and Separate State GSTINs",
    em="apply in several States in one go - but each State still approves and issues its own GSTIN.",
    kicker="/ Businesses expanding across States, foreign-owned companies and new entities &middot; GST registration &middot; Updated 2026-12-02",
    lead=("<strong>A GSTN advisory dated 1 October 2026 introduced a Multistate Registration facility on the GST portal. A person with one PAN can select several States or Union Territories and generate a single Master TRN, enter the common registration information once, and have it carried into each State application, where it can still be edited. "
          "The facility is currently available only to normal taxpayers. Each State processes its application separately and issues its own GSTIN, so every registration still carries its own returns and compliance. "
          "Commentators note the advisory does not change when registration is required and that the rules do not expressly mention a Master TRN.</strong>"),
    sections=[
        ("/ The facility at a glance", "How multistate registration works.",
         table(["Point", "Position"], [
             ["Introduced by", "GSTN advisory dated 1 October 2026"],
             ["Who can use it", "Normal taxpayers only, at present"],
             ["How", "Select States / UTs and generate one Master TRN under the same PAN"],
             ["Common data", "Common registration information entered once, carried into each State application, editable"],
             ["Approval", "Each State processes separately and issues its own GSTIN"],
             ["Compliance after", "Each GSTIN files its own returns as a distinct person"],
             ["Legal note", "Rules do not expressly mention a Master TRN, as commentators note"]])
         + ul("<strong>Queries after applying:</strong> see " + L("q257", "GST registration queries after Circular 257") + ".",
              "<strong>Suvidha Kendra visits:</strong> see " + L("bio", "biometric Aadhaar authentication") + ".",
              "<strong>Branches in other States:</strong> see " + L("cross", "cross-charge and ISD between distinct persons") + ".")),
        ("/ How to use it well", "Practical points.",
         ul("<strong>Premises in each State:</strong> keep separate address proof and consent documents ready for every location.",
            "<strong>Check each application:</strong> review the State-specific fields even though common data is pre-filled.",
            "<strong>Authorised signatories:</strong> confirm who will authenticate in each State.",
            "<strong>Plan inter-State flows:</strong> supplies between your own GSTINs can attract GST - plan invoicing early.",
            "<strong>Foreign-owned companies:</strong> line up the entity and bank account first - see the " + L("dbg", "doing-business guide") + ".",
            "<strong>GST basics:</strong> see the " + L("hub", "GST hub") + ".")
         + call_box("multistate GST registration", ["State-wise registration plan",
                                                    "Master TRN application",
                                                    "Premises documents for each State",
                                                    "Query replies",
                                                    "Inter-State invoicing and ISD setup"],
                    "PAN type, States, premises, start date.")
         + sources("GSTN advisory dated 1 October 2026 on Multistate Registration; CGST Rules rule 8; A2Z Taxcorp, TeamLease RegTech, Corpseed, thetaxcorp, taxo.online, TaxGuru, Mundhra Consulting.")),
    ],
    faqs=[("Can I apply for GST registration in several States at once?", "Yes. The Multistate Registration facility introduced by a GSTN advisory of 1 October 2026 lets you generate one Master TRN for several States or UTs under the same PAN."),
          ("Who can use multistate GST registration?", "Normal taxpayers only, at present."),
          ("Will I get one GSTIN for all States?", "No. Each State processes its application and issues its own GSTIN."),
          ("Do I still need documents for each State?", "Yes. Common information is pre-filled, but each place of business needs its own supporting documents."),
          ("Does the facility change when I must register?", "No. As commentators note, it is a portal facility and does not change the legal triggers for registration."),
          ("What should I send to start?", "WhatsApp +91 78018 87130 or email info@bharatquantumprospera.com with your PAN type and the States you need. Or book a call directly.")],
    related=[(P["q257"], "GST registration queries"),
             (P["bio"], "GST biometric Aadhaar authentication"),
             (P["cross"], "Cross-charge and ISD"),
             (P["dbg"], "Doing business in India guide")],
    cta_h="Registering for GST in several States?", cta_b=C,
    keywords="gst multistate registration, master trn gst, gst registration multiple states same pan, gstn advisory 1 october 2026, common registration information gst, gst registration in multiple states 2026, one pan multiple gstin, gst portal multistate facility, normal taxpayer multistate registration, state wise gstin",
    desc="GST multistate registration 2026: a GSTN advisory of 1 October 2026 lets one PAN generate a Master TRN for several States / UTs, with common registration information pre-filled and editable; normal taxpayers only; each State issues its own GSTIN; rules do not expressly mention a Master TRN, as commentators note.",
    howto={"name": "How to apply for GST in several States with a Master TRN", "description": "Plan, generate, complete, track.", "steps": [
        {"name": "Plan", "text": "List the States and the place of business in each."},
        {"name": "Generate", "text": "Select the States and generate the Master TRN."},
        {"name": "Complete", "text": "Review and complete each State application with its documents."},
        {"name": "Track", "text": "Reply to queries and note each GSTIN as it is issued."}]})]

for p in PAGES:
    html = page(slug=p["slug"], title=p["title"], description=p["desc"], keywords=p["keywords"], hero_kicker=p["kicker"],
                hero_title_html=f'{p["title"]}, <em>{p["em"]}</em>', hero_lead=p["lead"], sections=p["sections"], faqs=p["faqs"],
                related=[(h, "Related", t) for h, t in p["related"]], cta_headline=p["cta_h"], cta_body=p["cta_b"], howto=p["howto"])
    write_page(p["slug"], html)
print("Batch WO complete")
