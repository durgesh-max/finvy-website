# -*- coding: utf-8 -*-
"""Batch RT (1 Dec 2026): Professional tax in Tamil Nadu - levied by local bodies (municipal corporations, municipalities, panchayats) under
the Tamil Nadu Urban Local Bodies Act framework, so rates can differ by local body; Greater Chennai Corporation (GCC) revised its
half-yearly slab via Circular R.D.(HQ).C.No.PT/SPL/2024 dated 20 January 2025, applying from the second half of FY 2024-25 (Kredily,
Calcguru, Legality Simplified, ClearTax); half-yearly income bands (GCC): up to 21,000 nil; 21,001-30,000: 135 per half-year in most
tables (Lakshmikumaran & Sridharan calculator, Kredily, Calcguru) but 180 in others (Legality Simplified, ClearTax) - conflict noted, check
the circular; 30,001-45,000: 315; 45,001-60,000: 690; 60,001-75,000: 1,025; above 75,000: 1,250 per half-year (2,500 a year - top band
consistent); payment in two instalments - first half (April-September) by 30 September, second half (October-March) by 31 March (sources;
DT Next on Chennai Corporation's 30 September deadline); employers deduct from salary and remit to the local body; other corporations and
panchayats may set their own rates - check locally; constitutional cap 2,500 a year (Article 276); no 35% figure asserted.
Demand: sweep ac340 (30 Nov 2026), all 7 markets: 'professional tax tamil nadu payment / login' (0.40), 'professional tax penalty in tamil
nadu' (0.40); site has PT pages for Maharashtra, Karnataka, West Bengal, Telangana, Gujarat. Chennai employers and foreign-owned companies
need help. User steer 26 Nov 2026.
Facts (verified by web search 1 Dec 2026 - ClearTax, Kredily, Calcguru, BankBazaar, greytHR, Taxgarden, Zoho, FactoHR, IndiaFilings,
Legality Simplified on the Chennai revision, DT Next on the September deadline, Lakshmikumaran & Sridharan PT calculator). Penalties not
asserted; no fees; no portal menu paths. advisory_lib.contact() is not used."""
import advisory_lib as A
from advisory_lib import ul, table, call_box, sources
from build_lib import page, write_page

A.UPDATED = "Last updated: 1 December 2026."
SLUG = "professional-tax-tamil-nadu-chennai-2026-half-yearly-slab-21000-nil-1250-30-september-31-march-greater-chennai-corporation-revision"

C = ("WhatsApp +91 78018 87130 or email info@bharatquantumprospera.com with your locations in Tamil Nadu (local body), number of employees "
     "and half-yearly salary bands, PT registration details, recent payments, and any notice. Or book a call directly.")
