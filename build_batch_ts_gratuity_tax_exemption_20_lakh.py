# -*- coding: utf-8 -*-
"""Batch TS (1 Dec 2026): Gratuity tax exemption in India. Verified from 2+ sources (Income Tax Department tutorial on taxability of
retirement benefits and retirement-benefits page; Motilal Oswal; taxguru; Aditya Birla Sun Life; taxclue): government employees - gratuity
fully exempt; employees covered by the Payment of Gratuity Act - exempt up to the least of actual gratuity, 15 days' salary for each completed
year (last drawn salary x 15/26 x years) and INR 20 lakh; employees not covered - least of actual gratuity, half a month's average salary for
each completed year and INR 20 lakh; the INR 20 lakh limit is a lifetime aggregate across employers; gratuity received while in service is
taxable. Where the exemption sits in the Income-tax Act, 2025 is reported differently (section 19 table vs Schedule II) - stated as unsettled,
attributed. Date of the 20 lakh limit not stated (sources differ). No fees; no amounts beyond the statutory limit."""
import advisory_lib as A
from advisory_lib import ul, table, call_box, sources
from build_lib import page, write_page

A.UPDATED = "Last updated: 1 December 2026."
SLUG = "gratuity-tax-exemption-india-2026-20-lakh-limit-section-10-10-government-private-employees-formula-lifetime-cap-income-tax-act-2025"

P = {
    "calc": "gratuity-calculator-new-labour-codes-2026.html",
    "le": "leave-encashment-tax-exemption-section-10-10aa-25-lakh-new-regime-retirement-resignation-2026.html",
    "vrs": "vrs-compensation-tax-india-5-lakh-exemption-section-10-10c-commuted-pension-gratuity-retirement-benefits-2026.html",
    "pen": "is-income-tax-applicable-on-pension-india-2026-standard-deduction-commuted-pension-exemption-family-pension-senior-citizen-75-no-itr.html",
    "prov": "gratuity-provision-disallowed-under-which-section-40a-7-43b-leave-encashment-provision-43b-f-exide-supreme-court-approved-gratuity-fund-2026.html",
    "fnf": "full-and-final-settlement-two-working-days-code-on-wages-2026-resignation-dismissal-retrenchment-section-17-employer-exit-policy.html",
}
def L(k, t):
    return f'<a href="{P[k]}">{t}</a>'

C = ("WhatsApp +91 78018 87130 or email info@bharatquantumprospera.com with your gratuity statement, years of service, last drawn salary, "
     "any earlier gratuity exemption claimed, and whether you are a government employee. Or book a call directly.")
