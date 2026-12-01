# -*- coding: utf-8 -*-
"""Batch UW (1 Dec 2026): Leave travel allowance (LTA) under the Income-tax Act, 2025. Verified from 2+ sources: exemption now in section 11
read with Schedule III (serial number 8), corresponding to old section 10(5), with rule 278 of the Income-tax Rules, 2026 (taxmann; Business
Today on draft rule; taxguru); two journeys in a block of four calendar years, current block 1 January 2026 to 31 December 2029 (taxmann;
fibe / tax2win; ClearTax); not available in the new tax regime (Business Today 28 May 2025; Deccan Herald; Angel One); exemption covers travel
cost within India, not hotel or food (ClearTax; BankBazaar; Motilal Oswal) - stated as commonly described; carry-forward of one unused journey
under the 1961 rules - NOT asserted for the new Act (not confirmed). Older pages listing 2022-2025 as the current block are outdated. No fees."""
import advisory_lib as A
from advisory_lib import ul, table, call_box, sources
from build_lib import page, write_page

A.UPDATED = "Last updated: 1 December 2026."
SLUG = "lta-leave-travel-allowance-exemption-2026-income-tax-act-2025-schedule-iii-rule-278-block-2026-2029-two-journeys-old-regime-only"

P = {
    "f124": "form-124-old-form-12bb-investment-declaration-employer-hra-landlord-details-lta-home-loan-80c-proof-submission-tax-year-2026-27.html",
    "allw": "salary-allowances-income-tax-rules-2026-children-education-3000-hostel-9000-per-child-interest-free-loan-2-lakh-perquisite-hra-metro.html",
    "perq": "perquisite-limits-income-tax-rules-2026-meal-vouchers-200-gifts-15000-company-car-5000-7000-chauffeur-3000-salary-structure.html",
    "hra": "hra-exemption-2026-formula-calculation-8-metro-cities-50-percent-new-regime-section-10-13a.html",
    "sal": "salaried-employee-tax-hub-india-2026-form-130-tds-section-392-form-124-hra-home-loan-80c-80d-80e-80g-esop-employer-nps-new-vs-old-regime.html",
}
def L(k, t):
    return f'<a href="{P[k]}">{t}</a>'

C = ("WhatsApp +91 78018 87130 or email info@bharatquantumprospera.com with your salary structure, travel tickets and the LTA claims made "
     "in recent years. Or book a call directly.")
