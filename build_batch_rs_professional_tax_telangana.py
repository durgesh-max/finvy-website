# -*- coding: utf-8 -*-
"""Batch RS (30 Nov 2026): Professional tax in Telangana - levied under the Telangana (earlier Andhra Pradesh) Tax on Professions, Trades,
Callings and Employments Act, 1987, as adapted; salary slab consistent across sources for FY 2026-27 (FactoHR, Zoho, StartupGrantsIndia,
Calcguru, Kredily, greytHR, ClearTax): monthly salary up to 15,000 nil; 15,001-20,000: 150 a month (1,800 a year); above 20,000: 200 a month
(2,400 a year) - no separate February amount reported, unlike Maharashtra / Karnataka; sources say the slabs were not changed for 2026-27 and
the 2013 schedule continues; employer deducts from salary and pays to the state; filings online on the Telangana Commercial Taxes portal
against the PTIN (no menu paths); employer registration and enrolment (Form V reference in Taxaj - not detailed); due date, interest and
penalty not stated in reviewed sources - not asserted; constitutional cap 2,500 a year (Article 276); Hyderabad is a major hub for IT /
GCC and foreign-owned companies.
Demand: sweep ac340 (30 Nov 2026), all 7 markets: 'professional tax telangana' (seed), 'professional tax telangana challan download',
'payment status' (0.40); site now has Maharashtra, Karnataka, West Bengal and Gujarat PT pages. Hyderabad employers need payroll compliance.
User steer 26 Nov 2026.
Facts (verified by web search 30 Nov 2026 - FactoHR, Zoho Payroll Academy, IndiaFilings, StartupGrantsIndia, Kredily, Taxaj, greytHR,
ClearTax, Calcguru, Aditya Birla Capital). No fees; no due date or penalty asserted; no portal menu paths. advisory_lib.contact() is not
used."""
import advisory_lib as A
from advisory_lib import ul, table, call_box, sources
from build_lib import page, write_page

A.UPDATED = "Last updated: 30 November 2026."
SLUG = "professional-tax-telangana-2026-slab-nil-up-to-15000-150-200-per-month-2400-per-year-employer-ptin-hyderabad-payroll"

C = ("WhatsApp +91 78018 87130 or email info@bharatquantumprospera.com with your number of employees in Telangana and their salary bands, "
     "your PT registration / enrolment and PTIN details, recent payroll and payments, and any notice. Or book a call directly.")
