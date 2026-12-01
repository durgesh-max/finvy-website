# -*- coding: utf-8 -*-
"""Batch TM (1 Dec 2026): Statutory registers and minutes a private company must keep. Statute text (Companies Act, 2013) and 2+ sources
(taxguru, CAclubindia, IndiaFilings, ICSI Geeta Saar, iPleaders, legalserviceindia): register of members - section 88, Form MGT-1 (rule 3,
Management and Administration Rules); register of directors and KMP - section 170; register of loans, guarantees, security and acquisitions -
section 186(9), Form MBP-2 (rule 12, Meetings of Board Rules); register of contracts with related parties - section 189, Form MBP-4; register
of charges - section 85; register of significant beneficial owners - section 90; minutes of board, committee and general meetings - section
118, prepared and signed within 30 days of the meeting; secretarial standards issued by ICSI must be observed - section 118(10). Registers
kept at the registered office, paper or electronic. Retention-period claims not stated (secondary only). No fees; no penalty amounts."""
import advisory_lib as A
from advisory_lib import ul, table, call_box, sources
from build_lib import page, write_page

A.UPDATED = "Last updated: 1 December 2026."
SLUG = "statutory-registers-minutes-private-company-india-mgt-1-section-88-mbp-2-section-186-mbp-4-section-189-minutes-section-118-30-days-2026"

P = {
    "hub": "company-corporate-actions-hub-india-2026-share-capital-sh-7-allotment-pas-3-share-transfer-directors-name-change-registered-office-conversion.html",
    "chg": "charge-registration-company-loan-chg-1-30-days-section-77-satisfaction-chg-4-section-82-delay-chg-8-section-87-2026.html",
    "rpt": "related-party-transactions-section-188-companies-act-approval-arms-length-aoc-2-wholly-owned-subsidiary-2026.html",
    "185": "loan-to-director-from-company-section-185-private-company-exemption-director-loan-deemed-dividend-2-22-e-2026.html",
    "sbo": "significant-beneficial-owner-sbo-india-section-90-ben-1-ben-2-ben-4-foreign-parent-subsidiary-2026.html",
    "dir": "director-resignation-removal-india-dir-11-dir-12-section-168-169-resident-director-2026.html",
    "small": "small-company-definition-india-2026-paid-up-capital-10-crore-turnover-100-crore-gsr-880e-benefits-cash-flow-board-meetings-mgt-7a-caro.html",
}
def L(k, t):
    return f'<a href="{P[k]}">{t}</a>'

C = ("WhatsApp +91 78018 87130 or email info@bharatquantumprospera.com with the company name or CIN, the registers you currently keep, "
     "recent board and general meeting dates, and any upcoming due diligence or fundraise. Or book a call directly.")
