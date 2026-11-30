# -*- coding: utf-8 -*-
"""Batch SL (1 Dec 2026): Employer labour compliance hub 2026 - links the site's labour / payroll pages built 30 Nov - 1 Dec 2026 with
2+ sources each (see their builders: qr labour code checklist, sd POSH, se contract labour, sf factory, sg EPF higher pension, sh maternity,
si gig aggregator, sj lay-off / retrenchment / closure, sk full and final settlement, sc Haryana LWF, rv Delhi shop act, iv ESIC, sa PT
state-wise, gratuity calculator). All figures here are repeated only from those pages: four labour codes in force 21 November 2025;
central rules 8 May 2026; POSH Internal Committee at 10 or more employees; contract labour threshold 50 contract workers; factory 20 with
power / 40 without; maternity 26 weeks, creche at 50; aggregator contribution 1-2% of turnover capped at 5% of payouts; prior permission
for lay-off / retrenchment / closure at 300 workers (factories, mines, plantations); final wages within two working days; professional
tax capped at 2,500 a year. No new facts; no fees; no penalties."""
import advisory_lib as A
from advisory_lib import ul, table, call_box, sources
from build_lib import page, write_page

A.UPDATED = "Last updated: 1 December 2026."
SLUG = "employer-labour-compliance-india-2026-hub-labour-codes-posh-contract-labour-factory-maternity-gig-layoff-full-and-final-payroll"

P = {
    "chk": "labour-code-compliance-checklist-for-employers-india-2026-four-labour-codes-50-percent-wages-appointment-letter-fixed-term-gratuity-central-state-rules.html",
    "posh": "posh-compliance-for-employers-india-2026-internal-committee-10-employees-annual-report-board-report-disclosure-she-box-penalty-50000.html",
    "clra": "contract-labour-licence-registration-osh-code-2026-50-contract-workers-threshold-section-47-contractor-licence-principal-employer-duties.html",
    "fac": "factory-licence-registration-osh-code-2026-factory-threshold-20-workers-with-power-40-without-power-factories-act-transition-state-rules.html",
    "mat": "maternity-benefit-employer-compliance-code-on-social-security-2026-26-weeks-80-days-creche-50-employees-adoption-supreme-court-board-report.html",
    "gig": "gig-platform-workers-aggregator-contribution-code-on-social-security-2026-1-2-percent-turnover-5-percent-payouts-e-shram-onboarding.html",
    "lay": "layoff-retrenchment-closure-industrial-relations-code-2026-300-workers-prior-permission-15-days-compensation-reskilling-fund-60-days-notice.html",
    "fnf": "full-and-final-settlement-two-working-days-code-on-wages-2026-resignation-dismissal-retrenchment-section-17-employer-exit-policy.html",
    "eps": "epf-higher-pension-eps-95-status-2026-supreme-court-4-november-2022-joint-option-pending-applications-employer-pf-trust-records.html",
    "esic": "esic-registration-employer-2026-applicability-10-employees-21000-wage-limit-contribution-3-25-0-75-process.html",
    "pt": "professional-tax-state-wise-india-2026-slab-rates-maharashtra-karnataka-west-bengal-telangana-tamil-nadu-odisha-abolished-employer-guide.html",
    "lwf": "haryana-labour-welfare-fund-contribution-revised-2026-35-employee-70-employer-0-2-percent-cap-1-january-2026-gurugram-payroll.html",
    "grat": "gratuity-calculator-new-labour-codes-2026.html",
    "pay": "payroll-outsourcing-services-india-tds-salary-form-138-pf-esi-professional-tax-payslips-foreign-subsidiary-2026.html",
}
def L(k, t):
    return f'<a href="{P[k]}">{t}</a>'

C = ("WhatsApp +91 78018 87130 or email info@bharatquantumprospera.com with your headcount by location and type (employees, contract, "
     "gig), states, existing registrations, and the issue you want to fix. Or book a call directly.")
