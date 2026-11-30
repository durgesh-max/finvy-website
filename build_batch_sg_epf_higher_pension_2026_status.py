# -*- coding: utf-8 -*-
"""Batch SG (1 Dec 2026): EPF higher pension (EPS-95) status 2026 - Supreme Court judgment of 4 November 2022 allowing eligible members
to opt for pension on actual salary above the wage ceiling; EPFO online facility for validation of joint options. Lok Sabha data (Business
Today 12-13 Aug 2026, Angel One, LoansJagat): 15,24,365 applications, 11,595 pending as of 5 August 2026; EPFO later reported ~99% of
applications settled (November 2026 report - attributed). January 2026: Centre clarified uploading proof of an old joint option is not
mandatory (Kerala Kaumudi); salary slips, wage details, joint request / undertaking or old PF office letters can support applications.
February 2026 (Business Today): clarification restoring higher pension on actual salary applies to those who exercised the option before
the 1 September 2014 amendment - narrower than headlines; Punjab and Haryana High Court rejected automatic exclusion of retirees who did
not opt before 1 September 2014 (Tribune) - conflicting positions noted. No new application window reported (Angel One). November 2026:
pensioners asked the CBT to review status; disputes over exempted PF trust rules capping contributions (Business Today 11 and 17 Nov
2026). Employer angle: exempted PF trusts, wage records, employer validation. No pension amounts or contribution percentages asserted. No
fees. Demand: high search interest; employers / HR / retirees need help with records and replies. User steer 26 Nov 2026."""
import advisory_lib as A
from advisory_lib import ul, table, call_box, sources
from build_lib import page, write_page

A.UPDATED = "Last updated: 1 December 2026."
SLUG = "epf-higher-pension-eps-95-status-2026-supreme-court-4-november-2022-joint-option-pending-applications-employer-pf-trust-records"

C = ("WhatsApp +91 78018 87130 or email info@bharatquantumprospera.com with the member's service and salary history, joint option or "
     "application details, EPFO correspondence, and - for employers - PF trust rules and wage records. Or book a call directly.")
