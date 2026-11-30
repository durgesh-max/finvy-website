# -*- coding: utf-8 -*-
"""Batch SF (1 Dec 2026): Factory licence and registration under the OSH Code - Occupational Safety, Health and Working Conditions Code,
2020 in force 21 November 2025 (site labour code page), replacing the Factories Act, 1948 among others; OSH (Central) Rules, 2026 notified
8 May 2026 (Taxmann, Sansa Legal, L&S, iPleaders). Factory definition: manufacturing process with 20 or more workers with power, or 40 or
more without power - up from 10 and 20 under the Factories Act (Taxmann, TaxClue, India Briefing, L&S, Legal500); a State figure, where
different, prevails in that State (Taxmann). Units below the factory threshold but with 10 or more workers are establishments that must
register under the Code (Taxmann, TaxClue). Transition: existing Factories Act licences do not automatically lapse; licence and OSH
registration may co-exist until migration (goodreturns / commentary - attributed); policy direction is one registration per establishment
and a common licence (commentary). Licence validity and procedure set by state rules - no years asserted (sources inconsistent). Contract
labour threshold (50) is separate - linked page. Demand: manufacturers, foreign-owned plants, SEZ / industrial park units. User steer 26
Nov 2026. No fees; no penalties asserted; no portal menu paths; no section number for the licence asserted."""
import advisory_lib as A
from advisory_lib import ul, table, call_box, sources
from build_lib import page, write_page

A.UPDATED = "Last updated: 1 December 2026."
SLUG = "factory-licence-registration-osh-code-2026-factory-threshold-20-workers-with-power-40-without-power-factories-act-transition-state-rules"

C = ("WhatsApp +91 78018 87130 or email info@bharatquantumprospera.com with your plant location and state, number of workers (with and "
     "without power), existing Factories Act licence and registrations, and any notice. Or book a call directly.")
