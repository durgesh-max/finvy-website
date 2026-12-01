# -*- coding: utf-8 -*-
"""Batch TO (1 Dec 2026): Board meetings and AGM for a private company. Statute text (Companies Act, 2013) plus 2+ sources (iPleaders,
Taxmann, IndiaFilings, India Briefing, ICSI Geeta Saar, taxguru): first board meeting within 30 days of incorporation (s.173(1)); at least four
board meetings a year with not more than 120 days between two meetings (s.173(1)); OPC, small company and dormant company - at least one
meeting in each half of the calendar year with a gap of at least 90 days (s.173(5)); the section 173 meeting requirement and section 174 do not
apply to an OPC with only one director (s.173(5) - sources differ on how broadly OPCs are relieved; page states the single-director condition);
every company other than an OPC holds an AGM each year (s.96(1)); first AGM within nine months from the close of the first financial year;
later AGMs within six months from the close of the financial year and not more than 15 months apart (s.96(1)); minutes within 30 days
(s.118). Extension rules and penalties not stated. No fees; no amounts."""
import advisory_lib as A
from advisory_lib import ul, table, call_box, sources
from build_lib import page, write_page

A.UPDATED = "Last updated: 1 December 2026."
SLUG = "board-meetings-agm-private-company-india-section-173-four-meetings-120-days-section-96-agm-six-months-first-agm-nine-months-opc-small-company-2026"

P = {
    "small": "small-company-definition-india-2026-paid-up-capital-10-crore-turnover-100-crore-gsr-880e-benefits-cash-flow-board-meetings-mgt-7a-caro.html",
    "reg": "statutory-registers-minutes-private-company-india-mgt-1-section-88-mbp-2-section-186-mbp-4-section-189-minutes-section-118-30-days-2026.html",
    "dorm": "dormant-company-india-section-455-msc-1-msc-3-foreign-subsidiary-vs-strike-off-2026.html",
    "opc": "opc-registration-india-2026-one-person-company-process-documents-nri-nominee-compliance.html",
    "hub": "company-corporate-actions-hub-india-2026-share-capital-sh-7-allotment-pas-3-share-transfer-directors-name-change-registered-office-conversion.html",
    "cal": "foreign-owned-indian-subsidiary-annual-compliance-calendar-fy-2026-27.html",
}
def L(k, t):
    return f'<a href="{P[k]}">{t}</a>'

C = ("WhatsApp +91 78018 87130 or email info@bharatquantumprospera.com with the company name or CIN, date of incorporation, financial "
     "year end, last board meeting and AGM dates, and whether it is a small, dormant or one-person company. Or book a call directly.")
