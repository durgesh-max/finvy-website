# -*- coding: utf-8 -*-
"""Batch RV (1 Dec 2026): Shop and establishment registration in Delhi - Delhi Shops and Establishments Act, 1954.
Registration: online on the Delhi Labour Department's Shop & Establishment portal; Delhi Shops and Establishments (Amendment) Rules, 2021
(SCC Online 28 Sep 2021, TeamLease RegTech, greytHR, Mondaq) - occupier applies online within 90 days of commencing; changes notified online
within 30 days. 2025: Labour Department dropped the 21-year renewal requirement under section 5 - registration effectively one-time (Daily
Pioneer 2025, GKToday, Devdiscourse). One guide (factoHR, Nov 2026) instead describes section 5 registration as held in abeyance since 1990
- conflict, so the page says confirm on the portal and does not assert a certificate. 7 August 2025 notification exempted shops and
establishments (except liquor shops) from provisions on women's night work, opening / closing hours and weekly close day, subject to
conditions and prior submission of details to the Labour Department (DLA Piper 2025, JSA Sep 2025, Khaitan, KS&K, India Briefing).
Delhi Shops and Establishments (Amendment) Act, 2026 (Act No. 3 of 2026): passed 9 January 2026, assent 23 February 2026, notified
11 March 2026 (SCC Online 13 Mar 2026, ELP 20 Mar 2026, JSA Mar 2026, factoHR): applies to establishments with 20 or more employees;
10 hours a day including breaks; up to 60 hours a week including overtime; overtime 144 hours a quarter (replacing 150 a year); continuous
work 6 hours; spread-over 12 hours; women at night with prior written consent, CCTV, security, transport, at least two women per night
shift, POSH compliance; night = 9 pm-7 am summer, 8 pm-8 am winter; minimum age 14. Commencement: factoHR (6 Nov 2026) says it awaits a
separate commencement notification; SCC / ELP do not state commencement - page attributes and says confirm.
Demand: sweep ac340 (30 Nov 2026) state compliance cluster; site has Maharashtra, Karnataka, Gujarat shop act pages; Delhi NCR startups
and foreign-owned offices need payroll / labour compliance. User steer 26 Nov 2026.
No fees; penalty amounts not asserted (single-source, old Act); no portal menu paths. advisory_lib.contact() is not used."""
import advisory_lib as A
from advisory_lib import ul, table, call_box, sources
from build_lib import page, write_page

A.UPDATED = "Last updated: 1 December 2026."
SLUG = "shop-and-establishment-registration-delhi-2026-amendment-act-20-employees-night-shift-women-144-hours-overtime-renewal-removed"

C = ("WhatsApp +91 78018 87130 or email info@bharatquantumprospera.com with your Delhi address and business type, number of employees, "
     "shop and establishment registration details, working hours and shift pattern, and any notice. Or book a call directly.")