PAGES = [dict(
    slug=SLUG,
    title="Professional Tax in Tamil Nadu (2026): Half-Yearly Slab, Nil up to 21,000, 1,250 Top Band, Due 30 September and 31 March, Greater Chennai Corporation Revision",
    em="half-yearly, set by local bodies - and Chennai revised its slab.",
    kicker="/ Employers, startups and foreign-owned companies in Chennai and Tamil Nadu &middot; State and local taxes &middot; Updated 2026-12-01",
    lead=("<strong>In Tamil Nadu, professional tax is collected half-yearly by local bodies, so rates can differ by corporation or municipality. "
          "Greater Chennai Corporation revised its slab from the second half of 2024-25: half-yearly income up to 21,000 pays nothing and income above 75,000 pays 1,250 per half-year, 2,500 a year. "
          "Payments are due by 30 September for April-September and 31 March for October-March.</strong>"),
    sections=[
        ("/ Greater Chennai Corporation slab", "Per half-year (after the January 2025 circular).",
         table(["Half-yearly income", "PT per half-year"], [
             ["Up to 21,000", "Nil"],
             ["21,001 - 30,000", "135 in most tables; 180 in some - check the circular"],
             ["30,001 - 45,000", "315"],
             ["45,001 - 60,000", "690"],
             ["60,001 - 75,000", "1,025"],
             ["Above 75,000", "1,250"]])
         + ul("<strong>Due dates:</strong> first half (April-September) by 30 September; second half (October-March) by 31 March.",
              "<strong>Local bodies:</strong> other corporations, municipalities and panchayats may use their own schedules - confirm the rate where your office is.",
              "<strong>Not covered here:</strong> penalty and interest rates were not consistently stated in the sources reviewed.")),
        ("/ Practical points", "Getting Tamil Nadu PT right.",
         ul("<strong>Half-yearly, not monthly:</strong> configure payroll to compute PT on half-year income and remit twice a year.",
            "<strong>Disputed band:</strong> for 21,001 to 30,000, confirm 135 or 180 from the GCC circular before the next deduction.",
            "<strong>Second-half deadline:</strong> the next payment is due by 31 March 2027 for October 2026 - March 2027.",
            "<strong>Multiple locations:</strong> offices in different local bodies may face different rates.",
            "<strong>Foreign-owned companies:</strong> align PT with TDS, PF, ESI and labour code compliance from the first payroll.",
            "<strong>Other states:</strong> see the Maharashtra, Karnataka, West Bengal and Telangana pages for multi-state teams.")
         + call_box("Tamil Nadu PT help", ["PT registration with the local body",
                                           "Half-yearly payroll computation",
                                           "Arrears and notice replies",
                                           "Multi-location and multi-state mapping",
                                           "Payroll outsourcing for Chennai teams"],
                    "Locations, employees and salaries, registration, payments, notices.")
         + sources("Tamil Nadu urban local bodies professional tax framework; Greater Chennai Corporation Circular R.D.(HQ).C.No.PT/SPL/2024 dated 20 January 2025 (as reported); ClearTax, Kredily, Calcguru, BankBazaar, greytHR, Taxgarden, Zoho, FactoHR, IndiaFilings and Legality Simplified notes; DT Next on the Chennai Corporation deadline; Lakshmikumaran & Sridharan PT calculator; site state PT and payroll outsourcing pages.")),
    ],
    faqs=[("How is professional tax charged in Tamil Nadu?", "Half-yearly, by local bodies such as the Greater Chennai Corporation, on half-yearly income bands."),
          ("What is the professional tax slab in Chennai?", "Up to 21,000 half-yearly income: nil; 30,001-45,000: 315; 45,001-60,000: 690; 60,001-75,000: 1,025; above 75,000: 1,250 per half-year. The 21,001-30,000 band is shown as 135 or 180 in different sources."),
          ("When is Tamil Nadu professional tax due?", "By 30 September for April-September and by 31 March for October-March."),
          ("What is the maximum professional tax in Tamil Nadu?", "1,250 per half-year in Chennai's top band - 2,500 a year, the constitutional cap."),
          ("Do all Tamil Nadu cities use the Chennai slab?", "Not necessarily - other local bodies may set their own rates. Check with the local body where your office is."),
          ("What should I send to start?", "WhatsApp +91 78018 87130 or email info@bharatquantumprospera.com with locations, employees and salaries, registration and payments. Or book a call directly.")],
    related=[("professional-tax-telangana-2026-slab-nil-up-to-15000-150-200-per-month-2400-per-year-employer-ptin-hyderabad-payroll.html", "Professional tax in Telangana"),
             ("professional-tax-karnataka-2026-slab-25000-200-per-month-300-february-2500-employer-registration-enrolment-e-prerana-20th-due-date-interest.html", "Professional tax in Karnataka"),
             ("professional-tax-west-bengal-new-slab-from-1-october-2026-nil-up-to-20000-notification-1407-ft-1607-ft-employer-payroll-due-date.html", "Professional tax in West Bengal"),
             ("payroll-outsourcing-services-india-tds-salary-form-138-pf-esi-professional-tax-payslips-foreign-subsidiary-2026.html", "Payroll outsourcing")],
    cta_h="Employing staff in Tamil Nadu?", cta_b=C,
    keywords="professional tax tamil nadu, professional tax chennai, tamil nadu professional tax slab 2026, greater chennai corporation professional tax, professional tax half yearly tamil nadu, professional tax due date tamil nadu 30 september 31 march, chennai pt revised slab 2025, professional tax 1250 half year, tamil nadu pt employer, professional tax local body tamil nadu",
    desc="Professional tax in Tamil Nadu: half-yearly, set by local bodies; Greater Chennai Corporation revised slab (circular dated 20 January 2025) - nil up to 21,000, top band 1,250 per half-year above 75,000 (2,500 a year); 21,001-30,000 band shown as 135 or 180; due 30 September and 31 March.",
    howto={"name": "How to comply with Tamil Nadu professional tax", "description": "Identify, compute, pay, track.", "steps": [
        {"name": "Identify the local body", "text": "Confirm the corporation or municipality and its slab."},
        {"name": "Compute half-yearly", "text": "Apply the band to half-yearly salary income."},
        {"name": "Pay twice a year", "text": "By 30 September and 31 March."},
        {"name": "Track changes", "text": "Watch for local body revisions and confirm disputed bands."}]})]

for p in PAGES:
    html = page(slug=p["slug"], title=p["title"], description=p["desc"], keywords=p["keywords"], hero_kicker=p["kicker"],
                hero_title_html=f'{p["title"]}, <em>{p["em"]}</em>', hero_lead=p["lead"], sections=p["sections"], faqs=p["faqs"],
                related=[(h, "Related", t) for h, t in p["related"]], cta_headline=p["cta_h"], cta_body=p["cta_b"], howto=p["howto"])
    write_page(p["slug"], html)
print("Batch RT complete")
