# -*- coding: utf-8 -*-
"""Batch YV (6 Dec 2026): CTC breakup and salary structure 2026 - demand sweep ac358 (6 Dec) found 'ctc breakup', '... format in excel', '... meaning',
'... calculator india', '... letter' in all 7 markets; site had labour-code, perquisite and payroll pages but no CTC breakup page.
Verified (2+ sources + site pages): four labour codes in force from 21 November 2025, rules phased by state (site labour code page; Business Today;
Lawsikho); Code on Wages - basic plus DA should be at least half of total remuneration, with allowances above 50% added back to wages, which raises
PF, gratuity and NPS bases and can lower take-home pay while CTC stays the same (Business Today; Zee Business; Angel One; Lawsikho) - one view says
the 50% intent is not fully written into the law - attributed; state-level implementation varies (Lawsikho; Business Today); income tax: new regime
standard deduction INR 75,000, HRA exemption only in the old regime, employer NPS contribution within limits deductible (site salary / budget pages)
- percentages beyond site pages NOT restated; perquisite limits per site perquisite page. EPF statutory details per site payroll pages - wage
ceiling NOT restated. No fees."""
import advisory_lib as A
from advisory_lib import ul, table, call_box, sources
from build_lib import page, write_page

A.UPDATED = "Last updated: 6 December 2026."
SLUG = "ctc-breakup-salary-structure-india-2026-new-labour-codes-50-percent-wages-rule-basic-hra-pf-gratuity-take-home-new-tax-regime"

P = {
    "labour": "labour-code-compliance-checklist-for-employers-india-2026-four-labour-codes-50-percent-wages-appointment-letter-fixed-term-gratuity-central-state-rules.html",
    "perq": "perquisite-limits-income-tax-rules-2026-meal-vouchers-200-gifts-15000-company-car-5000-7000-chauffeur-3000-salary-structure.html",
    "payroll": "payroll-outsourcing-services-india-tds-salary-form-138-pf-esi-professional-tax-payslips-foreign-subsidiary-2026.html",
    "grat": "gratuity-calculator-new-labour-codes-2026.html",
    "high": "how-to-save-tax-on-high-salary-india-fy-2026-27-above-15-20-30-50-lakh-1-crore-new-regime-employer-nps-14-percent-surcharge-old-regime.html",
}
def L(k, t):
    return f'<a href="{P[k]}">{t}</a>'

C = ("WhatsApp +91 78018 87130 or email info@bharatquantumprospera.com with your headcount, states, current salary components and whether "
     "employees mostly use the new or old tax regime. Or book a call directly.")
