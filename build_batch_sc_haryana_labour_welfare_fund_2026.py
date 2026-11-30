# -*- coding: utf-8 -*-
"""Batch SC (1 Dec 2026): Haryana Labour Welfare Fund contribution revised 2026 - Haryana Labour Welfare Board notification
HLWB/REV/2026/3436 dated 8 May 2026 (TeamLease RegTech 10 May 2026; SCC Online 11 May 2026): employee contribution 0.2% of salary /
wages subject to a maximum of 35 a month (up from 34, which applied from 1 January 2025), effective 1 January 2026; employer contributes
twice the employee share (so up to 70 a month - greytHR); ceiling to be indexed annually to CPI from 1 January each year (TeamLease).
greytHR FAQ says 'effective May 2026' - conflict with 1 January 2026; page attributes both and suggests checking Jan-Apr 2026 payroll.
Act: Punjab Labour Welfare Fund Act, 1965 as applied to Haryana (TeamLease tag) / described by SCC as the Haryana Labour Welfare Fund Act
- page says 'labour welfare fund law applicable in Haryana'. Cap binds above 17,500 a month salary (arithmetic: 35 / 0.2%). Deposit
frequency, due dates, penalties and coverage details not stated in the sources - not asserted. Statutory contributions are levies, not
fees. Other states' LWF rates conflict across guides (salarybox, futurex, ezhrm, Zoho) - a state-wise page deferred. Demand: Gurugram /
Faridabad / Manesar employers; payroll compliance; user steer 26 Nov 2026. No fees; no penalties; no portal menu paths."""
import advisory_lib as A
from advisory_lib import ul, table, call_box, sources
from build_lib import page, write_page

A.UPDATED = "Last updated: 1 December 2026."
SLUG = "haryana-labour-welfare-fund-contribution-revised-2026-35-employee-70-employer-0-2-percent-cap-1-january-2026-gurugram-payroll"

C = ("WhatsApp +91 78018 87130 or email info@bharatquantumprospera.com with your number of employees in Haryana and their salary bands, "
     "LWF registration details, deductions and deposits for 2026, and any notice. Or book a call directly.")
