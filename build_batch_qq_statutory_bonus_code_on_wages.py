# -*- coding: utf-8 -*-
"""Batch QQ (30 Nov 2026): Statutory bonus under the Code on Wages, 2019 - the Code's principal provisions, including Chapter IV on bonus
(sections 26 to 41), came into force on 21 November 2025 and the Payment of Bonus Act, 1965 was repealed from that date (section 69(1));
bonus chapter applies to establishments employing 20 or more persons on any day in the accounting year (section 41(2)) - the old Act's
blanket coverage of factories regardless of headcount is gone; specified classes excluded (section 41(1)); eligible employee: drawing
wages up to the notified limit and having worked at least 30 days in the year (section 26(1)); minimum bonus 8.33% of wages or 100
rupees whichever higher, payable whether or not there is allocable surplus; maximum 20% (section 26(3), (5)); calculation ceiling: where
wages exceed the notified amount, bonus is computed as if wages were that amount or the minimum wage, whichever is higher (section 26(2));
notifications reported (Grant Thornton, August 2026) set eligibility at wages up to 21,000 a month and the calculation ceiling at 7,000
or the minimum wage if higher, deemed effective from 21 November 2025 (Taxmann flagged earlier that limits had not been prescribed as at
July 2026 - page attributes the figures as reported and asks readers to check the notification); allocable surplus 60% of available
surplus for banking companies, 67% for others (section 31); set-on / set-off up to the fourth accounting year (section 36); new
establishments - no set-on / set-off in first five years; payment by bank credit within eight months of year end (section 39), extendable
on application up to two years; disqualification for dismissal for fraud, violence, theft / sabotage, sexual harassment conviction
(section 29); the wider 'wages' definition (50% rule) affects bonus base; income tax: bonus is salary for employees, deductible for the
employer when paid (old section 43B) - see tax on bonus page.
Demand: ac326 gap list (30 Nov 2026) 'Payment of Bonus Act applicability / bonus under Code on Wages'; site has tax on bonus, Diwali bonus
perquisite and gratuity under labour codes pages but no statutory bonus compliance page. Employers, HR and foreign subsidiaries need
advice. User steer 26 Nov 2026.
Facts (verified by web search / fetch 30 Nov 2026 - Taxmann analysis of bonus under the Code on Wages (sections 26-41), Taxmann on
enforcement of wage, bonus and minimum wage provisions, Grant Thornton Labour Law Insights August 2026, KPMG flash news on labour code
implementation, Khaitan ERGO 22 November 2025, PIB document 23 November 2025, India Code text of the Code on Wages, 2019). No prices or
fees; no portal menu paths. advisory_lib.contact() is not used."""
import advisory_lib as A
from advisory_lib import ul, table, call_box, sources
from build_lib import page, write_page

A.UPDATED = "Last updated: 30 November 2026."
SLUG = "statutory-bonus-under-code-on-wages-2019-applicability-20-employees-8-33-percent-minimum-20-percent-maximum-payment-of-bonus-act-repealed-2026"

C = ("WhatsApp +91 78018 87130 or email info@bharatquantumprospera.com with your headcount through the year, salary structure "
     "(basic, DA, allowances), the employees within the wage limit, your profit and loss account and balance sheet for the year, "
     "past bonus paid and any set-on / set-off carried forward. Or book a call directly.")
