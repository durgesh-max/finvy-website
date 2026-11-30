# -*- coding: utf-8 -*-
"""Batch TF (1 Dec 2026): Form 26 - the tax audit report under section 63 of the Income-tax Act, 2025, replacing Forms 3CA, 3CB and 3CD.
Verified from 2+ sources: Form 26 is prescribed under section 63 read with rule 47 of the Income-tax Rules, 2026 and replaces Forms 3CA / 3CB
/ 3CD (CBDT Form 26 FAQs; Taxscan; ClearTax; Business Today; India Briefing); applies for tax years commencing on or after 1 April 2026, with
3CA / 3CB / 3CD continuing for earlier years (CBDT FAQ); references in Form 26 are to the 2025 Act and 2026 Rules, 44AB replaced by section 63
(CBDT FAQ; site pages already state 44AB = section 63). Consolidated structure (Parts A and B) - attributed as reported. Due date for the first
Form 26 not stated (unverified). Thresholds not restated - linked to audit-applicability page. No fees; no penalty amounts."""
import advisory_lib as A
from advisory_lib import ul, table, call_box, sources
from build_lib import page, write_page

A.UPDATED = "Last updated: 1 December 2026."
SLUG = "form-26-tax-audit-report-income-tax-act-2025-section-63-replaces-form-3ca-3cb-3cd-44ab-rule-47-tax-year-2026-27"

P = {
    "old": "form-3ca-3cb-3cd-tax-audit-india-2026-checklist.html",
    "app": "audit-applicability-india-company-llp-partnership-proprietorship-trust-statutory-tax-audit-limits-2026.html",
    "forms": "old-vs-new-income-tax-form-numbers-2026-15ca-145-15cb-146-10f-41.html",
    "hub": "income-tax-act-2025-guides-hub-what-changed-old-vs-new-sections-tds-393-itr-u-263-faceless-273-appeals-356-357-362-interest-423-2026.html",
}
def L(k, t):
    return f'<a href="{P[k]}">{t}</a>'

C = ("WhatsApp +91 78018 87130 or email info@bharatquantumprospera.com with your turnover or receipts for the year, the type of entity, "
     "last year's audit report and your accounting software. Or book a call directly.")
