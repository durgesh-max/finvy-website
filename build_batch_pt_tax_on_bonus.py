# -*- coding: utf-8 -*-
"""Batch PT (30 Nov 2026): Tax on bonus in India - annual / performance bonus, joining (sign-on) bonus and retention bonus are taxed as
salary in the year received, at slab rates, with TDS by the employer; levers: regime choice, employer NPS contribution (deductible up
to 14% of salary in the new regime - where the employer offers it), timing of payout across financial years, surcharge thresholds for
high earners, declaring the bonus to the employer so TDS is right; a bonus is not 'arrears' for section 89 relief unless it relates to
earlier years' salary; joining bonus repaid on leaving early: if repaid in the same financial year the employer usually reduces it in
Form 16; if repaid in a later year the Act is silent - a reported tribunal ruling (ClearTax case-law note) held a refunded sign-on bonus
cannot be reduced from taxable salary, while some practitioners suggest disclosing and claiming relief - a grey area needing advice;
TDS credit follows Form 26AS / AIS, not only Form 16; Income-tax Act, 2025 from 1 April 2026 - provisions continue under new section
numbers.
Demand: sweep ac319 (30 Nov 2026), all 7 markets: 'how to save tax on annual bonus', 'how to save tax on joining bonus', 'how to save
tax on your bonus' (coverage 0.50; foreign variants also appear - Indian intent targeted). Estate planning for senior citizens was
skipped because the site already has will / probate, family trust, inherited property and nominee pages. No bonus tax page on the site.
Salaried employees, especially switching jobs, need help. User steer 26 Nov 2026.
Facts (verified by web search 30 Nov 2026 - CAclubindia forum and expert threads on returned joining bonus, Moneylife tax help,
ClearTax case-law note 'Sign-on bonus refunded to employer cannot be reduced from taxable salary', Tax2win guide on signing bonus;
slab / employer NPS facts as on the site's high-salary page). No prices or fees, no portal menu paths. advisory_lib.contact() is not
used."""
import advisory_lib as A
from advisory_lib import ul, table, call_box, sources
from build_lib import page, write_page

A.UPDATED = "Last updated: 30 November 2026."
SLUG = "tax-on-bonus-india-how-to-save-tax-on-annual-bonus-joining-bonus-retention-bonus-repaid-joining-bonus-employer-nps-regime-2026"

C = ("WhatsApp +91 78018 87130 or email info@bharatquantumprospera.com with your salary and bonus details (type, amount, date paid), "
     "whether any bonus was repaid and when, Form 16 and Form 26AS / AIS, and which tax regime you use. Or book a call directly.")
