# -*- coding: utf-8 -*-
"""Batch SH (1 Dec 2026): Maternity benefit compliance for employers under the Code on Social Security, 2020 - Chapter VI (sections
59-72) replaced the Maternity Benefit Act, 1961 with the Code's provisions in force 21 November 2025; Social Security (Central) Rules,
2026 notified 8 May 2026 (KS&K, Taxmann, India Briefing, PRS). Coverage: factories, mines, plantations regardless of headcount; shops and
establishments with 10 or more employees (or 10+ on any day in the preceding 12 months) (KS&K, Taxmann). Eligibility: 80 days actually
worked in the 12 months before expected delivery (all three). Duration: 26 weeks (up to 8 before delivery) with fewer than two surviving
children; 12 weeks (up to 6 before) with two or more; adoptive / commissioning mothers 12 weeks from handover; miscarriage / MTP 6 weeks;
illness up to 1 extra month (all three); tubectomy 2 weeks (KS&K, Taxmann; India Briefing lists differently - noted). Supreme Court,
Hamsaanandini Nanduri v Union of India, 2026 INSC 246, 17 March 2026: struck down the three-month child-age condition for adoptive
mothers - 12 weeks regardless of age (mechanics described differently - noted). Creche: establishments with 50 or more employees (Rule 37
per KS&K), children under six; four visits a day (Taxmann); creche allowance alternative via agreement (KS&K, Taxmann - amount not quoted
here). Nursing breaks: two a day until child is 15 months (KS&K, Taxmann). Work from home after the benefit period by mutual agreement
(Taxmann, India Briefing). Written and electronic intimation of benefits at appointment (KS&K, Taxmann). No dismissal during absence
(KS&K, India Briefing). Companies (Accounts) Second Amendment Rules 2025 - board's report Maternity Benefit Act compliance statement from
14 July 2025 (site POSH page). Medical bonus amount single-source - not quoted; penalties not stated - not asserted. No fees."""
import advisory_lib as A
from advisory_lib import ul, table, call_box, sources
from build_lib import page, write_page

A.UPDATED = "Last updated: 1 December 2026."
SLUG = "maternity-benefit-employer-compliance-code-on-social-security-2026-26-weeks-80-days-creche-50-employees-adoption-supreme-court-board-report"

C = ("WhatsApp +91 78018 87130 or email info@bharatquantumprospera.com with your number of employees and locations, current maternity "
     "policy, creche arrangement, appointment letter wording, and any query or notice. Or book a call directly.")
