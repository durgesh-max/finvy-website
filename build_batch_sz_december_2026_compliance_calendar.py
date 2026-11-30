# -*- coding: utf-8 -*-
"""Batch SZ (1 Dec 2026): December 2026 compliance calendar - India tax, GST, MCA and payroll deadlines. Facts from the site's own pages
(each built from 2+ sources): advance tax third instalment 15 December 2026, 75% cumulative (advance-tax-q3 page); belated / revised ITR for
FY 2025-26 by 31 December 2026, late fee 5,000 (1,000 below 5 lakh income) (belated-itr page); GSTR-9 / 9C for FY 2025-26 due 31 December
2026 (gstr-9 pages); AOC-4 additional fee waiver till 31 December 2026 and MGT-7 till 31 January 2027 under MCA General Circular 05/2026
(company annual filing page; November calendar builder am); EPFO VISHWAS damages settlement applications by 28 December 2026 (EPFO page);
AIS mismatch revised return by 31 December (AIS page). Recurring monthly dates as used on the site's November 2026 calendar: TDS / TCS
deposit by the 7th, GSTR-1 by the 11th, GSTR-3B by the 20th; plus standard IFF by the 13th, PF / ESI by the 15th and PMT-06 by the 25th
for QRMP taxpayers. No fees beyond statutory late fees already on site; no new section numbers."""
import advisory_lib as A
from advisory_lib import ul, table, call_box, sources
from build_lib import page, write_page

A.UPDATED = "Last updated: 1 December 2026."
SLUG = "december-2026-compliance-calendar-india-tax-gst-mca-advance-tax-15-december-belated-itr-gstr-9-31-december-aoc-4-epfo-vishwas"

P = {
    "adv": "advance-tax-q3-december-15-2026-india.html",
    "itr": "belated-itr-31-december-2026-section-139-4-india.html",
    "ais": "ais-mismatch-itr-what-to-do-feedback-revised-return-31-december-2026-e-campaign-nri.html",
    "g9": "gstr-9-gstr-9c-fy-2025-26-mandatory-optional-tables-notification-05-2026-due-31-december-2026.html",
    "g9c": "gstr-9-pre-filing-audit-checklist-december-2026.html",
    "aoc": "company-annual-filing-india-2026-aoc-4-mgt-7-due-date-fee-waiver-circular-05-2026-ccfs-status-check.html",
    "epf": "epfo-vishwas-2026-pf-damages-settlement-reduced-rates-last-date-28-december-2026.html",
    "nri": "nri-year-end-tax-checklist-before-31-december-2026-refund-belated-itr-fast-ds-residency.html",
    "nov": "november-2026-compliance-calendar-india-tax-gst-mca.html",
    "cal": "india-tax-compliance-calendar-fy-2026-27-complete.html",
}
def L(k, t):
    return f'<a href="{P[k]}">{t}</a>'

C = ("WhatsApp +91 78018 87130 or email info@bharatquantumprospera.com with the filings you still have open for December - returns, GST, "
     "company forms or payroll - and any notice. Or book a call directly.")
