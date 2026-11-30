# -*- coding: utf-8 -*-
"""Batch SP (1 Dec 2026): Small company definition and benefits - Companies (Specification of Definition Details) Amendment Rules, 2025
(G.S.R. 880(E), 1 December 2025, effective on publication): small company = company other than a public company with paid-up capital not
exceeding 10 crore and turnover (preceding year P&L) not exceeding 100 crore, up from 4 crore / 40 crore (Business Today, LiveLaw,
Tribune, Taxmann, SCC Online, Angel One, TaxScan, Fox Mandal). Section 2(85) exclusions: holding or subsidiary company, section 8 company,
company governed by a special Act (statute). Statutory benefits (Companies Act text): no cash flow statement required (section 2(40));
minimum two board meetings a year, one in each half with at least 90 days gap (section 173(5)); abridged annual return Form MGT-7A;
fast-track merger route between small companies (section 233); lower penalties - half of the general penalty, subject to caps (section
446B); CARO 2020 does not apply to small companies; mandatory auditor rotation not applicable to private companies below its thresholds -
not asserted here. Proposed: Corporate Laws (Amendment) Bill 2026 would raise to 20 crore / 200 crore (site page, Kotak, Legal 500) -
proposal only. No fees; penalty amounts not quoted."""
import advisory_lib as A
from advisory_lib import ul, table, call_box, sources
from build_lib import page, write_page

A.UPDATED = "Last updated: 1 December 2026."
SLUG = "small-company-definition-india-2026-paid-up-capital-10-crore-turnover-100-crore-gsr-880e-benefits-cash-flow-board-meetings-mgt-7a-caro"

C = ("WhatsApp +91 78018 87130 or email info@bharatquantumprospera.com with your company's paid-up capital, last year's turnover, "
     "holding / subsidiary links, and current compliance calendar. Or book a call directly.")
