# -*- coding: utf-8 -*-
"""Batch SA (1 Dec 2026): Professional tax state-wise 2026 - hub page linking the site's 11 state PT pages. Every figure is taken from
the site's own verified state pages (built 27 Nov - 1 Dec 2026 with 2+ sources each - see those builders): Maharashtra (men up to 7,500
nil, 7,501-10,000 175, above 10,000 200; women up to 25,000 nil, above 200; 300 in February; PTRC / PTEC), Karnataka (nil below 25,000; 200 a month, 300 in February),
West Bengal (revised from 1 October 2026: nil up to 20,000; higher bands differ in sources), Telangana and Andhra Pradesh (nil up to
15,000; 150; 200), Tamil Nadu (half-yearly, local bodies; Chennai nil up to 21,000 half-yearly, 1,250 top band), Gujarat (see page -
no slab quoted here), Madhya Pradesh (annual: nil up to 2,25,000; 2,500 top), Assam (revised April 2025: nil up to 15,000; 180; 208),
Bihar (annual: nil up to 3,00,000; 2,500 above 10,00,000), Odisha (abolished from 1 April 2026). Delhi levies no PT (site Delhi shop act
page). Constitution Article 276 caps PT at 2,500 a year. Jharkhand upper bands not verified (Tax Garden / ClearTax / Zoho partial) - not
listed. No comparative 'highest / lowest' claims. Demand: sweep ac340 'professional tax state wise' / 'professional tax slab' queries;
multi-state employers and foreign-owned companies. User steer 26 Nov 2026. No fees; no penalties; no portal menu paths."""
import advisory_lib as A
from advisory_lib import ul, table, call_box, sources
from build_lib import page, write_page

A.UPDATED = "Last updated: 1 December 2026."
SLUG = "professional-tax-state-wise-india-2026-slab-rates-maharashtra-karnataka-west-bengal-telangana-tamil-nadu-odisha-abolished-employer-guide"

PT = {
    "mh": "professional-tax-maharashtra-2026-ptec-vs-ptrc-difference-slab-men-women-25000-2500-per-year-due-date-employer-deduction-penalty.html",
    "ka": "professional-tax-karnataka-2026-slab-25000-200-per-month-300-february-2500-employer-registration-enrolment-e-prerana-20th-due-date-interest.html",
    "wb": "professional-tax-west-bengal-new-slab-from-1-october-2026-nil-up-to-20000-notification-1407-ft-1607-ft-employer-payroll-due-date.html",
    "tg": "professional-tax-telangana-2026-slab-nil-up-to-15000-150-200-per-month-2400-per-year-employer-ptin-hyderabad-payroll.html",
    "ap": "professional-tax-andhra-pradesh-2026-slab-nil-up-to-15000-150-200-per-month-2400-per-year-employer-registration-enrolment-visakhapatnam-vijayawada.html",
    "tn": "professional-tax-tamil-nadu-chennai-2026-half-yearly-slab-21000-nil-1250-30-september-31-march-greater-chennai-corporation-revision.html",
    "gj": "professional-tax-and-shop-establishment-registration-gujarat-ahmedabad-2026.html",
    "mp": "professional-tax-madhya-pradesh-2026-annual-slab-225000-nil-1500-2000-2500-208-212-per-month-employer-indore-bhopal.html",
    "as": "professional-tax-assam-2026-revised-slab-april-2025-nil-up-to-15000-180-208-per-month-employer-guwahati-payroll.html",
    "br": "professional-tax-bihar-2026-annual-slab-nil-up-to-3-lakh-1000-2000-2500-above-10-lakh-employer-patna-payroll.html",
    "od": "odisha-professional-tax-abolished-from-1-april-2026-repeal-ordinance-stop-salary-deduction-arrears-employer-payroll-bhubaneswar.html",
    "dl": "shop-and-establishment-registration-delhi-2026-amendment-act-20-employees-night-shift-women-144-hours-overtime-renewal-removed.html",
}
def L(k, t):
    return f'<a href="{PT[k]}">{t}</a>'

C = ("WhatsApp +91 78018 87130 or email info@bharatquantumprospera.com with the states where you have staff, headcount and salary bands "
     "per state, your PT registrations, recent payments, and any notice. Or book a call directly.")
