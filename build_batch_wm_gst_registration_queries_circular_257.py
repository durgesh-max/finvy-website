# -*- coding: utf-8 -*-
"""Batch WM (2 Dec 2026): GST registration queries after CBIC Circular 257/03/2026-GST dated 26 October 2026 (guidelines for registration
applicants, 57th GST Council). Verified from 2+ sources: issued under section 168(1), complementing Instruction 03/2025-GST which addressed
officers (TeamLease RegTech; A2Z Taxcorp; CalcGuru; thetaxcorp; mygstrefund); officers are not to raise queries or seek documents outside
the prescribed list in FORM GST REG-03 (A2Z Taxcorp; thetaxcorp; mygstrefund) - prior approval for anything beyond the list reported by one
source - attributed; applicants should reply citing the circular where a query goes beyond the list (mygstrefund; commentary); processing
within 7 working days where Aadhaar authentication succeeds and within 30 days where physical verification is required (rule 9 as
reported by A2Z / CalcGuru); verification report to reflect what is found at the site (commentary) - attributed; residential premises not
to be presumed unsuitable (one commentary) - attributed; reply in REG-04 within 7 working days (rule 9(2); commentary); escalation to the
jurisdictional Chief Commissioner / Commissioner by email as reported - attributed. Circular does not change rule 9 time limits, as reported.
No fees."""
import advisory_lib as A
from advisory_lib import ul, table, call_box, sources
from build_lib import page, write_page

A.UPDATED = "Last updated: 2 December 2026."
SLUG = "gst-registration-query-reg-03-circular-257-03-2026-officers-cannot-ask-documents-outside-list-reply-reg-04-7-working-days-physical-verification-30-days"

P = {
    "rej": "gst-registration-rejected-or-suspended-reg-03-reg-05-rule-21a-reg-31-what-to-do-2026.html",
    "bio": "gst-registration-biometric-aadhaar-authentication-gst-suvidha-kendra-rule-8-4a-appointment-documents-arn-home-state-directors-2026.html",
    "prop": "sole-proprietorship-registration-india-documents-gst-udyam-shop-licence-online-2026.html",
    "nov": "gst-changes-from-1-november-2026-57th-gst-council-cbic-circulars.html",
}
def L(k, t):
    return f'<a href="{P[k]}">{t}</a>'

C = ("WhatsApp +91 78018 87130 or email info@bharatquantumprospera.com with your ARN, the REG-03 query, the documents already uploaded "
     "and the reply deadline. Or book a call directly.")