PAGES = [dict(
    slug=SLUG,
    title="Form 26 Tax Audit Report under the Income-tax Act 2025: Section 63 Replaces 44AB, One Form Replaces 3CA, 3CB and 3CD from Tax Year 2026-27",
    em="one consolidated report - and the first one covers the year you are in now.",
    kicker="/ Businesses, professionals, firms, LLPs and companies needing a tax audit &middot; Income tax &middot; Updated 2026-12-01",
    lead=("<strong>Under the Income-tax Act, 2025, the tax audit moves from section 44AB to section 63, and Forms 3CA, 3CB and 3CD are replaced by a single Form 26, prescribed with rule 47 of the Income-tax Rules, 2026. "
          "According to the CBDT FAQs, Form 26 applies for tax years beginning on or after 1 April 2026 - so the current tax year 2026-27 is the first one reported in Form 26 - while audits for earlier years still use Forms 3CA / 3CB / 3CD.</strong>"),
    sections=[
        ("/ Form 26 at a glance", "Old and new.",
         table(["Point", "Position (as reported)"], [
             ["Tax audit provision", "Section 63, Income-tax Act 2025 (old 44AB)"],
             ["Audit report", "Form 26 (replaces 3CA, 3CB and 3CD)"],
             ["Rule", "Rule 47, Income-tax Rules 2026"],
             ["Applies to", "Tax years beginning on or after 1 April 2026"],
             ["Earlier years", "Forms 3CA / 3CB / 3CD continue - see " + L("old", "3CA / 3CB / 3CD checklist")],
             ["Cross-references", "To the 2025 Act and 2026 Rules only"],
             ["Structure", "Consolidated report in parts (reported)"]])
         + ul("<strong>Who needs an audit:</strong> thresholds by entity are on the " + L("app", "audit applicability guide") + ".",
              "<strong>Due date:</strong> confirm the due date for the first Form 26 when the return calendar for tax year 2026-27 is notified.",
              "<strong>Other forms:</strong> see the " + L("forms", "old vs new form numbers") + " table.")),
        ("/ Preparing for Form 26 now", "Start before year-end.",
         ul("<strong>Map your books:</strong> ledgers and reports must support clauses that cite 2025 Act sections.",
            "<strong>Update section references:</strong> TDS, disallowances and deductions now cite new sections.",
            "<strong>TDS workings:</strong> reconcile deductions under the new TDS sections - see the " + L("hub", "Income-tax Act 2025 hub") + ".",
            "<strong>Fixed assets and depreciation:</strong> keep registers ready for the new schedules.",
            "<strong>Related-party and cash transactions:</strong> collect details through the year, not at audit time.",
            "<strong>Two formats in one season:</strong> audits for the earlier year use old forms; plan for both.")
         + call_box("Form 26 tax audit readiness", ["Audit applicability check",
                                                    "Books and ledger mapping",
                                                    "TDS and disallowance review",
                                                    "Tax audit and Form 26 reporting",
                                                    "Return filing after audit"],
                    "Turnover, entity type, last audit report, software.")
         + sources("Income-tax Act, 2025 section 63; Income-tax Rules, 2026 rule 47 and Form 26; CBDT Form 26 FAQs and guidance notes on forms under the Income-tax Rules, 2026; Taxscan, ClearTax, Business Today, India Briefing; site tax audit and form-number pages.")),
    ],
    faqs=[("What is Form 26 under the Income-tax Act 2025?", "The tax audit report under section 63, replacing Forms 3CA, 3CB and 3CD."),
          ("Which section replaces 44AB?", "Section 63 of the Income-tax Act, 2025."),
          ("From when does Form 26 apply?", "For tax years beginning on or after 1 April 2026, per the CBDT FAQs."),
          ("Are Forms 3CA, 3CB and 3CD still used?", "Yes, for audits of earlier years under the 1961 Act."),
          ("Did the tax audit thresholds change?", "See the audit applicability guide for the current thresholds by entity."),
          ("What should I send to start?", "WhatsApp +91 78018 87130 or email info@bharatquantumprospera.com with turnover, entity type and last audit report. Or book a call directly.")],
    related=[(P["old"], "Form 3CA / 3CB / 3CD checklist"),
             (P["app"], "Audit applicability and limits"),
             (P["forms"], "Old vs new income tax form numbers"),
             (P["hub"], "Income-tax Act 2025 guides hub")],
    cta_h="Will you need a tax audit this year?", cta_b=C,
    keywords="form 26 tax audit, form 26 income tax act 2025, section 63 tax audit, 44ab new section, form 3cd replaced, form 3ca 3cb replaced, rule 47 income tax rules 2026, tax audit report 2026-27, new tax audit form, form 26 applicability",
    desc="Form 26 tax audit report under the Income-tax Act 2025: section 63 replaces 44AB; Form 26 (rule 47) replaces Forms 3CA, 3CB and 3CD for tax years beginning on or after 1 April 2026; earlier years keep old forms; how to prepare.",
    howto={"name": "How to prepare for a Form 26 tax audit", "description": "Check, map, reconcile, report.", "steps": [
        {"name": "Check applicability", "text": "Turnover or receipts against section 63 thresholds."},
        {"name": "Map books", "text": "Ledgers to Form 26 clauses and new sections."},
        {"name": "Reconcile", "text": "TDS, disallowances and related-party data."},
        {"name": "Report", "text": "Audit and furnish Form 26, then file the return."}]})]

for p in PAGES:
    html = page(slug=p["slug"], title=p["title"], description=p["desc"], keywords=p["keywords"], hero_kicker=p["kicker"],
                hero_title_html=f'{p["title"]}, <em>{p["em"]}</em>', hero_lead=p["lead"], sections=p["sections"], faqs=p["faqs"],
                related=[(h, "Related", t) for h, t in p["related"]], cta_headline=p["cta_h"], cta_body=p["cta_b"], howto=p["howto"])
    write_page(p["slug"], html)
print("Batch TF complete")
