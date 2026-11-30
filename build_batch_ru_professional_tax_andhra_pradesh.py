# -*- coding: utf-8 -*-
"""Batch RU (1 Dec 2026): Professional tax in Andhra Pradesh - levied under the Andhra Pradesh Tax on Professions, Trades, Callings and
Employments Act, 1987 (First Schedule cited by Calcguru); salary slab for FY 2026-27 consistent across sources (Kredily, ClearTax, Tally,
Calcguru, greytHR, StartupGrantsIndia): monthly salary up to 15,000 nil; 15,001-20,000: 150 a month; 20,001 and above: 200 a month - 2,400
a year at the top band, within the 2,500 constitutional cap; employer deducts from salary and deposits with the state through the AP
Commercial Taxes department (online - no menu paths); employer registration and enrolment for businesses / professionals; due date (one
source says the 10th of the following month) and penalty amounts not consistently stated - not asserted; same three-band structure as
Telangana (shared origin of the 1987 Act); Visakhapatnam, Vijayawada and Amaravati employers and IT / pharma companies need payroll set-up.
Demand: sweep ac340 (30 Nov 2026) state PT cluster; site now has PT pages for Maharashtra, Karnataka, West Bengal, Telangana, Tamil Nadu and
Gujarat. User steer 26 Nov 2026.
Facts (verified by web search 1 Dec 2026 - Kredily, ClearTax, Tally state-wise guide, Calcguru FY 2026-27 slab, greytHR, StartupGrantsIndia,
BankBazaar, IndiaFilings, Zoho). No fees; due date and penalties not asserted; no portal menu paths. advisory_lib.contact() is not used."""
import advisory_lib as A
from advisory_lib import ul, table, call_box, sources
from build_lib import page, write_page

A.UPDATED = "Last updated: 1 December 2026."
SLUG = "professional-tax-andhra-pradesh-2026-slab-nil-up-to-15000-150-200-per-month-2400-per-year-employer-registration-enrolment-visakhapatnam-vijayawada"

C = ("WhatsApp +91 78018 87130 or email info@bharatquantumprospera.com with your number of employees in Andhra Pradesh and their salary "
     "bands, PT registration and enrolment details, recent payroll and payments, and any notice. Or book a call directly.")
