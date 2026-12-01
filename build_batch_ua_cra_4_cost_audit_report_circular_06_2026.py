# -*- coding: utf-8 -*-
"""Batch UA (1 Dec 2026): CRA-4 cost audit report filing for FY 2025-26 - MCA General Circular 06/2026 dated 27 October 2026. Verified from 2+
sources (MCA circular PDF hosted on ca2013 / caalley; Taxmann; Taxscan; StudyCafe; SAG Infotech; corplawupdates; calcguru): CRA-4 for FY
2025-26 filed up to 31 December 2026 attracts no additional fee; the normal filing fee remains payable; the circular covers CRA-4 only (not
CRA-2, and not AOC-4 / MGT-7, which are under General Circular 05/2026). Sources differ on whether the statutory due date itself moved or only
the additional fee was relaxed - attributed; page advises filing by 31 December 2026. Rule framework (Companies (Cost Records and Audit)
Rules, 2014): cost auditor submits the report to the board within 180 days from the end of the financial year (rule 6(5)); company files it
with the Central Government in CRA-4 within 30 days of receiving it (rule 6(6)); cost auditor appointment reported in CRA-2. No amounts."""
import advisory_lib as A
from advisory_lib import ul, table, call_box, sources
from build_lib import page, write_page

A.UPDATED = "Last updated: 1 December 2026."
SLUG = "cra-4-cost-audit-report-filing-fy-2025-26-mca-circular-06-2026-no-additional-fee-till-31-december-2026"

P = {
    "aud": "company-audit-applicability-checklist-india-caro-2020-internal-audit-secretarial-audit-cost-audit-thresholds-private-company-2026.html",
    "ann": "company-annual-filing-india-2026-aoc-4-mgt-7-due-date-fee-waiver-circular-05-2026-ccfs-status-check.html",
    "dec": "december-2026-compliance-calendar-india-tax-gst-mca-advance-tax-15-december-belated-itr-gstr-9-31-december-aoc-4-epfo-vishwas.html",
    "pvt": "private-limited-company-annual-compliance-checklist-india-2026-aoc-4-mgt-7-dir-3-kyc-adt-1-dpt-3-msme-1-board-meetings-agm.html",
    "roc": "roc-compliance-private-limited-company-llp-2026-27-calendar-due-dates-forms-late-fees.html",
}
def L(k, t):
    return f'<a href="{P[k]}">{t}</a>'

C = ("WhatsApp +91 78018 87130 or email info@bharatquantumprospera.com with the company CIN, the date the cost audit report was received, "
     "the cost auditor details and whether CRA-2 was filed. Or book a call directly.")
