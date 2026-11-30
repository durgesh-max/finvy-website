# -*- coding: utf-8 -*-
"""Batch QR (30 Nov 2026): Labour code compliance checklist for employers in India - the Code on Wages, 2019, the Industrial Relations
Code, 2020, the Code on Social Security, 2020 and the Occupational Safety, Health and Working Conditions (OSH) Code, 2020 took effect on
21 November 2025, replacing 29 older labour laws, with some provisions operationalised in phases; central rules under all four codes were
reported notified on 8-9 May 2026 (Lakshmikumaran & Sridharan); state rules are being notified state by state (e.g. Bihar and Andhra
Pradesh OSH rules reported mid-2026) - employers must check each state where they operate; key employer points: wages definition -
basic wages to be at least 50% of total remuneration, excess allowances added back for PF, gratuity and bonus calculations; written
appointment letters for all employees (OSH Code section 6); fixed-term employment permitted with parity of benefits and pro-rata
gratuity after one year; standing orders threshold raised to 300 workers; statutory bonus under the Code on Wages for establishments with
20+ persons (separate page); aggregators to contribute 1-2% of annual turnover for gig and platform worker social security (Code on
Social Security section 114) - specific schemes awaited; unified registration for establishments; annual health examinations under the
OSH Code; existing registrations continue for a transitional period; transitional protections for existing rights.
Not stated (unverified, left out): layoff / retrenchment permission threshold, 5% cap on aggregator contribution, age for health check-up,
women night shift conditions, wage payment deadlines, penalty amounts.
Demand: user steer 26 Nov 2026; search interest in 'labour code compliance checklist' and 'new labour codes impact on salary'. Site has
gratuity, bonus, EPF, ESIC and payroll pages but no overall checklist. Employers and foreign subsidiaries need a CA / payroll adviser.
Facts (verified by web search / fetch 30 Nov 2026 - EY alert on labour codes effective 21 November 2025, Lakshmikumaran & Sridharan
'what changed' tracker (verified 11 May 2026), KPMG blog December 2025, Lockton, SCC Online overview, Outlook India, JSA summary,
Khaitan ERGO 22 November 2025). No prices or fees; no penalties quoted; no portal menu paths. advisory_lib.contact() is not used."""
import advisory_lib as A
from advisory_lib import ul, table, call_box, sources
from build_lib import page, write_page

A.UPDATED = "Last updated: 30 November 2026."
SLUG = "labour-code-compliance-checklist-for-employers-india-2026-four-labour-codes-50-percent-wages-appointment-letter-fixed-term-gratuity-central-state-rules"

C = ("WhatsApp +91 78018 87130 or email info@bharatquantumprospera.com with your headcount by state, salary structure (basic, DA, "
     "allowances), types of workers (permanent, fixed-term, contract, gig), current registrations (PF, ESI, shops and establishments, "
     "factory, contract labour) and the states you operate in. Or book a call directly.")
