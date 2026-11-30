# -*- coding: utf-8 -*-
"""Batch SQ (1 Dec 2026): Producer company / FPO compliance - Companies Act, 2013 Chapter XXIA (sections 378A-378ZU), inserted by the
Companies (Amendment) Act, 2020 (dated 28 / 29 September 2020 in sources) with effect from 11 February 2021; Producer Companies Rules,
2021 (11 February 2021) (ca2013.com, Taxmann, TaxManagementIndia, ICAI branch pages, MCA producer company PDF). Section 378A defines
producer institution; section 378B objects; section 378ZQ - chapter overrides, private company provisions apply where not inconsistent.
Formation: ten or more individual producers, two or more producer institutions, or a combination (TaxGuru, IndiaFilings, CAclubindia,
MCA PDF). First AGM within 90 days of incorporation (extension up to three months), and not more than 15 months between AGMs (TaxGuru,
CAclubindia, IndiaFilings) - one compliance blog's 'six months' looks borrowed from private companies - noted. Internal audit by a
chartered accountant at intervals set by the articles (TaxGuru, CAclubindia). Lower penalties for producer companies under section 446B
(statute). FPO promotion scheme (central 10,000 FPO scheme) mentioned generally - no grant amounts. Tax deduction provisions not asserted.
Demand: FPOs, agri-startups, CSR-funded FPO promoters, foreign agri buyers sourcing from FPOs. User steer 26 Nov 2026. No fees."""
import advisory_lib as A
from advisory_lib import ul, table, call_box, sources
from build_lib import page, write_page

A.UPDATED = "Last updated: 1 December 2026."
SLUG = "producer-company-fpo-compliance-india-2026-chapter-xxia-378a-10-producers-first-agm-90-days-internal-audit-annual-filing"

C = ("WhatsApp +91 78018 87130 or email info@bharatquantumprospera.com with your producer company's incorporation date, member base, "
     "articles, last AGM and audit, and any ROC or tax notice. Or book a call directly.")
