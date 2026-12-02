# -*- coding: utf-8 -*-
"""Batch WU (2 Dec 2026): Company marked 'ACTIVE non-compliant' for not filing e-form INC-22A (ACTIVE). Verified from 2+ sources: companies
that did not file INC-22A by the deadline are marked ACTIVE non-compliant on the MCA master data (MCA ACTIVE page; TaxGuru; LegalDev;
Corpbiz); such companies cannot file SH-7, PAS-3, DIR-12 (except for cessation), INC-22 and INC-28 until compliant (MCA ACTIVE page;
TaxGuru; LegalDev; Startupflora); filing after 25 April 2019 attracts a fixed late fee of Rs 10,000 under the Companies (Registration
Offices and Fees) Rules, after which the company is marked ACTIVE compliant (MCA page; TaxGuru; LegalDev) - late fee kept per user rule;
the form is filed on the MCA V3 portal as a web form (one source dates the V3 web form to 14 July 2025) - attributed; status visible in
company master data (commentary); clearing annual filings and director KYC first is advised by commentary - attributed. No professional
fees."""
import advisory_lib as A
from advisory_lib import ul, table, call_box, sources
from build_lib import page, write_page

A.UPDATED = "Last updated: 2 December 2026."
SLUG = "company-active-non-compliant-inc-22a-mca-v3-sh-7-pas-3-dir-12-inc-22-blocked-how-to-become-active-compliant-2026"

P = {
    "dir3": "dir-3-kyc-deactivated-mca-filings-blocked-urgent-india.html",
    "ro": "change-registered-office-company-india-inc-22-inc-23-mgt-14-within-city-another-state-procedure-2026.html",
    "sh7": "increase-authorised-share-capital-sh-7-section-61-64-ordinary-resolution-30-days-before-fundraise-2026.html",
    "annual": "private-limited-company-annual-compliance-checklist-india-2026-aoc-4-mgt-7-dir-3-kyc-adt-1-dpt-3-msme-1-board-meetings-agm.html",
}
def L(k, t):
    return f'<a href="{P[k]}">{t}</a>'

C = ("WhatsApp +91 78018 87130 or email info@bharatquantumprospera.com with your CIN, what the MCA master data shows, the filing that is "
     "blocked and the status of annual filings and director KYC. Or book a call directly.")
