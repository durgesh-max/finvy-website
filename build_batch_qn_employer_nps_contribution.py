# -*- coding: utf-8 -*-
"""Batch QN (30 Nov 2026): Employer contribution to NPS in India - tax deduction for employees and employers - an employee can deduct the
employer's NPS contribution up to 14% of salary (basic plus dearness allowance) in the new regime; in the old regime the limit is 14%
for government employees and 10% for private-sector employees (old section 80CCD(2) - sources differ slightly on the old-regime private
limit after 2024; majority 10%); the deduction is available in both regimes, unlike the employee's own NPS contribution (80CCD(1) within
the 80C cap and the additional 50,000 under 80CCD(1B), old regime only); aggregate employer contribution to EPF, NPS and superannuation
above 7.5 lakh a year is a taxable perquisite with related accretions; the employer deducts its contribution as a business expense within
the prescribed percentage of salary (old section 36(1)(iva)); corporate NPS lets employers restructure CTC; from Tax Year 2026-27 the
employee deduction continues under new section numbers of the Income-tax Act, 2025 (one source cites section 124 - not asserted) with
limits unchanged per sources; withdrawal and annuity rules were revised by PFRDA (larger lump sum reported) - see the NPS for NRI page;
tax on exit not restated.
Demand: sweep ac326 (30 Nov 2026), all 7 markets: 'nps employer contribution percentage', 'nps employer contribution calculator', 'nps
employer contribution section' (coverage 0.50). Site mentions employer NPS on high salary and bonus pages and covers NPS for NRIs and
superannuation, but has no dedicated employer NPS page. HR / payroll teams and salaried employees need it. User steer 26 Nov 2026.
Facts (verified by web search 30 Nov 2026 - Protean (NSDL) articles on corporate NPS and the tax regime 2026, Business Today (June 2026)
on employer NPS and tax-free income, Value Research on employer NPS in the new regime, Tribune and Lokmat Times on NPS tax under the new
regime, Policybazaar, 5paisa Finschool, Tata Capital, Sahi on NPS rules 2026). No prices or fees; no portal menu paths.
advisory_lib.contact() is not used."""
import advisory_lib as A
from advisory_lib import ul, table, call_box, sources
from build_lib import page, write_page

A.UPDATED = "Last updated: 30 November 2026."
SLUG = "employer-contribution-to-nps-tax-deduction-india-14-percent-new-regime-10-percent-old-regime-80ccd-2-7-5-lakh-limit-corporate-nps-2026"

C = ("WhatsApp +91 78018 87130 or email info@bharatquantumprospera.com with your salary structure (basic, DA, CTC), whether your employer "
     "offers corporate NPS, current employer contributions to EPF, NPS and superannuation, the regime you use, and your own NPS "
     "contributions. Employers can share the payroll structure. Or book a call directly.")