PAGES = [dict(
    slug=SLUG,
    title="Small Company Definition in India (2026): Paid-up Capital up to 10 Crore and Turnover up to 100 Crore (G.S.R. 880(E)), and the Compliance Benefits",
    em="many more private companies now qualify - check if yours does.",
    kicker="/ Private companies, startups, family businesses and foreign-owned companies in India &middot; Company law &middot; Updated 2026-12-01",
    lead=("<strong>Since 1 December 2025, a private company is a small company if its paid-up capital is up to 10 crore and its turnover for the previous year is up to 100 crore - up from 4 crore and 40 crore - under G.S.R. 880(E). "
          "Holding and subsidiary companies, section 8 companies and companies under a special Act cannot be small companies, which rules out most Indian subsidiaries of foreign groups. "
          "Small companies skip the cash flow statement and CARO reporting, need only two board meetings a year, file an abridged annual return and face lower penalties.</strong>"),
    sections=[
        ("/ Definition", "Who is a small company.",
         table(["Test", "Position"], [
             ["Company type", "Not a public company"],
             ["Paid-up capital", "Up to 10 crore (was 4 crore)"],
             ["Turnover (previous year)", "Up to 100 crore (was 40 crore)"],
             ["Effective from", "1 December 2025 - G.S.R. 880(E)"],
             ["Excluded", "Holding or subsidiary companies, section 8 companies, companies under a special Act"],
             ["Proposed", "20 crore / 200 crore in the Corporate Laws (Amendment) Bill, 2026 - not yet law"]])
         + ul("<strong>Both tests:</strong> paid-up capital and turnover must both be within the limits.",
              "<strong>Foreign-owned companies:</strong> a wholly owned or majority-owned subsidiary is excluded as a subsidiary company.",
              "<strong>Year by year:</strong> status can change as capital or turnover changes - check each year.")),
        ("/ Benefits", "What small company status relaxes.",
         ul("<strong>No cash flow statement:</strong> small companies are outside the cash flow requirement.",
            "<strong>Board meetings:</strong> at least two a year - one in each half, at least 90 days apart.",
            "<strong>Annual return:</strong> abridged Form MGT-7A.",
            "<strong>CARO 2020:</strong> does not apply to small companies.",
            "<strong>Mergers:</strong> fast-track merger route between small companies.",
            "<strong>Penalties:</strong> lower penalties for many defaults - generally half, subject to caps.")
         + call_box("small company status", ["Eligibility check",
                                             "Compliance calendar reset",
                                             "Financial statements without cash flow",
                                             "Fast-track merger planning",
                                             "Bill 2026 impact review"],
                    "Paid-up capital, turnover, group links, compliance calendar.")
         + sources("Companies Act, 2013 sections 2(85), 2(40), 173(5), 233 and 446B; Companies (Specification of Definition Details) Amendment Rules, 2025 (G.S.R. 880(E), 1 December 2025); CARO 2020; Business Today, LiveLaw, Tribune, Taxmann, SCC Online, Angel One, TaxScan, Fox Mandal; site Corporate Laws (Amendment) Bill 2026 page.")),
    ],
    faqs=[("What is a small company in India now?", "A non-public company with paid-up capital up to 10 crore and previous-year turnover up to 100 crore, from 1 December 2025."),
          ("What were the earlier small company limits?", "Paid-up capital up to 4 crore and turnover up to 40 crore."),
          ("Can a subsidiary be a small company?", "No. Holding and subsidiary companies are excluded, as are section 8 companies and companies under a special Act."),
          ("What benefits does a small company get?", "No cash flow statement, no CARO reporting, two board meetings a year, abridged annual return, fast-track mergers and lower penalties."),
          ("Will the small company limits change again?", "The Corporate Laws (Amendment) Bill, 2026 proposes 20 crore and 200 crore; it is not yet law."),
          ("What should I send to start?", "WhatsApp +91 78018 87130 or email info@bharatquantumprospera.com with paid-up capital, turnover and group links. Or book a call directly.")],
    related=[("corporate-laws-amendment-bill-2026-csr-changes-net-profit-10-crore-unspent-90-days-small-company-20-crore-jpc-report-status.html", "Corporate Laws (Amendment) Bill 2026"),
             ("company-audit-applicability-checklist-india-caro-2020-internal-audit-secretarial-audit-cost-audit-thresholds-private-company-2026.html", "Company audit applicability"),
             ("company-annual-filing-india-2026-aoc-4-mgt-7-due-date-fee-waiver-circular-05-2026-ccfs-status-check.html", "Company annual filing"),
             ("roc-compliance-private-limited-company-llp-2026-27-calendar-due-dates-forms-late-fees.html", "ROC compliance calendar")],
    cta_h="Does your company now qualify as small?", cta_b=C,
    keywords="small company definition 2026, small company 10 crore 100 crore, gsr 880e small company, small company limit increased december 2025, small company benefits companies act, small company cash flow exemption, mgt-7a small company, caro not applicable small company, subsidiary not small company, small company board meetings two",
    desc="Small company definition in India (2026): paid-up capital up to 10 crore and turnover up to 100 crore from 1 December 2025 (G.S.R. 880(E)), up from 4 / 40 crore; subsidiaries and section 8 companies excluded; benefits - no cash flow statement, no CARO, two board meetings, MGT-7A, fast-track merger, lower penalties.",
    howto={"name": "How to check and use small company status", "description": "Test, confirm, reset, track.", "steps": [
        {"name": "Test the limits", "text": "Paid-up capital up to 10 crore and turnover up to 100 crore."},
        {"name": "Confirm exclusions", "text": "Not a holding, subsidiary, section 8 or special Act company."},
        {"name": "Reset compliance", "text": "Board meetings, MGT-7A, financial statements, CARO."},
        {"name": "Track changes", "text": "Recheck yearly; watch the 2026 Bill."}]})]

for p in PAGES:
    html = page(slug=p["slug"], title=p["title"], description=p["desc"], keywords=p["keywords"], hero_kicker=p["kicker"],
                hero_title_html=f'{p["title"]}, <em>{p["em"]}</em>', hero_lead=p["lead"], sections=p["sections"], faqs=p["faqs"],
                related=[(h, "Related", t) for h, t in p["related"]], cta_headline=p["cta_h"], cta_body=p["cta_b"], howto=p["howto"])
    write_page(p["slug"], html)
print("Batch SP complete")