PAGES = [dict(
    slug=SLUG,
    title="December 2026 Compliance Calendar: Advance Tax 15 December, Belated ITR and GSTR-9 by 31 December, AOC-4 Waiver, EPFO VISHWAS 28 December",
    em="the last month to fix FY 2025-26 - date by date.",
    kicker="/ Companies, foreign-owned subsidiaries, businesses, NRIs and employers in India &middot; Compliance calendar &middot; Updated 2026-12-01",
    lead=("<strong>December 2026 closes several FY 2025-26 windows at once: the belated or revised income tax return and the GSTR-9 / 9C annual return are both due by 31 December, and the AOC-4 additional-fee waiver ends the same day. "
          "The third advance tax instalment - 75% of estimated tax - falls on 15 December, and EPFO VISHWAS applications close on 28 December. "
          "Here is every key date, with links to the detailed guides.</strong>"),
    sections=[
        ("/ Date by date", "December 2026.",
         table(["Date", "What", "Who"], [
             ["7 Dec", "TDS and TCS deposit for November", "All deductors"],
             ["11 Dec", "GSTR-1 for November (monthly filers)", "GST-registered businesses"],
             ["13 Dec", "Invoice furnishing facility (IFF) for November", "QRMP taxpayers"],
             ["15 Dec", L("adv", "Advance tax third instalment") + " - 75% of estimated tax", "Taxpayers liable to advance tax"],
             ["15 Dec", "PF and ESI contributions for November", "Employers"],
             ["20 Dec", "GSTR-3B for November (monthly filers)", "GST-registered businesses"],
             ["25 Dec", "PMT-06 tax payment for November", "QRMP taxpayers"],
             ["28 Dec", L("epf", "EPFO VISHWAS") + " applications to settle PF damages", "Employers with old late-payment damages"],
             ["31 Dec", L("itr", "Belated / revised ITR") + " for FY 2025-26", "Individuals, NRIs, businesses"],
             ["31 Dec", L("g9", "GSTR-9 / GSTR-9C") + " for FY 2025-26", "GST-registered businesses above thresholds"],
             ["31 Dec", L("aoc", "AOC-4") + " additional-fee waiver ends (MGT-7 to 31 January 2027)", "Companies"]])
         + ul("<strong>Belated ITR late fee:</strong> 5,000, or 1,000 where income is below 5 lakh, plus interest - see the linked guide.",
              "<strong>AIS mismatches:</strong> correct them through a " + L("ais", "revised return by 31 December") + ".",
              "<strong>NRIs:</strong> use the " + L("nri", "NRI year-end checklist") + ".")),
        ("/ Priorities this month", "What to do first.",
         ul("<strong>Week 1:</strong> TDS deposit, GSTR-1, and reconciliation for GSTR-9 - see the " + L("g9c", "pre-filing checklist") + ".",
            "<strong>By 15 December:</strong> compute and pay advance tax to avoid interest; deposit PF and ESI.",
            "<strong>By 28 December:</strong> file EPFO VISHWAS if you carry old PF damages.",
            "<strong>By 31 December:</strong> belated or revised ITR, GSTR-9 / 9C, AOC-4 within the waiver.",
            "<strong>Foreign-owned companies:</strong> align with the parent's calendar - see the " + L("cal", "full FY 2026-27 calendar") + ".",
            "<strong>Missed November?</strong> Check the " + L("nov", "November 2026 calendar") + ".")
         + call_box("December 2026 compliance", ["Advance tax computation",
                                                 "Belated / revised ITR",
                                                 "GSTR-9 / 9C preparation",
                                                 "AOC-4 and MGT-7 filing",
                                                 "PF / EPFO VISHWAS"],
                    "Open filings, returns, GST data, company forms, notices.")
         + sources("Dates as stated on the linked Bharat Quantum Prospera guides (advance tax, belated ITR, GSTR-9 / 9C, company annual filing under MCA General Circular 05/2026, EPFO VISHWAS, AIS); recurring monthly dates as on the site's November 2026 calendar; confirm on the official portals before filing.")),
    ],
    faqs=[("When is the advance tax third instalment due in December 2026?", "15 December 2026 - 75% of the estimated tax for FY 2026-27, cumulatively."),
          ("What is the last date for a belated ITR for FY 2025-26?", "31 December 2026."),
          ("When is GSTR-9 for FY 2025-26 due?", "31 December 2026."),
          ("Until when is the AOC-4 additional fee waived?", "Until 31 December 2026 under MCA General Circular 05/2026; MGT-7 until 31 January 2027."),
          ("What is the last date for EPFO VISHWAS?", "28 December 2026."),
          ("What should I send to start?", "WhatsApp +91 78018 87130 or email info@bharatquantumprospera.com with your open December filings. Or book a call directly.")],
    related=[(P["itr"], "Belated ITR by 31 December 2026"),
             (P["g9"], "GSTR-9 / 9C due 31 December 2026"),
             (P["adv"], "Advance tax 15 December 2026"),
             (P["nov"], "November 2026 compliance calendar")],
    cta_h="Still have December filings open?", cta_b=C,
    keywords="december 2026 compliance calendar, december 2026 due dates india, advance tax 15 december 2026, belated itr 31 december 2026, gstr-9 31 december 2026, aoc-4 waiver 31 december, epfo vishwas 28 december, gstr-3b 20 december, tds due date 7 december, year end compliance india 2026",
    desc="December 2026 compliance calendar for India: TDS 7 Dec, GSTR-1 11 Dec, advance tax and PF / ESI 15 Dec, GSTR-3B 20 Dec, PMT-06 25 Dec, EPFO VISHWAS 28 Dec, and belated / revised ITR, GSTR-9 / 9C and the AOC-4 fee waiver all by 31 December 2026.",
    howto={"name": "How to close December 2026 compliance", "description": "Deposit, pay, file, close.", "steps": [
        {"name": "Deposit", "text": "TDS / TCS by 7 December; PF / ESI by 15 December."},
        {"name": "Pay advance tax", "text": "Third instalment by 15 December."},
        {"name": "File GST", "text": "GSTR-1, 3B and GSTR-9 / 9C on time."},
        {"name": "Close FY 2025-26", "text": "Belated / revised ITR and AOC-4 by 31 December."}]})]

for p in PAGES:
    html = page(slug=p["slug"], title=p["title"], description=p["desc"], keywords=p["keywords"], hero_kicker=p["kicker"],
                hero_title_html=f'{p["title"]}, <em>{p["em"]}</em>', hero_lead=p["lead"], sections=p["sections"], faqs=p["faqs"],
                related=[(h, "Related", t) for h, t in p["related"]], cta_headline=p["cta_h"], cta_body=p["cta_b"], howto=p["howto"])
    write_page(p["slug"], html)
print("Batch SZ complete")