PAGES = [dict(
    slug=SLUG,
    title="LTA (Leave Travel Allowance) Exemption in 2026: Income-tax Act 2025 Schedule III and Rule 278, Block 2026-2029, Two Journeys and Old Regime Only",
    em="a new four-year block started on 1 January 2026.",
    kicker="/ Salaried employees and payroll teams &middot; Income tax &middot; Updated 2026-12-01",
    lead=("<strong>Leave travel allowance remains exempt under the Income-tax Act, 2025, now through section 11 read with Schedule III (serial number 8) and rule 278 of the Income-tax Rules, 2026 - the successor to old section 10(5). "
          "You can claim it for two journeys in a block of four calendar years, and the current block runs from 1 January 2026 to 31 December 2029. "
          "The exemption covers travel within India and is available only in the old tax regime.</strong>"),
    sections=[
        ("/ The rules at a glance", "What applies (as reported).",
         table(["Point", "Position"], [
             ["Law", "Section 11 with Schedule III (Sl. 8), Income-tax Act 2025; rule 278, Income-tax Rules 2026"],
             ["Old reference", "Section 10(5), Income-tax Act 1961"],
             ["Journeys", "Two in a block of four calendar years"],
             ["Current block", "1 January 2026 to 31 December 2029"],
             ["What is covered", "Travel cost within India (not hotel or food, as commonly described)"],
             ["Regime", "Old regime only - fully taxable in the new regime"]])
         + ul("<strong>Outdated pages:</strong> many guides still show 2022-2025 as the current block - it ended on 31 December 2025.",
              "<strong>Carry-forward:</strong> the old rules allowed one unused journey to be carried to the next block - confirm the position under rule 278.",
              "<strong>Declare to employer:</strong> submit tickets with " + L("f124", "Form 124") + ".")),
        ("/ Claiming correctly", "Practical points.",
         ul("<strong>Keep tickets:</strong> travel proof is needed for the employer to exempt LTA in payroll.",
            "<strong>Plan the block:</strong> two journeys between 2026 and 2029.",
            "<strong>Compare regimes:</strong> LTA, HRA and other exemptions only help in the old regime - see " + L("hra", "HRA") + ".",
            "<strong>Other 2026 changes:</strong> see " + L("allw", "allowance limits") + " and " + L("perq", "perquisite limits") + ".",
            "<strong>Bigger picture:</strong> see the " + L("sal", "salaried employee tax hub") + ".",
            "<strong>Check older guides:</strong> rules and block years quoted before 2026 may be out of date.")
         + call_box("LTA claims", ["LTA eligibility check",
                                   "Block-year planning",
                                   "Old vs new regime comparison",
                                   "Form 124 review",
                                   "Return filing"],
                    "Salary structure, tickets, past LTA claims.")
         + sources("Income-tax Act, 2025 section 11 and Schedule III; Income-tax Rules, 2026 rule 278; Income-tax Act, 1961 section 10(5); taxmann, Business Today, taxguru, ClearTax, BankBazaar, Motilal Oswal, Deccan Herald, Angel One, fibe, tax2win.")),
    ],
    faqs=[("Is LTA exempt under the Income-tax Act 2025?", "Yes, through section 11 read with Schedule III (serial number 8) and rule 278, in the old regime."),
          ("What is the current LTA block?", "1 January 2026 to 31 December 2029."),
          ("How many journeys can I claim LTA for?", "Two journeys in each block of four calendar years."),
          ("Can I claim LTA in the new tax regime?", "No. LTA is fully taxable in the new regime."),
          ("Does LTA cover hotel and food costs?", "No, it covers travel cost within India, as commonly described."),
          ("What should I send to start?", "WhatsApp +91 78018 87130 or email info@bharatquantumprospera.com with your salary structure and tickets. Or book a call directly.")],
    related=[(P["f124"], "Form 124 declarations"),
             (P["allw"], "Salary allowance limits 2026"),
             (P["hra"], "HRA exemption guide"),
             (P["sal"], "Salaried employee tax hub")],
    cta_h="Planning your LTA claims?", cta_b=C,
    keywords="lta exemption 2026, leave travel allowance income tax act 2025, lta block 2026-2029, lta schedule iii rule 278, lta two journeys four years, lta new tax regime, lta section 10(5) new section, leave travel concession rules 2026, lta claim tickets, lta old regime only",
    desc="LTA exemption in 2026: now under section 11 read with Schedule III (Sl. 8) of the Income-tax Act 2025 and rule 278 of the 2026 Rules (old section 10(5)); two journeys in the block 1 January 2026 to 31 December 2029; travel within India; old regime only.",
    howto={"name": "How to claim LTA", "description": "Plan, travel, submit, file.", "steps": [
        {"name": "Plan", "text": "Use two journeys within the 2026-2029 block."},
        {"name": "Travel", "text": "Keep tickets for travel within India."},
        {"name": "Submit", "text": "Give proof to your employer with Form 124."},
        {"name": "File", "text": "Confirm the exemption in your return under the old regime."}]})]

for p in PAGES:
    html = page(slug=p["slug"], title=p["title"], description=p["desc"], keywords=p["keywords"], hero_kicker=p["kicker"],
                hero_title_html=f'{p["title"]}, <em>{p["em"]}</em>', hero_lead=p["lead"], sections=p["sections"], faqs=p["faqs"],
                related=[(h, "Related", t) for h, t in p["related"]], cta_headline=p["cta_h"], cta_body=p["cta_b"], howto=p["howto"])
    write_page(p["slug"], html)
print("Batch UW complete")
