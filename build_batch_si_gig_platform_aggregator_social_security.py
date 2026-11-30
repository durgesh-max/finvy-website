# -*- coding: utf-8 -*-
"""Batch SI (1 Dec 2026): Gig and platform workers - aggregator obligations under the Code on Social Security, 2020 (in force 21
November 2025; Social Security (Central) Rules, 2026 notified 8 May 2026 - site maternity page / KS&K / PIB / Business Today). Statutory
range: aggregators may be required to contribute 1-2% of annual turnover to the social security fund for gig and platform workers, capped
at 5% of amounts paid or payable to such workers (PIB factsheet / backgrounder, Free Press Journal, Fisher Phillips, Telangana Today);
final notified rate / basis not confirmed - page says 'statutory range'. Rules add self-assessment, provisional contribution and final
return procedures (reported). Aggregators to submit worker details electronically (API) within 45 days of the rules (reported); labour
ministry set 21 June 2026 for remaining aggregators to onboard e-Shram and integrate APIs; 15 aggregators incl. Zomato and Swiggy
already onboarded (Angel One; DLA Piper; JSA June 2026). Workers self-register on e-Shram with Aadhaar-linked ID, portable across
platforms. Contribution does not create EPF accounts (Chambers / Mondaq analysis). Demand: platforms, delivery, ride-hailing, foreign
platforms with India workers; CA / compliance help for turnover computation and returns. User steer 26 Nov 2026. No fees; penalties not
asserted; no portal menu paths."""
import advisory_lib as A
from advisory_lib import ul, table, call_box, sources
from build_lib import page, write_page

A.UPDATED = "Last updated: 1 December 2026."
SLUG = "gig-platform-workers-aggregator-contribution-code-on-social-security-2026-1-2-percent-turnover-5-percent-payouts-e-shram-onboarding"

C = ("WhatsApp +91 78018 87130 or email info@bharatquantumprospera.com with your platform model, number of gig or platform workers, "
     "annual turnover and payouts to workers, e-Shram onboarding status, and any notice. Or book a call directly.")