PAGES = [dict(
    slug=SLUG,
    title="Haryana Labour Welfare Fund Contribution Revised (2026): Employee Cap 35, Employer 70, 0.2% of Salary, Effective 1 January 2026",
    em="a small change - but Gurugram payrolls may owe arrears for early 2026.",
    kicker="/ Employers, IT and GCC companies, startups in Gurugram, Faridabad, Manesar and Haryana &middot; Labour compliance &middot; Updated 2026-12-01",
    lead=("<strong>The Haryana Labour Welfare Board raised the cap on employee contributions to the labour welfare fund from 34 to 35 a month, by notification HLWB/REV/2026/3436 dated 8 May 2026, effective 1 January 2026. "
          "The employee pays 0.2% of salary up to that cap, and the employer pays twice the employee's share - up to 70 a month. "
          "Because the notice came in May but applies from January, payroll for January to April 2026 may need a catch-up.</strong>"),
    sections=[
        ("/ What changed", "Haryana LWF at a glance.",
         table(["Point", "Position (as reported)"], [
             ["Employee contribution", "0.2% of salary or wages, up to 35 a month (was 34)"],
             ["Employer contribution", "Twice the employee share - up to 70 a month"],
             ["Notification", "HLWB/REV/2026/3436, dated 8 May 2026"],
             ["Effective from", "1 January 2026 (one payroll FAQ says May 2026)"],
             ["Previous cap", "34 a month, from 1 January 2025"],
             ["Future revisions", "Ceiling indexed to CPI each 1 January (reported)"]])
         + ul("<strong>When the cap applies:</strong> at 0.2%, the 35 cap is reached at salary above 17,500 a month.",
              "<strong>Date conflict:</strong> two sources give 1 January 2026; one payroll FAQ says May 2026 - check the notification for your payroll.",
              "<strong>Not covered here:</strong> deposit frequency, due dates and penalties were not stated in the sources reviewed - confirm with the Haryana Labour Welfare Board.")),
        ("/ Employer checklist", "Getting it right.",
         ul("<strong>Update payroll:</strong> apply the 35 / 70 caps.",
            "<strong>Review January-April 2026:</strong> if the old 34 cap was used, work out any shortfall with your adviser.",
            "<strong>Watch 1 January 2027:</strong> the ceiling is reported to be indexed to CPI each year.",
            "<strong>Records:</strong> keep employee-wise deductions and employer shares with deposit proof.",
            "<strong>Multi-state teams:</strong> labour welfare fund rules and rates differ by state - do not copy Haryana settings elsewhere.",
            "<strong>Payroll outsourcing:</strong> align LWF with PF, ESI, TDS and the labour codes.")
         + call_box("Haryana labour welfare fund", ["Payroll update for the 2026 caps",
                                                    "January-April 2026 catch-up",
                                                    "Registration and deposits",
                                                    "Notice replies",
                                                    "Multi-state payroll"],
                    "Employees and salaries, LWF registration, deductions, deposits, notices.")
         + sources("Haryana Labour Welfare Board notification HLWB/REV/2026/3436 dated 8 May 2026 (as reported); TeamLease RegTech (10 May 2026); SCC Online (11 May 2026); greytHR knowledge base; labour welfare fund law applicable in Haryana; site payroll outsourcing and labour code pages.")),
    ],
    faqs=[("What is the Haryana labour welfare fund contribution in 2026?", "Employee: 0.2% of salary up to 35 a month; employer: twice that, up to 70 a month."),
          ("When did the Haryana LWF change take effect?", "1 January 2026, per the notification dated 8 May 2026; one payroll FAQ refers to May 2026."),
          ("What was the earlier Haryana LWF cap?", "34 a month for employees, from 1 January 2025."),
          ("Will the Haryana LWF cap change again?", "Reports say the ceiling is indexed to the consumer price index each 1 January."),
          ("Do I need to correct January to April 2026 payroll?", "If the old cap was applied, check with your adviser whether a catch-up is needed."),
          ("What should I send to start?", "WhatsApp +91 78018 87130 or email info@bharatquantumprospera.com with employees, salaries, LWF registration and deposits. Or book a call directly.")],
    related=[("labour-code-compliance-checklist-for-employers-india-2026-four-labour-codes-50-percent-wages-appointment-letter-fixed-term-gratuity-central-state-rules.html", "Labour code compliance checklist"),
             ("professional-tax-state-wise-india-2026-slab-rates-maharashtra-karnataka-west-bengal-telangana-tamil-nadu-odisha-abolished-employer-guide.html", "Professional tax state-wise"),
             ("shop-and-establishment-registration-delhi-2026-amendment-act-20-employees-night-shift-women-144-hours-overtime-renewal-removed.html", "Shop and establishment registration in Delhi"),
             ("payroll-outsourcing-services-india-tds-salary-form-138-pf-esi-professional-tax-payslips-foreign-subsidiary-2026.html", "Payroll outsourcing")],
    cta_h="Running payroll in Haryana?", cta_b=C,
    keywords="haryana labour welfare fund 2026, haryana lwf contribution revised, haryana lwf 35 70, haryana labour welfare fund 0.2 percent, hlwb notification 2026, haryana lwf effective january 2026, labour welfare fund gurugram, haryana lwf employer contribution, lwf haryana cpi indexation, haryana lwf payroll",
    desc="Haryana Labour Welfare Fund contribution revised 2026: employee 0.2% of salary up to 35 a month (was 34), employer twice - up to 70; notification HLWB/REV/2026/3436 dated 8 May 2026, effective 1 January 2026; CPI indexation; payroll catch-up checklist.",
    howto={"name": "How to apply the 2026 Haryana LWF revision", "description": "Update, review, record, monitor.", "steps": [
        {"name": "Update payroll", "text": "Employee 0.2% up to 35; employer twice."},
        {"name": "Review early 2026", "text": "Check January-April 2026 deductions."},
        {"name": "Keep records", "text": "Employee-wise deductions and deposits."},
        {"name": "Monitor", "text": "Watch the 1 January indexation."}]})]

for p in PAGES:
    html = page(slug=p["slug"], title=p["title"], description=p["desc"], keywords=p["keywords"], hero_kicker=p["kicker"],
                hero_title_html=f'{p["title"]}, <em>{p["em"]}</em>', hero_lead=p["lead"], sections=p["sections"], faqs=p["faqs"],
                related=[(h, "Related", t) for h, t in p["related"]], cta_headline=p["cta_h"], cta_body=p["cta_b"], howto=p["howto"])
    write_page(p["slug"], html)
print("Batch SC complete")
