# -*- coding: utf-8 -*-
"""Batch SN (1 Dec 2026): Foreign company annual filings with the ROC - Form FC-3 (annual accounts) and Form FC-4 (annual return) for
foreign companies with a place of business in India (branch, liaison or project office), Companies Act, 2013 Chapter XXII (sections
379-393) and the Companies (Registration of Foreign Companies) Rules, 2014. FC-3: within six months of the close of the financial year
(Treelife, Legal Suvidha, India Briefing worked example 30 September for 31 March year-end, site LO/BO AAC page); liaison offices with no
income still file (Treelife). FC-4: within 60 days of the close of the financial year (Beacon Filing, TaxClue, site AAC page; no source
supports 30 days). FC-1 within 30 days of establishing a place of business (site RBI approval page, AAC page). Interaction with RBI /
FEMA: Annual Activity Certificate with audited accounts by 30 September (site pages; RBI notices). MCA instruction kit for FC-3 exists -
no portal menu paths. Penalties not asserted. Demand: foreign parents with India branch / LO / PO; recurring compliance; user steer 19
Nov 2026 (foreign companies). No fees."""
import advisory_lib as A
from advisory_lib import ul, table, call_box, sources
from build_lib import page, write_page

A.UPDATED = "Last updated: 1 December 2026."
SLUG = "foreign-company-fc-3-fc-4-annual-filing-india-branch-liaison-project-office-six-months-60-days-roc-companies-act-chapter-xxii-2026"

C = ("WhatsApp +91 78018 87130 or email info@bharatquantumprospera.com with the type of India office (branch, liaison or project), its "
     "financial year end, last FC-3 / FC-4 and AAC filings, and audited accounts status. Or book a call directly.")
