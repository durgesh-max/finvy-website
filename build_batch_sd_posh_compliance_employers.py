# -*- coding: utf-8 -*-
"""Batch SD (1 Dec 2026): POSH compliance for employers in India - Sexual Harassment of Women at Workplace (Prevention, Prohibition and
Redressal) Act, 2013. Internal Committee mandatory at workplaces with 10 or more employees; Local Committee by the District Officer for
smaller workplaces / complaints against the employer (PIB overview February 2026; TaxGuru says 'more than 10' - noted). IC: presiding
officer a senior woman employee, at least two employee members, one external member; at least half women (section 4). Complaint within
three months (extendable by three months); inquiry within 90 days; employer acts on recommendations within 60 days (sections 9, 11, 13).
IC annual report to employer and District Officer; employer includes number of cases in its annual report (sections 21, 22). Companies
(Accounts) Second Amendment Rules, 2025 - notified 30 May 2025, in force 14 July 2025 - board's report to state number of sexual
harassment complaints (received; disposed; pending beyond 90 days per Mondaq / Khaitan / JSA / Acuity) and a Maternity Benefit Act
compliance statement (Rule 8(5)(xiii)); scope: all companies per most sources (India Briefing says listed - conflict noted). Penalty
section 26: up to 50,000; repeat - twice the punishment and / or cancellation of licence or registration (some guides quote 1 lakh =
repeat). SHe-Box portal launched by MWCD 29 August 2024; IC registration on SHe-Box reported by some firms (S.S. Rana / Mondaq) and an
NCW advisory - attributed. Demand: high-intent employer compliance; foreign-owned subsidiaries; user steer 26 Nov 2026. No fees."""
import advisory_lib as A
from advisory_lib import ul, table, call_box, sources
from build_lib import page, write_page

A.UPDATED = "Last updated: 1 December 2026."
SLUG = "posh-compliance-for-employers-india-2026-internal-committee-10-employees-annual-report-board-report-disclosure-she-box-penalty-50000"

C = ("WhatsApp +91 78018 87130 or email info@bharatquantumprospera.com with your number of employees and offices, whether an Internal "
     "Committee exists, your POSH policy, last annual report and board report, and any complaint or notice. Or book a call directly.")
