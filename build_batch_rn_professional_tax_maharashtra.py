# -*- coding: utf-8 -*-
"""Batch RN (30 Nov 2026): Professional tax in Maharashtra - PTEC vs PTRC, slab and compliance - levied under the Maharashtra State Tax on
Professions, Trades, Callings and Employments Act, 1975, administered by the state tax department (MahaGST); PTRC (registration certificate)
is held by an employer to deduct PT from employees' salaries and deposit it; PTEC (enrolment certificate) is held by the business, company,
LLP, partner, director or professional for its own PT; constitutional cap of 2,500 a year per person (Article 276) - PTEC annual tax is
commonly 2,500; salary slab (per BankBazaar, Kredily, Zoho, StartupGrantsIndia - consistent): men - up to 7,500 a month nil, 7,501-10,000
175 a month, above 10,000 200 a month with 300 in February (2,500 a year); women - up to 25,000 a month nil (amendment effective 1 April 2023
per Zoho), above 25,000 200 a month with 300 in February; exemptions listed by BankBazaar include persons with more than 40% disability and
those aged 65 and above; returns / payment - a Finance Department notification of 28 February 2026 reportedly sets the 15th of the
following month for return and payment, and MahaGST reported revised due dates for FY 2025-26 PTRC returns - check the current MahaGST
notification for periodicity (monthly vs annual) and dates; late payment attracts interest and penalty under the Act (rates not quoted -
unverified); PT paid is deductible from salary income under the old regime and new regime? - not stated (standard deduction / PT deduction
under old regime - site salary pages); directors and partners - PTEC each; companies with offices in several states register per state law.
Demand: sweep ac340 (30 Nov 2026), all 7 markets: 'professional tax maharashtra slab / payment / login' (0.50), 'difference between ptec and
ptrc' (0.25), 'professional tax penalty' variants (0.40); site has only a Gujarat PT page. Employers and businesses in Maharashtra need a CA /
payroll adviser. User steer 26 Nov 2026.
Facts (verified by web search 30 Nov 2026 - BankBazaar, Kredily, Zoho Payroll Academy, StartupGrantsIndia calculator, greytHR, Tally on PT
calculation; MahaGST rate schedule page reported (fetch failed - certificate error)). No fees; no penalty amounts; no portal menu paths.
advisory_lib.contact() is not used."""
import advisory_lib as A
from advisory_lib import ul, table, call_box, sources
from build_lib import page, write_page

A.UPDATED = "Last updated: 30 November 2026."
SLUG = "professional-tax-maharashtra-2026-ptec-vs-ptrc-difference-slab-men-women-25000-2500-per-year-due-date-employer-deduction-penalty"

C = ("WhatsApp +91 78018 87130 or email info@bharatquantumprospera.com with your entity type, number of employees in Maharashtra and "
     "their salary bands, whether you hold PTEC / PTRC, past returns and payments, and any notice from the state tax department. "
     "Or book a call directly.")
