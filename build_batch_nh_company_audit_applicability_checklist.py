# -*- coding: utf-8 -*-
"""Batch NH (29 Nov 2026): Company audit applicability checklist for private and unlisted public companies - CARO 2020
applicability and exemptions, internal audit (section 138, rule 13 of the Companies (Accounts) Rules), secretarial audit
(section 204, rule 9 of the Companies (Appointment and Remuneration of Managerial Personnel) Rules), and cost records and cost
audit (section 148, Companies (Cost Records and Audit) Rules, 2014), with links to the general audit, CSR and Ind AS pages.
Demand: sweep ac295 (29 Nov 2026), all 7 markets: 'caro 2020 applicability on small companies' (coverage 0.20), 'caro 2020
applicability for private limited companies', 'caro 2020 applicability limit' (0.33-0.50), 'internal audit applicability
companies act 2013' / 'for private limited company' / 'criteria' (0.33-0.50), 'secretarial audit applicability companies act
2013' / 'for private companies' (0.33-0.40), 'cost audit applicability as per companies act' / 'for service sector' (0.40-0.50).
The site has only one FAQ on this inside the general audit page. Growing private companies and foreign-owned subsidiaries need a
clear checklist. User steer 26 Nov 2026.
Facts (verified by web search 29 Nov 2026 - ICSI 'Geeta Saar 65' on pecuniary limits, TaxGuru and Taxmann on CARO and internal
audit, ca2013.com section 204 text, Tally and TaxGuru on cost audit thresholds, ICMAI material): CARO 2020 does not apply to a
private company that is not a holding or subsidiary of a public company, with paid-up capital and reserves and surplus not more
than INR 1 crore, borrowings from banks or financial institutions not more than INR 1 crore at any time in the year, and total
revenue not more than INR 10 crore (also not to banking, insurance, section 8 companies, one person companies and small
companies); internal audit for private companies applies where turnover in the preceding year is INR 200 crore or more or
outstanding bank / public financial institution borrowings are INR 100 crore or more at any time in the preceding year; for
unlisted public companies, also paid-up capital of INR 50 crore or more or outstanding deposits of INR 25 crore or more;
secretarial audit applies to listed companies, public companies with paid-up capital of INR 50 crore or more or turnover of
INR 250 crore or more, and every company with outstanding bank / public financial institution borrowings of INR 100 crore or
more; cost records apply to companies in specified sectors with overall turnover of INR 35 crore or more; cost audit applies in
regulated sectors (Table A) where overall turnover is INR 50 crore or more and turnover of covered products or services is
INR 25 crore or more, and in non-regulated sectors (Table B) at INR 100 crore and INR 35 crore. The small company limits are not
quoted (not re-verified). No fees, no portal menu paths. advisory_lib.contact() is not used."""
import advisory_lib as A
from advisory_lib import ul, table, call_box, sources
from build_lib import page, write_page

A.UPDATED = "Last updated: 29 November 2026."
SLUG = "company-audit-applicability-checklist-india-caro-2020-internal-audit-secretarial-audit-cost-audit-thresholds-private-company-2026"

C = ("WhatsApp +91 78018 87130 or email info@bharatquantumprospera.com with the company's CIN, whether it is private, public "
     "or listed, its holding or subsidiary relationships, the last two years' turnover, paid-up capital and reserves, bank "
     "borrowings and deposits, and the products or services it deals in. Or book a call directly.")
