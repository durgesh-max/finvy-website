# -*- coding: utf-8 -*-
"""Batch UV (1 Dec 2026): Changed jobs mid-year - two employers, Form 122 (old Form 12B) and TDS. Verified from 2+ sources: Form 122 replaces
Forms 12B and 12BAA under section 392(4)(a) of the Income-tax Act, 2025 and rule 204 of the Income-tax Rules, 2026 (Income Tax Department
Form 122 FAQ dated 1 April 2026 and form notes; Webtel checklist; taxguru); it reports salary from another employer in the same year so the
current employer can deduct TDS on total salary (ITD FAQ; ClearTax; Motilal Oswal on Form 12B purpose); Form 124 replaces Form 12BB and Form
138 replaces Form 24Q (ClearTax; ITD Form 124 FAQ; site pages). Why tax falls short when previous salary is not declared - each employer
allows the basic exemption slab and standard deduction separately (site ITR-without-Form-16 page; ClearTax / Motilal Oswal on 12B purpose).
Interest for shortfall under sections 424 / 425 per site interest page. Form 130 per site pages. No fees."""
import advisory_lib as A
from advisory_lib import ul, table, call_box, sources
from build_lib import page, write_page

A.UPDATED = "Last updated: 1 December 2026."
SLUG = "changed-jobs-mid-year-tax-two-employers-form-122-old-form-12b-previous-salary-declaration-tds-shortfall-two-form-130-2026"

P = {
    "tdss": "tds-on-salary-section-392-old-192-rates-limit-calculation-form-130-2026-27.html",
    "f124": "form-124-old-form-12bb-investment-declaration-employer-hra-landlord-details-lta-home-loan-80c-proof-submission-tax-year-2026-27.html",
    "nof16": "how-to-file-itr-without-form-16-form-130-india-2026-salary-slips-26as-ais-tds-mismatch-employer-not-deposited-step-by-step.html",
    "adv": "advance-tax-calculator-fy-2026-27-15-december-instalment.html",
    "sal": "salaried-employee-tax-hub-india-2026-form-130-tds-section-392-form-124-hra-home-loan-80c-80d-80e-80g-esop-employer-nps-new-vs-old-regime.html",
    "epf": "is-epf-interest-taxable-india-contribution-above-2-5-lakh-rule-9d-taxable-account-interest-after-leaving-job-withdrawal-before-5-years-2026.html",
}
def L(k, t):
    return f'<a href="{P[k]}">{t}</a>'

C = ("WhatsApp +91 78018 87130 or email info@bharatquantumprospera.com with payslips or Form 130 from both employers, your Form 26AS / AIS "
     "and your investment proofs. Or book a call directly.")