PAGES = [dict(
    slug=SLUG,
    title="Foreign Company Annual Filing in India (2026): Form FC-3 Accounts within Six Months, FC-4 Annual Return within 60 Days, for Branch, Liaison and Project Offices",
    em="the ROC side of running a branch or liaison office - separate from the RBI AAC.",
    kicker="/ Foreign parents with a branch, liaison or project office in India &middot; Company law compliance &middot; Updated 2026-12-01",
    lead=("<strong>A foreign company with a place of business in India - a branch, liaison or project office - files two returns with the Registrar of Companies each year under Chapter XXII of the Companies Act, 2013: Form FC-3 with its annual accounts within six months of the year end, and Form FC-4, the annual return, within 60 days. "
          "A liaison office with no income still files. "
          "These ROC filings sit alongside the RBI Annual Activity Certificate, which is due with audited accounts by 30 September.</strong>"),
    sections=[
        ("/ The filings", "Foreign company compliance at a glance.",
         table(["Filing", "What and when (as reported)"], [
             ["Form FC-1", "Registration within 30 days of establishing a place of business"],
             ["Form FC-3", "Annual accounts - within six months of the financial year end"],
             ["Form FC-4", "Annual return - within 60 days of the financial year end"],
             ["Annual Activity Certificate", "To RBI through the AD bank, with audited accounts, by 30 September"],
             ["Who", "Branch, liaison and project offices of foreign companies"],
             ["Nil activity", "Liaison offices with no income still file until closure"]])
         + ul("<strong>Worked example:</strong> for a 31 March year end, FC-3 falls due by 30 September and FC-4 within 60 days of 31 March.",
              "<strong>Parent accounts:</strong> FC-3 can depend on the parent's financial statements being finalised - plan early.",
              "<strong>Not covered here:</strong> penalty amounts were not consistently stated in the sources reviewed.")),
        ("/ Compliance checklist", "Keeping the India office clean.",
         ul("<strong>Calendar:</strong> FC-4 (60 days), FC-3 (six months), AAC (30 September) and tax filings.",
            "<strong>Audit:</strong> get the India office accounts audited in time for both FC-3 and the AAC.",
            "<strong>Changes:</strong> report changes in the foreign company or its India office as the rules require.",
            "<strong>Closure:</strong> keep filing until the office is formally closed with RBI and the ROC.",
            "<strong>Tax:</strong> branch and project offices file Indian tax returns; liaison offices have their own reporting.",
            "<strong>Structure review:</strong> compare a branch with a subsidiary if activity grows - see the linked guide.")
         + call_box("foreign company annual filings", ["FC-3 and FC-4 preparation",
                                                       "AAC and audit coordination",
                                                       "Back-filing missed years",
                                                       "Office closure",
                                                       "Branch vs subsidiary review"],
                    "Office type, year end, last filings, audited accounts.")
         + sources("Companies Act, 2013 Chapter XXII (sections 379-393); Companies (Registration of Foreign Companies) Rules, 2014; MCA instruction kit for Form FC-3; Treelife, Legal Suvidha, India Briefing, Beacon Filing, TaxClue; RBI notices on branch and liaison offices; site AAC and RBI approval pages.")),
    ],
    faqs=[("What is Form FC-3?", "The annual accounts filing of a foreign company with a place of business in India, due within six months of the financial year end."),
          ("What is Form FC-4?", "The annual return of a foreign company's India place of business, due within 60 days of the financial year end."),
          ("Does a liaison office with no income file FC-3?", "Yes. Liaison offices file even with nil income until formally closed."),
          ("Is FC-3 the same as the Annual Activity Certificate?", "No. FC-3 goes to the Registrar of Companies; the AAC goes to RBI through the AD bank by 30 September."),
          ("When must a foreign company register with the ROC?", "File Form FC-1 within 30 days of establishing a place of business in India."),
          ("What should I send to start?", "WhatsApp +91 78018 87130 or email info@bharatquantumprospera.com with office type, year end, last filings and accounts status. Or book a call directly.")],
    related=[("liaison-office-branch-office-annual-activity-certificate-aac-form-49c-162-india-2026.html", "Liaison / branch office Annual Activity Certificate"),
             ("rbi-approval-place-of-business-india-liaison-branch-project-office-form-fnc-2026.html", "RBI approval for branch, liaison and project offices"),
             ("branch-office-vs-liaison-vs-wos-india-foreign.html", "Branch vs liaison vs subsidiary"),
             ("project-office-india-foreign-company-registration-fema-conditions-tax-2026.html", "Project office in India")],
    cta_h="Running a branch or liaison office in India?", cta_b=C,
    keywords="form fc-3, form fc-4, foreign company annual filing india, fc-3 due date six months, fc-4 due date 60 days, liaison office annual compliance roc, branch office fc-3 fc-4, project office annual return, companies act chapter xxii foreign company, foreign company roc compliance 2026",
    desc="Foreign company annual filing in India (2026): Form FC-3 annual accounts within six months and FC-4 annual return within 60 days of year end for branch, liaison and project offices; FC-1 within 30 days; nil-income liaison offices still file; separate from the RBI AAC due 30 September.",
    howto={"name": "How a foreign company files FC-3 and FC-4", "description": "Plan, audit, file, track.", "steps": [
        {"name": "Plan the calendar", "text": "FC-4 at 60 days, FC-3 at six months, AAC by 30 September."},
        {"name": "Audit", "text": "India office accounts audited on time."},
        {"name": "File", "text": "FC-4 and FC-3 with the ROC."},
        {"name": "Track changes", "text": "Report changes; keep filing until closure."}]})]

for p in PAGES:
    html = page(slug=p["slug"], title=p["title"], description=p["desc"], keywords=p["keywords"], hero_kicker=p["kicker"],
                hero_title_html=f'{p["title"]}, <em>{p["em"]}</em>', hero_lead=p["lead"], sections=p["sections"], faqs=p["faqs"],
                related=[(h, "Related", t) for h, t in p["related"]], cta_headline=p["cta_h"], cta_body=p["cta_b"], howto=p["howto"])
    write_page(p["slug"], html)
print("Batch SN complete")
