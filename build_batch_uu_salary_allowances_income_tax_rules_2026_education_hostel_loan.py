# -*- coding: utf-8 -*-
"""Batch UU (1 Dec 2026): Salary allowances raised by the Income-tax Rules, 2026 - children education, hostel, interest-free loans. Verified
from 2+ sources: Rules notified 20 March 2026, effective 1 April 2026 (EY; KPMG; Business Today 1 April 2026); children education allowance
exemption INR 3,000 per month per child, up to two children (earlier INR 100) (BDO; Business Today; ClearTax; greythr; scconline on draft);
hostel expenditure allowance INR 9,000 per month per child, up to two children (earlier INR 300) (BDO; Business Today; scconline); interest-free
or concessional loan perquisite threshold INR 2,00,000 (earlier INR 20,000), value still computed on SBI rate less interest paid, medical
treatment loans treated separately (ClearTax; greythr; Oracle PeopleSoft note; Khaitan) ; HRA metro list per site HRA page (8 cities, 50%).
Regime applicability of education / hostel allowances conflicts between sources - attributed. Several sources describe draft rules - final
figures as reported. No fees."""
import advisory_lib as A
from advisory_lib import ul, table, call_box, sources
from build_lib import page, write_page

A.UPDATED = "Last updated: 1 December 2026."
SLUG = "salary-allowances-income-tax-rules-2026-children-education-3000-hostel-9000-per-child-interest-free-loan-2-lakh-perquisite-hra-metro"

P = {
    "perq": "perquisite-limits-income-tax-rules-2026-meal-vouchers-200-gifts-15000-company-car-5000-7000-chauffeur-3000-salary-structure.html",
    "hra": "hra-exemption-2026-formula-calculation-8-metro-cities-50-percent-new-regime-section-10-13a.html",
    "sal": "salaried-employee-tax-hub-india-2026-form-130-tds-section-392-form-124-hra-home-loan-80c-80d-80e-80g-esop-employer-nps-new-vs-old-regime.html",
    "f124": "form-124-old-form-12bb-investment-declaration-employer-hra-landlord-details-lta-home-loan-80c-proof-submission-tax-year-2026-27.html",
    "tdss": "tds-on-salary-section-392-old-192-rates-limit-calculation-form-130-2026-27.html",
}
def L(k, t):
    return f'<a href="{P[k]}">{t}</a>'

C = ("WhatsApp +91 78018 87130 or email info@bharatquantumprospera.com with your salary structure, allowance details, any employer loan "
     "terms and the regime you use. Or book a call directly.")
