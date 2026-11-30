# -*- coding: utf-8 -*-
"""Batch SE (1 Dec 2026): Contract labour licence and registration under the OSH Code - Occupational Safety, Health and Working
Conditions Code, 2020, in force 21 November 2025 replacing the Contract Labour (Regulation and Abolition) Act, 1970 among others (site
labour code page builder qr); central OSH rules reported notified 8 May 2026 (TaxGuru OSH Rules 2026, iPleaders, site page: 'May 2026');
state rules uneven. Contract labour provisions apply where 50 contract workers were engaged in the preceding 12 months, up from 20 under
CLRA (TaxGuru, Treelife, KS&K, India Briefing, L&S) - '50 or more' vs 'more than 50' wording differs - noted. Contractor licence under
section 47 before supplying or executing work through contract labour; contractors below the threshold need none; licence reported valid
five years; single licence across establishments / states reported (Form and portal detail single-source - not asserted). Aggregation:
headcount across vendors counts for the establishment threshold (Treelife). Principal employer: common establishment registration under
the Code (reported at 10 or more workers incl. contract labour - sources differ); must provide prescribed welfare facilities to contract
workers (section 53 per one source - stated generally). Core activity restrictions on contract labour (KS&K) - stated generally with
'exceptions apply'. Demand: high-intent employer / manufacturer / facility-management compliance; foreign-owned plants. User steer 26 Nov
2026. No fees; no penalties asserted; no portal menu paths."""
import advisory_lib as A
from advisory_lib import ul, table, call_box, sources
from build_lib import page, write_page

A.UPDATED = "Last updated: 1 December 2026."
SLUG = "contract-labour-licence-registration-osh-code-2026-50-contract-workers-threshold-section-47-contractor-licence-principal-employer-duties"

C = ("WhatsApp +91 78018 87130 or email info@bharatquantumprospera.com with your locations, number of contract workers per contractor "
     "over the last 12 months, existing CLRA registrations and licences, contractor agreements, and any notice. Or book a call directly.")
