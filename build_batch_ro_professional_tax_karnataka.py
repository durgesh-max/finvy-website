# -*- coding: utf-8 -*-
"""Batch RO (30 Nov 2026): Professional tax in Karnataka - levied under the Karnataka Tax on Professions, Trades, Callings and Employments
Act, 1976; salary slab (RegisterKaro, Calcguru and others - most recent sources): monthly salary below 25,000 nil; 25,000 and above 200 a
month with 300 in February, 2,500 a year; some older guides (IndiaFilings, an older BankBazaar table) still show a 15,000 threshold - the
25,000 figure is the better supported current position (rules effective 1 April 2025 per Calcguru) - confirm on the state portal; employers
hold a registration certificate for payroll deduction and an enrolment certificate for their own PT; compliance on the e-PRERANA portal
(Aditya Birla Capital, Calcguru); employer deducts monthly, files returns and pays by the 20th of the following month (Kredily - confirm);
late payment interest 1.25% a month (Kredily, BankBazaar); a penalty cap figure cited by one source is not stated (unverified); cap of 2,500
per person a year (Article 276); multi-state employers register state by state; foreign-owned subsidiaries in Bengaluru commonly need both
certificates.
Demand: sweep ac340 (30 Nov 2026), all 7 markets: 'professional tax karnataka slab / payment / login' (0.50), 'professional tax penalty and
interest in karnataka' (0.40); site has Gujarat and Maharashtra PT pages only. Bengaluru employers and startups need payroll compliance help.
User steer 26 Nov 2026.
Facts (verified by web search 30 Nov 2026 - BankBazaar Karnataka PT slab, RegisterKaro PT slab rates, Kredily Karnataka PT, IndiaFilings,
ClearTax, Aditya Birla Capital, Calcguru). No fees; no penalty cap; no portal menu paths. advisory_lib.contact() is not used."""
import advisory_lib as A
from advisory_lib import ul, table, call_box, sources
from build_lib import page, write_page

A.UPDATED = "Last updated: 30 November 2026."
SLUG = "professional-tax-karnataka-2026-slab-25000-200-per-month-300-february-2500-employer-registration-enrolment-e-prerana-20th-due-date-interest"

C = ("WhatsApp +91 78018 87130 or email info@bharatquantumprospera.com with your entity type, number of employees in Karnataka and "
     "their salary bands, whether you hold the employer registration and enrolment certificates, past returns and payments, and any "
     "notice. Or book a call directly.")
