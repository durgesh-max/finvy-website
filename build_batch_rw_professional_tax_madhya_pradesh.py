# -*- coding: utf-8 -*-
"""Batch RW (1 Dec 2026): Professional tax in Madhya Pradesh - Madhya Pradesh Vritti Kar Adhiniyam, 1995, administered by the
Commercial Tax Department (mptax.mp.gov.in - no menu paths). Slab is set on ANNUAL salary, unlike most states (Calcguru FY 2026-27,
BankBazaar, Zoho, Kredily, factoHR, IndiaFilings, Digit, Keka): annual salary up to 2,25,000 nil; 2,25,001-3,00,000: 1,500 a year;
3,00,001-4,00,000: 2,000 a year; above 4,00,000: 2,500 a year. Monthly payroll equivalents (Calcguru / others): nil up to 18,750 a
month; 125 a month (18,751-25,000); 167 a month (25,001-33,333); top band 208 a month for 11 months and 212 in the last month (2,500).
Within the 2,500 constitutional cap (Article 276). Due dates and penalties not consistently stated - not asserted.
Demand: sweep ac340 (30 Nov 2026) state PT cluster; site has PT pages for Maharashtra, Karnataka, West Bengal, Telangana, Tamil Nadu,
Andhra Pradesh, Gujarat. Indore, Bhopal employers and IT / manufacturing units. Telangana shops act deferred - sources conflict on
renewal / validity (factoHR, Keka, greytHR, CSIS, Bombay Chamber Apr 2026). User steer 26 Nov 2026.
No fees; no due date or penalty asserted; no portal menu paths. advisory_lib.contact() is not used."""
import advisory_lib as A
from advisory_lib import ul, table, call_box, sources
from build_lib import page, write_page

A.UPDATED = "Last updated: 1 December 2026."
SLUG = "professional-tax-madhya-pradesh-2026-annual-slab-225000-nil-1500-2000-2500-208-212-per-month-employer-indore-bhopal"

C = ("WhatsApp +91 78018 87130 or email info@bharatquantumprospera.com with your number of employees in Madhya Pradesh and their annual "
     "salaries, PT registration and enrolment details, recent payroll and payments, and any notice. Or book a call directly.")