PAGES = [dict(
    slug=SLUG,
    title="GST Registration Query (REG-03) After Circular 257/03/2026 (2026): Officers Cannot Ask for Documents Outside the Prescribed List, Reply in REG-04 Within 7 Working Days, Physical Verification Timelines and Escalation",
    em="a query asking for documents beyond the list can be answered by citing the circular.",
    kicker="/ New GST applicants, founders and foreign-owned companies &middot; GST registration &middot; Updated 2026-12-02",
    lead=("<strong>CBIC Circular 257/03/2026-GST of 26 October 2026 gives guidelines for GST registration applicants, complementing the earlier instruction to officers. "
          "Officers are not to raise queries or ask for documents outside the prescribed list in FORM GST REG-03, and applicants can reply citing the circular where a query goes beyond it. "
          "Applications with successful Aadhaar authentication are to be processed within 7 working days, and within 30 days where physical verification is needed; replies to a query go in REG-04 within 7 working days. "
          "Commentary adds that verification reports should reflect what is actually found at the premises and that a home address should not be presumed unsuitable.</strong>"),
    sections=[
        ("/ The guidelines at a glance", "What applicants can rely on.",
         table(["Point", "Position"], [
             ["Circular", "257/03/2026-GST, 26 October 2026, under section 168(1)"],
             ["Queries", "Only within the prescribed list in REG-03; prior approval for more, as one source reports"],
             ["Reply", "In REG-04 within 7 working days"],
             ["Aadhaar authenticated", "Processed within 7 working days"],
             ["Physical verification", "Within 30 days"],
             ["Site report", "Should reflect what is found at the premises, as commentary notes"],
             ["Home address", "Not to be presumed unsuitable, as one commentary notes"],
             ["Persistent issues", "Escalation to the jurisdictional Chief Commissioner or Commissioner by email, as reported"]])
         + ul("<strong>Rejected or suspended:</strong> see " + L("rej", "GST registration rejected or suspended") + ".",
              "<strong>Suvidha Kendra visit:</strong> see " + L("bio", "biometric Aadhaar authentication") + ".",
              "<strong>Other October circulars:</strong> see " + L("nov", "GST changes from 1 November 2026") + ".")),
        ("/ How to answer a REG-03 query", "Practical points.",
         ul("<strong>Compare with the list:</strong> check each item asked for against the prescribed document list.",
            "<strong>Reply on time:</strong> file REG-04 within 7 working days even if a request seems excessive.",
            "<strong>Cite the circular:</strong> where a request goes beyond the list, say so politely and keep a copy.",
            "<strong>Premises proof:</strong> make sure rent agreements, consent letters and utility bills match the application.",
            "<strong>Home-based businesses:</strong> explain how the premises is used - see " + L("prop", "proprietorship registration") + ".",
            "<strong>Escalate if stuck:</strong> use the grievance route described in the circular before the application lapses.")
         + call_box("GST registration queries", ["REG-03 query review",
                                                "REG-04 reply drafting",
                                                "Premises documents check",
                                                "Escalation support",
                                                "Fresh application after rejection"],
                    "ARN, query, uploaded documents, deadline.")
         + sources("CBIC Circular 257/03/2026-GST dated 26 October 2026; Instruction 03/2025-GST; CGST Rules rule 9; TeamLease RegTech, A2Z Taxcorp, CalcGuru, thetaxcorp, mygstrefund, TaxGuru.")),
    ],
    faqs=[("Can a GST officer ask for any document in REG-03?", "No. Circular 257/03/2026-GST says officers should not raise queries or seek documents outside the prescribed list."),
          ("How long do I have to reply to a REG-03 query?", "Reply in REG-04 within 7 working days."),
          ("How long does GST registration take after the circular?", "Within 7 working days where Aadhaar authentication succeeds, and within 30 days where physical verification is required."),
          ("Can I register GST at my home address?", "Commentary on the circular notes that a residence should not be presumed unsuitable; supporting documents still matter."),
          ("What if the officer asks for extra documents?", "Reply within time, cite the circular for items outside the list, and escalate if the problem continues."),
          ("What should I send to start?", "WhatsApp +91 78018 87130 or email info@bharatquantumprospera.com with your ARN and the query. Or book a call directly.")],
    related=[(P["rej"], "GST registration rejected or suspended"),
             (P["bio"], "GST biometric Aadhaar authentication"),
             (P["prop"], "Proprietorship registration and GST"),
             (P["nov"], "GST changes from 1 November 2026")],
    cta_h="Stuck on a GST registration query?", cta_b=C,
    keywords="circular 257/03/2026, gst registration query reg-03, reg-04 reply 7 working days, gst officer asking extra documents, gst registration documents list 2026, gst registration physical verification 30 days, gst registration home address, gst registration delay complaint, cbic guidelines registration applicants, gst arn query reply",
    desc="GST registration query REG-03 after Circular 257/03/2026-GST (26 October 2026): officers not to seek documents outside the prescribed list; reply in REG-04 within 7 working days; 7 working days with Aadhaar authentication, 30 days with physical verification; home premises not presumed unsuitable as commentary notes; escalation.",
    howto={"name": "How to answer a GST registration query", "description": "Compare, reply, cite, escalate.", "steps": [
        {"name": "Compare", "text": "Check the query against the prescribed document list."},
        {"name": "Reply", "text": "File REG-04 within 7 working days."},
        {"name": "Cite", "text": "Cite Circular 257 for requests outside the list."},
        {"name": "Escalate", "text": "Use the grievance route if the issue continues."}]})]

for p in PAGES:
    html = page(slug=p["slug"], title=p["title"], description=p["desc"], keywords=p["keywords"], hero_kicker=p["kicker"],
                hero_title_html=f'{p["title"]}, <em>{p["em"]}</em>', hero_lead=p["lead"], sections=p["sections"], faqs=p["faqs"],
                related=[(h, "Related", t) for h, t in p["related"]], cta_headline=p["cta_h"], cta_body=p["cta_b"], howto=p["howto"])
    write_page(p["slug"], html)
print("Batch WM complete")
