# -*- coding: utf-8 -*-
"""Batch RY (1 Dec 2026): Professional tax in Assam - Assam Professions, Trades, Callings and Employments Taxation Act, 1947,
administered by the Commissionerate of Taxes, Assam (no menu paths). Revised salary slab from 1 April 2025 (greytHR help article on the
April 2025 revision, StartupGrantsIndia FY 2026-27, Calcguru main Assam page, Digit, factoHR): monthly salary up to 15,000 nil;
15,001-25,000: 180 a month; above 25,000: 208 a month (2,496 a year) - within the 2,500 annual cap (Article 276). Older 2014 schedule
(nil up to 10,000; 150 for 10,001-15,000; 180; 208) still shown by some guides (Zoho Payroll Academy, one Calcguru Q&A) - conflict noted
on page; the 150 band is described as removed by the 2025 revision. Due dates and penalties not consistently stated - not asserted.
Demand: sweep ac340 PT cluster; Guwahati employers, tea and oil sector units, NE hub companies. Site has PT pages for 8 states plus the
Odisha repeal. User steer 26 Nov 2026. No fees; no due date or penalty asserted; no portal menu paths. advisory_lib.contact() is not used."""
import advisory_lib as A
from advisory_lib import ul, table, call_box, sources
from build_lib import page, write_page

A.UPDATED = "Last updated: 1 December 2026."
SLUG = "professional-tax-assam-2026-revised-slab-april-2025-nil-up-to-15000-180-208-per-month-employer-guwahati-payroll"

C = ("WhatsApp +91 78018 87130 or email info@bharatquantumprospera.com with your number of employees in Assam and their salary bands, "
     "PT registration and enrolment details, recent payroll and payments, and any notice. Or book a call directly.")