PAGES = [dict(
    slug=SLUG,
    title="Professional Tax in Karnataka (2026): Slab of 200 a Month Above 25,000, 300 in February, Employer Registration and Enrolment, Due Date and Interest",
    em="the threshold moved to 25,000 - check your payroll settings.",
    kicker="/ Employers, startups and foreign-owned subsidiaries in Bengaluru and Karnataka &middot; State taxes &middot; Updated 2026-11-30",
    lead=("<strong>In Karnataka, employees earning 25,000 a month or more pay professional tax of 200 a month and 300 in February - 2,500 a year - while those below 25,000 pay nothing, per current sources (older guides still show 15,000). "
          "Employers need a registration certificate to deduct and pay employees' PT and an enrolment certificate for their own, with compliance on the e-PRERANA portal. "
          "Payment is reported due by the 20th of the following month, and late payment attracts interest of 1.25% a month.</strong>"),
    sections=[
        ("/ Slab and compliance", "Karnataka at a glance.",
         table(["Point", "Position"], [
             ["Salary below 25,000 a month", "Nil"],
             ["Salary 25,000 and above", "200 a month; 300 in February; 2,500 a year"],
             ["Older threshold", "15,000 in older guides - 25,000 is the better supported current figure"],
             ["Employer registration", "To deduct and deposit employees' PT"],
             ["Enrolment", "For the business / employer's own PT"],
             ["Portal", "e-PRERANA"],
             ["Due date (reported)", "By the 20th of the following month - confirm on the portal"],
             ["Interest on late payment", "1.25% a month"]])
         + ul("<strong>Cap:</strong> professional tax cannot exceed 2,500 per person a year under the Constitution.",
              "<strong>Penalties:</strong> beyond interest, penalties apply under the Act - amounts not quoted here; check before settling arrears.")),
        ("/ Practical points", "Payroll set-up for Karnataka.",
         ul("<strong>Update the threshold:</strong> payroll set to the old 15,000 limit over-deducts from employees between 15,000 and 25,000.",
            "<strong>February:</strong> configure the 300 deduction so the annual total reaches 2,500.",
            "<strong>New entities:</strong> foreign-owned subsidiaries in Bengaluru usually need both registration and enrolment from the first payroll.",
            "<strong>Multi-state teams:</strong> each state has its own PT rules - see the Maharashtra and Gujarat pages.",
            "<strong>Arrears:</strong> pay with interest and file pending returns before notices escalate.",
            "<strong>Payroll outsourcing:</strong> align PT with TDS, PF and ESI runs.")
         + call_box("Karnataka PT help", ["Registration and enrolment",
                                          "Payroll PT set-up and returns",
                                          "Arrears and interest computation",
                                          "Notice replies",
                                          "Multi-state payroll mapping"],
                    "Entity type, employees and salaries, certificates, past returns, notices.")
         + sources("Karnataka Tax on Professions, Trades, Callings and Employments Act, 1976; Constitution of India Article 276; BankBazaar, RegisterKaro, Kredily, IndiaFilings, ClearTax, Aditya Birla Capital and Calcguru guides; site Maharashtra and Gujarat professional tax and payroll outsourcing pages.")),
    ],
    faqs=[("What is the professional tax slab in Karnataka?", "Below 25,000 a month: nil. 25,000 and above: 200 a month with 300 in February, totalling 2,500 a year. Older guides show a 15,000 threshold."),
          ("When is professional tax due in Karnataka?", "Reported as the 20th of the following month for employers' payments and returns - confirm on the e-PRERANA portal."),
          ("What is the interest on late professional tax in Karnataka?", "1.25% a month on late payment, as reported by payroll and tax guides."),
          ("Do employers need both registration and enrolment in Karnataka?", "Generally yes - registration to deduct employees' PT and enrolment for the employer's own PT."),
          ("Is professional tax deducted for salary below 25,000 in Karnataka?", "No, under the current threshold. Check that payroll is not using the older 15,000 limit."),
          ("What should I send to start?", "WhatsApp +91 78018 87130 or email info@bharatquantumprospera.com with entity type, employees and salaries, certificates, past returns and notices. Or book a call directly.")],
    related=[("professional-tax-maharashtra-2026-ptec-vs-ptrc-difference-slab-men-women-25000-2500-per-year-due-date-employer-deduction-penalty.html", "Professional tax in Maharashtra"),
             ("professional-tax-and-shop-establishment-registration-gujarat-ahmedabad-2026.html", "Professional tax in Gujarat"),
             ("payroll-outsourcing-services-india-tds-salary-form-138-pf-esi-professional-tax-payslips-foreign-subsidiary-2026.html", "Payroll outsourcing"),
             ("labour-code-compliance-checklist-for-employers-india-2026-four-labour-codes-50-percent-wages-appointment-letter-fixed-term-gratuity-central-state-rules.html", "Labour code compliance checklist")],
    cta_h="Employing staff in Karnataka?", cta_b=C,
    keywords="professional tax karnataka, professional tax karnataka slab, karnataka professional tax 25000, professional tax karnataka due date, professional tax karnataka interest 1.25, karnataka pt registration enrolment, e-prerana professional tax, professional tax bangalore, professional tax karnataka february 300, pt karnataka employer",
    desc="Professional tax in Karnataka: below 25,000 a month nil; 25,000 and above 200 a month with 300 in February (2,500 a year) - older guides show 15,000; employer registration and enrolment on e-PRERANA; due by the 20th of the following month (reported); interest 1.25% a month.",
    howto={"name": "How to comply with Karnataka professional tax", "description": "Register, configure, pay, file.", "steps": [
        {"name": "Register and enrol", "text": "Registration for payroll deduction; enrolment for the employer."},
        {"name": "Configure payroll", "text": "25,000 threshold, 200 a month, 300 in February."},
        {"name": "Pay and file", "text": "By the 20th of the following month on e-PRERANA (confirm)."},
        {"name": "Clear arrears", "text": "Pay with interest and file pending returns."}]})]

for p in PAGES:
    html = page(slug=p["slug"], title=p["title"], description=p["desc"], keywords=p["keywords"], hero_kicker=p["kicker"],
                hero_title_html=f'{p["title"]}, <em>{p["em"]}</em>', hero_lead=p["lead"], sections=p["sections"], faqs=p["faqs"],
                related=[(h, "Related", t) for h, t in p["related"]], cta_headline=p["cta_h"], cta_body=p["cta_b"], howto=p["howto"])
    write_page(p["slug"], html)
print("Batch RO complete")