PAGES = [dict(
    slug=SLUG,
    title="Salary Allowances under the Income-tax Rules 2026: Children Education INR 3,000 and Hostel INR 9,000 per Child a Month, Interest-Free Loan Threshold INR 2 Lakh",
    em="limits frozen for decades finally moved - check your salary structure.",
    kicker="/ Salaried employees, parents, HR and payroll teams &middot; Income tax &middot; Updated 2026-12-01",
    lead=("<strong>The Income-tax Rules, 2026 - notified on 20 March 2026 and effective from 1 April 2026 - raised several long-unchanged salary limits. "
          "The children education allowance exemption is now INR 3,000 per month per child and the hostel allowance INR 9,000 per month per child, each for up to two children (earlier INR 100 and INR 300). "
          "Interest-free or concessional loans from an employer are not taxed as a perquisite up to INR 2 lakh (earlier INR 20,000); above that, the benefit is still valued at the SBI rate less interest you pay.</strong>"),
    sections=[
        ("/ The new limits at a glance", "Old vs new (as reported).",
         table(["Item", "Earlier", "Income-tax Rules 2026"], [
             ["Children education allowance", "INR 100 a month per child", "INR 3,000 a month per child, up to 2 children"],
             ["Hostel expenditure allowance", "INR 300 a month per child", "INR 9,000 a month per child, up to 2 children"],
             ["Interest-free / concessional loan", "No perquisite up to INR 20,000", "No perquisite up to INR 2,00,000"],
             ["Loan valuation above threshold", "SBI rate less interest paid", "SBI rate less interest paid"],
             ["Medical treatment loans", "Treated separately", "Treated separately"],
             ["Effective from", "-", "1 April 2026 (tax year 2026-27)"]])
         + ul("<strong>Regime:</strong> sources differ on whether the education and hostel exemptions apply only in the old regime - confirm before planning.",
              "<strong>Other perquisites:</strong> meal, gift and car limits changed too - see " + L("perq", "new perquisite limits") + ".",
              "<strong>HRA:</strong> see the " + L("hra", "HRA exemption guide") + " for the metro city list and formula.")),
        ("/ Using the new limits", "Practical points.",
         ul("<strong>Parents:</strong> ask your employer to restructure pay to include education and hostel allowances where useful.",
            "<strong>Employer loans:</strong> small loans up to INR 2 lakh no longer create a perquisite.",
            "<strong>Declarations:</strong> update Form 124 (old 12BB) - see " + L("f124", "Form 124") + ".",
            "<strong>TDS:</strong> check payroll reflects the new limits - see " + L("tdss", "TDS on salary") + ".",
            "<strong>Bigger picture:</strong> see the " + L("sal", "salaried employee tax hub") + ".",
            "<strong>Draft vs final:</strong> some articles quote draft-stage figures - rely on the notified rules.")
         + call_box("salary allowance planning", ["Salary structure review",
                                                  "Allowance and perquisite valuation",
                                                  "Employer loan review",
                                                  "Old vs new regime comparison",
                                                  "Payroll TDS check"],
                    "Salary structure, allowances, loan terms, regime.")
         + sources("Income-tax Rules, 2026 (notified 20 March 2026); EY and KPMG alerts on the Income-tax Rules 2026; BDO India; Business Today (1 April 2026); ClearTax; greytHR; Oracle PeopleSoft payroll note; Khaitan and Co; SCC Online on the draft rules.")),
    ],
    faqs=[("What is the children education allowance exemption from 2026?", "INR 3,000 per month per child, for up to two children, under the Income-tax Rules 2026."),
          ("What is the hostel allowance exemption now?", "INR 9,000 per month per child, for up to two children."),
          ("Is an interest-free loan from my employer taxable?", "Not as a perquisite up to INR 2 lakh; above that, the benefit is valued at the SBI rate less interest you pay."),
          ("From when do the new allowance limits apply?", "From 1 April 2026, tax year 2026-27."),
          ("Do these allowances work in the new tax regime?", "Sources differ on the education and hostel allowances - confirm before relying on them."),
          ("What should I send to start?", "WhatsApp +91 78018 87130 or email info@bharatquantumprospera.com with your salary structure. Or book a call directly.")],
    related=[(P["perq"], "New perquisite limits 2026"),
             (P["hra"], "HRA exemption guide"),
             (P["sal"], "Salaried employee tax hub"),
             (P["f124"], "Form 124 declarations")],
    cta_h="Reworking your salary for 2026-27?", cta_b=C,
    keywords="children education allowance 3000, hostel allowance 9000, income tax rules 2026 allowances, interest free loan perquisite 2 lakh, education allowance exemption 2026, hostel allowance exemption 2026, employer loan perquisite sbi rate, salary structure 2026-27, new allowance limits income tax, cea hostel allowance new regime",
    desc="Salary allowances under the Income-tax Rules 2026 (from 1 April 2026): children education allowance INR 3,000 and hostel allowance INR 9,000 per month per child (up to two); interest-free employer loans not a perquisite up to INR 2 lakh, valued at SBI rate above that.",
    howto={"name": "How to use the new allowance limits", "description": "Review, restructure, declare, check.", "steps": [
        {"name": "Review", "text": "List allowances and employer loans."},
        {"name": "Restructure", "text": "Add education and hostel allowances where useful."},
        {"name": "Declare", "text": "Update employer declarations."},
        {"name": "Check", "text": "Confirm payroll TDS uses the new limits."}]})]

for p in PAGES:
    html = page(slug=p["slug"], title=p["title"], description=p["desc"], keywords=p["keywords"], hero_kicker=p["kicker"],
                hero_title_html=f'{p["title"]}, <em>{p["em"]}</em>', hero_lead=p["lead"], sections=p["sections"], faqs=p["faqs"],
                related=[(h, "Related", t) for h, t in p["related"]], cta_headline=p["cta_h"], cta_body=p["cta_b"], howto=p["howto"])
    write_page(p["slug"], html)
print("Batch UU complete")