PAGES = [dict(
    slug=SLUG,
    title="Gratuity Tax Exemption in India (2026): The INR 20 Lakh Limit, Government vs Private Employees, the Formula, Lifetime Cap and the Income-tax Act 2025",
    em="fully tax-free for government staff - capped and formula-based for everyone else.",
    kicker="/ Salaried employees, retirees, resigning staff and employers &middot; Income tax &middot; Updated 2026-12-01",
    lead=("<strong>Gratuity received on retirement, resignation or termination is fully tax-exempt for government employees. "
          "For others, the exemption is the least of the actual gratuity, the formula amount and INR 20 lakh - with the formula depending on whether the employer is covered by the Payment of Gratuity Act. "
          "The INR 20 lakh limit applies across your whole career, not per employer, and gratuity received while still in service is taxable.</strong>"),
    sections=[
        ("/ Exemption at a glance", "Who gets what.",
         table(["Employee", "Exempt amount (least of)", "Note"], [
             ["Government employee", "Fully exempt", "No cap"],
             ["Covered by the Payment of Gratuity Act", "Actual gratuity; 15 days' salary per year (last drawn salary x 15/26 x years); INR 20 lakh", "Most private employers"],
             ["Not covered by the Act", "Actual gratuity; half a month's average salary per year; INR 20 lakh", "Average salary basis"],
             ["Gratuity received while in service", "Taxable", "Not an exemption case"]])
         + ul("<strong>Lifetime cap:</strong> exemption already claimed with earlier employers reduces what is left of the INR 20 lakh.",
              "<strong>2025 Act:</strong> sources describe the location of this exemption in the Income-tax Act, 2025 differently - check the current text before quoting a section.",
              "<strong>Compute it:</strong> use the " + L("calc", "gratuity calculator") + ".")),
        ("/ Planning around gratuity", "Practical points.",
         ul("<strong>Leave encashment:</strong> has its own exemption - see " + L("le", "leave encashment") + ".",
            "<strong>VRS:</strong> compensation is treated separately - see " + L("vrs", "VRS tax") + ".",
            "<strong>Pension:</strong> commuted and uncommuted pension rules - see " + L("pen", "pension tax") + ".",
            "<strong>Taxable excess:</strong> any gratuity above the exempt amount is taxed as salary; relief for arrears may help.",
            "<strong>Employers:</strong> provisions for gratuity are deductible only in specific cases - see " + L("prov", "gratuity provision") + ".",
            "<strong>Timing:</strong> exits under the labour codes have settlement timelines - see " + L("fnf", "full and final settlement") + ".")
         + call_box("gratuity and retirement tax", ["Exempt amount computation",
                                                    "Lifetime cap check",
                                                    "Retirement benefits planning",
                                                    "Salary arrears relief",
                                                    "Return filing on retirement"],
                    "Gratuity statement, service years, salary, earlier claims.")
         + sources("Income-tax Act, 1961 section 10(10); Income-tax Act, 2025 (location reported differently); Payment of Gratuity Act, 1972; Income Tax Department tutorial on taxability of retirement benefits; Motilal Oswal, taxguru, Aditya Birla Sun Life, taxclue.")),
    ],
    faqs=[("Is gratuity taxable in India?", "Gratuity on retirement or exit is exempt within limits: fully for government employees, and up to the least of actual gratuity, the formula amount and INR 20 lakh for others."),
          ("What is the gratuity tax exemption limit?", "INR 20 lakh for non-government employees, applied across the whole career."),
          ("What is the formula for employees covered by the Payment of Gratuity Act?", "Last drawn salary x 15/26 x completed years of service."),
          ("Is the INR 20 lakh limit per employer?", "No. It is a lifetime aggregate across employers."),
          ("Is gratuity received while in service exempt?", "No. Gratuity received while still in service is taxable."),
          ("What should I send to start?", "WhatsApp +91 78018 87130 or email info@bharatquantumprospera.com with your gratuity statement and service details. Or book a call directly.")],
    related=[(P["calc"], "Gratuity calculator"),
             (P["le"], "Leave encashment tax exemption"),
             (P["vrs"], "VRS compensation tax"),
             (P["pen"], "Is pension taxable?")],
    cta_h="Retiring or leaving your job?", cta_b=C,
    keywords="gratuity tax exemption, gratuity taxable or not, gratuity 20 lakh limit, section 10(10) gratuity, gratuity tax government employee, gratuity tax private employee, gratuity exemption formula, gratuity lifetime limit, gratuity income tax act 2025, gratuity tax calculation 2026",
    desc="Gratuity tax exemption in India: fully exempt for government employees; for others the least of actual gratuity, the formula amount (15/26 for Payment of Gratuity Act cover, half-month average otherwise) and INR 20 lakh; lifetime cap; in-service gratuity taxable; 2025 Act location unsettled.",
    howto={"name": "How to work out tax-free gratuity", "description": "Classify, compute, cap, report.", "steps": [
        {"name": "Classify", "text": "Government, covered or not covered by the Gratuity Act."},
        {"name": "Compute", "text": "Formula amount using last drawn or average salary."},
        {"name": "Apply the cap", "text": "INR 20 lakh less earlier exemptions claimed."},
        {"name": "Report", "text": "Exempt part and taxable excess in the return."}]})]

for p in PAGES:
    html = page(slug=p["slug"], title=p["title"], description=p["desc"], keywords=p["keywords"], hero_kicker=p["kicker"],
                hero_title_html=f'{p["title"]}, <em>{p["em"]}</em>', hero_lead=p["lead"], sections=p["sections"], faqs=p["faqs"],
                related=[(h, "Related", t) for h, t in p["related"]], cta_headline=p["cta_h"], cta_body=p["cta_b"], howto=p["howto"])
    write_page(p["slug"], html)
print("Batch TS complete")
