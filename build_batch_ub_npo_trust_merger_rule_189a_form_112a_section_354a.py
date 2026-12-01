# -*- coding: utf-8 -*-
"""Batch UB (1 Dec 2026): Merger of registered non-profit organisations (trusts, societies, section 8 companies) under the Income-tax Act,
2025 - section 354A, rule 189A and Form 112A. Verified from 2+ sources (Income Tax Department section 354A text; Taxscan; India Briefing;
LiveLaw; CAclubindia; StaffNews; SCC Online; corpseed; calcguru; a2ztaxcorp notification PDF): the Income-tax (Eighth Amendment) Rules, 2026
(Notification No. 139/2026, G.S.R. 961(E)) insert rule 189A and Form 112A into the Income-tax Rules, 2026, made under section 533 read with
sections 352(4) and 354A; under section 354A, where a registered non-profit organisation merges with another registered non-profit
organisation having the same or similar objects and prescribed conditions are met, section 352 (tax on accreted income) does not apply; a
regularly registered organisation cannot merge with a provisionally registered one (or vice versa); objects of the merged organisation cannot be
amended for five years from the end of the financial year of merger; Form 112A is the intimation of merger to the jurisdictional Principal
Commissioner or Commissioner. Notification date (30 October vs 3 November 2026) and the Form 112A time limit (one source: one month after the
merger month) are attributed. No fees; no amounts."""
import advisory_lib as A
from advisory_lib import ul, table, call_box, sources
from build_lib import page, write_page

A.UPDATED = "Last updated: 1 December 2026."
SLUG = "trust-ngo-merger-income-tax-act-2025-section-354a-rule-189a-form-112a-accreted-income-section-352-same-objects-2026"

P = {
    "reg": "trust-registration-12ab-section-332-80g-ngo-provisional-regular-renewal-form-104-105-2026.html",
    "aud": "ngo-trust-audit-india-form-10b-10bb-applicability-5-crore-foreign-contribution-due-date-itr-7-85-percent-application-form-10-9a-2026.html",
    "fcra": "fcra-registration-ngo-fc-4-annual-return-31-december-sbi-new-delhi-account-20-percent-admin-renewal-2026.html",
    "sec8": "section-8-company-registration-india-non-profit-licence-12a-80g-csr-1-compliance-2026.html",
    "80g": "section-80g-donation-deduction-now-section-133-income-tax-act-2025-new-regime-not-allowed-cash-2000-limit-50-100-percent-form-10be-2026.html",
    "ita": "income-tax-act-2025-guides-hub-what-changed-old-vs-new-sections-tds-393-itr-u-263-faceless-273-appeals-356-357-362-interest-423-2026.html",
}
def L(k, t):
    return f'<a href="{P[k]}">{t}</a>'

C = ("WhatsApp +91 78018 87130 or email info@bharatquantumprospera.com with both organisations' registration certificates, their objects "
     "clauses, the proposed merger scheme and recent audited accounts. Or book a call directly.")
