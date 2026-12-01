# -*- coding: utf-8 -*-
"""Batch TP (1 Dec 2026): Private limited company annual compliance checklist - hub for domestic private companies linking site guides.
Facts repeated only from site page titles / text (each built from statute text or 2+ sources): INC-20A commencement declaration within 180
days; first board meeting within 30 days, four board meetings with 120-day gap, AGM within six months of year end (builder to); ADT-1 within 15
days of auditor appointment; AOC-4 within 30 days and MGT-7 within 60 days of the AGM (company annual filing page), MGT-7A for small companies
and OPCs; DIR-3 KYC once every three years due 30 June (DIR-3 KYC page); DPT-3 due 30 June; MSME Form 1 half-yearly due 31 October and 30 April;
charges CHG-1 within 30 days (builder tl); registers and minutes within 30 days (builder tm); section 186 and 185 rules. No new facts; no
fees; no penalty amounts."""
import advisory_lib as A
from advisory_lib import ul, table, call_box, sources
from build_lib import page, write_page

A.UPDATED = "Last updated: 1 December 2026."
SLUG = "private-limited-company-annual-compliance-checklist-india-2026-aoc-4-mgt-7-dir-3-kyc-adt-1-dpt-3-msme-1-board-meetings-agm"

P = {
    "inc20a": "form-inc-20a-commencement-of-business-180-days-penalty-applicability-india-2026.html",
    "meet": "board-meetings-agm-private-company-india-section-173-four-meetings-120-days-section-96-agm-six-months-first-agm-nine-months-opc-small-company-2026.html",
    "adt": "form-adt-1-auditor-appointment-15-days-first-auditor-rotation-adt-3-india-2026.html",
    "ann": "company-annual-filing-india-2026-aoc-4-mgt-7-due-date-fee-waiver-circular-05-2026-ccfs-status-check.html",
    "mgt7": "mgt-7-mgt-7a-annual-return-29-november-2026-india.html",
    "kyc": "dir-3-kyc-director-annual-compliance-india.html",
    "dpt": "form-dpt-3-return-of-deposits-india-2026.html",
    "msme": "msme-form-1-half-yearly-return-outstanding-payments-micro-small-enterprises-45-days-due-31-october-30-april-revised-form-2024-ageing.html",
    "chg": "charge-registration-company-loan-chg-1-30-days-section-77-satisfaction-chg-4-section-82-delay-chg-8-section-87-2026.html",
    "reg": "statutory-registers-minutes-private-company-india-mgt-1-section-88-mbp-2-section-186-mbp-4-section-189-minutes-section-118-30-days-2026.html",
    "186": "section-186-companies-act-inter-corporate-loans-guarantees-investments-60-percent-limit-special-resolution-interest-rate-mbp-2-2026.html",
    "185": "loan-to-director-from-company-section-185-private-company-exemption-director-loan-deemed-dividend-2-22-e-2026.html",
    "small": "small-company-definition-india-2026-paid-up-capital-10-crore-turnover-100-crore-gsr-880e-benefits-cash-flow-board-meetings-mgt-7a-caro.html",
    "fos": "foreign-owned-indian-subsidiary-annual-compliance-calendar-fy-2026-27.html",
    "hub": "company-corporate-actions-hub-india-2026-share-capital-sh-7-allotment-pas-3-share-transfer-directors-name-change-registered-office-conversion.html",
}
def L(k, t):
    return f'<a href="{P[k]}">{t}</a>'

C = ("WhatsApp +91 78018 87130 or email info@bharatquantumprospera.com with the company name or CIN, incorporation date, last AGM date "
     "and the filings you are unsure about. Or book a call directly.")
