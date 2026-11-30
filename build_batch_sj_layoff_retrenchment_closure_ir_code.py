# -*- coding: utf-8 -*-
"""Batch SJ (1 Dec 2026): Lay-off, retrenchment and closure under the Industrial Relations Code, 2020 - in force 21 November 2025
(Taxmann notification post, DLA Piper, BDO, ELP), replacing the Industrial Disputes Act, 1947, Standing Orders Act, 1946 and Trade Unions
Act, 1926; Industrial Relations (Central) Rules, 2026 notified 8 May 2026 (Taxmann). Facts confirmed by KS&K and Taxmann (Bar & Bench in
part): prior government permission (Chapter X) at 300 workers (average daily, preceding 12 months) - up from 100; government may notify
a higher number (both say upward only - one search snippet said states may lower; page says 'confirm your state'); Taxmann: Chapter X
covers factories, mines and plantations only. Retrenchment: one month's written notice with reasons or wages in lieu (one year's continuous
service); Chapter X - three months' notice and prior permission; compensation 15 days' average pay per completed year (part above six
months counts); worker re-skilling fund - employer contributes 15 days' last-drawn wages per retrenched worker within 10 days of
retrenchment; last-in-first-out; re-employment preference if recruiting within one year. Closure: 60 days' notice to government (not for
units with fewer than 50 workers or construction); 300+ - apply for permission at least 90 days before, deemed granted if no order in 60
days. Lay-off compensation: 50% of basic wages plus DA (one year's service; badli / casual excluded). Penalty figures single-source
(Taxmann) - not asserted. Retrenchment application lead time (KS&K 60 days) unverified - not asserted. Demand: employers restructuring,
foreign-owned plants exiting / downsizing. User steer 26 Nov 2026. No fees."""
import advisory_lib as A
from advisory_lib import ul, table, call_box, sources
from build_lib import page, write_page

A.UPDATED = "Last updated: 1 December 2026."
SLUG = "layoff-retrenchment-closure-industrial-relations-code-2026-300-workers-prior-permission-15-days-compensation-reskilling-fund-60-days-notice"

C = ("WhatsApp +91 78018 87130 or email info@bharatquantumprospera.com with your establishment type and state, average daily headcount "
     "over the last 12 months, the proposed lay-off, retrenchment or closure, and any notice. Or book a call directly.")