PAGES = [dict(
    slug=SLUG,
    title="Merger of Trusts and NGOs under the Income-tax Act 2025: Section 354A, Rule 189A and Form 112A - When the Accreted Income Tax Does Not Apply",
    em="two charities can now combine without triggering the exit tax - if the conditions are met.",
    kicker="/ Trusts, societies, section 8 companies and their trustees &middot; Income tax &middot; Updated 2026-12-01",
    lead=("<strong>The CBDT has notified rule 189A and Form 112A (Income-tax (Eighth Amendment) Rules, 2026) setting out how registered non-profit organisations can merge under section 354A of the Income-tax Act, 2025. "
          "If a registered organisation merges with another registered organisation that has the same or similar objects and the conditions are met, the tax on accreted income under section 352 does not apply. "
          "A regularly registered organisation cannot merge with a provisionally registered one, the merged entity cannot change its objects for five years, and the merger is reported to the tax authority in Form 112A.</strong>"),
    sections=[
        ("/ The rules at a glance", "What applies.",
         table(["Point", "Position (as reported)"], [
             ["Law", "Section 354A, Income-tax Act 2025"],
             ["Rule and form", "Rule 189A and Form 112A, Income-tax Rules 2026"],
             ["Notification", "Income-tax (Eighth Amendment) Rules 2026 - No. 139/2026, G.S.R. 961(E)"],
             ["Effect", "Accreted income tax under section 352 does not apply if conditions are met"],
             ["Objects", "Same or similar objects required"],
             ["Registration type", "Regular cannot merge with provisional, or vice versa"],
             ["Lock-in", "No change of objects for five years from the end of the merger year"],
             ["Reporting", "Form 112A to the jurisdictional Principal Commissioner or Commissioner"]])
         + ul("<strong>Dates differ:</strong> sources give the notification date as 30 October or 3 November 2026.",
              "<strong>Form 112A timing:</strong> one source states one month after the month of merger - confirm against the rule text.",
              "<strong>Registration basics:</strong> see " + L("reg", "trust registration and renewal") + ".")),
        ("/ Planning a merger", "Practical steps.",
         ul("<strong>Compare objects:</strong> both organisations must share the same or similar objects.",
            "<strong>Check registration status:</strong> both must be on the same footing - regular or provisional.",
            "<strong>Legal route:</strong> the merger must also be valid under trust, society or company law.",
            "<strong>Accounts and audit:</strong> bring both organisations' audits up to date - see " + L("aud", "NGO audit") + ".",
            "<strong>Foreign contribution:</strong> FCRA approvals need separate handling - see " + L("fcra", "FCRA") + ".",
            "<strong>Donor certificates:</strong> plan continuity of 80G status - see " + L("80g", "donation deduction") + ".")
         + call_box("a trust or NGO merger", ["Eligibility under section 354A",
                                              "Rule 189A conditions review",
                                              "Form 112A intimation",
                                              "Registration and 80G continuity",
                                              "Audit and returns of both entities"],
                    "Registration certificates, objects, scheme, accounts.")
         + sources("Income-tax Act, 2025 sections 352, 354A and 533; Income-tax Rules, 2026 rule 189A and Form 112A (Notification No. 139/2026, G.S.R. 961(E)); Income Tax Department section 354A text; Taxscan, India Briefing, LiveLaw, CAclubindia, StaffNews, SCC Online, corpseed, calcguru.")),
    ],
    faqs=[("Can two registered trusts merge without tax on accreted income?", "Yes, under section 354A, if they have the same or similar objects and meet the rule 189A conditions."),
          ("Which form reports an NGO merger?", "Form 112A, filed with the jurisdictional Principal Commissioner or Commissioner."),
          ("Can a provisionally registered trust merge with a regularly registered one?", "No. Rule 189A bars mergers between regular and provisional registrations."),
          ("Can the merged organisation change its objects?", "Not for five years from the end of the financial year of the merger."),
          ("When was rule 189A notified?", "Through the Income-tax (Eighth Amendment) Rules, 2026; sources give 30 October or 3 November 2026."),
          ("What should I send to start?", "WhatsApp +91 78018 87130 or email info@bharatquantumprospera.com with both registration certificates and the merger plan. Or book a call directly.")],
    related=[(P["reg"], "Trust registration and renewal"),
             (P["aud"], "NGO and trust audit"),
             (P["sec8"], "Section 8 company"),
             (P["ita"], "Income-tax Act 2025 guides hub")],
    cta_h="Planning to merge two charities?", cta_b=C,
    keywords="trust merger income tax, ngo merger india 2026, section 354a income tax act 2025, rule 189a, form 112a, accreted income section 352, merger of registered non-profit organisations, charitable trust merger tax, society merger income tax, cbdt npo merger rules",
    desc="Merger of trusts and NGOs under the Income-tax Act 2025: section 354A, rule 189A and Form 112A (Notification 139/2026) - accreted income tax under section 352 not applied if same or similar objects and conditions met; no regular-provisional mergers; five-year objects lock-in; Form 112A intimation.",
    howto={"name": "How to merge two registered non-profit organisations", "description": "Check, plan, merge, report.", "steps": [
        {"name": "Check eligibility", "text": "Same or similar objects; same registration footing."},
        {"name": "Plan", "text": "Legal route under trust, society or company law."},
        {"name": "Merge", "text": "Complete the merger and keep objects unchanged."},
        {"name": "Report", "text": "File Form 112A with the tax authority."}]})]

for p in PAGES:
    html = page(slug=p["slug"], title=p["title"], description=p["desc"], keywords=p["keywords"], hero_kicker=p["kicker"],
                hero_title_html=f'{p["title"]}, <em>{p["em"]}</em>', hero_lead=p["lead"], sections=p["sections"], faqs=p["faqs"],
                related=[(h, "Related", t) for h, t in p["related"]], cta_headline=p["cta_h"], cta_body=p["cta_b"], howto=p["howto"])
    write_page(p["slug"], html)
print("Batch UB complete")