PAGES = [dict(
    slug=SLUG,
    title="Statutory Bonus Under the Code on Wages, 2019 (2026): Applicability to 20+ Employees, 8.33% Minimum, 20% Maximum, Wage Limits and Payment Within Eight Months",
    em="the Payment of Bonus Act is gone - the rules now sit in the Code on Wages.",
    kicker="/ Employers, HR and payroll teams, foreign-owned subsidiaries &middot; Labour codes &middot; Updated 2026-11-30",
    lead=("<strong>From 21 November 2025 the Code on Wages, 2019 governs statutory bonus and the Payment of Bonus Act, 1965 stands repealed. "
          "The bonus chapter applies to establishments employing 20 or more persons on any day in the year; eligible employees within the wage limit who worked at least 30 days get a minimum of 8.33% of wages (or 100 rupees, whichever is higher) and up to 20%, depending on allocable surplus. "
          "Bonus must be credited to employees' bank accounts within eight months of the year end.</strong>"),
    sections=[
        ("/ The rules at a glance", "Under the Code on Wages, 2019.",
         table(["Point", "Position"], [
             ["In force", "21 November 2025; Payment of Bonus Act, 1965 repealed"],
             ["Applies to", "Establishments with 20 or more persons employed on any day in the accounting year"],
             ["Eligible employee", "Wages within the notified limit; at least 30 days worked in the year"],
             ["Minimum bonus", "8.33% of wages or 100 rupees, whichever is higher - even without allocable surplus"],
             ["Maximum bonus", "20% of wages"],
             ["Allocable surplus", "60% of available surplus for banking companies, 67% for others"],
             ["Set-on / set-off", "Carried forward up to the fourth accounting year"],
             ["Payment", "Bank credit within eight months of the year end (extension on application, total up to two years)"]])
         + ul("<strong>Wage limits:</strong> notifications reported in August 2026 set eligibility at wages up to 21,000 a month and compute bonus on 7,000 a month or the minimum wage, if higher, effective from 21 November 2025 - confirm against the current notification.",
              "<strong>New establishments:</strong> no set-on or set-off in the first five accounting years, with modified rules in years six and seven.")),
        ("/ Practical points", "For employers and payroll teams.",
         ul("<strong>Check headcount:</strong> crossing 20 persons on any single day in the year brings the bonus chapter in; the old Act's coverage of every factory regardless of headcount no longer applies.",
            "<strong>Wages definition:</strong> the Code's wider 'wages' definition, with exclusions capped, can change the bonus base - review salary structures.",
            "<strong>Compute allocable surplus:</strong> work it from the accounts after prescribed deductions, then apply set-on or set-off.",
            "<strong>Disqualification:</strong> employees dismissed for fraud, violent behaviour, theft or sabotage, or convicted of sexual harassment, are disqualified.",
            "<strong>Income tax:</strong> bonus is salary for employees; the employer deducts it when actually paid - see the tax on bonus page.",
            "<strong>Records:</strong> keep registers and computations; inspectors under the Code can call for them.")
         + call_box("Bonus compliance help", ["Applicability and eligibility review",
                                              "Allocable surplus and bonus computation",
                                              "Set-on / set-off tracking",
                                              "Salary structure review under the wages definition",
                                              "Payroll and tax treatment"],
                    "Headcount, salary structure, accounts, past bonus, carry-forwards.")
         + sources("Code on Wages, 2019 (sections 26 to 41, 69); Ministry of Labour notifications on commencement (21 November 2025) and bonus wage limits as reported; Taxmann analysis of bonus under the Code and of enforcement of wage provisions; Grant Thornton Labour Law Insights (August 2026); KPMG flash news and Khaitan ERGO (November 2025) on labour code implementation; PIB note (23 November 2025); site tax on bonus, gratuity under labour codes and employee benefits pages.")),
    ],
    faqs=[("Is the Payment of Bonus Act still applicable?", "No. It was repealed from 21 November 2025, when the bonus chapter of the Code on Wages, 2019 came into force."),
          ("Which establishments must pay statutory bonus?", "Establishments employing 20 or more persons on any day during the accounting year, other than excluded classes such as government establishments and specified institutions."),
          ("What is the minimum and maximum bonus?", "Minimum 8.33% of wages or 100 rupees, whichever is higher, payable even without allocable surplus. Maximum 20% of wages."),
          ("Who is eligible for statutory bonus?", "Employees drawing wages within the notified limit who worked at least 30 days in the year. Notifications reported in August 2026 put the limit at 21,000 a month - check the current notification."),
          ("When must bonus be paid?", "Within eight months of the close of the accounting year, by credit to the employee's bank account. The government can extend this on application, up to two years in total."),
          ("What should I send to start?", "WhatsApp +91 78018 87130 or email info@bharatquantumprospera.com with headcount, salary structure, accounts, past bonus and carry-forwards. Or book a call directly.")],
    related=[("tax-on-bonus-india-how-to-save-tax-on-annual-bonus-joining-bonus-retention-bonus-repaid-joining-bonus-employer-nps-regime-2026.html", "Tax on bonus"),
             ("gratuity-calculator-new-labour-codes-2026.html", "Gratuity under the labour codes"),
             ("foreign-company-india-subsidiary-employee-benefits-payroll-epf-esic-gratuity-2026.html", "Employee benefits and payroll"),
             ("gratuity-provision-disallowed-under-which-section-40a-7-43b-leave-encashment-provision-43b-f-exide-supreme-court-approved-gratuity-fund-2026.html", "Gratuity and leave provisions for tax")],
    cta_h="Working out statutory bonus?", cta_b=C,
    keywords="statutory bonus code on wages, payment of bonus act applicability, bonus under code on wages 2019, payment of bonus act repealed, minimum bonus 8.33 percent, maximum bonus 20 percent, bonus eligibility wage limit 21000, bonus calculation ceiling 7000, allocable surplus bonus, bonus payment time limit 8 months",
    desc="Statutory bonus under the Code on Wages, 2019 (in force 21 November 2025; Payment of Bonus Act repealed): applies to establishments with 20+ persons; 30 days' work; minimum 8.33% or 100 rupees, maximum 20%; allocable surplus 60% / 67%; set-on / set-off; reported wage limits; payment within eight months.",
    howto={"name": "How to work out statutory bonus", "description": "Check, compute, adjust, pay.", "steps": [
        {"name": "Check applicability", "text": "20+ persons on any day; list employees within the wage limit with 30+ days."},
        {"name": "Compute allocable surplus", "text": "From the accounts after prescribed deductions; 67% (60% for banks)."},
        {"name": "Apply limits and carry-forwards", "text": "Between 8.33% and 20%; apply set-on or set-off."},
        {"name": "Pay on time", "text": "Credit to bank accounts within eight months of the year end."}]})]

for p in PAGES:
    html = page(slug=p["slug"], title=p["title"], description=p["desc"], keywords=p["keywords"], hero_kicker=p["kicker"],
                hero_title_html=f'{p["title"]}, <em>{p["em"]}</em>', hero_lead=p["lead"], sections=p["sections"], faqs=p["faqs"],
                related=[(h, "Related", t) for h, t in p["related"]], cta_headline=p["cta_h"], cta_body=p["cta_b"], howto=p["howto"])
    write_page(p["slug"], html)
print("Batch QQ complete")
