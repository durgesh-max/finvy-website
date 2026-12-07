# -*- coding: utf-8 -*-
"""Batch ZZZG (7 Dec 2026): New York LLC publication requirement - 120 days, two newspapers, six weeks, Certificate of Publication, suspension, foreign
LLCs - for Indian founders forming or registering LLCs in New York - priority sweep ac394 (7 Dec) found 'new york llc publication requirement',
'new york foreign llc publication requirement', 'new york city llc publication requirement', 'what happens if you ignore new york's llc
publication requirement' in all 7 markets (coverage 0.33-0.50); site NY incorporation page mentions it briefly (user priority: US incorporation).
Verified / sourced: under NY LLC Law s206(a), within 120 days after the initial articles of organization take effect, a notice must be published
once a week for six successive weeks in two newspapers of the county where the LLC's office is located, one weekly and one daily, designated by the
county clerk; the LLC then files a Certificate of Publication with the newspapers' affidavits with the Department of State; failure to publish and
file within 120 days suspends the LLC's authority to carry on, conduct or transact business; foreign LLCs that fail to comply within 120 days after
qualification face the same suspension (NY Senate s206; NY Department of State certificate of publication pages for domestic and foreign LLCs;
Wolters Kluwer July 2026; Oneida and Onondaga county clerk guidance). Suspension does not dissolve the company; late compliance restores authority
(practitioner sources) - attributed. Costs NOT stated (no fees rule; vary by county). No fees."""
import advisory_lib as A
from advisory_lib import ul, table, call_box, sources
from build_lib import page, write_page

A.UPDATED = "Last updated: 7 December 2026."
SLUG = "new-york-llc-publication-requirement-2026-120-days-two-newspapers-six-weeks-certificate-of-publication-suspension-foreign-llc-indian-founders"

P = {
    "ny": "us-incorporation-in-new-york.html",
    "de": "us-incorporation-in-delaware.html",
    "dvl": "delaware-c-corp-vs-llc.html",
    "annual": "us-state-annual-reports-and-franchise-tax-for-indian-owned-llcs-and-corporations-2026-delaware-wyoming-texas-2-65-million-california-deadlines.html",
    "agent": "what-is-registered-agent.html",
    "einf": "how-to-get-ein-as-foreign-founder.html",
    "f5472": "file-form-5472-foreign-owned-us-llc.html",
}
def L(k, t):
    return f'<a href="{P[k]}">{t}</a>'

C = ("WhatsApp +91 78018 87130 or email info@bharatquantumprospera.com with the LLC name, the date the articles of organization (or the foreign "
     "registration) took effect, the county of the New York office, and whether any publication has started. Or book a call directly.")