PAGES = [dict(
    slug=SLUG,
    title="Board Meetings and AGM for a Private Company (2026): Section 173 Four Meetings and 120-Day Gap, Section 96 AGM Within Six Months, First AGM in Nine Months, OPC and Small Company Relaxations",
    em="four board meetings, one AGM, and gaps that are easy to miss.",
    kicker="/ Private companies, startups, OPCs and foreign-owned subsidiaries &middot; Company law &middot; Updated 2026-12-01",
    lead=("<strong>A private company must hold its first board meeting within 30 days of incorporation and then at least four board meetings a year, with no more than 120 days between two meetings (section 173). "
          "One-person, small and dormant companies need only one meeting in each half of the calendar year, at least 90 days apart. "
          "Every company other than a one-person company holds an annual general meeting - the first within nine months of the end of its first financial year, and later ones within six months of each year end and not more than 15 months apart (section 96).</strong>"),
    sections=[
        ("/ Meetings at a glance", "Section 173 and section 96.",
         table(["Requirement", "Rule", "Applies to"], [
             ["First board meeting", "Within 30 days of incorporation", "All companies"],
             ["Board meetings each year", "At least four; gap not more than 120 days", "Private companies generally"],
             ["Relaxed board meetings", "One in each half of the calendar year; gap at least 90 days", "OPC, small and dormant companies - see " + L("small", "small company")],
             ["Single-director OPC", "Section 173 meeting rule and section 174 do not apply", "OPC with one director"],
             ["First AGM", "Within nine months of the close of the first financial year", "All companies except OPCs"],
             ["Later AGMs", "Within six months of year end; not more than 15 months apart", "All companies except OPCs"],
             ["Minutes", "Signed within 30 days", "All meetings - see " + L("reg", "registers and minutes")]])
         + ul("<strong>OPCs:</strong> sources describe the OPC relief differently - the statute ties the board-meeting exemption to having only one director.",
              "<strong>Dormant companies:</strong> see " + L("dorm", "dormant status") + ".",
              "<strong>Foreign-owned subsidiaries:</strong> plan meetings into the " + L("cal", "annual compliance calendar") + ".")),
        ("/ Running meetings properly", "Practical habits.",
         ul("<strong>Fix a calendar:</strong> schedule all four board meetings at the start of the year.",
            "<strong>Notice and agenda:</strong> follow the secretarial standards on notice and quorum.",
            "<strong>Video meetings:</strong> allowed subject to the rules - record attendance carefully.",
            "<strong>AGM business:</strong> adopt accounts, appoint or ratify auditors where needed, declare dividend if any.",
            "<strong>After the AGM:</strong> annual filings follow - see the " + L("hub", "company corporate actions hub") + ".",
            "<strong>OPC owners:</strong> see " + L("opc", "OPC compliance") + ".")
         + call_box("board meetings and AGM", ["Meeting calendar",
                                               "Notices, agenda and minutes",
                                               "AGM documents and resolutions",
                                               "Post-AGM filings",
                                               "Secretarial standards check"],
                    "CIN, incorporation date, year end, last meeting dates, company type.")
         + sources("Companies Act, 2013 sections 96, 118, 173 and 174; ICSI secretarial standards and Geeta Saar on AGMs; iPleaders, Taxmann, IndiaFilings, India Briefing, taxguru.")),
    ],
    faqs=[("How many board meetings must a private company hold?", "At least four a year, with not more than 120 days between two meetings."),
          ("When is the first board meeting due?", "Within 30 days of incorporation."),
          ("What relaxation applies to small, dormant and one-person companies?", "One board meeting in each half of the calendar year, at least 90 days apart."),
          ("When must the AGM be held?", "Within six months of the end of the financial year, and not more than 15 months after the previous AGM; the first AGM within nine months of the end of the first financial year."),
          ("Does a one-person company hold an AGM?", "No. Section 96 exempts one-person companies from holding an AGM."),
          ("What should I send to start?", "WhatsApp +91 78018 87130 or email info@bharatquantumprospera.com with the CIN, year end and last meeting dates. Or book a call directly.")],
    related=[(P["small"], "Small company benefits"),
             (P["reg"], "Statutory registers and minutes"),
             (P["dorm"], "Dormant company"),
             (P["hub"], "Company corporate actions hub")],
    cta_h="Behind on meetings or the AGM?", cta_b=C,
    keywords="board meeting private company, section 173 board meetings, four board meetings 120 days, first board meeting 30 days, agm due date private company, section 96 agm six months, first agm nine months, opc board meeting exemption, small company board meetings, agm 15 months gap",
    desc="Board meetings and AGM for a private company: first board meeting within 30 days, four meetings a year with 120-day gap (section 173), one per half-year for OPC / small / dormant companies; AGM within six months of year end, first within nine months, 15-month gap (section 96); OPCs exempt from AGM.",
    howto={"name": "How to plan board meetings and the AGM", "description": "Schedule, notify, hold, record.", "steps": [
        {"name": "Schedule", "text": "Four board meetings within 120-day gaps, or two for eligible companies."},
        {"name": "Notify", "text": "Notice and agenda as per secretarial standards."},
        {"name": "Hold the AGM", "text": "Within six months of year end."},
        {"name": "Record and file", "text": "Minutes within 30 days, then annual filings."}]})]

for p in PAGES:
    html = page(slug=p["slug"], title=p["title"], description=p["desc"], keywords=p["keywords"], hero_kicker=p["kicker"],
                hero_title_html=f'{p["title"]}, <em>{p["em"]}</em>', hero_lead=p["lead"], sections=p["sections"], faqs=p["faqs"],
                related=[(h, "Related", t) for h, t in p["related"]], cta_headline=p["cta_h"], cta_body=p["cta_b"], howto=p["howto"])
    write_page(p["slug"], html)
print("Batch TO complete")