PAGES = [dict(
    slug=SLUG,
    title="Tax on Bonus in India (2026): How to Save Tax on Annual, Joining and Retention Bonus, and What Happens When You Repay a Joining Bonus",
    em="a bonus is salary - timing, regime and employer NPS are the levers.",
    kicker="/ Salaried employees and job switchers &middot; Bonus tax &middot; Updated 2026-11-30",
    lead=("<strong>Annual, performance, joining and retention bonuses are all taxed as salary in the year you receive them, at your slab rate, with TDS by the employer. "
          "The practical levers are the regime choice, employer NPS contribution (deductible up to 14% of salary in the new regime where the employer offers it), the timing of the payout and surcharge thresholds. "
          "Repaying a joining bonus after leaving early is a grey area - same-year repayment is usually adjusted by the employer, but later-year repayment needs careful handling.</strong>"),
    sections=[
        ("/ How bonuses are taxed", "Type of bonus and timing.",
         table(["Situation", "Tax position"], [
             ["Annual or performance bonus", "Salary in the year received, at slab rates; TDS by the employer"],
             ["Joining (sign-on) bonus", "Salary in the year received"],
             ["Retention bonus", "Salary in the year received"],
             ["Joining bonus repaid in the same financial year", "Employer usually reduces it in Form 16; claim any excess TDS as refund"],
             ["Joining bonus repaid in a later year", "Act is silent; a reported tribunal ruling did not allow reduction from salary - take advice before claiming"],
             ["Bonus relating to earlier years' salary", "May qualify for arrears relief with Form 10E - see the salary arrears page"]])
         + ul("<strong>TDS credit:</strong> credit follows Form 26AS and AIS; if Form 16 is wrong, report correctly in the return and keep proof.",
              "<strong>Law in force:</strong> from 1 April 2026 the Income-tax Act, 2025 applies; these provisions continue under new section numbers.")),
        ("/ How to reduce tax on a bonus", "Legitimate levers.",
         ul("<strong>Employer NPS:</strong> ask whether part of the bonus can go as employer NPS contribution, within the 14% limit in the new regime.",
            "<strong>Regime check:</strong> a large bonus can change which regime is cheaper - compute both for the year.",
            "<strong>Timing:</strong> where the employer allows, a payout in a different financial year can keep income below a higher slab or surcharge threshold.",
            "<strong>Declare to the employer:</strong> share other income and investments so TDS on the bonus month is right - avoid a big shortfall or refund wait.",
            "<strong>Capital gains harvesting:</strong> use the annual exemption on equity gains and set off losses in the bonus year.",
            "<strong>Job switch year:</strong> give the new employer details of salary and TDS from the old employer so slab and TDS are computed on total income.")
         + call_box("Bonus tax help", ["Regime comparison for the bonus year",
                                       "Employer NPS and payout timing",
                                       "Repaid joining bonus treatment",
                                       "Form 16, 26AS and AIS reconciliation",
                                       "Return filing and refund"],
                    "Salary and bonus details, repayments, Form 16, 26AS / AIS, regime.")
         + sources("Income-tax Act, 2025; CAclubindia threads on returned joining bonus; Moneylife tax help; ClearTax case-law note on refunded sign-on bonus; Tax2win guide on signing bonus; site high-salary tax, salary arrears and regime pages.")),
    ],
    faqs=[("Is bonus taxable in India?", "Yes. Annual, performance, joining and retention bonuses are taxed as salary in the year received, at slab rates, with TDS by the employer."),
          ("How can I save tax on my annual bonus?", "Check whether part can go to employer NPS (up to 14% of salary in the new regime), compare regimes for the year, consider payout timing where the employer allows, and use capital gains exemptions in that year."),
          ("Is a joining bonus taxable?", "Yes, it is salary in the year you receive it."),
          ("I repaid my joining bonus - can I get the tax back?", "If repaid in the same financial year, the employer usually reduces it in Form 16 and you can claim excess TDS as refund. If repaid in a later year, the law is silent and a reported tribunal ruling did not allow a reduction - take advice before claiming."),
          ("Does section 89 relief apply to a bonus?", "Only if the bonus relates to salary for earlier years, like arrears. Then Form 10E must be filed before the return."),
          ("What should I send to start?", "WhatsApp +91 78018 87130 or email info@bharatquantumprospera.com with salary and bonus details, any repayment, Form 16, 26AS / AIS and your regime. Or book a call directly.")],
    related=[("how-to-save-tax-on-high-salary-india-fy-2026-27-above-15-20-30-50-lakh-1-crore-new-regime-employer-nps-14-percent-surcharge-old-regime.html", "Save tax on a high salary"),
             ("tax-on-salary-arrears-india-section-89-relief-form-10e-how-to-calculate-pay-revision-pension-arrears-old-new-regime-2026.html", "Tax on salary arrears"),
             ("which-regime-new-vs-old-tax-regime-decision-india-2026-27.html", "New vs old regime decision"),
             ("form-26as-vs-ais-vs-tis-india-2026.html", "Form 26AS vs AIS vs TIS")],
    cta_h="Got a bonus or repaid one?", cta_b=C,
    keywords="tax on bonus india, how to save tax on annual bonus, how to save tax on joining bonus, joining bonus tax, retention bonus tax, joining bonus repaid tax refund, sign on bonus clawback tax india, employer nps bonus, bonus tds, bonus tax new regime",
    desc="Tax on bonus in India: annual, joining and retention bonus taxed as salary in the year received; save tax with employer NPS (up to 14% in the new regime), regime choice and timing; joining bonus repaid - same-year adjustment vs later-year grey area.",
    howto={"name": "How to handle tax on a bonus", "description": "Check, plan, declare, file.", "steps": [
        {"name": "Check the bonus type", "text": "Annual, joining, retention or earlier-year salary."},
        {"name": "Plan the levers", "text": "Employer NPS, regime comparison, payout timing."},
        {"name": "Declare to the employer", "text": "Share other income and old-employer salary so TDS is right."},
        {"name": "File and reconcile", "text": "Match 26AS / AIS; handle any repaid bonus with advice."}]})]

for p in PAGES:
    html = page(slug=p["slug"], title=p["title"], description=p["desc"], keywords=p["keywords"], hero_kicker=p["kicker"],
                hero_title_html=f'{p["title"]}, <em>{p["em"]}</em>', hero_lead=p["lead"], sections=p["sections"], faqs=p["faqs"],
                related=[(h, "Related", t) for h, t in p["related"]], cta_headline=p["cta_h"], cta_body=p["cta_b"], howto=p["howto"])
    write_page(p["slug"], html)
print("Batch PT complete")