PAGES = [dict(
    slug=SLUG,
    title="Professional Tax State-Wise in India (2026): Slab Rates for Maharashtra, Karnataka, West Bengal, Telangana, Tamil Nadu and More, Odisha Abolished",
    em="one table for multi-state payroll - and the 2025-26 changes most teams missed.",
    kicker="/ Multi-state employers, foreign-owned subsidiaries and payroll teams across India &middot; State taxes &middot; Updated 2026-12-01",
    lead=("<strong>Professional tax is a state levy, capped at 2,500 a year per person by Article 276 of the Constitution, and each state sets its own slab, basis and dates. "
          "Several changed recently: West Bengal revised its slab from 1 October 2026, Assam from 1 April 2025, Chennai from the second half of 2024-25, and Odisha abolished PT from 1 April 2026. "
          "This page summarises the states we cover and links to each detailed guide.</strong>"),
    sections=[
        ("/ State-wise table", "Headline slabs at a glance.",
         table(["State", "Basis", "Nil up to", "Top band / note"], [
             [L("mh", "Maharashtra"), "Monthly", "7,500 (men), 25,000 (women)", "175 (men 7,501-10,000); 200 a month, 300 in February"],
             [L("ka", "Karnataka"), "Monthly", "Below 25,000", "200 a month, 300 in February"],
             [L("wb", "West Bengal"), "Monthly", "20,000 (from 1 October 2026)", "Higher bands differ in sources - see page"],
             [L("tg", "Telangana"), "Monthly", "15,000", "150, then 200 a month (2,400 a year)"],
             [L("ap", "Andhra Pradesh"), "Monthly", "15,000", "150, then 200 a month (2,400 a year)"],
             [L("tn", "Tamil Nadu (Chennai)"), "Half-yearly, local bodies", "21,000 per half-year", "1,250 per half-year"],
             [L("as", "Assam"), "Monthly", "15,000 (from April 2025)", "180, then 208 a month"],
             [L("mp", "Madhya Pradesh"), "Annual", "2,25,000 a year", "2,500 a year (208 / 212 a month)"],
             [L("br", "Bihar"), "Annual", "3,00,000 a year", "2,500 above 10,00,000"],
             [L("gj", "Gujarat"), "See page", "See page", "Registration and Ahmedabad detail"],
             [L("od", "Odisha"), "Abolished", "-", "No PT from 1 April 2026; old arrears recoverable"],
             [L("dl", "Delhi"), "No PT levied", "-", "Shop and establishment rules still apply"]])
         + ul("<strong>Cap:</strong> no state can charge more than 2,500 a year per person.",
              "<strong>Basis differs:</strong> monthly (most), half-yearly (Tamil Nadu) or annual (Madhya Pradesh, Bihar) - copy-pasting payroll settings across states causes errors.",
              "<strong>Dates and penalties:</strong> differ by state and were not always consistently reported - see each state page.")),
        ("/ Multi-state payroll", "Getting PT right across states.",
         ul("<strong>Apply by work location:</strong> PT follows the state where the employee works, not the head office.",
            "<strong>Register in each state:</strong> employer registration and business enrolment are state by state.",
            "<strong>Watch recent changes:</strong> West Bengal (October 2026), Assam (April 2025), Chennai (2025) and the Odisha repeal (April 2026).",
            "<strong>February extras:</strong> Maharashtra and Karnataka use 300 in February; Telangana and Andhra Pradesh do not.",
            "<strong>Annual-slab states:</strong> band employees on projected yearly pay and true up.",
            "<strong>Salary deduction:</strong> PT paid is deductible from salary income, within the 2,500 cap.")
         + call_box("multi-state professional tax", ["State-by-state PT mapping",
                                                     "Registrations and enrolments",
                                                     "Payroll settings and corrections",
                                                     "Arrears and notice replies",
                                                     "Payroll outsourcing"],
                    "States, headcount, salaries, registrations, payments, notices.")
         + sources("Constitution of India Article 276; state professional tax Acts and notifications as summarised on the linked Bharat Quantum Prospera state pages (each built from two or more sources, 27 November - 1 December 2026); site payroll outsourcing and labour code pages.")),
    ],
    faqs=[("What is the maximum professional tax in India?", "2,500 a year per person, the cap in Article 276 of the Constitution."),
          ("Is professional tax the same in every state?", "No. Each state sets its own slab, basis (monthly, half-yearly or annual), dates and penalties."),
          ("Which states changed professional tax recently?", "West Bengal from 1 October 2026, Assam from 1 April 2025, Chennai from 2024-25, and Odisha abolished PT from 1 April 2026."),
          ("Does Delhi have professional tax?", "No. Delhi does not levy professional tax, though shop and establishment rules apply."),
          ("Which state's PT applies to a remote or transferred employee?", "Generally the state where the employee works; confirm for each case and register where needed."),
          ("What should I send to start?", "WhatsApp +91 78018 87130 or email info@bharatquantumprospera.com with states, headcount, registrations and payments. Or book a call directly.")],
    related=[(PT["wb"], "Professional tax in West Bengal"),
             (PT["mh"], "Professional tax in Maharashtra"),
             (PT["od"], "Odisha professional tax abolished"),
             ("payroll-outsourcing-services-india-tds-salary-form-138-pf-esi-professional-tax-payslips-foreign-subsidiary-2026.html", "Payroll outsourcing")],
    cta_h="Running payroll in more than one state?", cta_b=C,
    keywords="professional tax state wise, professional tax slab state wise 2026, professional tax in india 2026, professional tax rates all states, professional tax maximum 2500, professional tax multi state payroll, which states levy professional tax, delhi professional tax, odisha professional tax abolished, professional tax monthly half yearly annual",
    desc="Professional tax state-wise in India (2026): headline slabs for Maharashtra, Karnataka, West Bengal (revised October 2026), Telangana, Andhra Pradesh, Tamil Nadu, Assam, Madhya Pradesh, Bihar and Gujarat; Odisha abolished from 1 April 2026; Delhi levies none; 2,500 cap; multi-state payroll tips.",
    howto={"name": "How to manage professional tax across states", "description": "Map, register, configure, monitor.", "steps": [
        {"name": "Map employees", "text": "List staff by work state and salary band."},
        {"name": "Register", "text": "Employer registration and enrolment in each state."},
        {"name": "Configure payroll", "text": "Use each state's basis - monthly, half-yearly or annual."},
        {"name": "Monitor changes", "text": "Track state revisions and repeals."}]})]

for p in PAGES:
    html = page(slug=p["slug"], title=p["title"], description=p["desc"], keywords=p["keywords"], hero_kicker=p["kicker"],
                hero_title_html=f'{p["title"]}, <em>{p["em"]}</em>', hero_lead=p["lead"], sections=p["sections"], faqs=p["faqs"],
                related=[(h, "Related", t) for h, t in p["related"]], cta_headline=p["cta_h"], cta_body=p["cta_b"], howto=p["howto"])
    write_page(p["slug"], html)
print("Batch SA complete")