PAGES = [dict(
    slug=SLUG,
    title="Professional Tax in Andhra Pradesh (2026): Nil up to 15,000, 150 and 200 a Month, 2,400 a Year, Employer Registration and Enrolment",
    em="the same three bands as Telangana - set up payroll once, correctly.",
    kicker="/ Employers, IT and pharma companies, startups in Visakhapatnam, Vijayawada and Andhra Pradesh &middot; State taxes &middot; Updated 2026-12-01",
    lead=("<strong>Andhra Pradesh charges no professional tax on monthly salary up to 15,000, 150 a month from 15,001 to 20,000, and 200 a month above 20,000 - 2,400 a year at the top band. "
          "Employers deduct PT from salaries and deposit it with the state's Commercial Taxes department, and businesses and professionals also hold enrolment for their own PT. "
          "The slab mirrors Telangana's, which helps companies with teams in both states.</strong>"),
    sections=[
        ("/ Slab and registration", "Andhra Pradesh at a glance.",
         table(["Monthly salary", "PT a month", "PT a year"], [
             ["Up to 15,000", "Nil", "Nil"],
             ["15,001 - 20,000", "150", "1,800"],
             ["Above 20,000", "200", "2,400"]])
         + ul("<strong>Employer duties:</strong> registration to deduct and deposit employees' PT; enrolment for the business's own PT.",
              "<strong>Cap:</strong> PT cannot exceed 2,500 per person a year.",
              "<strong>Not covered here:</strong> due dates and penalties were not consistently stated in the sources reviewed - confirm with the AP Commercial Taxes department.")),
        ("/ Practical points", "Payroll set-up in Andhra Pradesh.",
         ul("<strong>Register before the first payroll:</strong> obtain employer registration and enrolment.",
            "<strong>Same as Telangana:</strong> the bands match - but registrations and payments are separate for each state.",
            "<strong>No February extra:</strong> unlike Maharashtra and Karnataka, the top band is a flat 200 a month.",
            "<strong>Multi-state teams:</strong> apply the slab by work location - see the other state PT pages.",
            "<strong>Arrears and notices:</strong> clear missed deposits promptly.",
            "<strong>Payroll outsourcing:</strong> align PT with TDS, PF and ESI.")
         + call_box("Andhra Pradesh PT help", ["Registration and enrolment",
                                               "Payroll PT set-up and deposits",
                                               "Arrears and notice replies",
                                               "Multi-state PT mapping",
                                               "Payroll outsourcing"],
                    "Employees and salaries, registration, payroll, payments, notices.")
         + sources("Andhra Pradesh Tax on Professions, Trades, Callings and Employments Act, 1987; Constitution of India Article 276; Kredily, ClearTax, Tally, Calcguru, greytHR, StartupGrantsIndia, BankBazaar, IndiaFilings and Zoho guides; site Telangana, Tamil Nadu and other state PT pages and payroll outsourcing.")),
    ],
    faqs=[("What is the professional tax slab in Andhra Pradesh?", "Up to 15,000 a month: nil. 15,001 to 20,000: 150 a month. Above 20,000: 200 a month (2,400 a year)."),
          ("Is Andhra Pradesh professional tax the same as Telangana?", "The salary bands are the same, but registration and payments are separate for each state."),
          ("Who pays professional tax in Andhra Pradesh?", "Employers deduct it from salaries and deposit it; businesses and professionals also pay their own PT under enrolment."),
          ("What is the maximum professional tax in Andhra Pradesh?", "2,400 a year at the top band, within the 2,500 constitutional cap."),
          ("When is Andhra Pradesh PT due?", "Due dates were not consistently stated in the sources reviewed - confirm with the AP Commercial Taxes department."),
          ("What should I send to start?", "WhatsApp +91 78018 87130 or email info@bharatquantumprospera.com with employees and salaries, registration, payroll and payments. Or book a call directly.")],
    related=[("professional-tax-telangana-2026-slab-nil-up-to-15000-150-200-per-month-2400-per-year-employer-ptin-hyderabad-payroll.html", "Professional tax in Telangana"),
             ("professional-tax-tamil-nadu-chennai-2026-half-yearly-slab-21000-nil-1250-30-september-31-march-greater-chennai-corporation-revision.html", "Professional tax in Tamil Nadu"),
             ("professional-tax-karnataka-2026-slab-25000-200-per-month-300-february-2500-employer-registration-enrolment-e-prerana-20th-due-date-interest.html", "Professional tax in Karnataka"),
             ("payroll-outsourcing-services-india-tds-salary-form-138-pf-esi-professional-tax-payslips-foreign-subsidiary-2026.html", "Payroll outsourcing")],
    cta_h="Employing staff in Andhra Pradesh?", cta_b=C,
    keywords="professional tax andhra pradesh, andhra pradesh professional tax slab 2026, professional tax visakhapatnam, professional tax vijayawada, ap professional tax 15000 150 200, professional tax andhra pradesh employer, ap pt registration enrolment, professional tax andhra pradesh 2400, ap commercial taxes professional tax, pt andhra pradesh payroll",
    desc="Professional tax in Andhra Pradesh: nil up to 15,000 a month, 150 for 15,001-20,000, 200 above 20,000 (2,400 a year); employer registration and business enrolment with the AP Commercial Taxes department; same bands as Telangana; due dates and penalties to be confirmed.",
    howto={"name": "How to comply with Andhra Pradesh professional tax", "description": "Register, configure, deposit, record.", "steps": [
        {"name": "Register and enrol", "text": "Employer registration and business enrolment."},
        {"name": "Configure payroll", "text": "Nil up to 15,000; 150 and 200 bands."},
        {"name": "Deposit", "text": "Pay with the Commercial Taxes department by the notified dates."},
        {"name": "Keep records", "text": "Monthly deductions and deposits per employee."}]})]

for p in PAGES:
    html = page(slug=p["slug"], title=p["title"], description=p["desc"], keywords=p["keywords"], hero_kicker=p["kicker"],
                hero_title_html=f'{p["title"]}, <em>{p["em"]}</em>', hero_lead=p["lead"], sections=p["sections"], faqs=p["faqs"],
                related=[(h, "Related", t) for h, t in p["related"]], cta_headline=p["cta_h"], cta_body=p["cta_b"], howto=p["howto"])
    write_page(p["slug"], html)
print("Batch RU complete")