PAGES = [dict(
    slug=SLUG,
    title="Private Limited Company Annual Compliance Checklist (India, 2026): AOC-4, MGT-7, DIR-3 KYC, ADT-1, DPT-3, MSME-1, Board Meetings, AGM and Registers",
    em="one list for the whole year - so no form slips through.",
    kicker="/ Founders, directors and finance teams of private limited companies &middot; Company law &middot; Updated 2026-12-01",
    lead=("<strong>A private limited company has a predictable yearly rhythm: board meetings through the year, the AGM within six months of year end, AOC-4 within 30 days and MGT-7 within 60 days of the AGM, ADT-1 within 15 days of appointing the auditor, DPT-3 and DIR-3 KYC due 30 June, and MSME Form 1 every half-year. "
          "New companies also file INC-20A within 180 days. This checklist maps every item to a detailed guide.</strong>"),
    sections=[
        ("/ The checklist", "What and when.",
         table(["Item", "When (as on the linked guide)", "Guide"], [
             ["Commencement of business", "INC-20A within 180 days of incorporation", L("inc20a", "INC-20A")],
             ["Board meetings", "First within 30 days; four a year, 120-day gap", L("meet", "Board meetings and AGM")],
             ["AGM", "Within six months of year end", L("meet", "AGM rules")],
             ["Auditor appointment", "ADT-1 within 15 days", L("adt", "ADT-1")],
             ["Financial statements", "AOC-4 within 30 days of the AGM", L("ann", "Annual filing")],
             ["Annual return", "MGT-7 within 60 days of the AGM (MGT-7A for small companies and OPCs)", L("mgt7", "MGT-7 / 7A")],
             ["Director KYC", "DIR-3 KYC once every three years, due 30 June", L("kyc", "DIR-3 KYC")],
             ["Return of deposits", "DPT-3 due 30 June", L("dpt", "DPT-3")],
             ["Dues to micro and small suppliers", "MSME Form 1 by 31 October and 30 April", L("msme", "MSME Form 1")],
             ["Charges", "CHG-1 within 30 days of creating security", L("chg", "Charges")],
             ["Registers and minutes", "Minutes signed within 30 days", L("reg", "Registers")]])
         + ul("<strong>Small companies:</strong> lighter meeting and return rules - see " + L("small", "small company benefits") + ".",
              "<strong>Foreign-owned subsidiaries:</strong> add FEMA and transfer pricing items - see the " + L("fos", "foreign-owned subsidiary calendar") + ".",
              "<strong>One-off changes:</strong> see the " + L("hub", "company corporate actions hub") + ".")),
        ("/ Staying on track", "Habits that prevent defaults.",
         ul("<strong>Close books early:</strong> audit and AGM depend on timely accounts.",
            "<strong>Plan the AGM date:</strong> AOC-4 and MGT-7 deadlines run from it.",
            "<strong>Director KYC:</strong> track every director's DIN cycle.",
            "<strong>Loans and investments:</strong> check sections 185 and 186 before funds move - see " + L("185", "section 185") + " and " + L("186", "section 186") + ".",
            "<strong>Supplier payments:</strong> pay micro and small suppliers within 45 days to keep MSME Form 1 clean.",
            "<strong>Tax side:</strong> income tax, TDS and GST calendars run alongside MCA filings.")
         + call_box("annual company compliance", ["Annual compliance calendar",
                                                  "Board meetings, AGM and minutes",
                                                  "AOC-4 and MGT-7 filing",
                                                  "DIR-3 KYC, DPT-3 and MSME-1",
                                                  "Registers and charges"],
                    "CIN, incorporation date, last AGM, open filings.")
         + sources("Companies Act, 2013 and rules as summarised on the linked Bharat Quantum Prospera guides (each built from statute text, MCA material or two or more sources).")),
    ],
    faqs=[("What are the annual filings for a private limited company?", "AOC-4 within 30 days and MGT-7 within 60 days of the AGM, plus ADT-1 when an auditor is appointed, DPT-3 and DIR-3 KYC due 30 June, and MSME Form 1 where applicable."),
          ("How many board meetings must a private company hold?", "At least four a year with not more than 120 days between two meetings; small companies and OPCs have relaxations."),
          ("When is the AGM due?", "Within six months of the end of the financial year."),
          ("How often is DIR-3 KYC filed now?", "Once every three years, due 30 June, as stated on the linked guide."),
          ("What must a newly incorporated company file?", "INC-20A within 180 days, and ADT-1 for the first auditor."),
          ("What should I send to start?", "WhatsApp +91 78018 87130 or email info@bharatquantumprospera.com with the CIN, incorporation date and last AGM date. Or book a call directly.")],
    related=[(P["ann"], "AOC-4 and MGT-7 annual filing"),
             (P["meet"], "Board meetings and AGM"),
             (P["kyc"], "DIR-3 KYC"),
             (P["fos"], "Foreign-owned subsidiary calendar")],
    cta_h="Want your annual compliance handled?", cta_b=C,
    keywords="private limited company annual compliance, pvt ltd compliance checklist, company annual compliance india 2026, aoc-4 mgt-7 due date, dir-3 kyc, adt-1, dpt-3, msme form 1, roc compliance checklist, startup company compliance",
    desc="Private limited company annual compliance checklist: INC-20A, board meetings and AGM, ADT-1 within 15 days, AOC-4 within 30 days and MGT-7 within 60 days of the AGM, DIR-3 KYC and DPT-3 by 30 June, MSME Form 1 half-yearly, charges and registers.",
    howto={"name": "How to manage a private company compliance year", "description": "Plan, meet, file, track.", "steps": [
        {"name": "Plan", "text": "Set dates for meetings, audit and AGM."},
        {"name": "Meet", "text": "Board meetings and the AGM on time."},
        {"name": "File", "text": "ADT-1, AOC-4, MGT-7, DPT-3, DIR-3 KYC, MSME-1."},
        {"name": "Track", "text": "Registers, charges and one-off changes."}]})]

for p in PAGES:
    html = page(slug=p["slug"], title=p["title"], description=p["desc"], keywords=p["keywords"], hero_kicker=p["kicker"],
                hero_title_html=f'{p["title"]}, <em>{p["em"]}</em>', hero_lead=p["lead"], sections=p["sections"], faqs=p["faqs"],
                related=[(h, "Related", t) for h, t in p["related"]], cta_headline=p["cta_h"], cta_body=p["cta_b"], howto=p["howto"])
    write_page(p["slug"], html)
print("Batch TP complete")
