# -*- coding: utf-8 -*-
"""Batch RR (30 Nov 2026): Professional tax in West Bengal - revised slabs from 1 October 2026 - West Bengal State Tax on Professions, Trades,
Callings and Employments Act, 1979; Finance Department notifications 1407-F.T. dated 18 August 2026 and 1607-F.T. dated 16 September 2026
revised the salary schedule with effect from 1 October 2026 (Taxaj, SGCMS, TeamLease RegTech, NewKerala): nil up to 20,000 a month (old
threshold 10,000); 20,001-30,000: 100 a month; 30,001-40,000: 140 a month (Taxaj and SGCMS agree on these bands); higher bands differ
between sources (Taxaj reports 140 up to 50,000 and a top rate of 208 above 1 lakh; SGCMS uses a different band structure) - not
asserted, readers told to check the notification; old schedule (nil up to 10,000, 110 for 10,001-15,000, 130 for 15,001-25,000 ... 200
above 40,000 - Kredily, Bajaj Finserv) applies to salary for September 2026 and earlier, including arrears paid later (Taxaj); first
deposit on new slabs for October 2026 salaries due by 21 November 2026 (Taxaj); annual cap 2,500 (Article 276) - most sources; late
payment penalty reported at 1% a month (BankBazaar - older source); employer enrolment / registration and monthly deposits continue.
Demand: sweep ac340 (30 Nov 2026), all 7 markets: 'professional tax west bengal slab / payment / login / challan download' (0.33-0.40),
'professional tax penalty in west bengal' (0.40); site has Maharashtra, Karnataka and Gujarat PT pages; the October 2026 revision makes most
guides out of date. Kolkata employers need payroll changes. User steer 26 Nov 2026.
Facts (verified by web search 30 Nov 2026 - Taxaj on new slabs from 1 October 2026, SGCMS regulatory update, TeamLease RegTech on the
amendment and draft, NewKerala (23 August 2026) on revised rates, Kredily, Bajaj Finserv, BankBazaar, Zoho, greytHR). Upper bands not
asserted; no fees; no portal menu paths. advisory_lib.contact() is not used."""
import advisory_lib as A
from advisory_lib import ul, table, call_box, sources
from build_lib import page, write_page

A.UPDATED = "Last updated: 30 November 2026."
SLUG = "professional-tax-west-bengal-new-slab-from-1-october-2026-nil-up-to-20000-notification-1407-ft-1607-ft-employer-payroll-due-date"

C = ("WhatsApp +91 78018 87130 or email info@bharatquantumprospera.com with your number of employees in West Bengal and their salary "
     "bands, your PT enrolment / registration details, October 2026 payroll and deposits, and any notice. Or book a call directly.")