PAGES = [dict(
    slug=SLUG,
    title="EPF Higher Pension (EPS-95) Status 2026: Supreme Court 2022 Ruling, Joint Option, Pending Applications, Employer and PF Trust Records",
    em="most applications are processed - the hard cases turn on records.",
    kicker="/ Employees, retirees, HR teams and employers with exempted PF trusts &middot; Payroll and retirement &middot; Updated 2026-12-01",
    lead=("<strong>After the Supreme Court's 4 November 2022 ruling, eligible EPF members could apply for pension on actual salary through EPFO's joint option validation facility. "
          "Government data put applications at 15,24,365, with 11,595 still pending on 5 August 2026, and the Centre clarified in January 2026 that proof of an old joint option is not mandatory. "
          "Remaining disputes centre on eligibility before the September 2014 amendment and on exempted PF trust rules - both decided on records.</strong>"),
    sections=[
        ("/ Where things stand", "Higher pension at a glance.",
         table(["Point", "Position (as reported)"], [
             ["Basis", "Supreme Court judgment, 4 November 2022"],
             ["Applications", "15,24,365 received; 11,595 pending on 5 August 2026 (Lok Sabha data)"],
             ["Later update", "EPFO reported about 99% settled (November 2026 report)"],
             ["Old joint option proof", "Not mandatory - Centre's January 2026 clarification"],
             ["New window", "None reported"],
             ["Open disputes", "Pre-2014 eligibility; exempted PF trust rules"]])
         + ul("<strong>Eligibility differs by source:</strong> a February 2026 clarification links restored pension to options before the 1 September 2014 amendment, while the Punjab and Haryana High Court rejected automatic exclusion of retirees who had not opted - check your facts.",
              "<strong>Supporting records:</strong> salary slips, wage details, a joint request and undertaking, or old PF office letters can support an application.",
              "<strong>Status checks:</strong> rely on EPFO's own channels, not unverified messages.")),
        ("/ What to do", "Employees, retirees and employers.",
         ul("<strong>Members:</strong> collect salary history and contribution proof before replying to any EPFO query.",
            "<strong>Retirees:</strong> if rejected for not opting before 2014, take advice in light of the High Court ruling.",
            "<strong>Employers:</strong> validate member wage data promptly and keep historic payroll records.",
            "<strong>Exempted PF trusts:</strong> review trust rules on contribution caps and joint options - these are being disputed.",
            "<strong>Tax on arrears:</strong> plan the income-tax treatment of any pension arrears.",
            "<strong>Grievances:</strong> escalate through EPFO's grievance system with documents.")
         + call_box("EPF higher pension", ["Eligibility review",
                                           "Records and reply preparation",
                                           "Employer validation support",
                                           "PF trust rule review",
                                           "Tax on pension arrears"],
                    "Service and salary history, joint option, EPFO letters, trust rules, wage records.")
         + sources("Supreme Court judgment of 4 November 2022 (EPS-95 higher pension); Lok Sabha data as reported by Business Today, Angel One and LoansJagat (August 2026); Kerala Kaumudi (January 2026 clarification); Business Today (February, August and November 2026); Tribune (Punjab and Haryana High Court); site pension tax and payroll pages.")),
    ],
    faqs=[("What is the EPF higher pension?", "Pension under EPS-95 on actual salary above the wage ceiling, for eligible members, following the Supreme Court's 4 November 2022 ruling."),
          ("How many higher pension applications are pending?", "Government data showed 11,595 pending out of 15,24,365 on 5 August 2026; a later report said about 99% were settled."),
          ("Do I need proof of an old joint option?", "No. The Centre clarified in January 2026 that uploading it is not mandatory; other records can support the claim."),
          ("Is there a new window to apply for higher pension?", "No new window has been reported."),
          ("Why are some exempted PF trust members being refused?", "Disputes concern trust rules that cap contributions or lack joint-option provisions; pensioners have sought the Centre's and CBT's intervention."),
          ("What should I send to start?", "WhatsApp +91 78018 87130 or email info@bharatquantumprospera.com with salary history, joint option details and EPFO letters. Or book a call directly.")],
    related=[("is-income-tax-applicable-on-pension-india-2026-standard-deduction-commuted-pension-exemption-family-pension-senior-citizen-75-no-itr.html", "Income tax on pension"),
             ("foreign-company-india-subsidiary-employee-benefits-payroll-epf-esic-gratuity-2026.html", "Employee benefits and payroll"),
             ("labour-code-compliance-checklist-for-employers-india-2026-four-labour-codes-50-percent-wages-appointment-letter-fixed-term-gratuity-central-state-rules.html", "Labour code compliance checklist"),
             ("payroll-outsourcing-services-india-tds-salary-form-138-pf-esi-professional-tax-payslips-foreign-subsidiary-2026.html", "Payroll outsourcing")],
    cta_h="Stuck on a higher pension application?", cta_b=C,
    keywords="epf higher pension 2026, eps 95 higher pension status, higher pension pending applications, joint option proof not mandatory, supreme court higher pension 2022, epfo higher pension update, exempted pf trust higher pension, higher pension rejected 2014, higher pension new window, higher pension employer validation",
    desc="EPF higher pension (EPS-95) status 2026: Supreme Court ruling of 4 November 2022; 15,24,365 applications, 11,595 pending on 5 August 2026; old joint option proof not mandatory (January 2026); pre-2014 eligibility and exempted PF trust disputes; steps for members, retirees and employers.",
    howto={"name": "How to pursue an EPF higher pension claim", "description": "Check, collect, reply, escalate.", "steps": [
        {"name": "Check eligibility", "text": "Service dates, salary and any pre-2014 option."},
        {"name": "Collect records", "text": "Salary slips, wage details, old PF letters."},
        {"name": "Reply to EPFO", "text": "Answer queries with documents."},
        {"name": "Escalate", "text": "Use EPFO grievance channels or take advice."}]})]

for p in PAGES:
    html = page(slug=p["slug"], title=p["title"], description=p["desc"], keywords=p["keywords"], hero_kicker=p["kicker"],
                hero_title_html=f'{p["title"]}, <em>{p["em"]}</em>', hero_lead=p["lead"], sections=p["sections"], faqs=p["faqs"],
                related=[(h, "Related", t) for h, t in p["related"]], cta_headline=p["cta_h"], cta_body=p["cta_b"], howto=p["howto"])
    write_page(p["slug"], html)
print("Batch SG complete")