PAGES = [dict(
    slug=SLUG,
    title="Employer Labour Compliance in India (2026): One Hub for the Labour Codes, POSH, Contract Labour, Factories, Maternity, Gig Workers, Lay-offs and Payroll",
    em="every threshold that matters, in one place.",
    kicker="/ Employers, startups, manufacturers and foreign-owned subsidiaries in India &middot; Labour and payroll compliance &middot; Updated 2026-12-01",
    lead=("<strong>India's four labour codes came into force on 21 November 2025, with central rules notified on 8 May 2026, and they reset most employer thresholds. "
          "This hub lists the headcount triggers and duties employers ask about most - from POSH at 10 employees to government permission for lay-offs at 300 - and links to a detailed guide for each. "
          "State rules still vary, so each guide flags what to confirm locally.</strong>"),
    sections=[
        ("/ Thresholds at a glance", "Headcount triggers and key duties.",
         table(["Topic", "Trigger or rule", "Guide"], [
             ["POSH", "Internal Committee at each workplace with 10 or more employees", L("posh", "POSH compliance")],
             ["Maternity benefit", "26 weeks (first two children); creche at 50 employees", L("mat", "Maternity benefit")],
             ["Contract labour", "Rules apply at 50 contract workers; contractor licence", L("clra", "Contract labour licence")],
             ["Factories", "20 workers with power, 40 without", L("fac", "Factory licence")],
             ["Lay-off, retrenchment, closure", "Prior permission at 300 workers (factories, mines, plantations)", L("lay", "Lay-off and retrenchment")],
             ["Final wages on exit", "Within two working days", L("fnf", "Full and final settlement")],
             ["Gig and platform workers", "Aggregator contribution 1-2% of turnover, capped at 5% of payouts", L("gig", "Gig aggregator contribution")],
             ["ESIC", "Registration and contributions for covered employees", L("esic", "ESIC registration")],
             ["Professional tax", "State levy, capped at 2,500 a year", L("pt", "Professional tax state-wise")],
             ["Labour welfare fund", "State contributions - e.g. Haryana revised 2026", L("lwf", "Haryana LWF 2026")],
             ["EPF higher pension", "Pending cases and PF trust disputes", L("eps", "EPF higher pension")]])
         + ul("<strong>Start here:</strong> the " + L("chk", "labour code compliance checklist") + " covers wages, appointment letters, fixed-term parity and gratuity.",
              "<strong>Gratuity:</strong> use the " + L("grat", "gratuity calculator under the labour codes") + ".",
              "<strong>State rules:</strong> thresholds, forms and timelines can differ by state - each guide notes what to confirm.")),
        ("/ How to use this hub", "Building a compliance calendar.",
         ul("<strong>Map your headcount:</strong> employees, contract workers and gig workers, by location and state.",
            "<strong>Mark the triggers:</strong> 10, 20, 40, 50 and 300 are the numbers that change your duties.",
            "<strong>Registrations first:</strong> establishment, PF, ESIC, professional tax and shop act registrations.",
            "<strong>Policies next:</strong> POSH, maternity, exit and final settlement, contractor management.",
            "<strong>Payroll last:</strong> wage definitions, deductions, PT, LWF and timely final settlements.",
            "<strong>Outsource if needed:</strong> see " + L("pay", "payroll outsourcing") + " for foreign-owned subsidiaries.")
         + call_box("employer labour compliance", ["Headcount and threshold mapping",
                                                   "Registrations and licences",
                                                   "POSH, maternity and exit policies",
                                                   "Payroll and state levies",
                                                   "Compliance calendar"],
                    "Headcount by type and location, states, registrations, issues.")
         + sources("Code on Wages, 2019; Industrial Relations Code, 2020; Code on Social Security, 2020; Occupational Safety, Health and Working Conditions Code, 2020; central rules (8 May 2026); POSH Act, 2013; facts as summarised on the linked Bharat Quantum Prospera guides, each built from two or more sources.")),
    ],
    faqs=[("When did India's new labour codes come into force?", "On 21 November 2025, with central rules notified on 8 May 2026; state rules are being notified separately."),
          ("At what headcount does POSH apply?", "An Internal Committee is required at each workplace with 10 or more employees."),
          ("When do contract labour rules apply under the OSH Code?", "Where 50 contract workers were engaged in the preceding 12 months."),
          ("When is government permission needed for lay-offs?", "For factories, mines and plantations with 300 or more workers."),
          ("How fast must final wages be paid on exit?", "Within two working days under section 17(2) of the Code on Wages."),
          ("What should I send to start?", "WhatsApp +91 78018 87130 or email info@bharatquantumprospera.com with headcount, states and registrations. Or book a call directly.")],
    related=[(P["chk"], "Labour code compliance checklist"),
             (P["posh"], "POSH compliance for employers"),
             (P["lay"], "Lay-off, retrenchment and closure"),
             (P["pay"], "Payroll outsourcing")],
    cta_h="Want one view of your labour compliance?", cta_b=C,
    keywords="employer labour compliance india 2026, labour codes compliance hub, labour law thresholds india 10 20 50 300, posh contract labour factory maternity compliance, labour codes 21 november 2025, central rules 8 may 2026, employer compliance calendar india, foreign subsidiary labour compliance, payroll compliance india 2026, labour law checklist employers",
    desc="Employer labour compliance in India (2026): one hub for the four labour codes - POSH at 10 employees, maternity and creche at 50, contract labour at 50, factories at 20 / 40, lay-off permission at 300, final wages in two days, gig aggregator contribution, ESIC, PT, LWF and EPF higher pension.",
    howto={"name": "How to organise employer labour compliance in India", "description": "Map, mark, register, document.", "steps": [
        {"name": "Map headcount", "text": "Employees, contract and gig workers by location."},
        {"name": "Mark thresholds", "text": "10, 20, 40, 50 and 300."},
        {"name": "Register", "text": "Establishment, PF, ESIC, PT, shop act."},
        {"name": "Document", "text": "Policies, payroll and timely settlements."}]})]

for p in PAGES:
    html = page(slug=p["slug"], title=p["title"], description=p["desc"], keywords=p["keywords"], hero_kicker=p["kicker"],
                hero_title_html=f'{p["title"]}, <em>{p["em"]}</em>', hero_lead=p["lead"], sections=p["sections"], faqs=p["faqs"],
                related=[(h, "Related", t) for h, t in p["related"]], cta_headline=p["cta_h"], cta_body=p["cta_b"], howto=p["howto"])
    write_page(p["slug"], html)
print("Batch SL complete")