PAGES = [dict(
    slug=SLUG,
    title="Company Audit Applicability Checklist India (2026): CARO 2020 Applicability and Exemptions, Internal Audit, Secretarial Audit and Cost Audit Thresholds for Private and Unlisted Public Companies",
    em="which audits your company must have this year.",
    kicker="/ Growing private companies, unlisted public companies and foreign-owned subsidiaries &middot; Companies Act audit thresholds &middot; Updated 2026-11-29",
    lead=("<strong>Every company in India needs a statutory audit, but the extra audits depend on size. "
          "CARO 2020 reporting applies to most companies, except - among others - private companies (not holding or subsidiary of a public company) with paid-up capital plus reserves up to INR 1 crore, bank borrowings up to INR 1 crore and revenue up to INR 10 crore. "
          "Internal audit applies to a private company with turnover of INR 200 crore or more or bank borrowings of INR 100 crore or more; secretarial audit to companies with bank borrowings of INR 100 crore or more (and larger public companies); and cost audit to companies in specified sectors once turnover crosses the sector thresholds.</strong>"),
    sections=[
        ("/ Audit applicability at a glance", "Companies Act, 2013 and rules.",
         table(["Audit or report", "Applies to (summary)"], [
             ["Statutory audit (section 139)", "Every company"],
             ["CARO 2020", "Most companies; private company exempt if not holding / subsidiary of a public company and paid-up capital + reserves up to INR 1 crore, bank / FI borrowings up to INR 1 crore at any time in the year, and revenue up to INR 10 crore; also exempt: banking, insurance, section 8, one person and small companies"],
             ["Internal audit - private company", "Turnover INR 200 crore or more, or outstanding bank / PFI borrowings INR 100 crore or more, in the preceding year"],
             ["Internal audit - unlisted public company", "Paid-up capital INR 50 crore or more, turnover INR 200 crore or more, bank / PFI borrowings INR 100 crore or more, or outstanding deposits INR 25 crore or more"],
             ["Secretarial audit (section 204)", "Listed companies; public companies with paid-up capital INR 50 crore or more or turnover INR 250 crore or more; any company with bank / PFI borrowings INR 100 crore or more"],
             ["Cost records (section 148)", "Companies in specified sectors with overall turnover INR 35 crore or more"],
             ["Cost audit - regulated sectors", "Overall turnover INR 50 crore or more and covered products / services INR 25 crore or more"],
             ["Cost audit - non-regulated sectors", "Overall turnover INR 100 crore or more and covered products / services INR 35 crore or more"]])
         + ul("<strong>Read the timing rule:</strong> most tests look at the preceding financial year or the latest audited figures; borrowing tests can be triggered at any point - check the exact wording for your case.",
              "<strong>Other size-based duties:</strong> CSR under section 135 and Ind AS have their own thresholds - see the linked pages.")),
        ("/ Practical points", "Avoid the common misses.",
         ul("<strong>Subsidiaries of public companies:</strong> a private company that is a subsidiary or holding company of a public company loses the CARO exemption, whatever its size.",
            "<strong>Foreign-owned subsidiaries:</strong> a private subsidiary of a foreign company is tested on its own numbers, but check whether it is a subsidiary of an Indian public company in the group.",
            "<strong>Internal auditor:</strong> can be a chartered accountant, cost accountant or other professional decided by the board, and may be an employee; the statutory auditor cannot act as internal auditor.",
            "<strong>Secretarial auditor:</strong> must be a company secretary in practice; the report is annexed to the board's report.",
            "<strong>Cost auditor:</strong> must be a cost accountant in practice; cost records must be kept even below the audit thresholds once the records threshold is crossed.",
            "<strong>Review every year:</strong> thresholds are tested annually, so a growing company can move into new audits quickly.")
         + call_box("audit applicability and annual compliance", ["Year-by-year applicability review",
                                                                  "CARO 2020 readiness for first-time companies",
                                                                  "Internal audit setup and reporting",
                                                                  "Coordinating secretarial and cost audits",
                                                                  "Board and AGM compliance calendar"],
                    "CIN, company type and group links, two years' turnover, capital and reserves, borrowings and deposits, products.")
         + sources("Companies Act, 2013 (sections 135, 138, 139, 143, 148 and 204); Companies (Auditor's Report) Order, 2020; Companies (Accounts) Rules, 2014 (rule 13); Companies (Appointment and Remuneration of Managerial Personnel) Rules, 2014 (rule 9); Companies (Cost Records and Audit) Rules, 2014; ICSI, TaxGuru, Taxmann, Tally and ICMAI material; site audit applicability, CSR and Ind AS pages.")),
    ],
    faqs=[("Is CARO 2020 applicable to private limited companies?", "Yes, unless the company meets all the exemption conditions: it is not a holding or subsidiary of a public company, its paid-up capital plus reserves and surplus is up to INR 1 crore, its borrowings from banks or financial institutions do not exceed INR 1 crore at any time in the year, and its total revenue is up to INR 10 crore. One person companies, small companies, section 8 companies and banking and insurance companies are also outside CARO."),
          ("When is internal audit mandatory for a private company?", "When, in the preceding financial year, turnover is INR 200 crore or more, or outstanding loans or borrowings from banks or public financial institutions are INR 100 crore or more at any time (section 138 read with rule 13)."),
          ("Which companies need a secretarial audit?", "Listed companies, public companies with paid-up capital of INR 50 crore or more or turnover of INR 250 crore or more, and every company - including private companies - with outstanding bank or public financial institution borrowings of INR 100 crore or more."),
          ("When does cost audit apply?", "For companies in specified sectors: in regulated sectors where overall turnover is INR 50 crore or more and turnover of covered products or services is INR 25 crore or more, and in non-regulated sectors at INR 100 crore and INR 35 crore. Cost records apply from overall turnover of INR 35 crore."),
          ("Is CARO applicable to a subsidiary of a public company?", "Yes. A private company that is a holding or subsidiary company of a public company cannot use the private company exemption from CARO 2020, whatever its size."),
          ("What should I send to start?", "WhatsApp +91 78018 87130 or email info@bharatquantumprospera.com with the CIN, company type and group links, two years' turnover, capital and reserves, borrowings and deposits, and products or services. Or book a call directly.")],
    related=[("audit-applicability-india-company-llp-partnership-proprietorship-trust-statutory-tax-audit-limits-2026.html", "Audit applicability for all business types"),
             ("best-ca-csr-section-135-companies-act-india-2026.html", "CSR under section 135"),
             ("ind-as-vs-ifrs-differences-carve-outs-applicability-indian-subsidiary-foreign-parent-group-reporting-2026.html", "Ind AS vs IFRS and applicability"),
             ("roc-compliance-private-limited-company-llp-2026-27-calendar-due-dates-forms-late-fees.html", "ROC compliance calendar")],
    cta_h="Not sure which audits apply to your company?", cta_b=C,
    keywords="caro 2020 applicability, caro 2020 applicability for private limited companies, caro 2020 applicability limit, internal audit applicability companies act 2013, internal audit applicability for private limited company, secretarial audit applicability, secretarial audit applicability for private companies, cost audit applicability as per companies act, cost audit applicability for service sector, company audit applicability checklist",
    desc="Company audit applicability in India: CARO 2020 exemption limits for private companies (INR 1 crore capital + reserves, INR 1 crore borrowings, INR 10 crore revenue), internal audit (INR 200 crore turnover / INR 100 crore borrowings), secretarial audit and cost audit thresholds.",
    howto={"name": "How to check which audits apply to your company", "description": "Type, numbers, test, plan.", "steps": [
        {"name": "Identify the company type", "text": "Private, unlisted public or listed, and any holding or subsidiary links to public companies."},
        {"name": "Collect the numbers", "text": "Turnover, paid-up capital and reserves, bank borrowings and deposits for the relevant years."},
        {"name": "Test each audit", "text": "CARO, internal, secretarial, cost records and cost audit thresholds."},
        {"name": "Appoint and plan", "text": "Appoint the right auditors and build the reports into the annual calendar."}]})]

for p in PAGES:
    html = page(slug=p["slug"], title=p["title"], description=p["desc"], keywords=p["keywords"], hero_kicker=p["kicker"],
                hero_title_html=f'{p["title"]}, <em>{p["em"]}</em>', hero_lead=p["lead"], sections=p["sections"], faqs=p["faqs"],
                related=[(h, "Related", t) for h, t in p["related"]], cta_headline=p["cta_h"], cta_body=p["cta_b"], howto=p["howto"])
    write_page(p["slug"], html)
print("Batch NH complete")