PAGES = [dict(
    slug=SLUG,
    title="Professional Tax in Madhya Pradesh (2026): Annual Slab, Nil up to 2,25,000, 1,500 / 2,000 / 2,500 a Year, 208 and 212 a Month",
    em="an annual slab - which trips up payroll set up for monthly states.",
    kicker="/ Employers, startups and units in Indore, Bhopal and Madhya Pradesh &middot; State taxes &middot; Updated 2026-12-01",
    lead=("<strong>Madhya Pradesh sets professional tax on annual salary: nil up to 2,25,000 a year, 1,500 from 2,25,001 to 3,00,000, 2,000 from 3,00,001 to 4,00,000, and 2,500 above 4,00,000. "
          "At the top band employers usually deduct 208 a month for eleven months and 212 in the last month. "
          "The tax falls under the Madhya Pradesh Vritti Kar Adhiniyam, 1995 and is administered by the state's Commercial Tax Department.</strong>"),
    sections=[
        ("/ Slab", "Madhya Pradesh at a glance.",
         table(["Annual salary", "PT a year", "Typical monthly deduction"], [
             ["Up to 2,25,000", "Nil", "Nil (up to 18,750 a month)"],
             ["2,25,001 - 3,00,000", "1,500", "125"],
             ["3,00,001 - 4,00,000", "2,000", "167"],
             ["Above 4,00,000", "2,500", "208 for 11 months, 212 in the last"]])
         + ul("<strong>Annual, not monthly:</strong> the band depends on yearly salary - monthly figures are payroll equivalents.",
              "<strong>Cap:</strong> 2,500 a year, the constitutional maximum.",
              "<strong>Not covered here:</strong> due dates and penalties were not consistently stated in the sources reviewed - confirm with the Commercial Tax Department.")),
        ("/ Practical points", "Payroll set-up in Madhya Pradesh.",
         ul("<strong>Project annual salary:</strong> place each employee in a band using expected yearly pay, and true up for mid-year joiners and increments.",
            "<strong>Last-month adjustment:</strong> at the top band, the final month carries 212 so the year totals 2,500.",
            "<strong>Register before payroll:</strong> employer registration and business enrolment with the Commercial Tax Department.",
            "<strong>Multi-state teams:</strong> apply each state's slab by work location - see the other state PT pages.",
            "<strong>Arrears and notices:</strong> clear missed deposits promptly.",
            "<strong>Payroll outsourcing:</strong> align PT with TDS, PF and ESI.")
         + call_box("Madhya Pradesh PT help", ["Registration and enrolment",
                                               "Annual-slab payroll set-up",
                                               "Arrears and notice replies",
                                               "Multi-state PT mapping",
                                               "Payroll outsourcing"],
                    "Employees and salaries, registration, payroll, payments, notices.")
         + sources("Madhya Pradesh Vritti Kar Adhiniyam, 1995; Constitution of India Article 276; Calcguru FY 2026-27 slab, BankBazaar, Zoho Payroll Academy, Kredily, factoHR, IndiaFilings, Digit and Keka guides; site state PT pages and payroll outsourcing.")),
    ],
    faqs=[("What is the professional tax slab in Madhya Pradesh?", "Annual salary up to 2,25,000: nil; 2,25,001-3,00,000: 1,500; 3,00,001-4,00,000: 2,000; above 4,00,000: 2,500 a year."),
          ("Is Madhya Pradesh professional tax monthly or annual?", "The slab is set on annual salary; employers deduct monthly equivalents through payroll."),
          ("Why is the deduction 212 in one month?", "At the top band, 208 for eleven months plus 212 in the last month makes 2,500 for the year."),
          ("What is the maximum professional tax in Madhya Pradesh?", "2,500 a year, the constitutional cap."),
          ("Which law governs Madhya Pradesh professional tax?", "The Madhya Pradesh Vritti Kar Adhiniyam, 1995, administered by the Commercial Tax Department."),
          ("What should I send to start?", "WhatsApp +91 78018 87130 or email info@bharatquantumprospera.com with employees and salaries, registration, payroll and payments. Or book a call directly.")],
    related=[("professional-tax-andhra-pradesh-2026-slab-nil-up-to-15000-150-200-per-month-2400-per-year-employer-registration-enrolment-visakhapatnam-vijayawada.html", "Professional tax in Andhra Pradesh"),
             ("professional-tax-maharashtra-2026-ptec-vs-ptrc-difference-slab-men-women-25000-2500-per-year-due-date-employer-deduction-penalty.html", "Professional tax in Maharashtra"),
             ("professional-tax-and-shop-establishment-registration-gujarat-ahmedabad-2026.html", "Professional tax and shop act in Gujarat"),
             ("payroll-outsourcing-services-india-tds-salary-form-138-pf-esi-professional-tax-payslips-foreign-subsidiary-2026.html", "Payroll outsourcing")],
    cta_h="Employing staff in Madhya Pradesh?", cta_b=C,
    keywords="professional tax madhya pradesh, mp professional tax slab 2026, professional tax indore, professional tax bhopal, madhya pradesh vritti kar, mp professional tax 225000, professional tax 208 212 madhya pradesh, mp pt annual slab, mp commercial tax professional tax, professional tax madhya pradesh employer",
    desc="Professional tax in Madhya Pradesh: annual slab - nil up to 2,25,000, 1,500 (to 3,00,000), 2,000 (to 4,00,000), 2,500 above; top band 208 a month for 11 months and 212 in the last; Madhya Pradesh Vritti Kar Adhiniyam, 1995; due dates and penalties to be confirmed.",
    howto={"name": "How to comply with Madhya Pradesh professional tax", "description": "Register, band, deduct, record.", "steps": [
        {"name": "Register and enrol", "text": "Employer registration and business enrolment."},
        {"name": "Band by annual salary", "text": "Nil, 1,500, 2,000 or 2,500 a year."},
        {"name": "Deduct monthly", "text": "125, 167 or 208 a month; 212 in the last month at the top band."},
        {"name": "Keep records", "text": "Deductions and deposits per employee; true up for changes."}]})]

for p in PAGES:
    html = page(slug=p["slug"], title=p["title"], description=p["desc"], keywords=p["keywords"], hero_kicker=p["kicker"],
                hero_title_html=f'{p["title"]}, <em>{p["em"]}</em>', hero_lead=p["lead"], sections=p["sections"], faqs=p["faqs"],
                related=[(h, "Related", t) for h, t in p["related"]], cta_headline=p["cta_h"], cta_body=p["cta_b"], howto=p["howto"])
    write_page(p["slug"], html)
print("Batch RW complete")
