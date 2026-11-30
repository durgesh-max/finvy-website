# -*- coding: utf-8 -*-
"""Batch RZ (1 Dec 2026): Professional tax in Bihar - Bihar Tax on Professions, Trades, Callings and Employments Act, 2011, administered
by the Commercial Taxes Department, Bihar (no menu paths). Slab on ANNUAL income for salaried persons (Zoho Payroll Academy, Calcguru FY
2026-27, StartupGrantsIndia, IndiaFilings, ClearTax, factoHR, Digit): up to 3,00,000 nil; 3,00,001-5,00,000: 1,000 a year; 5,00,001-
10,00,000: 2,000 a year; above 10,00,000: 2,500 a year (Article 276 cap). greytHR help article labels the same amounts as monthly bands
with typos - treated as an error and noted. Monthly payroll split not consistently stated - not asserted. Due dates and penalties not
asserted. Demand: sweep ac340 PT cluster; Patna employers, startups and multi-state payroll. Site has PT pages for 9 states plus Odisha
repeal. User steer 26 Nov 2026. No fees; no due date or penalty asserted; no portal menu paths. advisory_lib.contact() is not used."""
import advisory_lib as A
from advisory_lib import ul, table, call_box, sources
from build_lib import page, write_page

A.UPDATED = "Last updated: 1 December 2026."
SLUG = "professional-tax-bihar-2026-annual-slab-nil-up-to-3-lakh-1000-2000-2500-above-10-lakh-employer-patna-payroll"

C = ("WhatsApp +91 78018 87130 or email info@bharatquantumprospera.com with your number of employees in Bihar and their annual salaries, "
     "PT registration and enrolment details, recent payroll and payments, and any notice. Or book a call directly.")
