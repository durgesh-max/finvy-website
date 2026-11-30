# -*- coding: utf-8 -*-
"""Batch SB (1 Dec 2026): Professional tax in Punjab - Punjab State Development Tax (PSDT) under the Punjab State Development Tax Act,
2018, administered by the Department of Taxation, Punjab (no menu paths). Flat 200 a month (2,400 a year) for persons whose annual
income exceeds 2,50,000 - majority of sources (Calcguru FY 2026-27 PSDT, Tax Garden 2026, IndiaFilings, factoHR, ClearTax, Zimyo,
StartupGrantsIndia); one outlier guide uses a monthly 15,000 threshold - conflict noted. Employers deduct from salary and deposit;
businesses / professionals pay their own. Registration timing, due date, interest / penalty and annual return form reported by some
vendor guides only - not asserted. Within the 2,500 cap (Article 276). Demand: sweep ac340 PT cluster; Ludhiana / Mohali / Amritsar
employers. User steer 26 Nov 2026. No fees; no penalty / interest / due date asserted; no portal menu paths."""
import advisory_lib as A
from advisory_lib import ul, table, call_box, sources
from build_lib import page, write_page

A.UPDATED = "Last updated: 1 December 2026."
SLUG = "professional-tax-punjab-state-development-tax-2026-200-per-month-above-2-5-lakh-psdt-employer-ludhiana-mohali"
HUB = "professional-tax-state-wise-india-2026-slab-rates-maharashtra-karnataka-west-bengal-telangana-tamil-nadu-odisha-abolished-employer-guide.html"

C = ("WhatsApp +91 78018 87130 or email info@bharatquantumprospera.com with your number of employees in Punjab and their annual salaries, "
     "PSDT registration details, recent payroll and payments, and any notice. Or book a call directly.")
PAGES = [dict(
    slug=SLUG,
    title="Professional Tax in Punjab (2026): State Development Tax of 200 a Month above 2.5 Lakh, PSDT for Employers in Ludhiana and Mohali",
    em="called State Development Tax - one flat rate above 2.5 lakh a year.",
    kicker="/ Employers, startups and professionals in Ludhiana, Mohali, Amritsar and Punjab &middot; State taxes &middot; Updated 2026-12-01",
    lead=("<strong>Punjab's version of professional tax is the Punjab State Development Tax (PSDT) under the Punjab State Development Tax Act, 2018. "
          "Most sources describe a flat 200 a month - 2,400 a year - for persons whose annual income exceeds 2,50,000, with nothing payable below that. "
          "Employers deduct it from salaries and deposit it with the Department of Taxation, Punjab.</strong>"),
    sections=[
        ("/ Rate", "Punjab at a glance.",
         table(["Annual income", "PSDT a month", "PSDT a year"], [
             ["Up to 2,50,000", "Nil", "Nil"],
             ["Above 2,50,000", "200", "2,400"]])
         + ul("<strong>Different threshold in one guide:</strong> one payroll guide uses a monthly 15,000 cut-off instead - most sources use 2,50,000 a year; confirm with the Department of Taxation.",
              "<strong>Cap:</strong> 2,400 a year is within the 2,500 constitutional limit.",
              "<strong>Not covered here:</strong> registration timing, due dates, interest and penalties were reported only by some vendor guides - confirm with the department.")),
        ("/ Practical points", "PSDT in payroll.",
         ul("<strong>Band by annual income:</strong> project yearly salary and deduct 200 a month once it exceeds 2,50,000.",
            "<strong>Register before payroll:</strong> employer registration for deducting and depositing PSDT.",
            "<strong>Own liability:</strong> businesses and professionals also pay PSDT on their own account.",
            "<strong>Multi-state teams:</strong> apply each state's slab by work location - see the state-wise PT page.",
            "<strong>Arrears and notices:</strong> clear missed deposits promptly.",
            "<strong>Payroll outsourcing:</strong> align PSDT with TDS, PF and ESI.")
         + call_box("Punjab PSDT help", ["Registration",
                                         "Payroll PSDT set-up",
                                         "Arrears and notice replies",
                                         "Multi-state PT mapping",
                                         "Payroll outsourcing"],
                    "Employees and salaries, registration, payroll, payments, notices.")
         + sources("Punjab State Development Tax Act, 2018; Constitution of India Article 276; Calcguru PSDT FY 2026-27, Tax Garden, IndiaFilings, factoHR, ClearTax, Zimyo and StartupGrantsIndia guides; site state-wise PT hub and payroll outsourcing.")),
    ],
    faqs=[("Is there professional tax in Punjab?", "Yes, as the Punjab State Development Tax under the Punjab State Development Tax Act, 2018."),
          ("How much is Punjab State Development Tax?", "Most sources: 200 a month (2,400 a year) for annual income above 2,50,000; nil below that."),
          ("Who deducts PSDT?", "Employers deduct it from salaries and deposit it; businesses and professionals pay their own."),
          ("Is PSDT within the professional tax cap?", "Yes. 2,400 a year is within the 2,500 constitutional limit."),
          ("Why do some guides show a 15,000 monthly threshold?", "One guide uses that cut-off; most use 2,50,000 a year - confirm with the Department of Taxation, Punjab."),
          ("What should I send to start?", "WhatsApp +91 78018 87130 or email info@bharatquantumprospera.com with employees and salaries, registration, payroll and payments. Or book a call directly.")],
    related=[(HUB, "Professional tax state-wise in India"),
             ("professional-tax-bihar-2026-annual-slab-nil-up-to-3-lakh-1000-2000-2500-above-10-lakh-employer-patna-payroll.html", "Professional tax in Bihar"),
             ("professional-tax-madhya-pradesh-2026-annual-slab-225000-nil-1500-2000-2500-208-212-per-month-employer-indore-bhopal.html", "Professional tax in Madhya Pradesh"),
             ("payroll-outsourcing-services-india-tds-salary-form-138-pf-esi-professional-tax-payslips-foreign-subsidiary-2026.html", "Payroll outsourcing")],
    cta_h="Employing staff in Punjab?", cta_b=C,
    keywords="professional tax punjab, punjab state development tax, psdt punjab 200 per month, punjab development tax 2.5 lakh, professional tax ludhiana, professional tax mohali, punjab state development tax act 2018, psdt employer deduction, punjab pt 2400, development tax punjab salary",
    desc="Professional tax in Punjab: Punjab State Development Tax (PSDT) under the 2018 Act - flat 200 a month (2,400 a year) for annual income above 2,50,000 per most sources; one guide uses 15,000 a month; employer deduction; dates and penalties to be confirmed.",
    howto={"name": "How to comply with Punjab State Development Tax", "description": "Register, band, deduct, record.", "steps": [
        {"name": "Register", "text": "Employer registration with the Department of Taxation."},
        {"name": "Check income", "text": "PSDT applies above 2,50,000 a year."},
        {"name": "Deduct", "text": "200 a month through payroll."},
        {"name": "Keep records", "text": "Deductions and deposits per employee."}]})]

for p in PAGES:
    html = page(slug=p["slug"], title=p["title"], description=p["desc"], keywords=p["keywords"], hero_kicker=p["kicker"],
                hero_title_html=f'{p["title"]}, <em>{p["em"]}</em>', hero_lead=p["lead"], sections=p["sections"], faqs=p["faqs"],
                related=[(h, "Related", t) for h, t in p["related"]], cta_headline=p["cta_h"], cta_body=p["cta_b"], howto=p["howto"])
    write_page(p["slug"], html)
print("Batch SB complete")
