# -*- coding: utf-8 -*-
"""Batch QE (30 Nov 2026): NGO and charitable trust audit in India - registered trusts, societies and section 8 companies claiming
exemption must get their accounts audited and file the audit report: Form 10B where total income before exemption exceeds 5 crore, or
the entity received foreign contribution, or applied income outside India; Form 10BB in other cases where income before exemption
exceeds the maximum amount not chargeable to tax (applicability to be rechecked every year); the audit report is due one month before
the return due date - generally 30 September for the 31 October ITR-7 date (check CBDT extensions for the year - an extension was
reported for AY 2026-27); ITR-7 for trusts, institutions, political parties and similar; at least 85% of income to be applied to
objects in the year, with accumulation beyond the free 15% through Form 10 for a specified purpose and period, and deemed application
through Form 9A where income could not be applied; registration and 80G renewals on time (site trust registration page); FCRA entities
also file the FC-4 annual return (site FCRA page); from 1 April 2026 the Income-tax Act, 2025 has a revised framework for exempt
entities and audit reports (new section numbers - site pages already refer to them; numbers not repeated here).
Demand: sweep ac323 (30 Nov 2026), all 7 markets: 'ngo audit', 'ngo audit last date', 'ngo audit report format / sample', 'ngo
auditor' (coverage 0.50); 'charitable trust tax exemption' (0.50). Site has trust registration (12AB / 80G), FCRA and section 8 pages
but no NGO audit / annual compliance page. NGOs must hire CAs for audit. User steer 26 Nov 2026.
Facts (verified by web search 30 Nov 2026 - TaxAJ on Form 10B vs 10BB for FY 2025-26, NGO Experts on audit requirements and ITR-7,
TaxGarden ITR-7 guide AY 2026-27, IncorpX NGO compliance calendar 2026-27, LegalDev, Taxguru, BankBazaar ITR-7, Income Tax Department
FAQ note). The 5 crore threshold and 85% application are statutory; due dates stated as the general rule with a note to check
extensions; no government fees; no portal menu paths. advisory_lib.contact() is not used."""
import advisory_lib as A
from advisory_lib import ul, table, call_box, sources
from build_lib import page, write_page

A.UPDATED = "Last updated: 30 November 2026."
SLUG = "ngo-trust-audit-india-form-10b-10bb-applicability-5-crore-foreign-contribution-due-date-itr-7-85-percent-application-form-10-9a-2026"

C = ("WhatsApp +91 78018 87130 or email info@bharatquantumprospera.com with the entity type (trust, society or section 8 company), "
     "registration and 80G details, total receipts and income for the year, whether you received foreign contribution or spent "
     "outside India, accumulation plans, and last year's audit report. Or book a call directly.")
