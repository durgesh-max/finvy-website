# -*- coding: utf-8 -*-
"""Batch PJ (30 Nov 2026): Tax on maturity of ULIPs and LIC / life insurance policies in India - maturity proceeds exempt under the
old section 10(10D) only if conditions are met (premium within 10% of sum assured for policies issued on or after 1 April 2012, with
older and specified-disability policies on different limits); ULIPs issued on or after 1 February 2021 lose the exemption where the
annual premium exceeds 2.5 lakh (aggregate across such ULIPs) - then taxed as capital gains (equity-oriented ULIPs under the equity
capital gains rules, others under general rules); non-ULIP policies issued on or after 1 April 2023 lose the exemption where the
premium for any year exceeds 5 lakh (aggregate test per the budget speech; statute text 'any year' - CBDT guidelines November 2023) -
then the excess of receipts over premiums is taxed as income from other sources (old section 56(2)(xiii)); death proceeds are always
exempt; TDS at 2% on taxable life insurance payouts to residents (Income Tax Department note, old section 194DA). Income-tax Act,
2025 from 1 April 2026 - rules continue under new section numbers (not quoted).
Demand: sweep ac313 (30 Nov 2026), all 7 markets: 'tax on maturity of ulip plan', 'is income tax applicable on lic maturity amount'
(coverage 0.50). No Indian life insurance maturity page on the site (only the foreign policy page). Policyholders, HNIs and NRIs
need advice. User steer 26 Nov 2026.
Facts (verified by web search 30 Nov 2026 - Income Tax Department 'Taxation of Life Insurance Policies' (January 2026), HDFC Life,
Bajaj, ClearTax, Business Today (July 2025) on ULIPs above 2.5 lakh; Deccan Herald, Zee Business, Business Standard (August 2023),
KPMG budget note, Taxmann, EY alert (November 2023) on the 5 lakh rule for non-ULIP policies). The 2.5 lakh / 5 lakh premium figures
and the 2% TDS rate are statutory tax thresholds and rates (kept under the user's 27 Nov rule), not prices or fees. No portal menu
paths. advisory_lib.contact() is not used."""
import advisory_lib as A
from advisory_lib import ul, table, call_box, sources
from build_lib import page, write_page

A.UPDATED = "Last updated: 30 November 2026."
SLUG = "tax-on-ulip-lic-maturity-india-section-10-10d-ulip-premium-above-2-5-lakh-capital-gains-policy-premium-above-5-lakh-taxable-tds-2026"

C = ("WhatsApp +91 78018 87130 or email info@bharatquantumprospera.com with the policy documents (type - ULIP or traditional, "
     "issue date, annual premium, sum assured), all other policies you hold with their premiums, the maturity or surrender "
     "statement, any TDS deducted, and whether you are resident or NRI. Or book a call directly.")