PAGES = [dict(
    slug=SLUG,
    title="Professional Tax in Telangana (2026): Nil up to 15,000, 150 and 200 a Month, 2,400 a Year, Employer PTIN and Hyderabad Payroll",
    em="a simple three-band slab - but registration and filings still need care.",
    kicker="/ Employers, IT and GCC companies, startups and foreign-owned subsidiaries in Hyderabad &middot; State taxes &middot; Updated 2026-11-30",
    lead=("<strong>Telangana's professional tax slab is unchanged for 2026-27: no PT on monthly salary up to 15,000, 150 a month from 15,001 to 20,000, and 200 a month above 20,000 - 2,400 a year at the top band, with no extra February amount. "
          "Employers deduct PT from salaries and pay it to the state, filing online on the Telangana Commercial Taxes portal against their PTIN. "
          "Hyderabad's large IT and global capability centre workforce makes correct set-up important for foreign-owned employers.</strong>"),
    sections=[
        ("/ Slab and registration", "Telangana at a glance.",
         table(["Monthly salary", "PT a month", "PT a year"], [
             ["Up to 15,000", "Nil", "Nil"],
             ["15,001 - 20,000", "150", "1,800"],
             ["Above 20,000", "200", "2,400"]])
         + ul("<strong>No change for 2026-27:</strong> sources report the existing schedule continues.",
              "<strong>Employer role:</strong> deduct from salary, pay to the state and file online against the PTIN.",
              "<strong>Not covered here:</strong> due dates, interest and penalties were not stated consistently in the sources reviewed - confirm on the state portal.")),
        ("/ Practical points", "Payroll set-up in Telangana.",
         ul("<strong>Register early:</strong> obtain employer registration and enrolment before the first payroll in Telangana.",
            "<strong>Simple slab:</strong> unlike Maharashtra and Karnataka, there is no 300 February deduction - do not copy other states' settings.",
            "<strong>Multi-state teams:</strong> apply each state's slab by work location - see the Maharashtra, Karnataka and West Bengal pages.",
            "<strong>Foreign-owned companies:</strong> align PT with TDS, PF, ESI and labour code compliance from day one.",
            "<strong>Arrears:</strong> clear missed payments and filings before notices escalate.",
            "<strong>Records:</strong> keep monthly deduction and payment records for each employee.")
         + call_box("Telangana PT help", ["Registration and enrolment",
                                          "Payroll PT set-up and filings",
                                          "Arrears and notice replies",
                                          "Multi-state PT mapping",
                                          "Payroll outsourcing for Hyderabad teams"],
                    "Employees and salaries, registration / PTIN, payroll, payments, notices.")
         + sources("Telangana Tax on Professions, Trades, Callings and Employments Act (as adapted); Constitution of India Article 276; FactoHR, Zoho Payroll Academy, IndiaFilings, StartupGrantsIndia, Kredily, Taxaj, greytHR, ClearTax, Calcguru and Aditya Birla Capital guides; site Maharashtra, Karnataka and West Bengal PT and payroll outsourcing pages.")),
    ],
    faqs=[("What is the professional tax slab in Telangana?", "Up to 15,000 a month: nil. 15,001 to 20,000: 150 a month. Above 20,000: 200 a month (2,400 a year)."),
          ("Has Telangana professional tax changed in 2026?", "Sources report the slab is unchanged for 2026-27."),
          ("Is there a February extra deduction in Telangana?", "No separate February amount is reported - the top band is 200 every month."),
          ("Who pays professional tax in Telangana?", "Employers deduct it from salaries and pay it to the state; businesses and professionals also have enrolment obligations."),
          ("Where are Telangana PT returns filed?", "Online on the Telangana Commercial Taxes portal against the employer's PTIN."),
          ("What should I send to start?", "WhatsApp +91 78018 87130 or email info@bharatquantumprospera.com with employees and salaries, registration / PTIN, payroll and payments. Or book a call directly.")],
    related=[("professional-tax-karnataka-2026-slab-25000-200-per-month-300-february-2500-employer-registration-enrolment-e-prerana-20th-due-date-interest.html", "Professional tax in Karnataka"),
             ("professional-tax-west-bengal-new-slab-from-1-october-2026-nil-up-to-20000-notification-1407-ft-1607-ft-employer-payroll-due-date.html", "Professional tax in West Bengal"),
             ("professional-tax-maharashtra-2026-ptec-vs-ptrc-difference-slab-men-women-25000-2500-per-year-due-date-employer-deduction-penalty.html", "Professional tax in Maharashtra"),
             ("payroll-outsourcing-services-india-tds-salary-form-138-pf-esi-professional-tax-payslips-foreign-subsidiary-2026.html", "Payroll outsourcing")],
    cta_h="Employing staff in Telangana?", cta_b=C,
    keywords="professional tax telangana, telangana professional tax slab 2026, professional tax hyderabad, telangana pt 15000 150 200, professional tax telangana employer, ptin telangana, professional tax telangana payment, telangana commercial taxes professional tax, professional tax telangana 2400, pt telangana it companies",
    desc="Professional tax in Telangana: slab unchanged for 2026-27 - nil up to 15,000 a month, 150 for 15,001-20,000, 200 above 20,000 (2,400 a year, no February extra); employer deducts and files online against PTIN; due dates and penalties to be confirmed on the state portal.",
    howto={"name": "How to comply with Telangana professional tax", "description": "Register, configure, pay, file.", "steps": [
        {"name": "Register", "text": "Employer registration and enrolment; obtain PTIN."},
        {"name": "Configure payroll", "text": "Nil up to 15,000; 150 and 200 bands; no February extra."},
        {"name": "Pay and file", "text": "Deposit and file online by the state's due dates."},
        {"name": "Keep records", "text": "Monthly deduction and payment records per employee."}]})]

for p in PAGES:
    html = page(slug=p["slug"], title=p["title"], description=p["desc"], keywords=p["keywords"], hero_kicker=p["kicker"],
                hero_title_html=f'{p["title"]}, <em>{p["em"]}</em>', hero_lead=p["lead"], sections=p["sections"], faqs=p["faqs"],
                related=[(h, "Related", t) for h, t in p["related"]], cta_headline=p["cta_h"], cta_body=p["cta_b"], howto=p["howto"])
    write_page(p["slug"], html)
print("Batch RS complete")