PAGES = [dict(
    slug=SLUG,
    title="Maternity Benefit Compliance for Employers under the Code on Social Security (2026): 26 Weeks, 80 Days, Creche at 50, Adoption Ruling, Board Report",
    em="the Code replaced the 1961 Act - and March 2026 changed adoption leave.",
    kicker="/ Employers, startups and foreign-owned subsidiaries in India &middot; Labour and company compliance &middot; Updated 2026-12-01",
    lead=("<strong>Since 21 November 2025, maternity benefit sits in Chapter VI of the Code on Social Security, 2020, replacing the Maternity Benefit Act, 1961, with central rules notified on 8 May 2026. "
          "A woman who has worked 80 days in the previous 12 months gets 26 weeks of paid leave for her first two children and 12 weeks after that, and establishments with 50 or more employees must provide a creche. "
          "In March 2026 the Supreme Court removed the child-age limit on adoption leave, and companies must state maternity benefit compliance in the board's report.</strong>"),
    sections=[
        ("/ Entitlements", "Maternity benefit at a glance.",
         table(["Point", "Position (as reported)"], [
             ["Coverage", "Factories, mines, plantations; shops and establishments with 10 or more employees"],
             ["Eligibility", "80 days worked in the 12 months before expected delivery"],
             ["Leave", "26 weeks (fewer than two surviving children); 12 weeks (two or more)"],
             ["Adoption / commissioning mother", "12 weeks from handover - no child-age limit after the March 2026 ruling"],
             ["Other leave", "Miscarriage or MTP 6 weeks; illness up to 1 extra month"],
             ["Creche", "Establishments with 50 or more employees; children under six"],
             ["Nursing breaks", "Two a day until the child is 15 months old"]])
         + ul("<strong>Supreme Court, 17 March 2026:</strong> Hamsaanandini Nanduri v Union of India struck down the three-month child-age condition for adoptive mothers.",
              "<strong>Work from home:</strong> may be allowed after the leave by mutual agreement, where the work permits.",
              "<strong>Not covered here:</strong> medical bonus amounts and penalties were not consistently stated in the sources reviewed.")),
        ("/ Employer checklist", "Getting maternity benefit right.",
         ul("<strong>Inform at appointment:</strong> tell each woman employee, in writing and electronically, about her benefits.",
            "<strong>Update the policy:</strong> remove any age limit for adoption leave and align with the Code.",
            "<strong>Creche:</strong> provide one (or an agreed alternative) once you have 50 or more employees, with visits allowed.",
            "<strong>No adverse action:</strong> do not dismiss or change service conditions during maternity absence.",
            "<strong>Board's report:</strong> companies state Maternity Benefit Act compliance from 14 July 2025, alongside POSH figures.",
            "<strong>Payroll:</strong> pay leave wages on time and keep records for inspection.")
         + call_box("maternity benefit compliance", ["Policy review under the Code",
                                                     "Appointment letter and intimation wording",
                                                     "Creche arrangement review",
                                                     "Board report statement",
                                                     "Labour code alignment"],
                    "Employees and locations, policy, creche, appointment letters, notices.")
         + sources("Code on Social Security, 2020, Chapter VI (sections 59-72); Social Security (Central) Rules, 2026 (8 May 2026); Hamsaanandini Nanduri v Union of India, 2026 INSC 246 (17 March 2026); KS&amp;K, Taxmann, India Briefing, PRS Legislative Research, Khaitan &amp; Co, HSF Kramer, Mondaq; Companies (Accounts) Second Amendment Rules, 2025; site POSH and labour code pages.")),
    ],
    faqs=[("How long is maternity leave in India in 2026?", "26 weeks for a woman with fewer than two surviving children and 12 weeks for two or more, under the Code on Social Security, 2020."),
          ("Who is eligible for maternity benefit?", "A woman who has actually worked at least 80 days in the 12 months before her expected delivery."),
          ("What is the adoption leave rule after the Supreme Court ruling?", "Adoptive mothers get 12 weeks from handover regardless of the child's age, after the 17 March 2026 judgment."),
          ("When must an employer provide a creche?", "Establishments with 50 or more employees must provide a creche for children under six."),
          ("Do companies have to disclose maternity benefit compliance?", "Yes. Since 14 July 2025, the board's report must include a statement of compliance with maternity benefit law."),
          ("What should I send to start?", "WhatsApp +91 78018 87130 or email info@bharatquantumprospera.com with employees, policy, creche and appointment letters. Or book a call directly.")],
    related=[("posh-compliance-for-employers-india-2026-internal-committee-10-employees-annual-report-board-report-disclosure-she-box-penalty-50000.html", "POSH compliance for employers"),
             ("labour-code-compliance-checklist-for-employers-india-2026-four-labour-codes-50-percent-wages-appointment-letter-fixed-term-gratuity-central-state-rules.html", "Labour code compliance checklist"),
             ("foreign-company-india-subsidiary-employee-benefits-payroll-epf-esic-gratuity-2026.html", "Subsidiary employee benefits and payroll"),
             ("payroll-outsourcing-services-india-tds-salary-form-138-pf-esi-professional-tax-payslips-foreign-subsidiary-2026.html", "Payroll outsourcing")],
    cta_h="Is your maternity policy up to date?", cta_b=C,
    keywords="maternity benefit employer compliance 2026, maternity leave code on social security, 26 weeks maternity leave india, maternity benefit 80 days eligibility, creche 50 employees, adoption maternity leave supreme court 2026, hamsaanandini nanduri judgment, maternity benefit board report statement, social security central rules 2026 maternity, maternity policy startup india",
    desc="Maternity benefit compliance under the Code on Social Security (2026): 26 weeks / 12 weeks, 80-day eligibility, adoption leave without age limit after the 17 March 2026 Supreme Court ruling, creche at 50 employees, nursing breaks, intimation at appointment, board's report statement.",
    howto={"name": "How to comply with maternity benefit rules", "description": "Inform, update, provide, report.", "steps": [
        {"name": "Inform", "text": "Written and electronic intimation at appointment."},
        {"name": "Update policy", "text": "Code entitlements and adoption leave without age limit."},
        {"name": "Provide facilities", "text": "Creche at 50 employees; nursing breaks."},
        {"name": "Report", "text": "Board's report compliance statement for companies."}]})]

for p in PAGES:
    html = page(slug=p["slug"], title=p["title"], description=p["desc"], keywords=p["keywords"], hero_kicker=p["kicker"],
                hero_title_html=f'{p["title"]}, <em>{p["em"]}</em>', hero_lead=p["lead"], sections=p["sections"], faqs=p["faqs"],
                related=[(h, "Related", t) for h, t in p["related"]], cta_headline=p["cta_h"], cta_body=p["cta_b"], howto=p["howto"])
    write_page(p["slug"], html)
print("Batch SH complete")