PAGES = [dict(
    slug=SLUG,
    title="Statutory Registers and Minutes a Private Company Must Keep (2026): MGT-1, Directors Register, MBP-2, MBP-4, Charges, SBO and Minutes Within 30 Days",
    em="investors, banks and auditors ask for them first - and gaps show up in every due diligence.",
    kicker="/ Private companies, startups and foreign-owned subsidiaries &middot; Company law &middot; Updated 2026-12-01",
    lead=("<strong>Every private company must keep statutory registers at its registered office - members (section 88, Form MGT-1), directors and key managerial personnel (section 170), loans, guarantees and investments (section 186(9), Form MBP-2), related-party contracts (section 189, Form MBP-4), charges (section 85) and significant beneficial owners (section 90). "
          "Minutes of board, committee and general meetings must be prepared and signed within 30 days of each meeting under section 118, following the ICSI secretarial standards.</strong>"),
    sections=[
        ("/ Registers at a glance", "What to keep.",
         table(["Register", "Section", "Form / note"], [
             ["Members", "88", "MGT-1 (rule 3, Management and Administration Rules)"],
             ["Directors and key managerial personnel", "170", "With shareholding details"],
             ["Loans, guarantees, security and acquisitions", "186(9)", "MBP-2"],
             ["Contracts with related parties", "189", "MBP-4 - see " + L("rpt", "related party transactions")],
             ["Charges", "85", "See " + L("chg", "charge registration")],
             ["Significant beneficial owners", "90", "See " + L("sbo", "SBO guide")],
             ["Minutes of meetings", "118", "Prepared and signed within 30 days"]])
         + ul("<strong>Where:</strong> at the registered office, in paper or electronic form.",
              "<strong>Secretarial standards:</strong> section 118(10) requires the ICSI standards on board and general meetings to be followed.",
              "<strong>Small companies:</strong> some meeting relaxations apply - see " + L("small", "small company benefits") + ".")),
        ("/ Keeping them audit-ready", "Practical habits.",
         ul("<strong>Update as you go:</strong> enter allotments, transfers and director changes when they happen.",
            "<strong>Minutes discipline:</strong> circulate drafts, sign within 30 days, keep page-numbered books.",
            "<strong>Director loans:</strong> check section 185 before lending - see " + L("185", "loans to directors") + ".",
            "<strong>Director changes:</strong> update the register with DIR-12 filings - see " + L("dir", "director changes") + ".",
            "<strong>Before a fundraise:</strong> investors review registers and minutes in due diligence.",
            "<strong>Foreign-owned companies:</strong> keep registers consistent with FEMA filings and parent records.")
         + call_box("statutory registers and minutes", ["Registers set-up or rebuild",
                                                        "Minutes drafting and review",
                                                        "Secretarial standards check",
                                                        "Due diligence readiness",
                                                        "Annual secretarial compliance"],
                    "CIN, registers kept, meeting dates, upcoming deals.")
         + sources("Companies Act, 2013 sections 85, 88, 90, 118, 170, 186 and 189; Companies (Management and Administration) Rules, 2014; Companies (Meetings of Board and its Powers) Rules, 2014; ICSI secretarial standards and Geeta Saar; taxguru, CAclubindia, IndiaFilings, iPleaders.")),
    ],
    faqs=[("Which statutory registers must a private company keep?", "Members (MGT-1), directors and KMP, loans and investments (MBP-2), related-party contracts (MBP-4), charges and significant beneficial owners, among others."),
          ("Where are statutory registers kept?", "At the registered office, in paper or electronic form."),
          ("When must minutes be signed?", "Within 30 days of the meeting under section 118."),
          ("Are secretarial standards mandatory?", "Yes. Section 118(10) requires the ICSI secretarial standards on board and general meetings to be followed."),
          ("Which form is the register of members?", "Form MGT-1, under section 88."),
          ("What should I send to start?", "WhatsApp +91 78018 87130 or email info@bharatquantumprospera.com with the CIN, registers kept and meeting dates. Or book a call directly.")],
    related=[(P["hub"], "Company corporate actions hub"),
             (P["rpt"], "Related party transactions - section 188"),
             (P["chg"], "Charge registration - CHG-1"),
             (P["185"], "Loans to directors - section 185")],
    cta_h="Are your registers up to date?", cta_b=C,
    keywords="statutory registers private company, register of members mgt-1, mbp-2 register, mbp-4 register, register of directors section 170, minutes section 118, minutes within 30 days, secretarial standards ss-1 ss-2, statutory records companies act 2013, company registers due diligence",
    desc="Statutory registers and minutes a private company must keep: members MGT-1 (section 88), directors and KMP (section 170), MBP-2 (section 186), MBP-4 (section 189), charges, SBO; minutes within 30 days under section 118; ICSI secretarial standards.",
    howto={"name": "How to keep statutory registers and minutes", "description": "List, update, sign, review.", "steps": [
        {"name": "List", "text": "Identify every register that applies."},
        {"name": "Update", "text": "Enter each event as it happens."},
        {"name": "Sign minutes", "text": "Within 30 days of each meeting."},
        {"name": "Review", "text": "Yearly check before audit and filings."}]})]

for p in PAGES:
    html = page(slug=p["slug"], title=p["title"], description=p["desc"], keywords=p["keywords"], hero_kicker=p["kicker"],
                hero_title_html=f'{p["title"]}, <em>{p["em"]}</em>', hero_lead=p["lead"], sections=p["sections"], faqs=p["faqs"],
                related=[(h, "Related", t) for h, t in p["related"]], cta_headline=p["cta_h"], cta_body=p["cta_b"], howto=p["howto"])
    write_page(p["slug"], html)
print("Batch TM complete")