PAGES = [dict(
    slug=SLUG,
    title="Gig and Platform Workers: Aggregator Contribution under the Code on Social Security (2026) - 1-2% of Turnover, 5% Payout Cap, e-Shram Onboarding",
    em="platforms now carry a social security cost - and a data-sharing duty.",
    kicker="/ Delivery, ride-hailing, e-commerce and foreign platforms with India workers &middot; Labour compliance &middot; Updated 2026-12-01",
    lead=("<strong>The Code on Social Security, 2020, in force from 21 November 2025, makes aggregators fund social security for gig and platform workers: the statutory range is 1% to 2% of annual turnover, capped at 5% of what the aggregator pays or owes those workers. "
          "The Social Security (Central) Rules, 2026, notified on 8 May 2026, add self-assessment and return procedures, and the labour ministry set 21 June 2026 for remaining aggregators to join the e-Shram portal. "
          "The contribution funds government schemes - it does not open EPF accounts for workers.</strong>"),
    sections=[
        ("/ Obligations", "Aggregators at a glance.",
         table(["Point", "Position (as reported)"], [
             ["Law", "Code on Social Security, 2020 - in force 21 November 2025"],
             ["Rules", "Social Security (Central) Rules, 2026 - notified 8 May 2026"],
             ["Contribution range", "1% to 2% of annual turnover"],
             ["Cap", "5% of amounts paid or payable to gig and platform workers"],
             ["Procedure", "Self-assessment, provisional contribution and final return"],
             ["e-Shram", "Aggregator onboarding and API integration - remaining platforms by 21 June 2026"]])
         + ul("<strong>Rate not settled here:</strong> sources describe the statutory range; confirm the notified rate and basis before computing.",
              "<strong>Worker data:</strong> aggregators are reported to owe electronic submission of worker details within 45 days of the rules.",
              "<strong>Workers:</strong> self-register on e-Shram and get an Aadhaar-linked ID that moves with them across platforms.")),
        ("/ Platform checklist", "Getting ready.",
         ul("<strong>Are you an aggregator?</strong> Check whether your model connects buyers and gig or platform workers.",
            "<strong>Compute the base:</strong> track annual turnover and payouts to workers separately - both matter for the cap.",
            "<strong>Onboard e-Shram:</strong> complete aggregator onboarding and API integration.",
            "<strong>Returns:</strong> plan self-assessment, provisional contribution and final return under the rules.",
            "<strong>Contracts:</strong> review worker terms so classification as gig, platform or employee is clear.",
            "<strong>Foreign platforms:</strong> check how India turnover and payouts are measured for your India business.")
         + call_box("aggregator social security compliance", ["Aggregator status review",
                                                             "Turnover and payout computation",
                                                             "e-Shram onboarding support",
                                                             "Contribution returns",
                                                             "Worker classification review"],
                    "Platform model, workers, turnover, payouts, e-Shram status, notices.")
         + sources("Code on Social Security, 2020 (gig and platform worker provisions); Social Security (Central) Rules, 2026 (8 May 2026); PIB factsheet and backgrounder; labour ministry update on e-Shram onboarding (Angel One); DLA Piper and JSA (June 2026); Free Press Journal, Telangana Today, Business Today, Fisher Phillips; Chambers / Mondaq analysis; site labour code and gig worker income tax pages.")),
    ],
    faqs=[("How much must aggregators contribute for gig workers?", "The Code's range is 1% to 2% of annual turnover, capped at 5% of amounts paid or payable to gig and platform workers; confirm the notified rate."),
          ("When did aggregator obligations start?", "The Code came into force on 21 November 2025, and the Social Security (Central) Rules were notified on 8 May 2026."),
          ("What is the e-Shram deadline for aggregators?", "The labour ministry set 21 June 2026 for remaining aggregators to onboard and integrate APIs."),
          ("Does the contribution create EPF accounts for gig workers?", "No. It funds social security schemes for gig and platform workers, not EPF accounts."),
          ("How do gig workers register?", "They self-register on e-Shram and receive an Aadhaar-linked ID that is portable across platforms."),
          ("What should I send to start?", "WhatsApp +91 78018 87130 or email info@bharatquantumprospera.com with platform model, workers, turnover and payouts. Or book a call directly.")],
    related=[("income-tax-for-taxi-uber-ola-drivers-gig-workers-delivery-partners-india-44ad-not-44ae-194-o-tds-0-1-percent-refund-itr-gst-9-5-2026.html", "Income tax for gig workers and drivers"),
             ("labour-code-compliance-checklist-for-employers-india-2026-four-labour-codes-50-percent-wages-appointment-letter-fixed-term-gratuity-central-state-rules.html", "Labour code compliance checklist"),
             ("maternity-benefit-employer-compliance-code-on-social-security-2026-26-weeks-80-days-creche-50-employees-adoption-supreme-court-board-report.html", "Maternity benefit compliance"),
             ("payroll-outsourcing-services-india-tds-salary-form-138-pf-esi-professional-tax-payslips-foreign-subsidiary-2026.html", "Payroll outsourcing")],
    cta_h="Running a platform with gig workers?", cta_b=C,
    keywords="aggregator contribution gig workers, code on social security gig platform workers 2026, 1-2 percent turnover aggregator, 5 percent payout cap gig workers, e-shram aggregator onboarding june 2026, social security central rules 2026 aggregator, gig worker social security fund, platform worker registration e-shram, aggregator compliance india, foreign platform gig workers india",
    desc="Gig and platform workers - aggregator contribution under the Code on Social Security (2026): statutory range 1-2% of annual turnover capped at 5% of payouts; Social Security Central Rules 8 May 2026; e-Shram onboarding by 21 June 2026; no EPF accounts; platform checklist.",
    howto={"name": "How aggregators comply with gig worker social security", "description": "Assess, compute, onboard, file.", "steps": [
        {"name": "Assess status", "text": "Confirm whether you are an aggregator under the Code."},
        {"name": "Compute", "text": "Turnover-based contribution within the payout cap."},
        {"name": "Onboard", "text": "e-Shram aggregator onboarding and API integration."},
        {"name": "File", "text": "Self-assessment, provisional and final returns."}]})]

for p in PAGES:
    html = page(slug=p["slug"], title=p["title"], description=p["desc"], keywords=p["keywords"], hero_kicker=p["kicker"],
                hero_title_html=f'{p["title"]}, <em>{p["em"]}</em>', hero_lead=p["lead"], sections=p["sections"], faqs=p["faqs"],
                related=[(h, "Related", t) for h, t in p["related"]], cta_headline=p["cta_h"], cta_body=p["cta_b"], howto=p["howto"])
    write_page(p["slug"], html)
print("Batch SI complete")