PAGES = [dict(
    slug=SLUG,
    title="Company Shows 'ACTIVE Non-Compliant' on MCA (2026): INC-22A Not Filed, SH-7, PAS-3, DIR-12 and INC-22 Blocked, the Late Fee and How to Become ACTIVE Compliant",
    em="an old missed form can stop a fundraise, a new director or an office move today.",
    kicker="/ Private companies, founders and foreign-owned subsidiaries &middot; MCA compliance &middot; Updated 2026-12-02",
    lead=("<strong>Companies that did not file e-form INC-22A (ACTIVE) by the deadline are shown as 'ACTIVE non-compliant' in the MCA company master data. "
          "Until the status is cleared, the company cannot file SH-7 (change in capital), PAS-3 (allotment), DIR-12 (except for cessation), INC-22 (registered office) or INC-28. "
          "The fix is to file INC-22A on the MCA V3 portal with the fixed late fee that applies to filings after 25 April 2019; the company is then marked ACTIVE compliant. "
          "Commentary advises clearing pending annual filings and director KYC first so the form goes through.</strong>"),
    sections=[
        ("/ ACTIVE non-compliant at a glance", "What it blocks and how to clear it.",
         table(["Point", "Position"], [
             ["Status", "'ACTIVE non-compliant' in company master data"],
             ["Cause", "e-form INC-22A (ACTIVE) not filed by the deadline"],
             ["Blocked forms", "SH-7, PAS-3, DIR-12 (except cessation), INC-22, INC-28"],
             ["Late fee", "A fixed late fee for filing after 25 April 2019 - Rs 10,000 as stated by MCA"],
             ["Where to file", "MCA V3 portal web form (one source dates the switch to 14 July 2025)"],
             ["After filing", "Company marked ACTIVE compliant"],
             ["Before filing", "Clear annual filings and director KYC, as commentary advises"]])
         + ul("<strong>Director KYC problems:</strong> see " + L("dir3", "DIR-3 KYC deactivated") + ".",
              "<strong>Office move blocked:</strong> see " + L("ro", "change of registered office") + ".",
              "<strong>Capital increase blocked:</strong> see " + L("sh7", "increase in authorised capital") + ".")),
        ("/ How to fix it quickly", "Practical points.",
         ul("<strong>Check master data:</strong> confirm the ACTIVE status and any other flags on the CIN.",
            "<strong>Clear the backlog:</strong> file overdue AOC-4 and MGT-7 - see the " + L("annual", "annual compliance checklist") + ".",
            "<strong>Director KYC:</strong> make sure every director's DIN is active before filing.",
            "<strong>Registered office proof:</strong> keep photographs and address proof ready for the form.",
            "<strong>Plan the blocked filing:</strong> once ACTIVE compliant, file the pending SH-7, PAS-3 or DIR-12 within its own time limit.",
            "<strong>Foreign-owned companies:</strong> a blocked PAS-3 can also delay FEMA reporting of the allotment.")
         + call_box("ACTIVE non-compliant companies", ["Master data and status review",
                                                       "INC-22A filing",
                                                       "Annual filing backlog",
                                                       "Director KYC clean-up",
                                                       "Blocked forms after clearance"],
                    "CIN, master data, blocked form, filing status.")
         + sources("Companies (Incorporation) Rules rule 25A and e-form INC-22A (ACTIVE); MCA ACTIVE information page; Companies (Registration Offices and Fees) Rules; TaxGuru, LegalDev, Corpbiz, Startupflora, LegalWiz.")),
    ],
    faqs=[("What does ACTIVE non-compliant mean on MCA?", "The company did not file e-form INC-22A (ACTIVE) by the deadline, so it is flagged in the MCA master data."),
          ("Which forms are blocked for an ACTIVE non-compliant company?", "SH-7, PAS-3, DIR-12 (except for cessation), INC-22 and INC-28."),
          ("How do I make my company ACTIVE compliant?", "File INC-22A on the MCA V3 portal with the applicable late fee; the company is then marked ACTIVE compliant."),
          ("What is the late fee for INC-22A?", "A fixed late fee applies to filings after 25 April 2019 - Rs 10,000 as stated by MCA."),
          ("Should I clear other filings first?", "Commentary advises clearing pending annual filings and director KYC first so the form goes through."),
          ("What should I send to start?", "WhatsApp +91 78018 87130 or email info@bharatquantumprospera.com with your CIN and the blocked filing. Or book a call directly.")],
    related=[(P["dir3"], "DIR-3 KYC deactivated"),
             (P["ro"], "Change of registered office"),
             (P["sh7"], "Increase in authorised capital"),
             (P["annual"], "Annual compliance checklist")],
    cta_h="Company showing ACTIVE non-compliant?", cta_b=C,
    keywords="active non compliant company mca, inc-22a active form, active non-compliant sh-7 blocked, pas-3 blocked active non compliant, dir-12 blocked inc-22a, inc-22a late fee, how to become active compliant, mca v3 inc-22a, company master data active status, inc-22 blocked active",
    desc="Company ACTIVE non-compliant on MCA 2026: INC-22A not filed; SH-7, PAS-3, DIR-12 (except cessation), INC-22 and INC-28 blocked; file INC-22A on MCA V3 with the fixed late fee for filings after 25 April 2019 (Rs 10,000 as stated by MCA) to become ACTIVE compliant; clear annual filings and director KYC first.",
    howto={"name": "How to become ACTIVE compliant", "description": "Check, clear, file, resume.", "steps": [
        {"name": "Check", "text": "Confirm the ACTIVE status in master data."},
        {"name": "Clear", "text": "File overdue annual returns and director KYC."},
        {"name": "File", "text": "File INC-22A on MCA V3 with the late fee."},
        {"name": "Resume", "text": "File the blocked SH-7, PAS-3 or DIR-12."}]})]

for p in PAGES:
    html = page(slug=p["slug"], title=p["title"], description=p["desc"], keywords=p["keywords"], hero_kicker=p["kicker"],
                hero_title_html=f'{p["title"]}, <em>{p["em"]}</em>', hero_lead=p["lead"], sections=p["sections"], faqs=p["faqs"],
                related=[(h, "Related", t) for h, t in p["related"]], cta_headline=p["cta_h"], cta_body=p["cta_b"], howto=p["howto"])
    write_page(p["slug"], html)
print("Batch WU complete")
