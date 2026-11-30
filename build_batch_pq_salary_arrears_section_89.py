# -*- coding: utf-8 -*-
"""Batch PQ (30 Nov 2026): Tax on salary arrears and relief under section 89 (Form 10E) - arrears are taxed in the year received, which
can push income into a higher slab; relief under the old section 89(1) re-computes tax as if the arrears had been received in the
years they relate to; covers salary arrears, advance salary, gratuity for past services (taxable part), commuted pension, family
pension arrears and compensation on termination; Form 10E must be filed online before the return, otherwise the relief claimed in the
return is disallowed; computation: tax on total income of the receipt year with and without arrears, tax of each earlier year with and
without the arrears; relief = increase in the receipt year minus increase in earlier years (no relief if negative); relief can be
claimed under the old and new regime, but earlier years must be computed on the regime actually used then - the portal defaults to the
new regime for AY 2024-25 onward, a common source of wrong relief and 143(1) demands (CAclubindia expert thread March 2026); from Tax
Year 2026-27 the relief continues under new section numbers of the Income-tax Act, 2025 with a new form reported (not asserted).
Demand: sweep ac318 (30 Nov 2026), all 7 markets: 'how to calculate tax on salary arrears' (coverage 0.50). No section 89 / Form 10E
page on the site (leave encashment, VRS, gratuity, pension pages exist). Employees with pay revision arrears, pensioners and PSU staff
need help. User steer 26 Nov 2026.
Facts (verified by web search 30 Nov 2026 - Income Tax Department pages on section 89 and calculation of relief under sections 89 and
89A, Form 10E user manual and help video on the e-filing portal, ClearTax on salary arrears and Form 10E, Bajaj Finserv, Keka, IndiaFilings,
Policybazaar, CAclubindia expert thread, eztax). No portal menu paths. advisory_lib.contact() is not used."""
import advisory_lib as A
from advisory_lib import ul, table, call_box, sources
from build_lib import page, write_page

A.UPDATED = "Last updated: 30 November 2026."
SLUG = "tax-on-salary-arrears-india-section-89-relief-form-10e-how-to-calculate-pay-revision-pension-arrears-old-new-regime-2026"

C = ("WhatsApp +91 78018 87130 or email info@bharatquantumprospera.com with the arrears statement (amount and the years it relates "
     "to), Form 16 for the receipt year, your returns or income details for the earlier years with the regime used, and any "
     "notice received. Or book a call directly.")