PAGES = [dict(
    slug=SLUG,
    title="Contract Labour Licence and Registration under the OSH Code (2026): 50-Worker Threshold, Section 47 Contractor Licence, Principal Employer Duties",
    em="the threshold moved from 20 to 50 - but headcount across vendors adds up.",
    kicker="/ Manufacturers, facility-management users, foreign-owned plants and contractors in India &middot; Labour compliance &middot; Updated 2026-12-01",
    lead=("<strong>The Occupational Safety, Health and Working Conditions Code, 2020, in force from 21 November 2025, replaced the Contract Labour Act, 1970. "
          "Its contract labour rules apply where 50 contract workers were engaged in the previous 12 months, up from 20, and contractors at that level need a licence under section 47 before supplying workers. "
          "Principal employers register under the Code's common establishment registration and remain responsible for welfare facilities for contract workers.</strong>"),
    sections=[
        ("/ What changed", "Contract labour at a glance.",
         table(["Point", "Position (as reported)"], [
             ["Law", "OSH Code, 2020 - in force 21 November 2025; central rules reported May 2026"],
             ["Threshold", "50 contract workers in the preceding 12 months (was 20 under the 1970 Act)"],
             ["Contractor licence", "Section 47 - before supplying labour or executing work through contract labour"],
             ["Licence term", "Reported as five years; single licence across establishments reported"],
             ["Principal employer", "Common establishment registration under the Code; welfare facilities for contract workers"],
             ["State rules", "Being notified unevenly - check your state"]])
         + ul("<strong>Wording differs:</strong> some sources say 50 or more contract workers, others more than 50 - confirm the rule text.",
              "<strong>Aggregation:</strong> contract workers from several vendors are counted together for the establishment's threshold.",
              "<strong>Core activities:</strong> the Code restricts contract labour in core activities, with exceptions - check before outsourcing core work.")),
        ("/ Employer checklist", "Moving from CLRA to the OSH Code.",
         ul("<strong>Count contract workers:</strong> by establishment and by contractor, over the last 12 months.",
            "<strong>Check contractor licences:</strong> obtain copies and validity for each contractor at or above the threshold.",
            "<strong>Update registration:</strong> move old CLRA registrations to the Code's common registration as your state requires.",
            "<strong>Agreements:</strong> add licence, wage-payment and welfare clauses to contractor contracts.",
            "<strong>Wages and records:</strong> make sure contract workers are paid on time - the principal employer can be liable.",
            "<strong>Foreign-owned plants:</strong> review outsourcing models alongside PF, ESI and payroll.")
         + call_box("contract labour compliance", ["Threshold and applicability review",
                                                   "Registration and contractor licence checks",
                                                   "Contractor agreement clauses",
                                                   "Core activity review",
                                                   "Labour code transition"],
                    "Locations, contract headcount, registrations, licences, agreements, notices.")
         + sources("Occupational Safety, Health and Working Conditions Code, 2020 (section 47 and contract labour provisions); Contract Labour (Regulation and Abolition) Act, 1970 (repealed); TaxGuru and iPleaders on the OSH Central Rules 2026; Treelife, KS&amp;K, India Briefing, Lakshmikumaran &amp; Sridharan, Keka, NCAER; site labour code checklist.")),
    ],
    faqs=[("What is the contract labour threshold under the OSH Code?", "50 contract workers in the preceding 12 months, up from 20 under the old Contract Labour Act; wording (50 or more vs more than 50) varies in sources."),
          ("Does a contractor need a licence under the OSH Code?", "Yes, at or above the threshold, under section 47, before supplying labour or executing work through contract labour."),
          ("How long is a contract labour licence valid?", "Reported as five years under the Code; confirm under your state's rules."),
          ("Does the principal employer need separate registration?", "Sources describe the Code's common establishment registration covering this; confirm your state's rules."),
          ("Are contract workers from different vendors counted together?", "Yes, for the establishment's threshold, headcount across vendors is aggregated."),
          ("What should I send to start?", "WhatsApp +91 78018 87130 or email info@bharatquantumprospera.com with locations, contract headcount, registrations and licences. Or book a call directly.")],
    related=[("labour-code-compliance-checklist-for-employers-india-2026-four-labour-codes-50-percent-wages-appointment-letter-fixed-term-gratuity-central-state-rules.html", "Labour code compliance checklist"),
             ("posh-compliance-for-employers-india-2026-internal-committee-10-employees-annual-report-board-report-disclosure-she-box-penalty-50000.html", "POSH compliance for employers"),
             ("foreign-company-india-subsidiary-employee-benefits-payroll-epf-esic-gratuity-2026.html", "Subsidiary employee benefits and payroll"),
             ("payroll-outsourcing-services-india-tds-salary-form-138-pf-esi-professional-tax-payslips-foreign-subsidiary-2026.html", "Payroll outsourcing")],
    cta_h="Using contract labour in India?", cta_b=C,
    keywords="contract labour licence osh code, contract labour registration 2026, osh code contract labour 50 workers, section 47 contractor licence, clra replaced osh code, principal employer registration osh code, contract labour licence validity 5 years, single licence contract labour, core activity contract labour osh code, osh central rules 2026 contract labour",
    desc="Contract labour licence and registration under the OSH Code (2026): in force 21 November 2025 replacing CLRA; threshold 50 contract workers (was 20); section 47 contractor licence (reported five years); principal employer registration and welfare duties; core activity limits; state rules vary.",
    howto={"name": "How to comply with contract labour rules under the OSH Code", "description": "Count, check, register, document.", "steps": [
        {"name": "Count", "text": "Contract workers per establishment and contractor over 12 months."},
        {"name": "Check licences", "text": "Section 47 licences for contractors at the threshold."},
        {"name": "Register", "text": "Common establishment registration under the Code."},
        {"name": "Document", "text": "Agreements, wage proof and welfare facilities."}]})]

for p in PAGES:
    html = page(slug=p["slug"], title=p["title"], description=p["desc"], keywords=p["keywords"], hero_kicker=p["kicker"],
                hero_title_html=f'{p["title"]}, <em>{p["em"]}</em>', hero_lead=p["lead"], sections=p["sections"], faqs=p["faqs"],
                related=[(h, "Related", t) for h, t in p["related"]], cta_headline=p["cta_h"], cta_body=p["cta_b"], howto=p["howto"])
    write_page(p["slug"], html)
print("Batch SE complete")
