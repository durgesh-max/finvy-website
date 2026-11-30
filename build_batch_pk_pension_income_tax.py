# -*- coding: utf-8 -*-
"""Batch PK (30 Nov 2026): Is income tax applicable on pension in India - uncommuted (monthly) pension from a former employer taxed
as salary with the standard deduction (75,000 under the new regime, 50,000 under the old regime for FY 2025-26); commuted (lump-sum)
pension fully exempt for government employees and partly exempt for others (one-third if gratuity is also received, one-half if not)
under the old section 10(10A); family pension taxed as income from other sources with a deduction of one-third or 25,000 (new
regime) / 15,000 (old regime), whichever is lower; arrears relief under the old section 89; senior citizens aged 75 and above with
only pension and interest from the same specified bank can give a declaration to the bank, which computes and deducts tax, and need
not file a return (old section 194P); senior citizen interest deduction under the old regime (old section 80TTB). Income-tax Act,
2025 from 1 April 2026 - rules continue under new section numbers (not quoted).
Demand: sweep ac313 (30 Nov 2026), all 7 markets: 'is income tax applicable on pension' (coverage 0.50). Notice sweep ac314 was
saturated (defective return, AIS mismatch, 26AS, cash deposit, outstanding demand all covered). No resident pension tax page on
the site (only NRI pensioner and VRS pages). Pensioners and families need advice. User steer 26 Nov 2026.
Facts (verified by web search 30 Nov 2026 - ClearTax on pensions and ITR for pensioners FY 2025-26, Income Tax Department page on
income from pension, Axis Max Life, Bajaj Finserv (October 2026), TaxBuddy, Business Today, Shriram Life). The standard deduction,
family pension deduction and exemption fractions are statutory tax thresholds (kept under the user's 27 Nov rule), not prices or
fees. Section 194P is described from the statute without a form number. No portal menu paths. advisory_lib.contact() is not used."""
import advisory_lib as A
from advisory_lib import ul, table, call_box, sources
from build_lib import page, write_page

A.UPDATED = "Last updated: 30 November 2026."
SLUG = "is-income-tax-applicable-on-pension-india-2026-standard-deduction-commuted-pension-exemption-family-pension-senior-citizen-75-no-itr"

C = ("WhatsApp +91 78018 87130 or email info@bharatquantumprospera.com with your pension details (monthly or commuted, from "
     "government or a private employer, or family pension), any arrears received, your other income such as interest or rent, "
     "your age, and any TDS shown in Form 16 or AIS. Or book a call directly.")
