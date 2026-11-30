# -*- coding: utf-8 -*-
"""Batch QL (30 Nov 2026): Is EPF interest taxable in India - from FY 2021-22 interest on the employee's own provident fund contributions
above 2.5 lakh a year (5 lakh where the employer does not contribute) is taxable (provisos to old section 10(11) / 10(12)); Rule 9D
splits the PF account into a non-taxable account (balance as on 31 March 2021 plus contributions within the limit, with interest) and a
taxable account (excess contributions and their interest), and taxable interest is the interest accrued on the taxable account each
year - taxed as income from other sources at slab; VPF counts as the employee's own contribution (sources differ on details - check);
employer contributions to PF, NPS and superannuation above 7.5 lakh a year in aggregate, with related accretions, are a taxable perquisite;
interest credited after you leave employment and stop contributing has been held taxable by tribunals; withdrawal before five years of
continuous service is generally taxable (employer share and interest as salary, earlier deduction on own share reversed), with TDS where
the payment crosses the threshold (old section 192A) unless exceptions apply (ill-health, closure of business); transfers between
employers keep continuity; Income-tax Act, 2025 from 1 April 2026 - rules continue under new section numbers.
Demand: sweep ac326 (30 Nov 2026), all 7 markets: 'epf interest taxable after leaving job', 'epf interest taxable limit', 'epf taxable
interest calculator' (coverage 0.50). Site has an employer EPF scheme page but no employee page on EPF interest taxation. Salaried
high earners and job leavers need advice. User steer 26 Nov 2026.
Facts (verified by web search 30 Nov 2026 - Income Tax Department page on Rule 9D, Business Standard (September 2021) on taxable and
non-taxable PF balances, Deccan Herald explainer, ClearTax on EPF interest above 2.5 lakh, Angel One, IndiaFilings, Business Today (July
2025), Freefincal, TaxTMI, Drishti IAS). 7.5 lakh perquisite and 192A TDS stated from the statute as widely published, threshold for TDS
not quoted; no prices or fees; no portal menu paths. advisory_lib.contact() is not used."""
import advisory_lib as A
from advisory_lib import ul, table, call_box, sources
from build_lib import page, write_page

A.UPDATED = "Last updated: 30 November 2026."
SLUG = "is-epf-interest-taxable-india-contribution-above-2-5-lakh-rule-9d-taxable-account-interest-after-leaving-job-withdrawal-before-5-years-2026"

C = ("WhatsApp +91 78018 87130 or email info@bharatquantumprospera.com with your EPF passbook (including the taxable and non-taxable "
     "split), monthly employee and VPF contributions, employer contributions to PF, NPS and superannuation, dates of joining and "
     "leaving each employer, and any withdrawal planned. Or book a call directly.")