PAGES = [dict(
    slug=SLUG,
    title="Producer Company / FPO Compliance in India (2026): Chapter XXIA, Formation by 10 Producers, First AGM in 90 Days, Internal Audit, Annual Filing",
    em="a company built for farmers - with its own rulebook inside the Companies Act.",
    kicker="/ Farmer producer organisations, agri-startups, promoters and buyers sourcing from FPOs &middot; Company law &middot; Updated 2026-12-01",
    lead=("<strong>Producer companies - the legal form most farmer producer organisations (FPOs) use - are governed by Chapter XXIA of the Companies Act, 2013, sections 378A to 378ZU, in force since 11 February 2021, with private company rules applying where the chapter is silent. "
          "They can be formed by ten or more individual producers, two or more producer institutions, or a mix, must hold their first AGM within 90 days of incorporation, and must have an internal audit by a chartered accountant. "
          "Like other companies, they file annual accounts and returns with the ROC.</strong>"),
    sections=[
        ("/ Rules at a glance", "Producer company compliance.",
         table(["Point", "Position (as reported)"], [
             ["Law", "Companies Act, 2013 Chapter XXIA (sections 378A-378ZU), from 11 February 2021"],
             ["Rules", "Producer Companies Rules, 2021"],
             ["Who can form", "10+ individual producers, 2+ producer institutions, or a combination"],
             ["First AGM", "Within 90 days of incorporation (extension up to three months)"],
             ["Later AGMs", "Not more than 15 months apart"],
             ["Internal audit", "By a chartered accountant, at intervals set by the articles"],
             ["Other matters", "Private company provisions apply where not inconsistent with the chapter"]])
         + ul("<strong>AGM timing differs in one guide:</strong> one compliance blog says six months - most sources give 90 days for the first AGM and 15 months between AGMs.",
              "<strong>Penalties:</strong> producer companies are among those that get lower penalties for many defaults under the Companies Act.",
              "<strong>Before 2021:</strong> producer companies ran under Part IXA of the Companies Act, 1956, kept alive by the 2013 Act until Chapter XXIA came in.")),
        ("/ Annual checklist", "Running an FPO company well.",
         ul("<strong>Members:</strong> keep the member register current - membership is for producers and producer institutions.",
            "<strong>Board and AGM:</strong> hold board meetings and AGMs on time and minute them.",
            "<strong>Internal audit:</strong> appoint a chartered accountant as the articles require.",
            "<strong>Statutory audit and ROC filings:</strong> annual accounts and annual return, plus director KYC.",
            "<strong>Tax and GST:</strong> income-tax returns and GST where registered - agricultural produce rules need care.",
            "<strong>Schemes and buyers:</strong> clean books help with government FPO schemes, bank credit and buyer due diligence.")
         + call_box("producer company compliance", ["Annual ROC compliance",
                                                    "Internal and statutory audit",
                                                    "AGM and board documentation",
                                                    "Tax and GST for FPOs",
                                                    "Scheme and lender readiness"],
                    "Incorporation date, members, articles, last AGM and audit, notices.")
         + sources("Companies Act, 2013 Chapter XXIA (sections 378A-378ZU) and section 446B; Companies (Amendment) Act, 2020; Producer Companies Rules, 2021; MCA producer company note; Taxmann, TaxGuru, CAclubindia, IndiaFilings, TaxManagementIndia, ICAI branch law pages; site company law pages.")),
    ],
    faqs=[("Which law governs producer companies?", "Chapter XXIA of the Companies Act, 2013 (sections 378A to 378ZU), in force since 11 February 2021."),
          ("How many members are needed to form a producer company?", "Ten or more individual producers, two or more producer institutions, or a combination of both."),
          ("When must a producer company hold its first AGM?", "Within 90 days of incorporation, with a possible extension of up to three months; later AGMs not more than 15 months apart."),
          ("Is internal audit mandatory for producer companies?", "Yes. A chartered accountant carries out internal audit at intervals set by the articles."),
          ("Do company law rules apply to producer companies?", "Private company provisions apply where they are not inconsistent with Chapter XXIA."),
          ("What should I send to start?", "WhatsApp +91 78018 87130 or email info@bharatquantumprospera.com with incorporation date, members, articles and last AGM. Or book a call directly.")],
    related=[("small-company-definition-india-2026-paid-up-capital-10-crore-turnover-100-crore-gsr-880e-benefits-cash-flow-board-meetings-mgt-7a-caro.html", "Small company definition 2026"),
             ("section-8-company-registration-india-non-profit-licence-12a-80g-csr-1-compliance-2026.html", "Section 8 company registration and compliance"),
             ("company-annual-filing-india-2026-aoc-4-mgt-7-due-date-fee-waiver-circular-05-2026-ccfs-status-check.html", "Company annual filing"),
             ("roc-compliance-private-limited-company-llp-2026-27-calendar-due-dates-forms-late-fees.html", "ROC compliance calendar")],
    cta_h="Running a producer company or FPO?", cta_b=C,
    keywords="producer company compliance, fpo compliance india, producer company chapter xxia, section 378a producer company, producer company 10 producers, producer company first agm 90 days, producer company internal audit, farmer producer organisation company law, producer companies rules 2021, fpo annual filing",
    desc="Producer company / FPO compliance in India (2026): Companies Act Chapter XXIA (sections 378A-378ZU) from 11 February 2021; formation by 10 producers or 2 producer institutions; first AGM within 90 days; AGMs within 15 months; internal audit by a CA; ROC filings; lower penalties.",
    howto={"name": "How to keep a producer company compliant", "description": "Members, meetings, audit, filings.", "steps": [
        {"name": "Maintain members", "text": "Producers and producer institutions only."},
        {"name": "Hold meetings", "text": "First AGM in 90 days; AGMs within 15 months."},
        {"name": "Audit", "text": "Internal audit by a CA; statutory audit."},
        {"name": "File", "text": "ROC annual filings, tax and GST returns."}]})]

for p in PAGES:
    html = page(slug=p["slug"], title=p["title"], description=p["desc"], keywords=p["keywords"], hero_kicker=p["kicker"],
                hero_title_html=f'{p["title"]}, <em>{p["em"]}</em>', hero_lead=p["lead"], sections=p["sections"], faqs=p["faqs"],
                related=[(h, "Related", t) for h, t in p["related"]], cta_headline=p["cta_h"], cta_body=p["cta_b"], howto=p["howto"])
    write_page(p["slug"], html)
print("Batch SQ complete")