PAGES = [dict(
    slug=SLUG,
    title="Employer Contribution to NPS in India (2026): 14% Deduction in the New Regime, 10% in the Old Regime, the 7.5 Lakh Limit and Corporate NPS",
    em="one of the few deductions the new regime keeps.",
    kicker="/ Salaried employees, HR and payroll teams, employers &middot; NPS tax &middot; Updated 2026-11-30",
    lead=("<strong>An employee can deduct the employer's NPS contribution up to 14% of basic plus dearness allowance in the new regime - one of the few deductions that regime allows. "
          "In the old regime the limit is 14% for government employees and 10% for the private sector. "
          "Employer contributions to EPF, NPS and superannuation together above 7.5 lakh a year are taxable, and the employer deducts its contribution as a business expense within the prescribed limit.</strong>"),
    sections=[
        ("/ The limits", "Employee and employer side.",
         table(["Point", "Position"], [
             ["Employee deduction - new regime", "Employer's NPS contribution up to 14% of basic + DA"],
             ["Employee deduction - old regime", "14% for government employees; 10% for private-sector employees"],
             ["Employee's own NPS contribution", "Within the 80C cap plus an additional 50,000 - old regime only"],
             ["Aggregate cap on employer contributions", "EPF + NPS + superannuation above 7.5 lakh a year taxable as perquisite"],
             ["Employer's own deduction", "Contribution deductible as business expense within the prescribed percentage of salary"],
             ["From Tax Year 2026-27", "Continues under new section numbers of the Income-tax Act, 2025 with limits unchanged per sources"]])
         + ul("<strong>Salary for the limit:</strong> the percentage is applied to basic pay plus dearness allowance, not total CTC.",
              "<strong>Withdrawal rules:</strong> PFRDA has revised exit and lump-sum rules - see the NPS for NRI page and check the current position before planning exit.")),
        ("/ Practical points", "For employees and employers.",
         ul("<strong>Restructure CTC:</strong> employees in the new regime can ask for part of CTC as employer NPS contribution - the saving rises with the slab.",
            "<strong>Watch the 7.5 lakh cap:</strong> high earners with large EPF and superannuation contributions can cross it - excess and accretions become taxable.",
            "<strong>Employers:</strong> corporate NPS needs registration through a point of presence and payroll set-up; contributions should be timely and correctly reported in Form 16 (now Form 130).",
            "<strong>Compare with VPF:</strong> VPF interest above limits is taxable; NPS has market-linked returns and lock-in - weigh both.",
            "<strong>Old regime users:</strong> the additional 50,000 for own contribution and the employer contribution can both be used.",
            "<strong>Exit planning:</strong> tax on lump sum and annuity depends on the current rules - plan close to retirement.")
         + call_box("Employer NPS help", ["CTC restructuring with employer NPS",
                                          "7.5 lakh cap check",
                                          "Corporate NPS set-up for employers",
                                          "Regime comparison",
                                          "Exit and withdrawal tax planning"],
                    "Salary structure, corporate NPS, contributions, regime.")
         + sources("Income-tax Act, 1961 and Income-tax Act, 2025; Protean articles on corporate NPS and the 2026 tax regime; Business Today (June 2026), Value Research, Tribune, Lokmat Times, Policybazaar, 5paisa, Tata Capital and Sahi notes; site high salary tax, superannuation, NPS for NRI and EPF interest pages.")),
    ],
    faqs=[("What is the employer contribution limit for NPS deduction?", "Up to 14% of basic plus DA in the new regime. In the old regime, 14% for government employees and 10% for private-sector employees."),
          ("Is employer NPS contribution allowed in the new tax regime?", "Yes. The deduction for the employer's NPS contribution is available in the new regime, up to 14% of basic plus DA."),
          ("Under which section is employer NPS contribution deductible?", "Old section 80CCD(2) for the employee; from Tax Year 2026-27 it continues under the Income-tax Act, 2025 with a new section number. The employer deducts its contribution as a business expense within the prescribed limit."),
          ("Is there a limit on total employer contributions?", "Yes. Employer contributions to EPF, NPS and superannuation together above 7.5 lakh a year are taxable as a perquisite, with related accretions."),
          ("Can I claim the extra 50,000 NPS deduction in the new regime?", "No. The additional 50,000 for your own NPS contribution is available only in the old regime."),
          ("What should I send to start?", "WhatsApp +91 78018 87130 or email info@bharatquantumprospera.com with your salary structure, corporate NPS details, contributions and regime. Or book a call directly.")],
    related=[("how-to-save-tax-on-high-salary-india-fy-2026-27-above-15-20-30-50-lakh-1-crore-new-regime-employer-nps-14-percent-surcharge-old-regime.html", "Save tax on a high salary"),
             ("superannuation-fund-tax-india-withdrawal-taxability-section-10-13-commutation-transfer-to-nps-7-5-lakh-limit-2026.html", "Superannuation fund tax"),
             ("nps-for-nri-oci-account-opening-nre-nro-tax-deduction-80-percent-lump-sum-exit-2026.html", "NPS for NRIs and exit rules"),
             ("is-epf-interest-taxable-india-contribution-above-2-5-lakh-rule-9d-taxable-account-interest-after-leaving-job-withdrawal-before-5-years-2026.html", "Is EPF interest taxable")],
    cta_h="Structuring salary with NPS?", cta_b=C,
    keywords="nps employer contribution percentage, nps employer contribution section, nps employer contribution calculator, employer nps 14 percent new regime, 80ccd(2), employer nps old regime 10 percent, 7.5 lakh employer contribution limit, corporate nps tax benefit, employer nps deduction 36(1)(iva), nps new tax regime",
    desc="Employer contribution to NPS: employee deduction up to 14% of basic + DA in the new regime, 10% (private) / 14% (government) in the old; aggregate employer EPF + NPS + superannuation above 7.5 lakh taxable; employer business deduction; corporate NPS; own contribution deductions old regime only.",
    howto={"name": "How to use employer NPS for tax", "description": "Check, restructure, cap, report.", "steps": [
        {"name": "Check eligibility", "text": "Employer offers corporate NPS; note basic + DA."},
        {"name": "Restructure CTC", "text": "Route part of CTC as employer NPS within 14% (new regime) or the old-regime limit."},
        {"name": "Watch the 7.5 lakh cap", "text": "Add EPF, NPS and superannuation employer contributions."},
        {"name": "Report correctly", "text": "Ensure Form 130 shows the contribution and claim the deduction."}]})]

for p in PAGES:
    html = page(slug=p["slug"], title=p["title"], description=p["desc"], keywords=p["keywords"], hero_kicker=p["kicker"],
                hero_title_html=f'{p["title"]}, <em>{p["em"]}</em>', hero_lead=p["lead"], sections=p["sections"], faqs=p["faqs"],
                related=[(h, "Related", t) for h, t in p["related"]], cta_headline=p["cta_h"], cta_body=p["cta_b"], howto=p["howto"])
    write_page(p["slug"], html)
print("Batch QN complete")