PAGES = [dict(
    slug=SLUG,
    title="Shop and Establishment Registration in Delhi (2026): Online Registration, Renewal Removed, 2026 Amendment Act, 20 Employees and Night Shifts",
    em="one-time online registration, longer hours - and an amendment to watch.",
    kicker="/ Startups, retailers, offices and foreign-owned companies in Delhi &middot; Labour compliance &middot; Updated 2026-12-01",
    lead=("<strong>Delhi shops and commercial establishments register online with the Labour Department under the Delhi Shops and Establishments Act, 1954, and in 2025 Delhi dropped the old 21-year renewal, making registration effectively one-time. "
          "The Delhi Shops and Establishments (Amendment) Act, 2026, notified on 11 March 2026, limits the Act to establishments with 20 or more employees, allows 10-hour days and night work for women with consent and safeguards. "
          "One payroll guide reports it still awaits a commencement notification - so check its status before changing rosters.</strong>"),
    sections=[
        ("/ What applies now and what is changing", "Delhi at a glance.",
         table(["Point", "Position (as reported)"], [
             ["Registration", "Online with the Delhi Labour Department; apply within 90 days of starting (2021 rules)"],
             ["Changes", "Notify changes online within 30 days"],
             ["Renewal", "21-year renewal dropped in 2025 - one-time registration"],
             ["Night work and hours", "7 August 2025 exemption (except liquor shops), with conditions"],
             ["2026 Amendment Act", "Notified 11 March 2026; 20+ employees; 10 hours a day; 144 hours overtime a quarter"],
             ["Commencement", "One guide says a separate notification is awaited - confirm"]])
         + ul("<strong>2026 Act hours:</strong> up to 60 hours a week including overtime, 6 hours of continuous work, 12-hour spread-over.",
              "<strong>Women at night:</strong> prior written consent, CCTV, security, transport, at least two women per night shift and POSH compliance.",
              "<strong>Sources differ:</strong> one guide describes section 5 registration as in abeyance - confirm the current position on the Labour Department portal.")),
        ("/ Practical points", "Getting Delhi compliance right.",
         ul("<strong>Register or confirm:</strong> check your establishment's registration and update changes within 30 days.",
            "<strong>Headcount matters:</strong> once the 2026 Act applies, coverage depends on 20 or more employees - track it.",
            "<strong>Night shifts:</strong> document written consent and safeguards before rostering women at night.",
            "<strong>Overtime:</strong> plan for the quarterly cap and keep hours records.",
            "<strong>Payroll link:</strong> align with PF, ESI, TDS and the labour codes - Delhi has no professional tax.",
            "<strong>Foreign-owned offices:</strong> set this up with the company's first lease and hires.")
         + call_box("Delhi shop act help", ["Registration and change intimation",
                                            "2026 Amendment Act readiness",
                                            "Night shift consent and policy",
                                            "Hours and overtime records",
                                            "Payroll and labour code compliance"],
                    "Address, business type, employees, registration, hours, notices.")
         + sources("Delhi Shops and Establishments Act, 1954; Delhi Shops and Establishments (Amendment) Rules, 2021 (SCC Online, TeamLease RegTech, Mondaq); Delhi Labour Department on renewal (Daily Pioneer, GKToday, Devdiscourse, 2025); 7 August 2025 exemption (DLA Piper, JSA, Khaitan &amp; Co, KS&amp;K, India Briefing); Delhi Shops and Establishments (Amendment) Act, 2026 (SCC Online, ELP, JSA, factoHR); site Karnataka, Maharashtra and Gujarat shop act pages.")),
    ],
    faqs=[("Is shop and establishment registration required in Delhi?", "Delhi registration is online with the Labour Department under the 1954 Act and 2021 rules; one guide describes section 5 registration as in abeyance, so confirm the position for your establishment."),
          ("Does Delhi shop registration need renewal?", "In 2025 Delhi dropped the 21-year renewal requirement, making registration effectively one-time."),
          ("What did the Delhi Shops and Establishments (Amendment) Act, 2026 change?", "Coverage for 20 or more employees, 10-hour days, up to 60 hours a week including overtime, 144 hours overtime a quarter, 12-hour spread-over and night work for women with consent and safeguards."),
          ("Is the 2026 Delhi amendment in force?", "It was notified on 11 March 2026; one payroll guide (November 2026) says it awaits a commencement notification - confirm before relying on it."),
          ("Can women work night shifts in Delhi shops?", "Yes, with written consent and safeguards such as CCTV, transport, security and at least two women on the shift."),
          ("What should I send to start?", "WhatsApp +91 78018 87130 or email info@bharatquantumprospera.com with address, employees, registration and hours. Or book a call directly.")],
    related=[("shop-and-establishment-registration-karnataka-2026-amendment-act-38-validity-till-closure-osh-code-exemption-penalties-bengaluru.html", "Shop and establishment registration in Karnataka"),
             ("shop-act-licence-gumasta-maharashtra-2026-registration-20-workers-intimation-form-f-amendment-1-october-2025-renewal-documents.html", "Shop act licence in Maharashtra"),
             ("professional-tax-and-shop-establishment-registration-gujarat-ahmedabad-2026.html", "Professional tax and shop act in Gujarat"),
             ("payroll-outsourcing-services-india-tds-salary-form-138-pf-esi-professional-tax-payslips-foreign-subsidiary-2026.html", "Payroll outsourcing")],
    cta_h="Running an office or shop in Delhi?", cta_b=C,
    keywords="shop and establishment registration delhi, delhi shop act registration, delhi shops and establishments act 1954, delhi shops and establishments amendment act 2026, delhi shop registration renewal, delhi night shift women shops, delhi 20 employees shop act, delhi shop act overtime 144 hours, labour department delhi shop establishment, shop licence delhi",
    desc="Shop and establishment registration in Delhi: online with the Labour Department, 21-year renewal dropped in 2025; Delhi Shops and Establishments (Amendment) Act, 2026 notified 11 March 2026 - 20+ employees, 10-hour days, 144 hours overtime a quarter, women's night work with consent; commencement to be confirmed.",
    howto={"name": "How to handle Delhi shop and establishment compliance", "description": "Confirm, register, update, prepare.", "steps": [
        {"name": "Confirm the position", "text": "Check registration status on the Labour Department portal."},
        {"name": "Register or update", "text": "Apply online and notify changes within 30 days."},
        {"name": "Set hours policy", "text": "Hours, overtime and night shift consent records."},
        {"name": "Watch commencement", "text": "Track the 2026 Act's commencement and headcount."}]})]

for p in PAGES:
    html = page(slug=p["slug"], title=p["title"], description=p["desc"], keywords=p["keywords"], hero_kicker=p["kicker"],
                hero_title_html=f'{p["title"]}, <em>{p["em"]}</em>', hero_lead=p["lead"], sections=p["sections"], faqs=p["faqs"],
                related=[(h, "Related", t) for h, t in p["related"]], cta_headline=p["cta_h"], cta_body=p["cta_b"], howto=p["howto"])
    write_page(p["slug"], html)
print("Batch RV complete")