PAGES = [dict(
    slug=SLUG,
    title="Is EPF Interest Taxable in India (2026)? The 2.5 Lakh Contribution Limit, Rule 9D Taxable Account, Interest After Leaving a Job and Withdrawal Before 5 Years",
    em="tax-free only within the limits - and while you are employed.",
    kicker="/ Salaried employees, high earners and job leavers &middot; Provident fund tax &middot; Updated 2026-11-30",
    lead=("<strong>From FY 2021-22, interest on your own provident fund contributions above 2.5 lakh a year (5 lakh where the employer does not contribute) is taxable at your slab rate. "
          "Rule 9D splits your PF into a non-taxable and a taxable account, and only interest on the taxable account is taxed each year. "
          "Interest after you leave a job and stop contributing has been held taxable, and withdrawing before five years of continuous service generally makes the balance taxable.</strong>"),
    sections=[
        ("/ When EPF becomes taxable", "Limits, accounts and situations.",
         table(["Situation", "Tax position"], [
             ["Own contribution (incl. VPF) up to 2.5 lakh a year", "Interest exempt"],
             ["Own contribution above 2.5 lakh (5 lakh if no employer contribution)", "Interest on the excess taxable yearly - taxable account under Rule 9D"],
             ["Employer contribution to PF, NPS and superannuation above 7.5 lakh a year in total", "Excess and related accretions taxable as perquisite"],
             ["Interest after leaving employment (no contributions)", "Held taxable by tribunals as other income"],
             ["Withdrawal before five years of continuous service", "Generally taxable; TDS above the threshold, exceptions for ill-health, closure and similar"],
             ["Withdrawal after five years", "Exempt"]])
         + ul("<strong>Rule 9D accounts:</strong> the non-taxable account holds the balance as on 31 March 2021 plus contributions within the limit and their interest; the taxable account holds the excess and its interest.",
              "<strong>Law in force:</strong> from 1 April 2026 the Income-tax Act, 2025 applies; these rules continue under new section numbers.")),
        ("/ Practical points", "Avoid surprises in your return.",
         ul("<strong>Check the passbook split:</strong> EPFO shows taxable and non-taxable balances - report interest on the taxable part each year as other income.",
            "<strong>VPF planning:</strong> voluntary contributions push you over the limit quickly; compare the after-tax return with other options.",
            "<strong>Leaving a job:</strong> transfer the balance to the new employer's PF to keep continuity rather than leaving it idle.",
            "<strong>Before five years:</strong> avoid withdrawals that break continuity unless an exception applies; continuity counts across employers when transferred.",
            "<strong>TDS and AIS:</strong> EPFO deducts TDS on taxable interest and on early withdrawals above the threshold - match it in Form 26AS / AIS.",
            "<strong>NRIs:</strong> returning or leaving India changes residency and treaty questions - see the NRI pages.")
         + call_box("EPF tax help", ["Taxable interest computation",
                                     "Employer contribution perquisite check",
                                     "Withdrawal and transfer planning",
                                     "TDS and AIS reconciliation",
                                     "Return reporting"],
                    "Passbook, contributions, employer contributions, service dates, withdrawals.")
         + sources("Income-tax Act, 1961 and Income-tax Act, 2025; Income-tax Rules, Rule 9D; Income Tax Department page on Rule 9D; Business Standard, Deccan Herald, ClearTax, Angel One, IndiaFilings, Business Today, Freefincal, TaxTMI and Drishti IAS notes; site EPF scheme, high salary tax and pension pages.")),
    ],
    faqs=[("Is EPF interest taxable?", "Interest on your own contributions up to 2.5 lakh a year is exempt. Interest on contributions above that limit (5 lakh where the employer does not contribute) is taxable at your slab rate from FY 2021-22."),
          ("Does VPF count in the 2.5 lakh limit?", "Yes, voluntary contributions are part of your own contribution for the limit. Check your passbook split."),
          ("Is EPF interest taxable after leaving a job?", "Interest credited after you leave employment and stop contributing has been held taxable by tribunals as other income. Transfer the balance to your new employer's PF where possible."),
          ("Is EPF withdrawal taxable before five years?", "Generally yes, unless an exception applies such as ill-health or closure of business. TDS applies above the threshold. Withdrawal after five years of continuous service is exempt."),
          ("What is Rule 9D?", "It splits your PF into a non-taxable account and a taxable account from FY 2021-22, so only interest on the taxable account - contributions above the limit - is taxed."),
          ("What should I send to start?", "WhatsApp +91 78018 87130 or email info@bharatquantumprospera.com with your passbook, contributions, employer contributions, service dates and planned withdrawals. Or book a call directly.")],
    related=[("epf-scheme-2026-changes-employers-foreign-subsidiaries-nri-withdrawal-12-months-wages-definition.html", "EPF scheme 2026 changes"),
             ("how-to-save-tax-on-high-salary-india-fy-2026-27-above-15-20-30-50-lakh-1-crore-new-regime-employer-nps-14-percent-surcharge-old-regime.html", "Save tax on a high salary"),
             ("is-income-tax-applicable-on-pension-india-2026-standard-deduction-commuted-pension-exemption-family-pension-senior-citizen-75-no-itr.html", "Income tax on pension"),
             ("tds-on-salary-section-392-old-192-rates-limit-calculation-form-130-2026-27.html", "TDS on salary")],
    cta_h="Big PF balance or leaving a job?", cta_b=C,
    keywords="is epf interest taxable, epf interest taxable limit, epf interest taxable after leaving job, epf taxable interest calculator, rule 9d, pf contribution above 2.5 lakh taxable, vpf tax, epf withdrawal before 5 years tax, employer contribution 7.5 lakh perquisite, epf interest tds",
    desc="Is EPF interest taxable: interest on own contributions above 2.5 lakh a year (5 lakh without employer contribution) taxable from FY 2021-22 under Rule 9D accounts; employer contributions above 7.5 lakh perquisite; interest after leaving job held taxable; withdrawal before five years taxable.",
    howto={"name": "How to work out tax on EPF", "description": "Check, compute, plan, report.", "steps": [
        {"name": "Check contributions", "text": "Own contributions including VPF against the 2.5 lakh limit."},
        {"name": "Compute taxable interest", "text": "Interest on the Rule 9D taxable account for the year."},
        {"name": "Plan job changes", "text": "Transfer balances; avoid breaking five years' continuity."},
        {"name": "Report and match TDS", "text": "Report taxable interest as other income and match TDS in AIS."}]})]

for p in PAGES:
    html = page(slug=p["slug"], title=p["title"], description=p["desc"], keywords=p["keywords"], hero_kicker=p["kicker"],
                hero_title_html=f'{p["title"]}, <em>{p["em"]}</em>', hero_lead=p["lead"], sections=p["sections"], faqs=p["faqs"],
                related=[(h, "Related", t) for h, t in p["related"]], cta_headline=p["cta_h"], cta_body=p["cta_b"], howto=p["howto"])
    write_page(p["slug"], html)
print("Batch QL complete")
