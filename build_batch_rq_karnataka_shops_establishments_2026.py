# -*- coding: utf-8 -*-
"""Batch RQ (30 Nov 2026): Shop and establishment registration in Karnataka after the 2026 amendment - Karnataka Shops and Commercial
Establishments (Amendment) Act, 2026 (Karnataka Act No. 38 of 2026; notification dated 4 September 2026, in force with immediate effect -
AZB, KSandK, L&E Global / Khaitan) amends the 1961 Act: registration certificates valid until closure or cessation of business instead of
periodic renewal (AZB, KSandK) - L&E flags that the five-year validity / renewal subsection was not omitted, an apparent inconsistency;
registration, certificates, renewal and closure notifications digitised; refusal to be communicated within seven days (earlier 30) per L&E;
establishments employing 10 or more workers already registered under the OSH Code, 2020 are exempt (subject to conditions) - but per L&E the
Karnataka OSH rules were not yet notified, so the exemption's practical scope is unclear; godowns within 100 metres of the principal
establishment need no separate registration (L&E only); employers must issue service certificates within 7 days of application and must
not retain employees' original certificates or documents; night shift conditions for women revised / safeguards omitted; references to old
wage / compensation laws now point to the Code on Wages and Code on Social Security; penalties raised - e.g. general offences fine up to
3,000 for a first offence and 5,000 for subsequent offences (from 1,000 / 2,000), obstruction up to 10,000, false claims of deemed
registration up to 50,000 (L&E table - single source); compounding by Labour Officer at 50% of the fine for a first offence and 75% for
subsequent (AZB, L&E); appeal within 30 days with deposit (L&E); a 2019 order had already moved to self-certified renewal / permanent
validity per older guides; who must register, headcount thresholds and timelines not stated in sources reviewed - not asserted.
Demand: sweep ac340 (30 Nov 2026), all 7 markets: 'shop and establishment registration karnataka' (seed), related PT Karnataka demand;
site has Karnataka PT (#1122), Maharashtra shop act (#1123) and Gujarat pages. Bengaluru businesses and foreign-owned offices need help.
User steer 26 Nov 2026.
Facts (verified 30 Nov 2026 - KSandK newsletter on the Amendment Act 2026, AZB Partners note (18 September 2026), L&E Global / Khaitan
analysis, India Briefing, TeamLease RegTech on the bill, FoxMandal on OSH Code overlap, Keka on Karnataka registration). Statutory fines
quoted as penalties (allowed); no fees; no portal menu paths. advisory_lib.contact() is not used."""
import advisory_lib as A
from advisory_lib import ul, table, call_box, sources
from build_lib import page, write_page

A.UPDATED = "Last updated: 30 November 2026."
SLUG = "shop-and-establishment-registration-karnataka-2026-amendment-act-38-validity-till-closure-osh-code-exemption-penalties-bengaluru"

C = ("WhatsApp +91 78018 87130 or email info@bharatquantumprospera.com with your establishment details in Karnataka (address, type, "
     "number of workers), your current shop and establishment certificate if any, OSH Code status, and other registrations (PT, GST). "
     "Or book a call directly.")
