# -*- coding: utf-8 -*-
"""Batch TK (1 Dec 2026): Company corporate actions hub - one page linking the site's guides on changes a private company makes during its
life: capital, allotment, rights / bonus, loan conversion, share transfer, FC-TRS, directors, name, objects, registered office, conversions,
SBO, compounding and closure. Facts repeated only from site page titles (each page built from statute text or 2+ sources): SH-7 within 30
days (section 61); private placement under section 42 with PAS-4 and allotment within 60 days, PAS-3; rights section 62(1)(a), bonus section
63; loan conversion section 62(3); SH-4 share transfer; FC-TRS; DIR-11 / DIR-12, sections 168 / 169; name change INC-24; object clause
section 13; registered office INC-22 / INC-23 / MGT-14; private to public section 14 / INC-27; company to LLP Form 18; OPC conversion INC-6
(builder tj); SBO section 90 BEN-1 / BEN-2; compounding section 441 GNL-1. No new facts; no fees."""
import advisory_lib as A
from advisory_lib import ul, table, call_box, sources
from build_lib import page, write_page

A.UPDATED = "Last updated: 1 December 2026."
SLUG = "company-corporate-actions-hub-india-2026-share-capital-sh-7-allotment-pas-3-share-transfer-directors-name-change-registered-office-conversion"

P = {
    "cap": "increase-authorised-share-capital-sh-7-section-61-64-ordinary-resolution-30-days-before-fundraise-2026.html",
    "pp": "private-placement-shares-section-42-pas-4-pas-3-60-days-allotment-200-persons-startup-fundraise-2026.html",
    "rb": "rights-issue-bonus-issue-shares-private-company-section-62-1-a-section-63-procedure-pas-3-tax-2026.html",
    "loan": "convert-loan-into-equity-shares-section-62-3-director-loan-foreign-parent-ecb-conversion-pas-3-2026.html",
    "sh4": "form-sh-4-share-transfer-form-india-2026.html",
    "fctrs": "form-fc-trs-filing-checklist-india-2026.html",
    "dir": "director-resignation-removal-india-dir-11-dir-12-section-168-169-resident-director-2026.html",
    "name": "change-company-name-india-inc-24-special-resolution-mgt-14-name-reservation-fresh-certificate-2026.html",
    "obj": "change-object-clause-company-moa-alteration-section-13-special-resolution-mgt-14-new-business-activity-2026.html",
    "ro": "change-registered-office-company-india-inc-22-inc-23-mgt-14-within-city-another-state-procedure-2026.html",
    "pub": "convert-private-company-to-public-and-public-to-private-india-2026-section-14-inc-27-regional-director-rd-1-60-days-special-resolution.html",
    "llp": "convert-private-limited-company-to-llp-india-rules-form-18-section-47-xiiib-tax-free-conditions-60-lakh-5-crore-2026.html",
    "opc": "opc-to-private-limited-company-conversion-india-inc-6-rule-6-private-company-to-opc-rule-7-2021-amendment-no-two-year-wait-2026.html",
    "sbo": "significant-beneficial-owner-sbo-india-section-90-ben-1-ben-2-ben-4-foreign-parent-subsidiary-2026.html",
    "comp": "compounding-of-offences-companies-act-2013-section-441-regional-director-nclt-gnl-1-procedure-vs-adjudication-section-454-2026.html",
    "close": "business-closure-hub-india-2026-close-company-stk-2-llp-form-24-partnership-dissolution-sole-proprietorship-dormant-gst-cancellation.html",
}
def L(k, t):
    return f'<a href="{P[k]}">{t}</a>'

C = ("WhatsApp +91 78018 87130 or email info@bharatquantumprospera.com with the company name or CIN and the change you plan - capital, "
     "shares, directors, name, office or structure. Or book a call directly.")