PAGES = [dict(
    slug=SLUG,
    title="Is Income Tax Applicable on Pension in India (2026)? Monthly and Commuted Pension, Standard Deduction, Family Pension and the No-ITR Rule for Senior Citizens Aged 75+",
    em="yes for monthly pension - but there are real reliefs.",
    kicker="/ Retired employees, pensioners and families &middot; Pension tax &middot; Updated 2026-11-30",
    lead=("<strong>Monthly pension from a former employer is taxed as salary, with a standard deduction of 75,000 under the new regime (50,000 under the old regime) for FY 2025-26. "
          "Commuted (lump-sum) pension is fully exempt for government employees and partly exempt for others, and family pension is taxed as other income after a deduction. "
          "Senior citizens aged 75 and above with only pension and interest from the same bank can let the bank deduct tax and need not file a return.</strong>"),
    sections=[
        ("/ How each pension is taxed", "Type of pension decides the treatment.",
         table(["Pension", "Tax treatment"], [
             ["Monthly (uncommuted) pension from a former employer", "Taxed as salary; standard deduction 75,000 (new regime) or 50,000 (old regime) for FY 2025-26"],
             ["Commuted pension - government employee", "Fully exempt"],
             ["Commuted pension - other employee who also gets gratuity", "One-third of the full commuted value exempt"],
             ["Commuted pension - other employee without gratuity", "One-half of the full commuted value exempt"],
             ["Family pension (received by the family after the pensioner's death)", "Income from other sources; deduction of one-third or 25,000 (new regime) / 15,000 (old regime), whichever is lower"],
             ["Pension arrears", "Taxed in the year received; relief available to spread the tax over the earlier years"]])
         + ul("<strong>Aged 75 and above:</strong> a resident senior citizen with only pension and interest from the same specified bank can give a declaration to the bank; the bank computes tax after deductions and deducts it, and no return is needed.",
              "<strong>Law in force:</strong> FY 2025-26 is under the Income-tax Act, 1961; from 1 April 2026 the same rules continue under new section numbers of the Income-tax Act, 2025.")),
        ("/ Practical points", "For pensioners and families.",
         ul("<strong>Choose the regime:</strong> compare the new regime (higher standard deduction, lower rates) with the old regime (deductions such as senior citizen interest and health insurance) each year.",
            "<strong>Check TDS:</strong> the bank or employer deducts TDS on pension; match Form 16 and AIS, and declare other income such as interest and rent so TDS is enough.",
            "<strong>Interest income:</strong> senior citizens can claim the interest deduction under the old regime and submit a form to avoid TDS where total income is below the taxable limit.",
            "<strong>Arrears from pay revision:</strong> claim relief so arrears are taxed as if received in the earlier years - file the relief form before the return.",
            "<strong>Foreign pension:</strong> residents are taxed on foreign pensions too, with DTAA relief; NRIs drawing Indian pension have separate rules - see the related pages.",
            "<strong>Family pension:</strong> the family member files their own return and claims the deduction.")
         + call_box("Pension tax help", ["Regime comparison",
                                         "Commuted pension exemption check",
                                         "Arrears relief claim",
                                         "TDS and AIS matching",
                                         "Return filing for pensioners and families"],
                    "Pension type, arrears, other income, age, TDS.")
         + sources("Income-tax Act, 1961 and Income-tax Act, 2025; Income Tax Department page on income from pension; ClearTax, Axis Max Life, Bajaj Finserv, TaxBuddy, Business Today and Shriram Life notes; site NRI pensioner, NRI senior citizen and VRS compensation pages.")),
    ],
    faqs=[("Is income tax applicable on pension?", "Yes. Monthly pension from a former employer is taxed as salary, with a standard deduction of 75,000 under the new regime or 50,000 under the old regime for FY 2025-26."),
          ("Is commuted pension taxable?", "Commuted pension is fully exempt for government employees. Others get one-third exempt if they also receive gratuity, or one-half if they do not."),
          ("How is family pension taxed?", "Family pension is taxed as income from other sources, after a deduction of one-third of the pension or 25,000 under the new regime (15,000 under the old regime), whichever is lower."),
          ("Do senior citizens above 75 need to file an ITR?", "Not if they are resident, have only pension and interest from the same specified bank, and give a declaration to the bank. The bank then computes and deducts the tax."),
          ("Is pension arrears taxable in one year?", "Arrears are taxed in the year received, but relief is available to compute the tax as if they had been received in the earlier years."),
          ("What should I send to start?", "WhatsApp +91 78018 87130 or email info@bharatquantumprospera.com with your pension type, arrears, other income, age and TDS details. Or book a call directly.")],
    related=[("vrs-compensation-tax-india-5-lakh-exemption-section-10-10c-commuted-pension-gratuity-retirement-benefits-2026.html", "VRS compensation and retirement benefits"),
             ("nri-pensioner-life-certificate-from-abroad-30-november-2026-indian-pension-tax-dtaa.html", "NRI pensioner tax and life certificate"),
             ("nri-senior-citizen-tax-india-2026-exemption-limit-80ttb-advance-tax-15h-pension-retire-to-india.html", "Senior citizen tax"),
             ("gratuity-calculator-new-labour-codes-2026.html", "Gratuity calculator")],
    cta_h="Retired or receiving family pension?", cta_b=C,
    keywords="is income tax applicable on pension, income tax on pension india, pension taxable, standard deduction for pensioners 75000, commuted pension exemption, family pension deduction 25000, senior citizen 75 no itr, pension arrears relief, pension tax new regime 2026",
    desc="Is income tax applicable on pension in India: monthly pension taxed as salary (standard deduction 75,000 new regime / 50,000 old); commuted pension fully exempt for government employees, one-third or one-half for others; family pension deduction; no ITR for some seniors aged 75+.",
    howto={"name": "How to work out tax on pension", "description": "Identify, deduct, check TDS, file.", "steps": [
        {"name": "Identify the pension type", "text": "Monthly, commuted, family pension or arrears."},
        {"name": "Apply exemptions and deductions", "text": "Standard deduction, commuted pension exemption, family pension deduction."},
        {"name": "Check TDS", "text": "Match Form 16 and AIS; declare interest and other income."},
        {"name": "File or declare", "text": "File the return, or use the bank declaration route if aged 75+ and eligible."}]})]

for p in PAGES:
    html = page(slug=p["slug"], title=p["title"], description=p["desc"], keywords=p["keywords"], hero_kicker=p["kicker"],
                hero_title_html=f'{p["title"]}, <em>{p["em"]}</em>', hero_lead=p["lead"], sections=p["sections"], faqs=p["faqs"],
                related=[(h, "Related", t) for h, t in p["related"]], cta_headline=p["cta_h"], cta_body=p["cta_b"], howto=p["howto"])
    write_page(p["slug"], html)
print("Batch PK complete")