PAGES = [dict(
    slug=SLUG,
    title="CRA-4 Cost Audit Report Filing for FY 2025-26: MCA General Circular 06/2026 - No Additional Fee Until 31 December 2026",
    em="file the cost audit report by year end and the late fee does not apply.",
    kicker="/ Companies covered by cost audit, CFOs and cost auditors &middot; Company law &middot; Updated 2026-12-01",
    lead=("<strong>By General Circular 06/2026 dated 27 October 2026, the Ministry of Corporate Affairs allowed companies to file Form CRA-4 - the cost audit report - for FY 2025-26 up to 31 December 2026 without any additional fee. "
          "The normal filing fee still applies, and the relief covers CRA-4 only. "
          "Sources read the circular differently on whether the statutory due date moved, so the safe course is to file by 31 December 2026.</strong>"),
    sections=[
        ("/ The relief at a glance", "What changed.",
         table(["Point", "Position (as reported)"], [
             ["Circular", "MCA General Circular 06/2026, 27 October 2026"],
             ["Form", "CRA-4 (cost audit report) for FY 2025-26"],
             ["Relief", "No additional fee for filings up to 31 December 2026"],
             ["Normal fee", "Still payable"],
             ["Not covered", "CRA-2; AOC-4 and MGT-7 are under Circular 05/2026"],
             ["After 31 December 2026", "Additional fee can apply - sources differ on the date it runs from"]])
         + ul("<strong>Usual timeline:</strong> the cost auditor submits the report to the board within 180 days of the year end, and the company files CRA-4 within 30 days of receiving it.",
              "<strong>Who needs cost audit:</strong> see the " + L("aud", "audit applicability checklist") + ".",
              "<strong>Annual filings:</strong> AOC-4 and MGT-7 relief - see " + L("ann", "Circular 05/2026") + ".")),
        ("/ What to do now", "Before 31 December.",
         ul("<strong>Get the report:</strong> confirm the cost auditor has submitted it to the board.",
            "<strong>Board approval:</strong> consider and approve the report at a board meeting.",
            "<strong>Check CRA-2:</strong> the cost auditor appointment should already be on record.",
            "<strong>Prepare XBRL:</strong> CRA-4 is filed in XBRL format - allow time for validation.",
            "<strong>File by 31 December:</strong> it also falls in the " + L("dec", "December 2026 calendar") + ".",
            "<strong>Keep a calendar:</strong> see the " + L("roc", "ROC compliance calendar") + " for other forms.")
         + call_box("cost audit filings", ["Applicability review",
                                           "CRA-2 status check",
                                           "CRA-4 XBRL preparation",
                                           "Filing within the waiver window",
                                           "Annual ROC compliance"],
                    "CIN, report receipt date, cost auditor, CRA-2 status.")
         + sources("MCA General Circular 06/2026 dated 27 October 2026; Companies (Cost Records and Audit) Rules, 2014 rule 6; MCA General Circular 05/2026; Taxmann, Taxscan, StudyCafe, SAG Infotech, corplawupdates, calcguru.")),
    ],
    faqs=[("What does MCA General Circular 06/2026 allow?", "Filing of CRA-4 for FY 2025-26 up to 31 December 2026 without any additional fee."),
          ("Is the normal filing fee waived?", "No. Only the additional fee is relaxed; the normal fee remains payable."),
          ("Does the circular cover CRA-2?", "No. It covers CRA-4 only."),
          ("Was the CRA-4 due date extended?", "Sources read it differently - some call it an extension, others only a fee relaxation. File by 31 December 2026 to be safe."),
          ("When is CRA-4 normally due?", "Within 30 days of the company receiving the cost audit report."),
          ("What should I send to start?", "WhatsApp +91 78018 87130 or email info@bharatquantumprospera.com with the CIN and report details. Or book a call directly.")],
    related=[(P["ann"], "AOC-4 and MGT-7 - Circular 05/2026"),
             (P["aud"], "Company audit applicability"),
             (P["dec"], "December 2026 compliance calendar"),
             (P["pvt"], "Private company annual checklist")],
    cta_h="Cost audit report still pending?", cta_b=C,
    keywords="cra-4 filing fy 2025-26, mca circular 06/2026, cra-4 no additional fee 31 december 2026, cost audit report filing, cra-4 due date, cra-2 cost auditor appointment, cost audit rules rule 6, mca relaxation cra-4, cost audit xbrl, cra-4 late fee",
    desc="CRA-4 cost audit report filing for FY 2025-26: MCA General Circular 06/2026 (27 October 2026) allows filing up to 31 December 2026 without additional fee; normal fee payable; CRA-4 only; sources differ on due-date extension; usual 180-day and 30-day timelines.",
    howto={"name": "How to file CRA-4 within the waiver window", "description": "Receive, approve, prepare, file.", "steps": [
        {"name": "Receive", "text": "Cost audit report from the cost auditor."},
        {"name": "Approve", "text": "Board considers the report."},
        {"name": "Prepare", "text": "XBRL instance for CRA-4."},
        {"name": "File", "text": "On or before 31 December 2026."}]})]

for p in PAGES:
    html = page(slug=p["slug"], title=p["title"], description=p["desc"], keywords=p["keywords"], hero_kicker=p["kicker"],
                hero_title_html=f'{p["title"]}, <em>{p["em"]}</em>', hero_lead=p["lead"], sections=p["sections"], faqs=p["faqs"],
                related=[(h, "Related", t) for h, t in p["related"]], cta_headline=p["cta_h"], cta_body=p["cta_b"], howto=p["howto"])
    write_page(p["slug"], html)
print("Batch UA complete")