PAGES = [dict(
    slug=SLUG,
    title="Tax on ULIP and LIC Maturity in India (2026): Section 10(10D) Conditions, ULIPs With Premium Above 2.5 Lakh, Policies With Premium Above 5 Lakh, and TDS",
    em="tax-free only if the policy passes the premium tests.",
    kicker="/ Policyholders, high-premium investors and NRIs &middot; Life insurance maturity tax &middot; Updated 2026-11-30",
    lead=("<strong>Maturity money from a life insurance policy is tax-free only if the policy meets the exemption conditions. "
          "ULIPs issued on or after 1 February 2021 lose the exemption where the annual premium exceeds 2.5 lakh and are then taxed as capital gains; traditional policies issued on or after 1 April 2023 lose it where the premium for any year exceeds 5 lakh, and the gain is taxed as other income. "
          "Death proceeds are always exempt, and TDS at 2% applies on taxable payouts to residents.</strong>"),
    sections=[
        ("/ When maturity money is taxed", "Policy type, issue date and premium decide it.",
         table(["Policy", "Maturity position"], [
             ["Any policy - basic condition", "Exempt only if the premium stays within the limit relative to sum assured (10% for policies issued on or after 1 April 2012; older and specified-disability policies have different limits)"],
             ["ULIP issued on or after 1 February 2021, annual premium up to 2.5 lakh (all such ULIPs together)", "Exempt, if the basic condition is met"],
             ["ULIP issued on or after 1 February 2021, annual premium above 2.5 lakh", "Taxable as capital gains - equity-oriented ULIPs under the equity rules, others under general rules"],
             ["Traditional (non-ULIP) policy issued on or after 1 April 2023, premium above 5 lakh in any year", "Receipts less premiums paid taxable as income from other sources"],
             ["Policies issued before these dates", "Exempt if the basic condition is met"],
             ["Death benefit", "Always exempt"]])
         + ul("<strong>Several policies:</strong> the 2.5 lakh and 5 lakh tests look at all such policies together; you can choose which policies keep the exemption - CBDT issued guidelines in November 2023 for the 5 lakh rule.",
              "<strong>Law in force:</strong> maturity up to 31 March 2026 is under the Income-tax Act, 1961; from 1 April 2026 the same rules continue under new section numbers of the Income-tax Act, 2025.")),
        ("/ Practical points", "Before maturity and when you file.",
         ul("<strong>List every policy:</strong> issue date, type, annual premium and sum assured - the exemption depends on the combined picture, not one policy.",
            "<strong>Choose wisely:</strong> where premiums cross the limit, allocate the exemption to the policies with the larger gain, within the rules.",
            "<strong>ULIP gains:</strong> compute capital gains with the cost of units and holding period; equity-oriented ULIPs get the equity capital gains treatment.",
            "<strong>TDS:</strong> insurers deduct TDS at 2% on taxable payouts to residents; check Form 26AS and AIS, and claim credit in the return.",
            "<strong>Surrender and partial withdrawal:</strong> early exit can change both the exemption and any earlier tax deduction claimed on premiums - review before surrendering.",
            "<strong>NRIs:</strong> TDS for non-residents is at different rates and DTAA relief and reporting abroad apply; see the NRI pages.")
         + call_box("Life insurance maturity tax review", ["Exemption check across all policies",
                                                           "Allocation of the premium limit",
                                                           "ULIP capital gains computation",
                                                           "TDS credit and return filing",
                                                           "Surrender and NRI planning"],
                    "Policy documents, all premiums, maturity statement, TDS, residency.")
         + sources("Income-tax Act, 1961 and Income-tax Act, 2025; Finance Act 2021 and Finance Act 2023 amendments; CBDT guidelines (November 2023); Income Tax Department note on taxation of life insurance policies (January 2026); HDFC Life, Bajaj, ClearTax, Business Today, Business Standard, Deccan Herald, KPMG, Taxmann and EY notes; site section 80C, foreign life insurance and NRI tax pages.")),
    ],
    faqs=[("Is LIC maturity amount taxable?", "It is exempt if the policy meets the conditions - premium within the limit relative to sum assured, and for traditional policies issued on or after 1 April 2023, premium not above 5 lakh in any year. If it fails, the excess of receipts over premiums is taxed as other income."),
          ("Is ULIP maturity taxable?", "ULIPs issued on or after 1 February 2021 with annual premium above 2.5 lakh (all such ULIPs together) are taxed as capital gains on maturity. Others are exempt if the basic premium condition is met."),
          ("Is the death benefit from life insurance taxable?", "No. Amounts received on the death of the insured are always exempt."),
          ("Is TDS deducted on maturity of an insurance policy?", "Yes, where the payout is taxable, the insurer deducts TDS at 2% for residents. Claim credit for it in the return."),
          ("I have several policies - which ones stay tax-free?", "The premium limits apply across all such policies together, and you can choose which policies keep the exemption within the limit. CBDT issued guidelines on this in November 2023."),
          ("What should I send to start?", "WhatsApp +91 78018 87130 or email info@bharatquantumprospera.com with the policy documents, all premiums, the maturity statement, any TDS and your residency. Or book a call directly.")],
    related=[("section-80c-complete-list-india-2026.html", "Section 80C complete list"),
             ("foreign-life-insurance-policy-returning-nri-schedule-fa-fast-ds-tax-on-maturity.html", "Foreign life insurance policy"),
             ("is-nri-eligible-87a-rebate-indexation-nps-ppf-scss-sukanya-post-office-schemes-2026.html", "NRI eligibility for schemes and rebates"),
             ("nri-senior-citizen-tax-india-2026-exemption-limit-80ttb-advance-tax-15h-pension-retire-to-india.html", "NRI senior citizen tax")],
    cta_h="Policy maturing soon?", cta_b=C,
    keywords="tax on maturity of ulip plan, is income tax applicable on lic maturity amount, lic maturity taxable, ulip premium above 2.5 lakh tax, life insurance premium above 5 lakh taxable, section 10(10d) conditions, tds on insurance maturity 2 percent, death benefit tax free, insurance maturity tax 2026",
    desc="Tax on ULIP and LIC maturity in India: section 10(10D) conditions; ULIPs issued from 1 February 2021 with premium above 2.5 lakh taxed as capital gains; traditional policies from 1 April 2023 with premium above 5 lakh taxed as other income; death benefit exempt; 2% TDS.",
    howto={"name": "How to work out tax on a maturing policy", "description": "List, test, allocate, file.", "steps": [
        {"name": "List all policies", "text": "Type, issue date, annual premium and sum assured for every policy."},
        {"name": "Apply the tests", "text": "Premium vs sum assured; 2.5 lakh for ULIPs from 1 February 2021; 5 lakh for traditional policies from 1 April 2023."},
        {"name": "Allocate the exemption", "text": "Choose which policies keep the exemption within the limits."},
        {"name": "File and claim TDS", "text": "Report taxable gains under the right head and claim the 2% TDS."}]})]

for p in PAGES:
    html = page(slug=p["slug"], title=p["title"], description=p["desc"], keywords=p["keywords"], hero_kicker=p["kicker"],
                hero_title_html=f'{p["title"]}, <em>{p["em"]}</em>', hero_lead=p["lead"], sections=p["sections"], faqs=p["faqs"],
                related=[(h, "Related", t) for h, t in p["related"]], cta_headline=p["cta_h"], cta_body=p["cta_b"], howto=p["howto"])
    write_page(p["slug"], html)
print("Batch PJ complete")