PAGES = [dict(
    slug=SLUG,
    title="New York LLC Publication Requirement (2026): 120 Days, Two Newspapers for Six Weeks, the Certificate of Publication, What Happens If You Ignore It, and Foreign LLCs - for Indian Founders",
    em="a New York LLC that skips publication keeps its liability shield - but loses its authority to do business until it complies.",
    kicker="/ Indian founders forming New York LLCs, LLCs from other states registering in New York &middot; US incorporation &middot; Updated 2026-12-07",
    lead=("<strong>Under section 206 of the New York Limited Liability Company Law, within 120 days after an LLC's articles of organization take effect it must publish a notice once a week for six successive weeks in two newspapers in the county of its office - one weekly and one daily - designated by the county clerk. "
          "It then files a Certificate of Publication, with the newspapers' affidavits attached, with the New York Department of State. "
          "If the LLC does not publish and file within 120 days, its authority to carry on, conduct or transact business is suspended; practitioners note that the company is not dissolved and that later compliance restores its authority. LLCs formed elsewhere that register to do business in New York face the same requirement within 120 days of qualifying. "
          "Publication costs vary by county, which is one reason many founders form elsewhere and register in New York only if they must. CA Durgesh Chavda's team plans the state choice, manages publication timing and keeps the LLC in good standing.</strong>"),
    sections=[
        ("/ The requirement at a glance", "As set out in the statute and Department of State guidance.",
         table(["Point", "Position"], [
             ["Law", "New York LLC Law section 206 (domestic LLCs)"],
             ["Deadline", "Within 120 days after the articles of organization take effect"],
             ["Where", "Two newspapers in the county of the LLC office, designated by the county clerk"],
             ["Newspapers", "One weekly and one daily"],
             ["How long", "Once a week for six successive weeks"],
             ["Proof", "Certificate of Publication with affidavits, filed with the Department of State"],
             ["If missed", "Authority to carry on business suspended until compliance"],
             ["Foreign LLCs", "Same requirement within 120 days of qualifying in New York"]])
         + ul("<strong>Forming in New York:</strong> see " + L("ny", "US incorporation in New York") + ".",
              "<strong>Delaware alternative:</strong> see " + L("de", "US incorporation in Delaware") + " and " + L("dvl", "Delaware C corp vs LLC") + ".")),
        ("/ Practical points for Indian founders", "Plan publication on day one.",
         ul("<strong>Office county matters:</strong> the county of the LLC office decides the newspapers - and the cost varies by county.",
            "<strong>Diarise 120 days:</strong> publication takes six weeks, so start soon after formation.",
            "<strong>Keep the affidavits:</strong> the Certificate of Publication needs both newspapers' affidavits.",
            "<strong>Registered agent and address:</strong> see " + L("agent", "what is a registered agent") + ".",
            "<strong>Ongoing state filings:</strong> see " + L("annual", "US state annual reports and franchise tax") + ".",
            "<strong>Federal side:</strong> EIN and Form 5472 for foreign-owned LLCs - see " + L("einf", "EIN for foreign founders") + " and " + L("f5472", "filing Form 5472") + ".")
         + call_box("New York LLC set-up", ["State choice: New York or form elsewhere",
                                             "Publication timing and county newspapers",
                                             "Certificate of Publication filing",
                                             "Foreign LLC registration in New York",
                                             "EIN, Form 5472 and annual filings"],
                    "LLC name, effective date, county, status.")
         + sources("New York LLC Law section 206 (NY Senate); NY Department of State - Certificate of Publication for domestic and foreign LLCs and Forming a Limited Liability Company; Wolters Kluwer (July 2026) on the publication requirement; Oneida and Onondaga county clerk guidance; site guide on US incorporation in New York.")),
    ],
    faqs=[("What is the New York LLC publication requirement?", "Within 120 days of formation, an LLC must publish a notice in two county newspapers (one weekly, one daily) once a week for six weeks, then file a Certificate of Publication with the Department of State."),
          ("What happens if I ignore the publication requirement?", "The LLC's authority to carry on, conduct or transact business is suspended until it complies; practitioners note the LLC is not dissolved."),
          ("Does it apply to LLCs formed in other states?", "Yes - an LLC registering to do business in New York must meet the requirement within 120 days of qualifying."),
          ("Who chooses the newspapers?", "The county clerk of the county where the LLC's office is located designates them."),
          ("Does it apply in New York City?", "Yes - New York City counties follow the same rule; the county of the LLC office decides the newspapers."),
          ("What should I send to start?", "WhatsApp +91 78018 87130 or email info@bharatquantumprospera.com with the LLC details and effective date. Or book a call directly.")],
    related=[(P["ny"], "US incorporation in New York"),
             (P["de"], "US incorporation in Delaware"),
             (P["annual"], "US state annual reports and franchise tax"),
             (P["agent"], "What is a registered agent")],
    cta_h="Forming an LLC in New York?", cta_b=C,
    keywords="new york llc publication requirement, new york foreign llc publication requirement, new york city llc publication requirement, new york llc formation publication requirement, what happens if you ignore new york llc publication requirement, certificate of publication new york llc, ny llc 120 days publication, ny llc law section 206, new york llc indian founder, new york llc suspended authority",
    desc="New York LLC publication requirement (2026): within 120 days publish in two county newspapers (weekly and daily) for six weeks and file a Certificate of Publication; missing it suspends authority to do business; foreign LLCs too - for Indian founders.",
    howto={"name": "How to meet the New York LLC publication requirement", "description": "Confirm, publish, file, keep.", "steps": [
        {"name": "Confirm", "text": "Confirm the effective date and the county of the LLC office."},
        {"name": "Publish", "text": "Publish in the two county-clerk-designated newspapers once a week for six weeks."},
        {"name": "File", "text": "File the Certificate of Publication with both affidavits within 120 days."},
        {"name": "Keep", "text": "Keep the filing receipt with the LLC records and continue annual filings."}]})]

for p in PAGES:
    html = page(slug=p["slug"], title=p["title"], description=p["desc"], keywords=p["keywords"], hero_kicker=p["kicker"],
                hero_title_html=f'{p["title"]}, <em>{p["em"]}</em>', hero_lead=p["lead"], sections=p["sections"], faqs=p["faqs"],
                related=[(h, "Related", t) for h, t in p["related"]], cta_headline=p["cta_h"], cta_body=p["cta_b"], howto=p["howto"])
    write_page(p["slug"], html)
print("Batch ZZZG complete")