PAGES = [dict(
    slug=SLUG,
    title="Shop and Establishment Registration in Karnataka (2026): The Amendment Act of September 2026 - Validity Till Closure, OSH Code Exemption, New Employer Duties and Higher Penalties",
    em="the September 2026 amendment changed renewal, duties and fines.",
    kicker="/ Shops, offices, IT and startups, foreign-owned companies in Bengaluru and Karnataka &middot; Business registration &middot; Updated 2026-11-30",
    lead=("<strong>Karnataka amended its Shops and Commercial Establishments Act with effect from 4 September 2026. Registration certificates are now reported to stay valid until the business closes, processes have moved online, and establishments with 10 or more workers already registered under the OSH Code are exempt. "
          "Employers must issue service certificates within seven days and must not keep employees' original documents. "
          "Penalties have gone up sharply, with compounding at 50% of the fine for a first offence.</strong>"),
    sections=[
        ("/ What changed in 2026", "Karnataka Act No. 38 of 2026.",
         table(["Point", "Position"], [
             ["In force", "4 September 2026 (notification dated 4 September 2026)"],
             ["Validity", "Until closure or cessation of business (one firm flags an unrepealed five-year clause)"],
             ["Process", "Registration, certificates, renewal and closure notifications online"],
             ["OSH Code exemption", "10+ worker establishments registered under the OSH Code exempt - Karnataka OSH rules reported not yet notified"],
             ["Godowns within 100 metres", "No separate registration (reported by one firm)"],
             ["Employer duties", "Service certificate within 7 days; no retention of original documents"],
             ["Penalties (reported)", "General offences up to 3,000 first / 5,000 subsequent; false deemed-registration claims up to 50,000"],
             ["Compounding", "50% of fine for a first offence, 75% for subsequent"]])
         + ul("<strong>Sources differ:</strong> on validity and the godown rule - check the gazetted text before relying on single-source points.",
              "<strong>Not covered here:</strong> registration headcount thresholds and timelines were not stated in the sources reviewed - confirm with the labour department.")),
        ("/ Practical points", "What Karnataka employers should do now.",
         ul("<strong>Check your certificate:</strong> confirm whether your existing registration now continues until closure.",
            "<strong>HR policies:</strong> stop holding original certificates; set up a 7-day service certificate process.",
            "<strong>OSH Code:</strong> if you plan to rely on the exemption, track the Karnataka OSH rules and registration mechanism.",
            "<strong>Professional tax:</strong> get PT registration and enrolment alongside - see the Karnataka PT page.",
            "<strong>Multi-state:</strong> Maharashtra and Gujarat have their own shop laws - see the linked pages.",
            "<strong>Notices:</strong> higher fines make prompt replies and compounding decisions important.")
         + call_box("Karnataka registration help", ["Shop and establishment registration or update",
                                                    "Professional tax registration and enrolment",
                                                    "HR policy changes after the amendment",
                                                    "OSH Code and labour code mapping",
                                                    "Notices and compounding"],
                    "Establishment details, current certificate, OSH status, other registrations.")
         + sources("Karnataka Shops and Commercial Establishments Act, 1961 as amended by Karnataka Act No. 38 of 2026; KSandK newsletter, AZB Partners note (September 2026) and L&E Global / Khaitan analysis; India Briefing, TeamLease RegTech, FoxMandal and Keka notes; site Karnataka professional tax, Maharashtra shop act and labour code pages.")),
    ],
    faqs=[("What changed in the Karnataka Shops and Establishments Act in 2026?", "The Amendment Act in force from 4 September 2026 reportedly makes registration valid until closure, moves processes online, exempts OSH Code-registered establishments with 10+ workers, adds employer duties and raises penalties."),
          ("Do I need to renew shop and establishment registration in Karnataka?", "After the 2026 amendment, certificates are reported to remain valid until the business closes. One firm notes an unrepealed five-year renewal clause, so check the final text."),
          ("Are establishments under the OSH Code exempt?", "Establishments employing 10 or more workers already registered under the OSH Code are exempt, subject to conditions - but Karnataka's OSH rules were reported as not yet notified."),
          ("What new duties do employers have?", "Issue service certificates within 7 days of an employee's request and do not retain employees' original certificates or documents."),
          ("What are the penalties now?", "Reported fines include up to 3,000 for a first general offence and 5,000 for subsequent offences, with compounding at 50% (first) or 75% (subsequent) of the fine."),
          ("What should I send to start?", "WhatsApp +91 78018 87130 or email info@bharatquantumprospera.com with establishment details, current certificate, OSH status and other registrations. Or book a call directly.")],
    related=[("professional-tax-karnataka-2026-slab-25000-200-per-month-300-february-2500-employer-registration-enrolment-e-prerana-20th-due-date-interest.html", "Professional tax in Karnataka"),
             ("shop-act-licence-gumasta-maharashtra-2026-registration-20-workers-intimation-form-f-amendment-1-october-2025-renewal-documents.html", "Shop act licence in Maharashtra"),
             ("labour-code-compliance-checklist-for-employers-india-2026-four-labour-codes-50-percent-wages-appointment-letter-fixed-term-gratuity-central-state-rules.html", "Labour code compliance checklist"),
             ("payroll-outsourcing-services-india-tds-salary-form-138-pf-esi-professional-tax-payslips-foreign-subsidiary-2026.html", "Payroll outsourcing")],
    cta_h="Running an office or shop in Karnataka?", cta_b=C,
    keywords="shop and establishment registration karnataka, karnataka shops and commercial establishments amendment act 2026, karnataka shop act renewal, shop establishment certificate validity karnataka, osh code exemption karnataka, karnataka shop act penalty, service certificate 7 days karnataka, shop act bangalore, karnataka act 38 of 2026, labour registration karnataka",
    desc="Shop and establishment registration in Karnataka after the Amendment Act, 2026 (Act 38 of 2026, from 4 September 2026): validity until closure (reported), online processes, OSH Code exemption for 10+ workers, 7-day service certificate, no retention of originals, higher fines and compounding at 50% / 75%.",
    howto={"name": "How Karnataka employers should respond to the 2026 amendment", "description": "Check, update, align, track.", "steps": [
        {"name": "Check registration", "text": "Confirm your certificate's validity after the amendment."},
        {"name": "Update HR practice", "text": "7-day service certificates; return original documents."},
        {"name": "Align registrations", "text": "PT, GST and OSH Code status alongside."},
        {"name": "Track and respond", "text": "Watch for OSH rules; handle notices and compounding promptly."}]})]

for p in PAGES:
    html = page(slug=p["slug"], title=p["title"], description=p["desc"], keywords=p["keywords"], hero_kicker=p["kicker"],
                hero_title_html=f'{p["title"]}, <em>{p["em"]}</em>', hero_lead=p["lead"], sections=p["sections"], faqs=p["faqs"],
                related=[(h, "Related", t) for h, t in p["related"]], cta_headline=p["cta_h"], cta_body=p["cta_b"], howto=p["howto"])
    write_page(p["slug"], html)
print("Batch RQ complete")
