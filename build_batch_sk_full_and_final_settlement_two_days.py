# -*- coding: utf-8 -*-
"""Batch SK (1 Dec 2026): Full and final settlement within two working days under the Code on Wages, 2019 - section 17(2): wages due
to an employee who is removed, dismissed, retrenched, has resigned, or becomes unemployed due to closure must be paid within two working
days (LiveLaw, JSA, Nexdigm, Angel One, Zee Business, Goodreturns, DT Next, Hans India). Code in force 21 November 2025 (site labour code
page; Zee Business, Analytics Insight say active since then); Goodreturns cites 1 April 2026 - conflict noted. Clock: from the last
working day, not the resignation letter date (LiveLaw; others agree). Section 17(3) allows a different time limit to be set (LiveLaw) /
states may set timelines (one source) - page says check your state's rules. Gratuity, PF and bonus follow their own timelines (Analytics
Insight etc.) - not asserted here in days. One source extends to retirement / death - beyond statute text - not asserted. Penalties not
asserted. Demand: employers revising exit policies; HR / payroll; foreign-owned subsidiaries; employees asking. User steer 26 Nov 2026.
No fees."""
import advisory_lib as A
from advisory_lib import ul, table, call_box, sources
from build_lib import page, write_page

A.UPDATED = "Last updated: 1 December 2026."
SLUG = "full-and-final-settlement-two-working-days-code-on-wages-2026-resignation-dismissal-retrenchment-section-17-employer-exit-policy"

C = ("WhatsApp +91 78018 87130 or email info@bharatquantumprospera.com with your current exit and F&amp;F policy, payroll cycle, states "
     "where you have staff, and any pending settlements or complaints. Or book a call directly.")