PAGES = [dict(
    slug=SLUG,
    title="Professional Tax in Maharashtra (2026): PTEC vs PTRC, Salary Slab for Men and Women, 2,500 a Year, Return Dates and Employer Duties",
    em="two registrations, one small tax - and notices if you miss either.",
    kicker="/ Employers, companies, LLPs, directors, professionals in Maharashtra &middot; State taxes &middot; Updated 2026-11-30",
    lead=("<strong>Maharashtra professional tax comes with two registrations: PTRC, which an employer uses to deduct PT from employees' salaries and pay it to the state, and PTEC, under which the business, company, directors, partners or professionals pay their own PT. "
          "PT is capped at 2,500 a year per person. For employees, men earning above 10,000 a month and women above 25,000 pay 200 a month and 300 in February. "
          "A February 2026 notification reportedly moved return and payment to the 15th of the following month - check MahaGST for your periodicity.</strong>"),
    sections=[
        ("/ Slab and registrations", "Who pays what.",
         table(["Point", "Position"], [
             ["PTRC", "Employer's registration to deduct PT from salaries and deposit it"],
             ["PTEC", "Enrolment of the business, company, LLP, directors, partners, professionals for their own PT"],
             ["Annual cap", "2,500 per person a year (constitutional limit)"],
             ["Men - salary per month", "Up to 7,500 nil; 7,501-10,000: 175; above 10,000: 200 (300 in February)"],
             ["Women - salary per month", "Up to 25,000 nil; above 25,000: 200 (300 in February)"],
             ["Exemptions (as listed)", "Persons with more than 40% disability, those aged 65 and above, among others"],
             ["Return and payment", "Reportedly by the 15th of the following month (February 2026 notification) - confirm periodicity"]])
         + ul("<strong>Sources:</strong> slab rates as published consistently by payroll and tax guides; the official MahaGST schedule should be checked for any change.",
              "<strong>Penalties:</strong> late payment and late returns attract interest and penalty under the Act - rates not quoted here; check before paying arrears.")),
        ("/ Practical points", "Stay clean with the state tax department.",
         ul("<strong>New employers:</strong> obtain PTRC once you have employees in Maharashtra and deduct from the first salary above the slab.",
            "<strong>Companies and LLPs:</strong> the entity needs PTEC, and each director or designated partner may need PTEC too.",
            "<strong>Payroll set-up:</strong> configure the February 300 and the women's 25,000 threshold correctly.",
            "<strong>Multi-state teams:</strong> PT is state-specific - register in each state where you have employees and the state levies PT.",
            "<strong>Arrears:</strong> clear old PTEC / PTRC dues before they snowball - some states run amnesty schemes from time to time.",
            "<strong>Gujarat:</strong> see the separate Gujarat PT and shop registration page.")
         + call_box("Professional tax help", ["PTRC and PTEC registration",
                                              "Payroll PT set-up and returns",
                                              "Arrears and notice replies",
                                              "Multi-state PT mapping",
                                              "Shop and establishment registration"],
                    "Entity type, employees and salaries, PTEC / PTRC status, past returns, notices.")
         + sources("Maharashtra State Tax on Professions, Trades, Callings and Employments Act, 1975; Constitution of India Article 276; MahaGST rate schedule (reported); BankBazaar, Kredily, Zoho Payroll Academy, StartupGrantsIndia, greytHR and Tally guides; site Gujarat professional tax, payroll outsourcing and labour code pages.")),
    ],
    faqs=[("What is the difference between PTEC and PTRC?", "PTRC is the employer's registration to deduct PT from employees and pay it. PTEC is the enrolment under which the business, company, directors, partners or professionals pay their own PT."),
          ("What is the professional tax slab in Maharashtra?", "Men: up to 7,500 a month nil, 7,501-10,000 pay 175, above 10,000 pay 200 a month with 300 in February. Women: up to 25,000 nil, above 25,000 pay 200 a month with 300 in February."),
          ("What is the maximum professional tax per year?", "2,500 per person a year, the constitutional cap."),
          ("When is Maharashtra PT due?", "A February 2026 notification reportedly sets the 15th of the following month for return and payment. Confirm your monthly or annual periodicity with MahaGST."),
          ("Do company directors pay professional tax in Maharashtra?", "Generally yes, through PTEC, in addition to the company's own PTEC and its PTRC for employees."),
          ("What should I send to start?", "WhatsApp +91 78018 87130 or email info@bharatquantumprospera.com with entity type, employees and salaries, PTEC / PTRC status, past returns and notices. Or book a call directly.")],
    related=[("professional-tax-and-shop-establishment-registration-gujarat-ahmedabad-2026.html", "Professional tax and shop registration in Gujarat"),
             ("payroll-outsourcing-services-india-tds-salary-form-138-pf-esi-professional-tax-payslips-foreign-subsidiary-2026.html", "Payroll outsourcing"),
             ("labour-code-compliance-checklist-for-employers-india-2026-four-labour-codes-50-percent-wages-appointment-letter-fixed-term-gratuity-central-state-rules.html", "Labour code compliance checklist"),
             ("tds-on-salary-section-392-old-192-rates-limit-calculation-form-130-2026-27.html", "TDS on salary")],
    cta_h="Employing staff in Maharashtra?", cta_b=C,
    keywords="professional tax maharashtra, ptec vs ptrc, difference between ptec and ptrc, professional tax maharashtra slab, professional tax women 25000 maharashtra, professional tax 2500 per year, ptrc return due date, professional tax penalty maharashtra, ptec for directors, professional tax registration maharashtra",
    desc="Professional tax in Maharashtra: PTRC for employers vs PTEC for businesses, directors and professionals; cap 2,500 a year; men above 10,000 and women above 25,000 pay 200 a month and 300 in February; returns reportedly by the 15th of the following month from 2026 - confirm with MahaGST; penalties and arrears.",
    howto={"name": "How to comply with Maharashtra professional tax", "description": "Register, deduct, pay, file.", "steps": [
        {"name": "Register", "text": "PTRC as employer; PTEC for the entity, directors or partners."},
        {"name": "Deduct", "text": "Apply the slab in payroll, including February and the women's threshold."},
        {"name": "Pay and file", "text": "Deposit and file by the notified dates for your periodicity."},
        {"name": "Clean up", "text": "Clear arrears and reply to notices promptly."}]})]

for p in PAGES:
    html = page(slug=p["slug"], title=p["title"], description=p["desc"], keywords=p["keywords"], hero_kicker=p["kicker"],
                hero_title_html=f'{p["title"]}, <em>{p["em"]}</em>', hero_lead=p["lead"], sections=p["sections"], faqs=p["faqs"],
                related=[(h, "Related", t) for h, t in p["related"]], cta_headline=p["cta_h"], cta_body=p["cta_b"], howto=p["howto"])
    write_page(p["slug"], html)
print("Batch RN complete")