PAGES = [dict(
    slug=SLUG,
    title="Professional Tax in Assam (2026): Revised Slab from April 2025, Nil up to 15,000, 180 and 208 a Month, Employer Payroll in Guwahati",
    em="the 150 band went in 2025 - check your payroll was updated.",
    kicker="/ Employers, startups, tea and energy companies in Guwahati and Assam &middot; State taxes &middot; Updated 2026-12-01",
    lead=("<strong>Assam revised its professional tax slab from 1 April 2025: no PT on monthly salary up to 15,000, 180 a month from 15,001 to 25,000, and 208 a month above 25,000 - 2,496 a year at the top band. "
          "Some payroll guides still show the older schedule with nil only up to 10,000 and a 150 band, so payroll set up before 2025 may be over-deducting. "
          "The tax falls under the Assam Professions, Trades, Callings and Employments Taxation Act, 1947.</strong>"),
    sections=[
        ("/ Slab", "Assam at a glance (from 1 April 2025).",
         table(["Monthly salary", "PT a month", "PT a year"], [
             ["Up to 15,000", "Nil", "Nil"],
             ["15,001 - 25,000", "180", "2,160"],
             ["Above 25,000", "208", "2,496"]])
         + ul("<strong>Older schedule:</strong> nil up to 10,000 and 150 for 10,001 to 15,000 - still shown in some guides, but replaced by the 2025 revision per payroll sources.",
              "<strong>Cap:</strong> PT cannot exceed 2,500 a year.",
              "<strong>Not covered here:</strong> due dates and penalties were not consistently stated in the sources reviewed - confirm with the Commissionerate of Taxes, Assam.")),
        ("/ Practical points", "Payroll set-up in Assam.",
         ul("<strong>Check the 2025 change:</strong> staff earning 10,001 to 15,000 a month should no longer have PT deducted.",
            "<strong>Fix past over-deduction:</strong> review deductions since April 2025 and correct them with employees.",
            "<strong>Register before payroll:</strong> employer registration and business enrolment.",
            "<strong>Multi-state teams:</strong> apply each state's slab by work location - see the other state PT pages.",
            "<strong>Arrears and notices:</strong> clear missed deposits promptly.",
            "<strong>Payroll outsourcing:</strong> align PT with TDS, PF and ESI.")
         + call_box("Assam PT help", ["Registration and enrolment",
                                      "Payroll update for the 2025 slab",
                                      "Over-deduction corrections",
                                      "Arrears and notice replies",
                                      "Multi-state payroll"],
                    "Employees and salaries, registration, payroll, payments, notices.")
         + sources("Assam Professions, Trades, Callings and Employments Taxation Act, 1947; Constitution of India Article 276; greytHR on the April 2025 revision, StartupGrantsIndia, Calcguru, Digit and factoHR guides; Zoho Payroll Academy (older schedule); site state PT pages and payroll outsourcing.")),
    ],
    faqs=[("What is the professional tax slab in Assam?", "From 1 April 2025: up to 15,000 a month nil; 15,001-25,000: 180 a month; above 25,000: 208 a month."),
          ("Did Assam change professional tax in 2025?", "Yes. Payroll sources report a revision from 1 April 2025 that raised the nil limit to 15,000 and removed the 150 band."),
          ("What is the maximum professional tax in Assam?", "208 a month, 2,496 a year - within the 2,500 cap."),
          ("Why do some guides show different Assam rates?", "Some still show the older schedule with nil up to 10,000 and a 150 band."),
          ("Which law governs Assam professional tax?", "The Assam Professions, Trades, Callings and Employments Taxation Act, 1947."),
          ("What should I send to start?", "WhatsApp +91 78018 87130 or email info@bharatquantumprospera.com with employees and salaries, registration, payroll and payments. Or book a call directly.")],
    related=[("professional-tax-west-bengal-new-slab-from-1-october-2026-nil-up-to-20000-notification-1407-ft-1607-ft-employer-payroll-due-date.html", "Professional tax in West Bengal"),
             ("odisha-professional-tax-abolished-from-1-april-2026-repeal-ordinance-stop-salary-deduction-arrears-employer-payroll-bhubaneswar.html", "Odisha professional tax abolished"),
             ("professional-tax-madhya-pradesh-2026-annual-slab-225000-nil-1500-2000-2500-208-212-per-month-employer-indore-bhopal.html", "Professional tax in Madhya Pradesh"),
             ("payroll-outsourcing-services-india-tds-salary-form-138-pf-esi-professional-tax-payslips-foreign-subsidiary-2026.html", "Payroll outsourcing")],
    cta_h="Employing staff in Assam?", cta_b=C,
    keywords="professional tax assam, assam professional tax slab 2026, assam professional tax revised april 2025, professional tax guwahati, assam pt 15000 180 208, assam professional tax 2496, assam professions trades callings employments taxation act 1947, assam pt employer, professional tax assam payroll, assam pt old new slab",
    desc="Professional tax in Assam: revised slab from 1 April 2025 - nil up to 15,000 a month, 180 for 15,001-25,000, 208 above (2,496 a year); older 10,000 / 150 schedule still in some guides; Assam Professions, Trades, Callings and Employments Taxation Act, 1947.",
    howto={"name": "How to comply with Assam professional tax", "description": "Register, update, deduct, record.", "steps": [
        {"name": "Register and enrol", "text": "Employer registration and business enrolment."},
        {"name": "Update payroll", "text": "Apply the April 2025 slab: nil up to 15,000; 180; 208."},
        {"name": "Correct past deductions", "text": "Review deductions since April 2025."},
        {"name": "Keep records", "text": "Deductions and deposits per employee."}]})]

for p in PAGES:
    html = page(slug=p["slug"], title=p["title"], description=p["desc"], keywords=p["keywords"], hero_kicker=p["kicker"],
                hero_title_html=f'{p["title"]}, <em>{p["em"]}</em>', hero_lead=p["lead"], sections=p["sections"], faqs=p["faqs"],
                related=[(h, "Related", t) for h, t in p["related"]], cta_headline=p["cta_h"], cta_body=p["cta_b"], howto=p["howto"])
    write_page(p["slug"], html)
print("Batch RY complete")