PAGES = [dict(
    slug=SLUG,
    title="Factory Licence and Registration under the OSH Code (2026): Factory Threshold 20 Workers with Power, 40 without, Factories Act Transition, State Rules",
    em="fewer units are now 'factories' - but almost every unit still registers.",
    kicker="/ Manufacturers, foreign-owned plants and industrial park units in India &middot; Labour compliance &middot; Updated 2026-12-01",
    lead=("<strong>Under the Occupational Safety, Health and Working Conditions Code, 2020, in force from 21 November 2025, a factory is a unit running a manufacturing process with 20 or more workers using power, or 40 or more without power - up from 10 and 20 under the Factories Act, 1948. "
          "Smaller units with 10 or more workers still register as establishments under the Code. "
          "Existing factory licences do not lapse automatically, and the OSH (Central) Rules, 2026 were notified on 8 May 2026, with state rules following.</strong>"),
    sections=[
        ("/ What changed", "Factories at a glance.",
         table(["Point", "Position (as reported)"], [
             ["Law", "OSH Code, 2020 - in force 21 November 2025; replaced the Factories Act, 1948"],
             ["Factory threshold", "20 or more workers with power; 40 or more without power"],
             ["Old threshold", "10 with power; 20 without (Factories Act)"],
             ["Below threshold", "10 or more workers - register as an establishment under the Code"],
             ["State figures", "A different State number prevails in that State"],
             ["Existing licences", "Do not lapse automatically; may co-exist with OSH registration during migration"]])
         + ul("<strong>Central rules:</strong> OSH (Central) Rules, 2026 notified on 8 May 2026; states are notifying their own rules.",
              "<strong>Licence terms:</strong> validity and procedure depend on state rules - sources differ, so confirm for your state.",
              "<strong>Contract labour:</strong> a separate 50-worker test applies to contract labour - see the linked page.")),
        ("/ Plant checklist", "Moving from the Factories Act.",
         ul("<strong>Recount workers:</strong> with and without power, including contract workers where the rules require.",
            "<strong>Check the state number:</strong> your state may use a different threshold.",
            "<strong>Keep the old licence:</strong> do not let it lapse while migrating to OSH registration.",
            "<strong>Register:</strong> complete the Code's establishment registration where applicable.",
            "<strong>Safety and welfare:</strong> review the Code's health, safety and working-hours duties for your plant.",
            "<strong>Foreign-owned plants:</strong> align factory compliance with PF, ESI, payroll and contract labour.")
         + call_box("factory compliance under the OSH Code", ["Factory threshold review",
                                                              "Registration and licence migration",
                                                              "State rule check",
                                                              "Contract labour review",
                                                              "Labour code transition"],
                    "Location, workers, power use, licence, registrations, notices.")
         + sources("Occupational Safety, Health and Working Conditions Code, 2020 (definitions of establishment and factory); Factories Act, 1948 (repealed); OSH (Central) Rules, 2026 - Taxmann, Sansa Legal, Lakshmikumaran &amp; Sridharan, iPleaders; TaxClue, India Briefing, Legal500, Acuity Law; transition commentary (Goodreturns); site labour code checklist and contract labour page.")),
    ],
    faqs=[("What is a factory under the OSH Code?", "A unit with a manufacturing process and 20 or more workers using power, or 40 or more without power."),
          ("Has the factory threshold changed?", "Yes. Under the Factories Act it was 10 with power and 20 without."),
          ("Does a unit below the factory threshold need registration?", "Yes, if it has 10 or more workers, as an establishment under the Code."),
          ("Is my Factories Act licence still valid?", "Commentary says existing licences do not lapse automatically and can co-exist with OSH registration during migration - confirm with your state."),
          ("Can states use a different factory threshold?", "Yes. A State figure, where different, prevails in that State."),
          ("What should I send to start?", "WhatsApp +91 78018 87130 or email info@bharatquantumprospera.com with location, workers, licence and registrations. Or book a call directly.")],
    related=[("labour-code-compliance-checklist-for-employers-india-2026-four-labour-codes-50-percent-wages-appointment-letter-fixed-term-gratuity-central-state-rules.html", "Labour code compliance checklist"),
             ("contract-labour-licence-registration-osh-code-2026-50-contract-workers-threshold-section-47-contractor-licence-principal-employer-duties.html", "Contract labour licence under the OSH Code"),
             ("posh-compliance-for-employers-india-2026-internal-committee-10-employees-annual-report-board-report-disclosure-she-box-penalty-50000.html", "POSH compliance for employers"),
             ("payroll-outsourcing-services-india-tds-salary-form-138-pf-esi-professional-tax-payslips-foreign-subsidiary-2026.html", "Payroll outsourcing")],
    cta_h="Running a plant in India?", cta_b=C,
    keywords="factory licence osh code, factory registration 2026, factory definition osh code 20 workers 40 workers, factories act replaced osh code, osh central rules 2026 factory, factory licence transition, establishment registration 10 workers osh code, state factory threshold, factory licence validity, osh code manufacturing unit compliance",
    desc="Factory licence and registration under the OSH Code (2026): factory = 20+ workers with power or 40+ without (was 10 / 20); units with 10+ workers register as establishments; existing Factories Act licences co-exist during migration; OSH Central Rules 8 May 2026; state rules vary.",
    howto={"name": "How to move a factory to the OSH Code", "description": "Recount, check, register, migrate.", "steps": [
        {"name": "Recount workers", "text": "With and without power."},
        {"name": "Check state rules", "text": "State thresholds and licence terms."},
        {"name": "Register", "text": "Establishment registration under the Code."},
        {"name": "Migrate the licence", "text": "Keep the old licence valid until migration."}]})]

for p in PAGES:
    html = page(slug=p["slug"], title=p["title"], description=p["desc"], keywords=p["keywords"], hero_kicker=p["kicker"],
                hero_title_html=f'{p["title"]}, <em>{p["em"]}</em>', hero_lead=p["lead"], sections=p["sections"], faqs=p["faqs"],
                related=[(h, "Related", t) for h, t in p["related"]], cta_headline=p["cta_h"], cta_body=p["cta_b"], howto=p["howto"])
    write_page(p["slug"], html)
print("Batch SF complete")