PAGES = [dict(
    slug=SLUG,
    title="Labour Code Compliance Checklist for Employers in India (2026): Four Labour Codes, the 50% Wages Rule, Appointment Letters, Fixed-Term Gratuity and State Rules",
    em="29 old laws became four codes - payroll, contracts and registrations all need a review.",
    kicker="/ Employers, HR and payroll teams, foreign-owned subsidiaries &middot; Labour codes &middot; Updated 2026-11-30",
    lead=("<strong>The Code on Wages, the Industrial Relations Code, the Code on Social Security and the OSH Code took effect on 21 November 2025, replacing 29 older labour laws. "
          "Central rules under all four codes were reported notified in May 2026, and states are notifying their own rules one by one. "
          "For employers the big items are the 50% wages rule, written appointment letters, fixed-term employment with pro-rata gratuity, revised registrations and statutory bonus.</strong>"),
    sections=[
        ("/ The checklist", "What to review under each code.",
         table(["Code", "What employers should check"], [
             ["Code on Wages, 2019", "Basic wages at least 50% of remuneration; excess allowances count for PF, gratuity and bonus; statutory bonus for 20+ persons"],
             ["Industrial Relations Code, 2020", "Fixed-term employment with parity of benefits; standing orders threshold 300 workers; retrenchment process review"],
             ["Code on Social Security, 2020", "PF, ESI and gratuity under the new definitions; pro-rata gratuity for fixed-term staff after one year; aggregator contribution of 1-2% of turnover for gig workers (schemes awaited)"],
             ["OSH Code, 2020", "Written appointment letters; unified registration; annual health examinations; licences for contract labour"],
             ["Rules", "Central rules reported notified May 2026; check state rules for every state you operate in"]])
         + ul("<strong>Phased provisions:</strong> some provisions are operationalised in phases and existing registrations continue for a transitional period - track notifications.",
              "<strong>Not in this checklist:</strong> penalty amounts and thresholds we could not verify from primary text - check the codes and rules before acting.")),
        ("/ Practical points", "Turn the checklist into action.",
         ul("<strong>Restructure salaries:</strong> model the 50% rule on CTC - PF, gratuity and bonus costs may rise, and take-home pay can change.",
            "<strong>Issue appointment letters:</strong> to every employee, with terms, wages and working conditions.",
            "<strong>Fixed-term contracts:</strong> align benefits with permanent staff and provide for pro-rata gratuity.",
            "<strong>Registrations:</strong> map existing licences to the unified registration and keep records ready.",
            "<strong>Provisions in the books:</strong> revisit gratuity and leave actuarial valuations under the new wages base - see the gratuity provision page.",
            "<strong>Foreign subsidiaries:</strong> brief the parent on cost changes and update group HR policies for India.")
         + call_box("Labour code compliance help", ["Salary structure review under the 50% rule",
                                                    "Gratuity, bonus, PF and ESI recalculation",
                                                    "Appointment letter and fixed-term contract review",
                                                    "Registration mapping by state",
                                                    "Payroll set-up and outsourcing"],
                    "Headcount by state, salary structure, worker types, registrations.")
         + sources("Code on Wages, 2019; Industrial Relations Code, 2020; Code on Social Security, 2020; OSH Code, 2020; EY alert (November 2025); Lakshmikumaran & Sridharan labour code tracker (May 2026); KPMG blog (December 2025); Khaitan ERGO, JSA, Lockton, SCC Online and Outlook India summaries; site gratuity calculator, statutory bonus, ESIC registration and payroll pages.")),
    ],
    faqs=[("When did the new labour codes come into force?", "On 21 November 2025. The four codes replaced 29 older labour laws, with some provisions operationalised in phases."),
          ("Have the labour code rules been notified?", "Central rules under all four codes were reported notified in May 2026. States are notifying their own rules separately, so check each state you operate in."),
          ("What is the 50% wages rule?", "Basic wages should be at least 50% of total remuneration; allowances above that are treated as wages for PF, gratuity and bonus calculations."),
          ("Do fixed-term employees get gratuity?", "Yes. Fixed-term employees get benefits on par with permanent staff, including pro-rata gratuity after one year of service."),
          ("Are appointment letters mandatory?", "Yes. The OSH Code requires written appointment letters for employees setting out terms, wages and working conditions."),
          ("What should I send to start?", "WhatsApp +91 78018 87130 or email info@bharatquantumprospera.com with headcount by state, salary structure, worker types and registrations. Or book a call directly.")],
    related=[("gratuity-calculator-new-labour-codes-2026.html", "Gratuity under the labour codes"),
             ("statutory-bonus-under-code-on-wages-2019-applicability-20-employees-8-33-percent-minimum-20-percent-maximum-payment-of-bonus-act-repealed-2026.html", "Statutory bonus under the Code on Wages"),
             ("esic-registration-employer-2026-applicability-10-employees-21000-wage-limit-contribution-3-25-0-75-process.html", "ESIC registration for employers"),
             ("payroll-outsourcing-services-india-tds-salary-form-138-pf-esi-professional-tax-payslips-foreign-subsidiary-2026.html", "Payroll outsourcing")],
    cta_h="Labour codes changing your payroll?", cta_b=C,
    keywords="labour code compliance checklist, new labour codes india 2026, four labour codes employers, 50 percent wages rule labour code, appointment letter mandatory osh code, fixed term employee gratuity one year, labour code central rules notified, labour code state rules, new labour code salary structure, labour codes impact on employers",
    desc="Labour code compliance checklist for employers: four codes in force 21 November 2025 replacing 29 laws; central rules reported notified May 2026, state rules phased; 50% wages rule, appointment letters, fixed-term parity and pro-rata gratuity, standing orders at 300, bonus, gig aggregator contribution, unified registration.",
    howto={"name": "How to comply with the new labour codes", "description": "Map, restructure, document, register.", "steps": [
        {"name": "Map your workforce", "text": "Headcount by state and worker type, with current registrations."},
        {"name": "Restructure salaries", "text": "Apply the 50% wages rule and recompute PF, gratuity and bonus."},
        {"name": "Document employment", "text": "Issue appointment letters; align fixed-term contracts."},
        {"name": "Track rules and register", "text": "Follow central and state rules; move to unified registration."}]})]

for p in PAGES:
    html = page(slug=p["slug"], title=p["title"], description=p["desc"], keywords=p["keywords"], hero_kicker=p["kicker"],
                hero_title_html=f'{p["title"]}, <em>{p["em"]}</em>', hero_lead=p["lead"], sections=p["sections"], faqs=p["faqs"],
                related=[(h, "Related", t) for h, t in p["related"]], cta_headline=p["cta_h"], cta_body=p["cta_b"], howto=p["howto"])
    write_page(p["slug"], html)
print("Batch QR complete")