PAGES = [dict(
    slug=SLUG,
    title="CTC Breakup and Salary Structure in India (2026): Components, the Labour Code 50% Wages Rule, PF and Gratuity Impact, Take-Home Pay, and Tax Under the New Regime",
    em="the same CTC can mean very different take-home pay - the split matters for law, tax and morale.",
    kicker="/ Employers, HR and founders setting salaries; employees reading an offer letter &middot; Payroll &middot; Updated 2026-12-06",
    lead=("<strong>Cost to company (CTC) is everything an employer spends on an employee in a year - basic pay, allowances such as HRA, bonuses, and employer contributions like PF and gratuity - so take-home pay is always lower than CTC. "
          "Since the labour codes came into force on 21 November 2025, the Code on Wages pushes basic pay plus DA to at least half of total remuneration, with allowances above 50% added back to wages; that raises PF, gratuity and NPS bases and can trim monthly take-home pay while CTC stays the same (one view holds the 50% test is not fully written into the law, and state rules are phased). "
          "On tax, the new regime gives a INR 75,000 standard deduction but no HRA exemption, so structures built for the old regime often need rethinking.</strong>"),
    sections=[
        ("/ What sits inside a CTC", "Typical components and what changes.",
         table(["Component", "Notes"], [
             ["Basic pay (+ DA)", "Labour codes push this to at least half of total remuneration"],
             ["HRA", "Tax exemption only in the old regime"],
             ["Special / other allowances", "Above 50% of remuneration, the excess counts as wages for PF and gratuity"],
             ["Employer PF", "Part of CTC; base rises if wages rise"],
             ["Gratuity", "Calculated on wages; often shown in CTC"],
             ["Bonus / variable pay", "Paid on performance or statute; taxed when paid"],
             ["Perquisites (meal cards, car, gifts)", "Valued under the income-tax rules"],
             ["Employer NPS", "Can be tax-efficient within limits"]])
         + ul("<strong>Labour code details:</strong> see " + L("labour", "labour code compliance checklist") + ".",
              "<strong>Perquisite values:</strong> see " + L("perq", "perquisite limits under the 2026 rules") + ".",
              "<strong>Gratuity:</strong> see " + L("grat", "gratuity calculator under the new labour codes") + ".")),
        ("/ Designing a compliant, tax-sensible structure", "Practical points for employers and employees.",
         ul("<strong>Check the 50% test:</strong> compare basic plus DA with total remuneration and model the PF and gratuity effect.",
            "<strong>Plan for the regime employees choose:</strong> HRA and some allowances help only under the old regime.",
            "<strong>Show CTC and take-home clearly:</strong> offer letters should separate cash pay from employer contributions.",
            "<strong>Use tax-efficient elements within limits:</strong> employer NPS, perquisites valued under the rules - see " + L("high", "saving tax on a high salary") + ".",
            "<strong>Watch state rules:</strong> professional tax and labour code state rules differ by location.",
            "<strong>Run payroll properly:</strong> TDS, PF, ESI and professional tax - see " + L("payroll", "payroll services and compliance") + ".")
         + call_box("salary structures", ["CTC redesign under the labour codes",
                                          "New vs old regime salary planning",
                                          "PF, ESI, gratuity and bonus compliance",
                                          "Offer letter and payslip formats",
                                          "Monthly payroll and TDS"],
                    "Headcount, states, current components.")
         + sources("Code on Wages 2019 and the other labour codes (in force 21 November 2025); Business Today; Zee Business; Angel One; Lawsikho; Income-tax Act 2025 and Rules 2026 (standard deduction, perquisites); site guides on labour codes, perquisites and payroll.")),
    ],
    faqs=[("What is a CTC breakup?", "The split of cost to company into basic pay, allowances, bonuses and employer contributions such as PF and gratuity; take-home pay is CTC minus employer contributions, deductions and tax."),
          ("Does the new labour code change my CTC breakup?", "It pushes basic pay plus DA to at least half of total remuneration, with excess allowances added back to wages; that can raise PF and gratuity and lower take-home pay while CTC stays the same."),
          ("Is the 50% wages rule definitely law?", "Most coverage treats it as part of the Code on Wages; one view says the intent is not fully written into the law, and state rules are phased - check your state."),
          ("Is HRA useful under the new tax regime?", "No - HRA exemption is available only under the old regime; the new regime gives a INR 75,000 standard deduction instead."),
          ("Why is take-home pay lower than CTC?", "Because CTC includes employer PF, gratuity and other employer costs, and salary is further reduced by employee PF, professional tax and TDS."),
          ("What should I send to start?", "WhatsApp +91 78018 87130 or email info@bharatquantumprospera.com with headcount, states and current components. Or book a call directly.")],
    related=[(P["labour"], "Labour code compliance checklist"),
             (P["perq"], "Perquisite limits 2026"),
             (P["grat"], "Gratuity calculator"),
             (P["payroll"], "Payroll services and compliance")],
    cta_h="Restructuring salaries for 2026?", cta_b=C,
    keywords="ctc breakup, ctc breakup format, ctc breakup calculator india, salary structure india 2026, new labour code 50 percent wages rule, basic salary 50 percent of ctc, ctc vs take home salary, salary structure new tax regime, hra new regime, pf gratuity impact labour code",
    desc="CTC breakup and salary structure in India (2026): components (basic, HRA, allowances, employer PF, gratuity); labour codes from 21 November 2025 push basic plus DA to at least half of remuneration, raising PF and gratuity; new regime INR 75,000 standard deduction, no HRA exemption.",
    howto={"name": "How to build a CTC breakup in 2026", "description": "Wages, contributions, tax, document.", "steps": [
        {"name": "Wages", "text": "Set basic plus DA at or above half of total remuneration."},
        {"name": "Contributions", "text": "Compute employer PF and gratuity on the resulting wages."},
        {"name": "Tax", "text": "Model take-home pay under the regime the employee is likely to choose."},
        {"name": "Document", "text": "Show CTC, gross and take-home clearly in the offer letter and payslip."}]})]

for p in PAGES:
    html = page(slug=p["slug"], title=p["title"], description=p["desc"], keywords=p["keywords"], hero_kicker=p["kicker"],
                hero_title_html=f'{p["title"]}, <em>{p["em"]}</em>', hero_lead=p["lead"], sections=p["sections"], faqs=p["faqs"],
                related=[(h, "Related", t) for h, t in p["related"]], cta_headline=p["cta_h"], cta_body=p["cta_b"], howto=p["howto"])
    write_page(p["slug"], html)
print("Batch YV complete")