PAGES = [dict(
    slug=SLUG,
    title="NGO and Trust Audit in India (2026): Form 10B or 10BB, the 5 Crore and Foreign Contribution Tests, Audit Report Due Date, ITR-7 and the 85% Rule",
    em="the right audit form, on time, keeps the exemption alive.",
    kicker="/ Charitable trusts, societies, section 8 companies and NGOs &middot; NGO compliance &middot; Updated 2026-11-30",
    lead=("<strong>Registered trusts, societies and section 8 companies claiming exemption must have their accounts audited and file an audit report before the return. "
          "Form 10B applies where income before exemption exceeds 5 crore, or the entity received foreign contribution or applied income outside India; Form 10BB applies in other cases. "
          "The audit report is due one month before the return - generally 30 September for the 31 October ITR-7 date - and at least 85% of income must be applied to objects, with Form 10 or Form 9A where it is not.</strong>"),
    sections=[
        ("/ Which audit form and when", "Applicability and dates.",
         table(["Point", "Position"], [
             ["Form 10B", "Income before exemption above 5 crore, or foreign contribution received, or income applied outside India"],
             ["Form 10BB", "Other cases where income before exemption exceeds the maximum amount not chargeable to tax"],
             ["Audit report due date", "One month before the return due date - generally 30 September (check any CBDT extension)"],
             ["Return", "ITR-7, generally due 31 October for audited entities"],
             ["Application of income", "At least 85% to objects in the year; 15% can be set apart freely"],
             ["Shortfall", "Accumulation through Form 10 for a specified purpose and period, or deemed application through Form 9A"]])
         + ul("<strong>Check every year:</strong> applicability can change with receipts, foreign contribution and spending outside India.",
              "<strong>Law in force:</strong> from 1 April 2026 the Income-tax Act, 2025 has a revised framework for exempt entities and audit reports - plan the transition with the auditor.")),
        ("/ Practical points", "Keeping the exemption safe.",
         ul("<strong>Books and records:</strong> keep donor records, utilisation of corpus and specific grants, and object-wise application.",
            "<strong>Late or wrong audit report:</strong> exemption can be denied for the year - file the correct form on time.",
            "<strong>Anonymous donations and related persons:</strong> special rules and taxes apply; payments to trustees and relatives need care.",
            "<strong>Registration renewals:</strong> provisional and regular registration and 80G approval have their own timelines - see the trust registration page.",
            "<strong>Foreign contribution:</strong> FCRA-registered entities also file the FC-4 annual return - see the FCRA page.",
            "<strong>Donor reporting:</strong> 80G entities file the statement of donations and issue donor certificates within time.")
         + call_box("NGO audit and compliance", ["Form 10B / 10BB audit",
                                                 "ITR-7 filing",
                                                 "85% application and Form 10 / 9A",
                                                 "Registration and 80G renewals",
                                                 "FCRA and donor reporting"],
                    "Entity type, registration, receipts, foreign contribution, accumulation, last audit.")
         + sources("Income-tax Act, 1961 and Income-tax Act, 2025; Income-tax Rules on audit reports; TaxAJ, NGO Experts, TaxGarden, IncorpX, LegalDev, Taxguru and BankBazaar notes; Income Tax Department FAQ; site trust registration, FCRA and section 8 company pages.")),
    ],
    faqs=[("Is audit mandatory for an NGO or trust?", "Yes, for registered trusts, societies and section 8 companies claiming exemption where income before exemption exceeds the maximum amount not chargeable to tax. The audit report must be filed before the return."),
          ("Which form applies - 10B or 10BB?", "Form 10B where income before exemption exceeds 5 crore, or foreign contribution was received, or income was applied outside India. Form 10BB in other cases."),
          ("What is the last date for NGO audit?", "The audit report is due one month before the return due date - generally 30 September, with ITR-7 due 31 October. Check any CBDT extension for the year."),
          ("What is the 85% rule for trusts?", "At least 85% of income must be applied to the trust's objects in the year. A shortfall can be accumulated through Form 10 for a specified purpose and period, or covered by Form 9A in specified cases."),
          ("Which ITR form do trusts file?", "ITR-7."),
          ("What should I send to start?", "WhatsApp +91 78018 87130 or email info@bharatquantumprospera.com with entity type, registration, receipts, foreign contribution, accumulation plans and last audit report. Or book a call directly.")],
    related=[("trust-registration-12ab-section-332-80g-ngo-provisional-regular-renewal-form-104-105-2026.html", "Trust registration 12AB and 80G"),
             ("fcra-registration-ngo-fc-4-annual-return-31-december-sbi-new-delhi-account-20-percent-admin-renewal-2026.html", "FCRA registration and FC-4"),
             ("section-8-company-registration-india-non-profit-licence-12a-80g-csr-1-compliance-2026.html", "Section 8 company"),
             ("audit-applicability-india-company-llp-partnership-proprietorship-trust-statutory-tax-audit-limits-2026.html", "Audit applicability")],
    cta_h="Running an NGO or trust?", cta_b=C,
    keywords="ngo audit, ngo audit last date, ngo audit report format, trust audit form 10b, form 10bb, form 10b applicability 5 crore, itr-7 due date, 85 percent application trust, form 10 accumulation, form 9a, charitable trust tax exemption",
    desc="NGO and trust audit in India: Form 10B where income before exemption exceeds 5 crore, foreign contribution or application outside India, else Form 10BB; audit report one month before the return (generally 30 September); ITR-7; 85% application, Form 10 and 9A.",
    howto={"name": "How an NGO completes its annual audit", "description": "Form, audit, apply, file.", "steps": [
        {"name": "Pick the form", "text": "Form 10B or 10BB based on income, foreign contribution and spending outside India."},
        {"name": "Complete the audit", "text": "Audit accounts and file the report one month before the return due date."},
        {"name": "Check 85% application", "text": "Apply 85% to objects or file Form 10 / 9A for the shortfall."},
        {"name": "File ITR-7", "text": "File ITR-7 by the due date and keep registrations current."}]})]

for p in PAGES:
    html = page(slug=p["slug"], title=p["title"], description=p["desc"], keywords=p["keywords"], hero_kicker=p["kicker"],
                hero_title_html=f'{p["title"]}, <em>{p["em"]}</em>', hero_lead=p["lead"], sections=p["sections"], faqs=p["faqs"],
                related=[(h, "Related", t) for h, t in p["related"]], cta_headline=p["cta_h"], cta_body=p["cta_b"], howto=p["howto"])
    write_page(p["slug"], html)
print("Batch QE complete")