PAGES = [dict(
    slug=SLUG,
    title="Company Corporate Actions in India (2026): A Hub for Share Capital, Allotment, Share Transfer, Directors, Name, Objects, Registered Office and Conversions",
    em="every change has a resolution, a form and a deadline - find yours here.",
    kicker="/ Founders, directors, foreign parents and company secretaries &middot; Company law &middot; Updated 2026-12-01",
    lead=("<strong>Most changes in a private company follow the same pattern: a board or shareholder resolution, an MCA form and a deadline. "
          "Raising authorised capital needs SH-7 within 30 days, allotting shares needs PAS-3, a share transfer uses SH-4 (and FC-TRS where a non-resident is involved), and director changes use DIR-12. "
          "This hub maps each corporate action to a detailed guide.</strong>"),
    sections=[
        ("/ Find your action", "By change.",
         table(["Change", "Key law and forms", "Guide"], [
             ["Increase authorised capital", "Section 61; SH-7 within 30 days", L("cap", "Authorised capital")],
             ["Issue shares to investors", "Section 42; PAS-4, allotment within 60 days, PAS-3", L("pp", "Private placement")],
             ["Rights or bonus issue", "Sections 62(1)(a) and 63; PAS-3", L("rb", "Rights and bonus")],
             ["Convert a loan into shares", "Section 62(3); PAS-3", L("loan", "Loan to equity")],
             ["Transfer shares", "SH-4; FC-TRS for non-residents", L("sh4", "SH-4") + " &middot; " + L("fctrs", "FC-TRS")],
             ["Appoint or remove directors", "Sections 168 and 169; DIR-11, DIR-12", L("dir", "Director changes")],
             ["Change name", "Special resolution; INC-24", L("name", "Name change")],
             ["Change business objects", "Section 13; MGT-14", L("obj", "Object clause")],
             ["Move registered office", "INC-22, INC-23, MGT-14", L("ro", "Registered office")],
             ["Private to public or back", "Section 14; INC-27", L("pub", "Private / public")],
             ["OPC to private or back", "Rules 6 and 7; INC-6", L("opc", "OPC conversion")],
             ["Company to LLP", "Form 18; tax-free conditions", L("llp", "Company to LLP")]])
         + ul("<strong>Ownership disclosures:</strong> significant beneficial owners - see " + L("sbo", "SBO and BEN-2") + ".",
              "<strong>Missed a filing?</strong> See " + L("comp", "compounding of offences") + ".",
              "<strong>Closing instead?</strong> See the " + L("close", "business closure hub") + ".")),
        ("/ Habits that avoid trouble", "For every action.",
         ul("<strong>Check the articles first:</strong> many actions need the articles to allow them.",
            "<strong>Right resolution:</strong> board, ordinary or special - the guide for each action says which.",
            "<strong>Watch the clock:</strong> most MCA forms have 30-day or 60-day windows.",
            "<strong>Foreign shareholders:</strong> FEMA reporting runs alongside company filings.",
            "<strong>Update registers:</strong> members, directors and charges registers must match filings.",
            "<strong>Tell the bank and tax portals:</strong> after changes to name, office or signatories.")
         + call_box("a company corporate action", ["Action and route review",
                                                   "Board and shareholder resolutions",
                                                   "MCA form filing",
                                                   "FEMA reporting for foreign shareholders",
                                                   "Registers and records update"],
                    "CIN, planned change, shareholders, directors.")
         + sources("Companies Act, 2013 and rules as summarised on the linked Bharat Quantum Prospera guides (each built from statute text, MCA material or two or more sources); FEMA reporting as on the linked FC-TRS guide.")),
    ],
    faqs=[("Which form is filed to increase authorised share capital?", "Form SH-7, within 30 days of the resolution under section 61."),
          ("Which form reports an allotment of shares?", "Form PAS-3."),
          ("How are shares transferred in a private company?", "With Form SH-4; where a non-resident is involved, Form FC-TRS is also filed."),
          ("Which form is used for director appointment or resignation?", "Form DIR-12 by the company; a resigning director may file DIR-11."),
          ("How is the registered office changed?", "Through INC-22, INC-23 or MGT-14 depending on whether the move is within the city, the state or to another state."),
          ("What should I send to start?", "WhatsApp +91 78018 87130 or email info@bharatquantumprospera.com with the CIN and the planned change. Or book a call directly.")],
    related=[(P["cap"], "Increase authorised capital - SH-7"),
             (P["pp"], "Private placement of shares"),
             (P["dir"], "Director resignation and removal"),
             (P["ro"], "Change registered office")],
    cta_h="Planning a change in your company?", cta_b=C,
    keywords="company corporate actions india, roc filings private company, increase authorised capital sh-7, share allotment pas-3, share transfer sh-4, director change dir-12, company name change inc-24, registered office change inc-22, company conversion india, company law compliance hub",
    desc="Company corporate actions in India: hub linking guides on authorised capital (SH-7), private placement and PAS-3, rights and bonus, loan to equity, share transfer (SH-4, FC-TRS), directors (DIR-12), name, objects, registered office and conversions.",
    howto={"name": "How to carry out a company corporate action", "description": "Check, resolve, file, record.", "steps": [
        {"name": "Check", "text": "Articles, eligibility and the right route."},
        {"name": "Resolve", "text": "Board and shareholder resolutions as needed."},
        {"name": "File", "text": "The MCA form within its window."},
        {"name": "Record", "text": "Update registers, bank and tax records."}]})]

for p in PAGES:
    html = page(slug=p["slug"], title=p["title"], description=p["desc"], keywords=p["keywords"], hero_kicker=p["kicker"],
                hero_title_html=f'{p["title"]}, <em>{p["em"]}</em>', hero_lead=p["lead"], sections=p["sections"], faqs=p["faqs"],
                related=[(h, "Related", t) for h, t in p["related"]], cta_headline=p["cta_h"], cta_body=p["cta_b"], howto=p["howto"])
    write_page(p["slug"], html)
print("Batch TK complete")