PAGES = [dict(
    slug=SLUG,
    title="Changed Jobs Mid-Year? Tax with Two Employers (2026): Form 122 (Old Form 12B) to Declare Previous Salary, Why TDS Falls Short and How to File with Two Form 130s",
    em="two employers, one tax bill - declare the old salary or pay the gap later.",
    kicker="/ Employees who switched jobs during the year &middot; Income tax &middot; Updated 2026-12-01",
    lead=("<strong>If you changed jobs during the year, tell your new employer what you earned and the TDS deducted at the previous job using Form 122 - the form that replaced Form 12B under the Income-tax Act, 2025. "
          "Without it, each employer computes tax as if its salary were your only income, giving you the basic exemption and standard deduction twice, so TDS falls short. "
          "You must still add both salaries in your return, pay any balance, and use both Form 130s (old Form 16).</strong>"),
    sections=[
        ("/ The rules at a glance", "Forms and what they do.",
         table(["Form", "Earlier form", "Purpose (as reported)"], [
             ["Form 122", "Form 12B / 12BAA", "Declare salary and TDS from another employer in the same year"],
             ["Form 124", "Form 12BB", "Declare investments, HRA and other claims to the employer"],
             ["Form 130", "Form 16", "Annual salary TDS certificate from each employer"],
             ["Form 138", "Form 24Q", "Employer quarterly salary TDS statement"],
             ["Legal basis", "Section 192 / rules 26A, 26B", "Section 392(4)(a), rule 204 of the 2026 Rules"]])
         + ul("<strong>Why TDS falls short:</strong> each employer applies the slabs and standard deduction to its own salary only.",
              "<strong>Shortfall interest:</strong> unpaid tax can attract interest under sections 424 and 425 (old 234B and 234C) - see " + L("adv", "advance tax calculator") + ".",
              "<strong>Claims:</strong> investments and HRA go on " + L("f124", "Form 124") + ".")),
        ("/ What to do", "Step by step.",
         ul("<strong>Collect both Form 130s:</strong> or payslips if one is missing - see " + L("nof16", "filing without Form 16 / 130") + ".",
            "<strong>Submit Form 122:</strong> give the new employer your previous salary and TDS as soon as you join.",
            "<strong>Check 26AS / AIS:</strong> confirm TDS from both employers before filing.",
            "<strong>One standard deduction:</strong> claim it once in your return, not twice.",
            "<strong>Provident fund:</strong> transfer your PF rather than withdrawing - see " + L("epf", "EPF tax rules") + ".",
            "<strong>Bigger picture:</strong> see " + L("tdss", "TDS on salary") + " and the " + L("sal", "salaried employee tax hub") + ".")
         + call_box("tax after a job change", ["Combined salary computation",
                                               "Form 122 and Form 124 review",
                                               "TDS shortfall planning",
                                               "26AS / AIS reconciliation",
                                               "Return filing"],
                    "Form 130 or payslips from both employers, 26AS / AIS, proofs.")
         + sources("Income-tax Act, 2025 section 392; Income-tax Rules, 2026 rule 204 and Forms 122, 124, 130, 138; Income Tax Department Form 122 and Form 124 FAQs (1 April 2026); Webtel, taxguru, ClearTax, Motilal Oswal, Policybazaar.")),
    ],
    faqs=[("What is Form 122?", "The form under the Income-tax Rules 2026, replacing Form 12B, for declaring salary and TDS from another employer in the same year."),
          ("Why do I owe tax after changing jobs?", "Each employer gave you the basic exemption and standard deduction separately, so total TDS was too low."),
          ("Do I get two standard deductions with two employers?", "No. Only one standard deduction is allowed on total salary."),
          ("What if I did not submit Form 122?", "Add both salaries in your return, pay the balance tax and any interest."),
          ("Can I file with two Form 130s?", "Yes. Use both certificates and combine the salary and TDS in one return."),
          ("What should I send to start?", "WhatsApp +91 78018 87130 or email info@bharatquantumprospera.com with both Form 130s or payslips. Or book a call directly.")],
    related=[(P["tdss"], "TDS on salary"),
             (P["f124"], "Form 124 declarations"),
             (P["nof16"], "ITR without Form 16 / 130"),
             (P["sal"], "Salaried employee tax hub")],
    cta_h="Changed jobs this year?", cta_b=C,
    keywords="changed jobs mid year tax, two employers income tax, form 122 previous employer, form 12b now form 122, previous employer salary declaration, tds shortfall job change, two form 16 itr, two form 130, job switch tax payable, standard deduction two employers",
    desc="Changed jobs mid-year? Declare previous salary and TDS to the new employer in Form 122 (old Form 12B) under the Income-tax Rules 2026; otherwise TDS falls short as each employer gives the slab benefit and standard deduction; combine both Form 130s in your return.",
    howto={"name": "How to handle tax after changing jobs", "description": "Declare, collect, check, file.", "steps": [
        {"name": "Declare", "text": "Submit Form 122 to the new employer."},
        {"name": "Collect", "text": "Get Form 130 from both employers."},
        {"name": "Check", "text": "Match TDS in Form 26AS / AIS."},
        {"name": "File", "text": "Combine both salaries and pay any balance."}]})]

for p in PAGES:
    html = page(slug=p["slug"], title=p["title"], description=p["desc"], keywords=p["keywords"], hero_kicker=p["kicker"],
                hero_title_html=f'{p["title"]}, <em>{p["em"]}</em>', hero_lead=p["lead"], sections=p["sections"], faqs=p["faqs"],
                related=[(h, "Related", t) for h, t in p["related"]], cta_headline=p["cta_h"], cta_body=p["cta_b"], howto=p["howto"])
    write_page(p["slug"], html)
print("Batch UV complete")