PAGES = [dict(
    slug=SLUG,
    title="Professional Tax in Bihar (2026): Annual Slab, Nil up to 3 Lakh, 1,000 / 2,000 / 2,500 a Year, Employer Payroll in Patna",
    em="a high nil limit and an annual slab - easy to over-deduct.",
    kicker="/ Employers, startups and multi-state payroll teams in Patna and Bihar &middot; State taxes &middot; Updated 2026-12-01",
    lead=("<strong>Bihar sets professional tax on annual salary: nil up to 3,00,000 a year, 1,000 from 3,00,001 to 5,00,000, 2,000 from 5,00,001 to 10,00,000, and 2,500 above 10,00,000. "
          "With that nil limit, many junior staff pay nothing. "
          "The tax falls under the Bihar Tax on Professions, Trades, Callings and Employments Act, 2011.</strong>"),
    sections=[
        ("/ Slab", "Bihar at a glance.",
         table(["Annual salary", "PT a year"], [
             ["Up to 3,00,000", "Nil"],
             ["3,00,001 - 5,00,000", "1,000"],
             ["5,00,001 - 10,00,000", "2,000"],
             ["Above 10,00,000", "2,500"]])
         + ul("<strong>Annual basis:</strong> the band depends on yearly salary; one guide shows these as monthly bands, which appears to be an error.",
              "<strong>Cap:</strong> 2,500 a year, the constitutional maximum.",
              "<strong>Not covered here:</strong> the monthly deduction split, due dates and penalties were not consistently stated in the sources reviewed - confirm with the Commercial Taxes Department, Bihar.")),
        ("/ Practical points", "Payroll set-up in Bihar.",
         ul("<strong>Project annual salary:</strong> band each employee on expected yearly pay and true up for joiners, exits and increments.",
            "<strong>Do not copy monthly-state settings:</strong> Bihar's bands are annual, unlike Telangana or Andhra Pradesh.",
            "<strong>Register before payroll:</strong> employer registration and business enrolment.",
            "<strong>Multi-state teams:</strong> apply each state's slab by work location - see the other state PT pages.",
            "<strong>Arrears and notices:</strong> clear missed deposits promptly.",
            "<strong>Payroll outsourcing:</strong> align PT with TDS, PF and ESI.")
         + call_box("Bihar PT help", ["Registration and enrolment",
                                      "Annual-slab payroll set-up",
                                      "Arrears and notice replies",
                                      "Multi-state PT mapping",
                                      "Payroll outsourcing"],
                    "Employees and salaries, registration, payroll, payments, notices.")
         + sources("Bihar Tax on Professions, Trades, Callings and Employments Act, 2011; Constitution of India Article 276; Zoho Payroll Academy, Calcguru FY 2026-27, StartupGrantsIndia, IndiaFilings, ClearTax, factoHR and Digit guides; greytHR help article (monthly labelling noted as an error); site state PT pages and payroll outsourcing.")),
    ],
    faqs=[("What is the professional tax slab in Bihar?", "Annual salary up to 3,00,000: nil; 3,00,001-5,00,000: 1,000; 5,00,001-10,00,000: 2,000; above 10,00,000: 2,500 a year."),
          ("Is Bihar professional tax monthly or annual?", "The slab is set on annual salary; employers deduct it through payroll."),
          ("Who is exempt from professional tax in Bihar?", "Salaried persons earning up to 3,00,000 a year pay no PT."),
          ("What is the maximum professional tax in Bihar?", "2,500 a year, the constitutional cap."),
          ("Which law governs Bihar professional tax?", "The Bihar Tax on Professions, Trades, Callings and Employments Act, 2011."),
          ("What should I send to start?", "WhatsApp +91 78018 87130 or email info@bharatquantumprospera.com with employees and salaries, registration, payroll and payments. Or book a call directly.")],
    related=[("professional-tax-madhya-pradesh-2026-annual-slab-225000-nil-1500-2000-2500-208-212-per-month-employer-indore-bhopal.html", "Professional tax in Madhya Pradesh"),
             ("professional-tax-assam-2026-revised-slab-april-2025-nil-up-to-15000-180-208-per-month-employer-guwahati-payroll.html", "Professional tax in Assam"),
             ("odisha-professional-tax-abolished-from-1-april-2026-repeal-ordinance-stop-salary-deduction-arrears-employer-payroll-bhubaneswar.html", "Odisha professional tax abolished"),
             ("payroll-outsourcing-services-india-tds-salary-form-138-pf-esi-professional-tax-payslips-foreign-subsidiary-2026.html", "Payroll outsourcing")],
    cta_h="Employing staff in Bihar?", cta_b=C,
    keywords="professional tax bihar, bihar professional tax slab 2026, professional tax patna, bihar pt 3 lakh nil, bihar professional tax 1000 2000 2500, bihar tax on professions act 2011, bihar pt employer, professional tax bihar annual slab, bihar commercial taxes professional tax, professional tax bihar payroll",
    desc="Professional tax in Bihar: annual slab - nil up to 3,00,000, 1,000 (to 5,00,000), 2,000 (to 10,00,000), 2,500 above; Bihar Tax on Professions, Trades, Callings and Employments Act, 2011; payroll set-up; due dates and penalties to be confirmed.",
    howto={"name": "How to comply with Bihar professional tax", "description": "Register, band, deduct, record.", "steps": [
        {"name": "Register and enrol", "text": "Employer registration and business enrolment."},
        {"name": "Band by annual salary", "text": "Nil, 1,000, 2,000 or 2,500 a year."},
        {"name": "Deduct through payroll", "text": "Spread and true up the annual amount."},
        {"name": "Keep records", "text": "Deductions and deposits per employee."}]})]

for p in PAGES:
    html = page(slug=p["slug"], title=p["title"], description=p["desc"], keywords=p["keywords"], hero_kicker=p["kicker"],
                hero_title_html=f'{p["title"]}, <em>{p["em"]}</em>', hero_lead=p["lead"], sections=p["sections"], faqs=p["faqs"],
                related=[(h, "Related", t) for h, t in p["related"]], cta_headline=p["cta_h"], cta_body=p["cta_b"], howto=p["howto"])
    write_page(p["slug"], html)
print("Batch RZ complete")