PAGES = [dict(
    slug=SLUG,
    title="Professional Tax in West Bengal: New Slab From 1 October 2026 - Nil up to 20,000, 100 and 140 Bands, Old vs New Schedule and Employer Payroll Changes",
    em="the slab changed on 1 October 2026 - most payroll setups need an update.",
    kicker="/ Employers, HR and payroll teams in Kolkata and West Bengal &middot; State taxes &middot; Updated 2026-11-30",
    lead=("<strong>West Bengal revised its professional tax schedule from 1 October 2026 through notifications dated 18 August and 16 September 2026. "
          "Monthly salaries up to 20,000 now pay no PT (earlier 10,000), salaries from 20,001 to 30,000 pay 100 a month and 30,001 to 40,000 pay 140, per two independent sources; reported higher bands differ, so check the notification. "
          "September 2026 and earlier salaries stay on the old slabs, and the first deposit on the new slabs was due by 21 November 2026.</strong>"),
    sections=[
        ("/ Old vs new schedule", "Salary earners.",
         table(["Monthly salary", "From 1 October 2026", "Up to September 2026"], [
             ["Up to 10,000", "Nil", "Nil"],
             ["10,001 - 20,000", "Nil", "110 / 130 by band"],
             ["20,001 - 30,000", "100", "Old slab bands"],
             ["30,001 - 40,000", "140", "Old slab bands"],
             ["Above 40,000", "Check notification - sources differ", "200 a month"]])
         + ul("<strong>Notifications:</strong> 1407-F.T. dated 18 August 2026 and 1607-F.T. dated 16 September 2026 (as cited by Taxaj and SGCMS).",
              "<strong>Arrears:</strong> salary for September 2026 and earlier, even if paid later, stays on the old schedule (Taxaj).",
              "<strong>Cap:</strong> professional tax cannot exceed 2,500 per person a year.")),
        ("/ Practical points", "Fix payroll now.",
         ul("<strong>Update the threshold:</strong> stop deducting PT for staff earning 20,000 a month or less from October 2026 salaries.",
            "<strong>Re-check higher bands:</strong> read the notification for salaries above 40,000 before the next run.",
            "<strong>Refunds and adjustments:</strong> if October payroll used the old slabs, adjust or seek refund as the rules allow.",
            "<strong>Deposits:</strong> October 2026 salary PT was due by 21 November 2026 - catch up if missed; late payment carries a penalty (reported at 1% a month).",
            "<strong>Companies and directors:</strong> flat-rate classes continue - check the revised schedule for your category.",
            "<strong>Other states:</strong> see the Maharashtra and Karnataka PT pages for multi-state payroll.")
         + call_box("West Bengal PT help", ["Payroll update for the new slab",
                                            "Enrolment and registration",
                                            "Arrears, refunds and penalty review",
                                            "Notice replies",
                                            "Multi-state PT mapping"],
                    "Employees and salaries, enrolment details, October payroll, deposits, notices.")
         + sources("West Bengal State Tax on Professions, Trades, Callings and Employments Act, 1979; Finance Department notifications 1407-F.T. (18 August 2026) and 1607-F.T. (16 September 2026) as reported by Taxaj, SGCMS, TeamLease RegTech and NewKerala; Kredily, Bajaj Finserv, BankBazaar, Zoho and greytHR notes; site Maharashtra and Karnataka PT and payroll outsourcing pages.")),
    ],
    faqs=[("What is the new professional tax slab in West Bengal?", "From 1 October 2026: nil up to 20,000 a month, 100 for 20,001 to 30,000 and 140 for 30,001 to 40,000, per Taxaj and SGCMS. Higher bands are reported differently - check the notification."),
          ("When did the West Bengal PT change take effect?", "1 October 2026, under notifications dated 18 August 2026 (1407-F.T.) and 16 September 2026 (1607-F.T.)."),
          ("Do old slabs apply to arrears?", "Yes - salary for September 2026 and earlier stays on the old schedule even if paid later, as reported."),
          ("When is West Bengal PT due?", "The first deposit on the new slabs, for October 2026 salaries, was due by 21 November 2026, as reported."),
          ("What is the penalty for late PT in West Bengal?", "Reported at 1% a month on the unpaid amount - confirm against the current Act."),
          ("What should I send to start?", "WhatsApp +91 78018 87130 or email info@bharatquantumprospera.com with employees and salaries, enrolment details, October payroll and deposits. Or book a call directly.")],
    related=[("professional-tax-maharashtra-2026-ptec-vs-ptrc-difference-slab-men-women-25000-2500-per-year-due-date-employer-deduction-penalty.html", "Professional tax in Maharashtra"),
             ("professional-tax-karnataka-2026-slab-25000-200-per-month-300-february-2500-employer-registration-enrolment-e-prerana-20th-due-date-interest.html", "Professional tax in Karnataka"),
             ("payroll-outsourcing-services-india-tds-salary-form-138-pf-esi-professional-tax-payslips-foreign-subsidiary-2026.html", "Payroll outsourcing"),
             ("labour-code-compliance-checklist-for-employers-india-2026-four-labour-codes-50-percent-wages-appointment-letter-fixed-term-gratuity-central-state-rules.html", "Labour code compliance checklist")],
    cta_h="Employing staff in West Bengal?", cta_b=C,
    keywords="professional tax west bengal, west bengal professional tax slab 2026, west bengal pt new slab october 2026, professional tax west bengal 20000, notification 1407-ft professional tax, professional tax kolkata, west bengal professional tax due date, professional tax penalty west bengal, west bengal pt arrears old slab, professional tax west bengal employer",
    desc="Professional tax in West Bengal: revised slab from 1 October 2026 (notifications 1407-F.T. and 1607-F.T.) - nil up to 20,000 a month, 100 for 20,001-30,000, 140 for 30,001-40,000; higher bands differ in sources; old slabs for September 2026 and earlier; first new-slab deposit due 21 November 2026.",
    howto={"name": "How to update payroll for the West Bengal PT change", "description": "Read, update, adjust, deposit.", "steps": [
        {"name": "Read the notification", "text": "Confirm bands above 40,000 and your category."},
        {"name": "Update payroll", "text": "Nil up to 20,000; 100 and 140 bands from October 2026."},
        {"name": "Adjust", "text": "Correct any October deductions made on the old slab."},
        {"name": "Deposit on time", "text": "Pay monthly by the due date; clear any missed November deposit."}]})]

for p in PAGES:
    html = page(slug=p["slug"], title=p["title"], description=p["desc"], keywords=p["keywords"], hero_kicker=p["kicker"],
                hero_title_html=f'{p["title"]}, <em>{p["em"]}</em>', hero_lead=p["lead"], sections=p["sections"], faqs=p["faqs"],
                related=[(h, "Related", t) for h, t in p["related"]], cta_headline=p["cta_h"], cta_body=p["cta_b"], howto=p["howto"])
    write_page(p["slug"], html)
print("Batch RR complete")