PAGES = [dict(
    slug=SLUG,
    title="Full and Final Settlement in Two Working Days under the Code on Wages (2026): Resignation, Dismissal, Retrenchment, Section 17 and Exit Policy",
    em="the 30-to-45-day F&amp;F cycle no longer fits the law.",
    kicker="/ Employers, HR and payroll teams, foreign-owned subsidiaries and employees in India &middot; Payroll compliance &middot; Updated 2026-12-01",
    lead=("<strong>Section 17(2) of the Code on Wages, 2019 requires wages due to an employee who resigns, is removed, dismissed or retrenched, or loses work because the establishment closes, to be paid within two working days. "
          "Commentators read the clock as starting from the last working day, not the resignation letter. "
          "Exit policies built around a 30-to-45-day full and final settlement cycle need rework - while gratuity and PF follow their own separate timelines.</strong>"),
    sections=[
        ("/ The rule", "Final wages at a glance.",
         table(["Point", "Position (as reported)"], [
             ["Law", "Code on Wages, 2019 - section 17(2)"],
             ["Who", "Employees who resign, are removed, dismissed or retrenched, or lose work on closure"],
             ["Deadline", "Wages due paid within two working days"],
             ["Clock starts", "Last working day (commentary)"],
             ["In force", "Codes in force from 21 November 2025; one outlet cites 1 April 2026 - confirm"],
             ["Other dues", "Gratuity, PF and bonus follow their own timelines"]])
         + ul("<strong>State rules:</strong> the Code allows a different time limit to be set - check your state's rules.",
              "<strong>Scope limits:</strong> some articles extend the rule to retirement or death; the section's list does not say so.",
              "<strong>Not covered here:</strong> penalty amounts were not consistently stated in the sources reviewed.")),
        ("/ Employer checklist", "Fixing the exit process.",
         ul("<strong>Rewrite the policy:</strong> replace 30-to-45-day F&amp;F promises with a two-working-day wage payment.",
            "<strong>Start clearance early:</strong> run asset return and handover during the notice period, not after it.",
            "<strong>Separate the pieces:</strong> pay final wages on time; process gratuity, PF and bonus on their own timelines.",
            "<strong>Recoveries:</strong> deductions from final wages must be permissible under the Code - document them.",
            "<strong>Payroll systems:</strong> allow off-cycle runs for exits.",
            "<strong>Foreign-owned subsidiaries:</strong> align global exit approvals with the India deadline.")
         + call_box("full and final settlement compliance", ["Exit policy rewrite",
                                                            "Payroll off-cycle process",
                                                            "Permissible deductions review",
                                                            "Gratuity and PF timelines",
                                                            "Labour code alignment"],
                    "Exit policy, payroll cycle, states, pending settlements, complaints.")
         + sources("Code on Wages, 2019 (section 17); LiveLaw analysis; JSA, Nexdigm; Angel One, Zee Business, Goodreturns, DT Next, Hans India, Analytics Insight; site labour code checklist, gratuity and payroll pages.")),
    ],
    faqs=[("Is full and final settlement now due in two days?", "Wages due on resignation, removal, dismissal, retrenchment or closure must be paid within two working days under section 17(2) of the Code on Wages."),
          ("When does the two-day clock start?", "Commentary reads it as starting from the last working day, not the date the resignation is submitted."),
          ("Does the two-day rule cover gratuity and PF?", "No. Gratuity, PF and bonus follow their own statutory timelines."),
          ("When did the two-day rule start?", "The labour codes came into force on 21 November 2025; one outlet cites 1 April 2026 - confirm with your adviser."),
          ("Can states change the two-day limit?", "The Code allows a different time limit to be set; check your state's rules."),
          ("What should I send to start?", "WhatsApp +91 78018 87130 or email info@bharatquantumprospera.com with your exit policy, payroll cycle and states. Or book a call directly.")],
    related=[("labour-code-compliance-checklist-for-employers-india-2026-four-labour-codes-50-percent-wages-appointment-letter-fixed-term-gratuity-central-state-rules.html", "Labour code compliance checklist"),
             ("gratuity-calculator-new-labour-codes-2026.html", "Gratuity calculator under the labour codes"),
             ("layoff-retrenchment-closure-industrial-relations-code-2026-300-workers-prior-permission-15-days-compensation-reskilling-fund-60-days-notice.html", "Lay-off, retrenchment and closure"),
             ("payroll-outsourcing-services-india-tds-salary-form-138-pf-esi-professional-tax-payslips-foreign-subsidiary-2026.html", "Payroll outsourcing")],
    cta_h="Is your exit process two-day ready?", cta_b=C,
    keywords="full and final settlement 2 days, code on wages section 17 2, final settlement two working days, fnf settlement new labour code, resignation final salary 2 days, full and final settlement rules 2026, last working day wages payment, exit policy labour codes, gratuity pf timeline separate, f&f settlement india employer",
    desc="Full and final settlement in two working days under the Code on Wages (2026): section 17(2) covers resignation, removal, dismissal, retrenchment and closure; clock from the last working day; gratuity and PF separate; state variations; employer exit-policy checklist.",
    howto={"name": "How to meet the two-day final settlement rule", "description": "Plan, clear, pay, separate.", "steps": [
        {"name": "Plan in notice period", "text": "Start clearance and handover early."},
        {"name": "Compute", "text": "Final wages and permissible deductions."},
        {"name": "Pay in two working days", "text": "Off-cycle payroll from the last working day."},
        {"name": "Process other dues", "text": "Gratuity, PF and bonus on their own timelines."}]})]

for p in PAGES:
    html = page(slug=p["slug"], title=p["title"], description=p["desc"], keywords=p["keywords"], hero_kicker=p["kicker"],
                hero_title_html=f'{p["title"]}, <em>{p["em"]}</em>', hero_lead=p["lead"], sections=p["sections"], faqs=p["faqs"],
                related=[(h, "Related", t) for h, t in p["related"]], cta_headline=p["cta_h"], cta_body=p["cta_b"], howto=p["howto"])
    write_page(p["slug"], html)
print("Batch SK complete")