PAGES = [dict(
    slug=SLUG,
    title="POSH Compliance for Employers in India (2026): Internal Committee at 10 Employees, Annual Report, Board Report Disclosure, SHe-Box and Penalties",
    em="the law is from 2013 - the board report and portal checks are new.",
    kicker="/ Employers, startups and foreign-owned subsidiaries in India &middot; Labour and company compliance &middot; Updated 2026-12-01",
    lead=("<strong>Every workplace in India with 10 or more employees must have an Internal Committee under the POSH Act, 2013, file an annual report with the District Officer, and act on complaints within fixed timelines. "
          "Since 14 July 2025, companies must also disclose sexual harassment complaint numbers and Maternity Benefit Act compliance in the board's report. "
          "The penalty for non-compliance is up to 50,000, doubling for a repeat, with possible cancellation of licence or registration.</strong>"),
    sections=[
        ("/ Core duties", "POSH at a glance.",
         table(["Duty", "What the law requires"], [
             ["Internal Committee", "Each workplace with 10 or more employees; Local Committee for smaller ones"],
             ["Composition", "Senior woman presiding officer, at least two employees, one external member; at least half women"],
             ["Timelines", "Complaint within 3 months (extendable); inquiry within 90 days; employer action within 60 days"],
             ["Annual report", "IC to employer and District Officer; employer reports number of cases"],
             ["Board's report", "Complaint numbers and Maternity Benefit Act statement (from 14 July 2025)"],
             ["Penalty (section 26)", "Up to 50,000; repeat - twice, and possible cancellation of licence"]])
         + ul("<strong>Threshold wording:</strong> government material says 10 or more employees; one guide says more than 10 - set up the committee at 10.",
              "<strong>Board report detail:</strong> firms describe complaints received, disposed of and pending beyond 90 days; one source says only listed companies - most say all companies.",
              "<strong>SHe-Box:</strong> the government's online complaint portal; some firms report a duty to register the Internal Committee on it - confirm the current notification.")),
        ("/ Employer checklist", "Getting POSH right.",
         ul("<strong>Constitute the IC:</strong> at each office with 10 or more employees, with a qualified external member.",
            "<strong>Policy and notices:</strong> adopt a written policy and display committee details at the workplace.",
            "<strong>Training:</strong> run awareness sessions for staff and capacity building for committee members.",
            "<strong>Annual report:</strong> file it even if there were no complaints.",
            "<strong>Board's report:</strong> include complaint numbers and the maternity benefit statement for companies.",
            "<strong>Foreign-owned subsidiaries:</strong> set up POSH with the first India hires, alongside PF, ESI and payroll.")
         + call_box("POSH compliance", ["Internal Committee set-up",
                                        "POSH policy and notices",
                                        "Annual report and board report disclosure",
                                        "Compliance review for subsidiaries",
                                        "Labour code alignment"],
                    "Employees and offices, IC details, policy, reports, any complaint or notice.")
         + sources("Sexual Harassment of Women at Workplace (Prevention, Prohibition and Redressal) Act, 2013 (sections 4, 6, 9, 11, 13, 21, 22, 26); PIB overview (February 2026); Companies (Accounts) Second Amendment Rules, 2025 - Mondaq, Khaitan &amp; Co, JSA, Acuity Law, DLA Piper, India Briefing; SHe-Box notes - S.S. Rana, Mondaq; TaxGuru, Keka; site labour code and payroll pages.")),
    ],
    faqs=[("Is POSH compliance mandatory for small companies?", "An Internal Committee is required at each workplace with 10 or more employees; smaller workplaces fall under the District Officer's Local Committee."),
          ("Who should be on the Internal Committee?", "A senior woman employee as presiding officer, at least two employees and one external member, with at least half being women."),
          ("What are the POSH timelines?", "Complaint within three months (extendable by three), inquiry within 90 days, and employer action within 60 days of the report."),
          ("Do companies have to disclose POSH in the board's report?", "Yes. Since 14 July 2025, the board's report must give sexual harassment complaint numbers and a Maternity Benefit Act compliance statement."),
          ("What is the penalty for POSH non-compliance?", "Up to 50,000; for a repeat, twice the penalty and possible cancellation of licence or registration."),
          ("What should I send to start?", "WhatsApp +91 78018 87130 or email info@bharatquantumprospera.com with employees, offices, IC details and reports. Or book a call directly.")],
    related=[("labour-code-compliance-checklist-for-employers-india-2026-four-labour-codes-50-percent-wages-appointment-letter-fixed-term-gratuity-central-state-rules.html", "Labour code compliance checklist"),
             ("foreign-company-india-subsidiary-employee-benefits-payroll-epf-esic-gratuity-2026.html", "Subsidiary employee benefits and payroll"),
             ("shop-and-establishment-registration-delhi-2026-amendment-act-20-employees-night-shift-women-144-hours-overtime-renewal-removed.html", "Delhi shop act and night shifts"),
             ("payroll-outsourcing-services-india-tds-salary-form-138-pf-esi-professional-tax-payslips-foreign-subsidiary-2026.html", "Payroll outsourcing")],
    cta_h="Is your POSH compliance up to date?", cta_b=C,
    keywords="posh compliance for employers, posh act 2013 compliance, internal committee 10 employees, posh annual report district officer, posh board report disclosure 2025, companies accounts amendment rules 2025 posh, she-box portal registration, posh penalty 50000 section 26, posh compliance startup, posh compliance foreign subsidiary india",
    desc="POSH compliance for employers in India (2026): Internal Committee at workplaces with 10 or more employees, timelines, annual report to the District Officer, board's report disclosure from 14 July 2025, SHe-Box, and penalty up to 50,000 (double for repeat).",
    howto={"name": "How to comply with the POSH Act as an employer", "description": "Constitute, publish, train, report.", "steps": [
        {"name": "Constitute the IC", "text": "At each workplace with 10 or more employees."},
        {"name": "Publish policy", "text": "Written policy and committee details displayed."},
        {"name": "Train", "text": "Awareness for staff, capacity building for members."},
        {"name": "Report", "text": "Annual report to the District Officer; board's report disclosure."}]})]

for p in PAGES:
    html = page(slug=p["slug"], title=p["title"], description=p["desc"], keywords=p["keywords"], hero_kicker=p["kicker"],
                hero_title_html=f'{p["title"]}, <em>{p["em"]}</em>', hero_lead=p["lead"], sections=p["sections"], faqs=p["faqs"],
                related=[(h, "Related", t) for h, t in p["related"]], cta_headline=p["cta_h"], cta_body=p["cta_b"], howto=p["howto"])
    write_page(p["slug"], html)
print("Batch SD complete")