PAGES = [dict(
    slug=SLUG,
    title="Tax on Salary Arrears in India (2026): Section 89 Relief, Form 10E Before the Return, How to Calculate, and the Old vs New Regime Trap",
    em="file Form 10E first, and compute earlier years on the regime you actually used.",
    kicker="/ Employees, pensioners and PSU staff receiving arrears &middot; Section 89 relief &middot; Updated 2026-11-30",
    lead=("<strong>Salary arrears are taxed in the year you receive them, which can push you into a higher slab. "
          "Section 89 relief re-computes the tax as if the arrears had been received in the years they relate to - but only if Form 10E is filed online before the return; otherwise the relief is disallowed. "
          "Relief works under both regimes, but earlier years must be computed on the regime you actually used then.</strong>"),
    sections=[
        ("/ How the relief is computed", "Four steps.",
         table(["Step", "What to compute"], [
             ["1. Receipt year with arrears", "Tax on total income including the arrears"],
             ["2. Receipt year without arrears", "Tax on total income excluding the arrears - the difference is the extra tax this year"],
             ["3. Earlier years with arrears", "For each year the arrears relate to, tax with that year's share added"],
             ["4. Earlier years without arrears", "Tax as originally computed - the difference is the extra tax those years would have borne"],
             ["Relief", "Extra tax this year minus extra tax for earlier years; no relief if the result is negative"]])
         + ul("<strong>Covered receipts:</strong> salary and pension arrears, advance salary, gratuity for past services (taxable part), commuted pension and compensation on termination of employment.",
              "<strong>Law in force:</strong> FY 2025-26 is under the Income-tax Act, 1961; from Tax Year 2026-27 the relief continues under new section numbers of the Income-tax Act, 2025 - confirm the form for your year.")),
        ("/ Practical points", "Avoid disallowance and demands.",
         ul("<strong>Form 10E first:</strong> file it online before the return, every year you claim relief; the return processes without it but disallows the relief.",
            "<strong>Regime trap:</strong> the portal assumes the new regime for AY 2024-25 onward; if you used the old regime in an earlier year, compute that year on the old regime or the relief will be wrong.",
            "<strong>Employer relief:</strong> employers may allow the relief in TDS if you give the details - still file Form 10E yourself.",
            "<strong>When relief is zero:</strong> if earlier years had higher rates or income, relief may be nil - check before filing.",
            "<strong>Notices:</strong> a 143(1) intimation disallowing relief can be corrected by filing Form 10E and rectification or a revised return within time.",
            "<strong>Leave encashment and gratuity:</strong> check the separate exemptions first - see the related pages.")
         + call_box("Arrears relief help", ["Section 89 computation",
                                            "Form 10E filing",
                                            "Regime check for earlier years",
                                            "Rectification of disallowed relief",
                                            "Pension and gratuity arrears"],
                    "Arrears statement, Form 16, earlier-year details, notices.")
         + sources("Income-tax Act, 1961 and Income-tax Act, 2025; Income Tax Department pages on section 89 and calculation of relief; Form 10E user manual and help video; ClearTax, Bajaj Finserv, Keka, IndiaFilings, Policybazaar, CAclubindia and eztax notes; site pension, leave encashment, gratuity and VRS pages.")),
    ],
    faqs=[("How is tax on salary arrears calculated?", "Arrears are taxed in the year of receipt. Section 89 relief compares the extra tax this year with the extra tax the arrears would have caused in the years they relate to, and gives the difference as relief."),
          ("Is Form 10E mandatory for section 89 relief?", "Yes. Form 10E must be filed online before the return. Without it, the relief claimed in the return is disallowed."),
          ("Can I claim section 89 relief under the new tax regime?", "Yes, relief can be claimed under both regimes. But each earlier year must be computed on the regime actually used for that year - the portal defaults to the new regime for AY 2024-25 onward."),
          ("Which receipts qualify for section 89 relief?", "Salary and pension arrears, advance salary, gratuity for past services (taxable part), commuted pension and compensation on termination of employment."),
          ("My section 89 relief was disallowed - what now?", "File Form 10E if not filed, then seek rectification or file a revised return within time. Check the regime used for earlier years."),
          ("What should I send to start?", "WhatsApp +91 78018 87130 or email info@bharatquantumprospera.com with the arrears statement, Form 16, earlier-year details and any notice. Or book a call directly.")],
    related=[("is-income-tax-applicable-on-pension-india-2026-standard-deduction-commuted-pension-exemption-family-pension-senior-citizen-75-no-itr.html", "Income tax on pension"),
             ("leave-encashment-tax-exemption-section-10-10aa-25-lakh-new-regime-retirement-resignation-2026.html", "Leave encashment exemption"),
             ("vrs-compensation-tax-india-5-lakh-exemption-section-10-10c-commuted-pension-gratuity-retirement-benefits-2026.html", "VRS and retirement benefits"),
             ("gratuity-calculator-new-labour-codes-2026.html", "Gratuity calculator")],
    cta_h="Received arrears this year?", cta_b=C,
    keywords="tax on salary arrears, how to calculate tax on salary arrears, section 89 relief, form 10e, arrears relief calculation, pension arrears tax, section 89 new tax regime, form 10e mandatory, relief under section 89 disallowed, pay revision arrears tax",
    desc="Tax on salary arrears in India: taxed in the year received; section 89 relief re-computes tax as if received in earlier years; Form 10E must be filed before the return; relief under both regimes but earlier years on the regime actually used; how to calculate.",
    howto={"name": "How to claim relief on salary arrears", "description": "Compute, file 10E, file return, check.", "steps": [
        {"name": "Split the arrears by year", "text": "List the arrears against the years they relate to."},
        {"name": "Compute the relief", "text": "Extra tax this year minus extra tax for earlier years, using each year's actual regime."},
        {"name": "File Form 10E", "text": "File online before the return."},
        {"name": "Claim in the return", "text": "Claim the same relief in the return and keep the workings."}]})]

for p in PAGES:
    html = page(slug=p["slug"], title=p["title"], description=p["desc"], keywords=p["keywords"], hero_kicker=p["kicker"],
                hero_title_html=f'{p["title"]}, <em>{p["em"]}</em>', hero_lead=p["lead"], sections=p["sections"], faqs=p["faqs"],
                related=[(h, "Related", t) for h, t in p["related"]], cta_headline=p["cta_h"], cta_body=p["cta_b"], howto=p["howto"])
    write_page(p["slug"], html)
print("Batch PQ complete")