PAGES = [dict(
    slug=SLUG,
    title="Lay-off, Retrenchment and Closure under the Industrial Relations Code (2026): 300-Worker Permission, 15 Days' Compensation, Re-skilling Fund, 60 Days' Notice",
    em="the permission threshold tripled - the paperwork did not shrink.",
    kicker="/ Employers restructuring, foreign-owned plants and subsidiaries downsizing in India &middot; Labour compliance &middot; Updated 2026-12-01",
    lead=("<strong>Under the Industrial Relations Code, 2020, in force from 21 November 2025, factories, mines and plantations with 300 or more workers need prior government permission to lay off, retrench or close - up from 100. "
          "Every retrenched worker with a year's service is owed one month's notice (three months where permission applies), 15 days' average pay per completed year, and a separate contribution of 15 days' wages to a worker re-skilling fund within 10 days. "
          "Closures need 60 days' notice to the government, or a permission application 90 days ahead at 300 or more workers.</strong>"),
    sections=[
        ("/ The rules", "Lay-off, retrenchment and closure at a glance.",
         table(["Point", "Position (as reported)"], [
             ["Prior permission", "300 or more workers (average daily, last 12 months) - factories, mines, plantations"],
             ["Retrenchment notice", "One month (or wages in lieu); three months where permission applies"],
             ["Retrenchment compensation", "15 days' average pay per completed year of service"],
             ["Re-skilling fund", "15 days' last-drawn wages per retrenched worker, within 10 days"],
             ["Closure notice", "60 days to the government (not under 50 workers or construction)"],
             ["Closure at 300+", "Apply 90 days ahead; deemed granted if no order in 60 days"],
             ["Lay-off compensation", "50% of basic wages plus dearness allowance"]])
         + ul("<strong>Threshold changes:</strong> the government can notify a higher threshold - confirm the figure for your state.",
              "<strong>Fairness rules:</strong> last-in-first-out, and preference for retrenched workers if you recruit within a year.",
              "<strong>Not covered here:</strong> penalty amounts and application lead times were not consistently reported - confirm before acting.")),
        ("/ Employer checklist", "Planning a restructuring.",
         ul("<strong>Count correctly:</strong> average daily workers over the preceding 12 months decides whether permission applies.",
            "<strong>Check the category:</strong> the permission regime is reported to cover factories, mines and plantations.",
            "<strong>Budget the cost:</strong> notice pay, 15 days' compensation per year, the re-skilling fund contribution, and dues such as gratuity.",
            "<strong>Follow the order:</strong> seniority list and last-in-first-out, then notices to workers and the government.",
            "<strong>Closure:</strong> give 60 days' notice, or apply 90 days ahead at 300 or more workers.",
            "<strong>Foreign parents:</strong> plan India downsizing or exit with labour, tax and FEMA steps together.")
         + call_box("lay-off, retrenchment or closure", ["Applicability and headcount review",
                                                         "Compensation and dues computation",
                                                         "Notice and permission planning",
                                                         "Re-skilling fund and final settlement",
                                                         "Exit planning for foreign-owned units"],
                    "Establishment type, state, headcount, proposal, notices.")
         + sources("Industrial Relations Code, 2020 (lay-off, retrenchment and closure provisions); Industrial Relations (Central) Rules, 2026 (8 May 2026, as reported); KS&amp;K and Taxmann analyses; Bar &amp; Bench; DLA Piper, BDO, ELP on commencement; site labour code checklist and gratuity pages.")),
    ],
    faqs=[("When is government permission needed for layoffs in India?", "For factories, mines and plantations with 300 or more workers on average over the previous 12 months, under the Industrial Relations Code."),
          ("What is retrenchment compensation under the IR Code?", "15 days' average pay for every completed year of continuous service, plus notice or notice pay."),
          ("What is the worker re-skilling fund?", "Employers contribute 15 days' last-drawn wages for each retrenched worker, within 10 days of retrenchment."),
          ("How much notice is needed to close an establishment?", "60 days' notice to the government; at 300 or more workers, a permission application at least 90 days before closure."),
          ("How much is lay-off compensation?", "50% of basic wages plus dearness allowance for the days laid off, for workers with a year's service."),
          ("What should I send to start?", "WhatsApp +91 78018 87130 or email info@bharatquantumprospera.com with establishment type, state, headcount and the proposal. Or book a call directly.")],
    related=[("labour-code-compliance-checklist-for-employers-india-2026-four-labour-codes-50-percent-wages-appointment-letter-fixed-term-gratuity-central-state-rules.html", "Labour code compliance checklist"),
             ("gratuity-calculator-new-labour-codes-2026.html", "Gratuity calculator under the labour codes"),
             ("factory-licence-registration-osh-code-2026-factory-threshold-20-workers-with-power-40-without-power-factories-act-transition-state-rules.html", "Factory licence under the OSH Code"),
             ("payroll-outsourcing-services-india-tds-salary-form-138-pf-esi-professional-tax-payslips-foreign-subsidiary-2026.html", "Payroll outsourcing")],
    cta_h="Planning a lay-off, retrenchment or closure?", cta_b=C,
    keywords="retrenchment compensation industrial relations code, layoff permission 300 workers, industrial relations code 2020 retrenchment, worker reskilling fund 15 days wages, closure notice 60 days ir code, layoff compensation 50 percent, industrial relations central rules 2026, retrenchment notice one month, closure permission 90 days, downsizing india labour law 2026",
    desc="Lay-off, retrenchment and closure under the Industrial Relations Code (2026): prior permission at 300 workers for factories, mines and plantations; one / three months' notice; 15 days' compensation per year; re-skilling fund of 15 days' wages within 10 days; closure notice 60 days; lay-off pay 50%.",
    howto={"name": "How to carry out a retrenchment under the IR Code", "description": "Assess, compute, notify, settle.", "steps": [
        {"name": "Assess", "text": "Headcount, category and whether permission applies."},
        {"name": "Compute", "text": "Notice pay, 15 days per year, re-skilling fund, other dues."},
        {"name": "Notify", "text": "Seniority list, worker notices, government notice or permission."},
        {"name": "Settle", "text": "Pay dues and the fund contribution on time."}]})]

for p in PAGES:
    html = page(slug=p["slug"], title=p["title"], description=p["desc"], keywords=p["keywords"], hero_kicker=p["kicker"],
                hero_title_html=f'{p["title"]}, <em>{p["em"]}</em>', hero_lead=p["lead"], sections=p["sections"], faqs=p["faqs"],
                related=[(h, "Related", t) for h, t in p["related"]], cta_headline=p["cta_h"], cta_body=p["cta_b"], howto=p["howto"])
    write_page(p["slug"], html)
print("Batch SJ complete")
