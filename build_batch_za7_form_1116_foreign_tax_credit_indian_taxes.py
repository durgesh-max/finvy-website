# -*- coding: utf-8 -*-
"""Batch ZA7 (8 Dec 2026): Form 1116 foreign tax credit for Indian taxes on a US return - who files it, the USD 300 / 600 election to
skip it, passive vs general categories, the limitation formula, credit vs deduction, the April-March vs calendar-year mismatch and the
accrual election, refunds of Indian tax (Schedule C), carryback 1 year / carryforward 10 years, no credit on FEIE-excluded income, and
India-side Form 67 for the reverse case.
Priority sweep ac418 (8 Dec) found 'form 1116', 'foreign tax credit attach form 1116 if required' and 'you have foreign tax credit form
1116' in all 7 markets (coverage 0.57); the site mentions Form 1116 on 8 pages but has no dedicated guide. User priority: US taxation, NRI.
Sourced: IRS Instructions for Form 1116 (election: all foreign income passive, reported on qualified payee statements, creditable foreign
taxes not over USD 300 / 600 joint; election not for estates or trusts; tax year means the US tax year; accrual election in Part II;
Schedule C for foreign tax redeterminations); IRS 'Foreign Tax Credit - How to figure the credit' and 'Choosing to take credit or
deduction'; Treas. Reg. 1.905-1; IRS Publication 514 (carryback 1 / carryforward 10 years, 10-year refund claim period); India Rule 128 /
Form 67 and Form 44 (India side). No fees."""
import advisory_lib as A
from advisory_lib import ul, table, call_box, sources
from build_lib import page, write_page

A.UPDATED = "Last updated: 8 December 2026."
SLUG = "form-1116-foreign-tax-credit-for-indian-taxes-2026-who-must-file-300-600-election-passive-vs-general-india-april-march-year-mismatch-accrual-carryover-us-citizens-green-card"

P = {
    "uscit": "us-citizen-living-in-india-taxes-2026-file-in-both-countries-feie-132900-foreign-tax-credit-fbar-fatca-pfic-schedule-fa-rnor.html",
    "gc": "us-green-card-holder-india-tax-complete-2026.html",
    "f67": "form-67-foreign-tax-credit-india-2026.html",
    "x": "form-1040-x-amended-tax-return-2026-instructions-where-to-mail-from-india-e-file-wheres-my-amended-return-deadline-1040-nr-amend-f1-h1b-indians.html",
    "dual": "ca-for-nri-us-citizen-dual-tax-india-us-coordinated.html",
    "prop": "us-citizen-selling-property-in-india-inherited-tds-tax-power-of-attorney-us-capital-gains-2026.html",
    "sfcp": "streamlined-filing-compliance-procedures-2026-sfop-vs-sdop-us-citizens-green-card-holders-in-india-missed-fbar-form-14653-14654-330-days-delinquent-fbar-procedures-ended.html",
}
def L(k, t):
    return f'<a href="{P[k]}">{t}</a>'

C = ("WhatsApp +91 78018 87130 or email info@bharatquantumprospera.com with your US return, Indian return, Form 16 / 16A / 26AS or AIS "
     "showing Indian tax, and the type of Indian income (salary, interest, rent, capital gains). Or book a call directly.")
PAGES = [dict(
    slug=SLUG,
    title="Form 1116 Foreign Tax Credit for Indian Taxes (2026): Who Must File, the USD 300 / 600 Election and the India Tax-Year Mismatch",
    em="the credit is limited to the US tax on the same foreign income - and the US tax year decides the timing.",
    kicker="/ US citizens, green card holders and US residents with Indian income &middot; US taxation &middot; Updated 2026-12-08",
    lead=("<strong>Form 1116 is how a US citizen, green card holder or US resident claims a credit on the US return for income tax paid to India on Indian-source income - salary, NRO interest, rent, capital gains or dividends - so the same income is not taxed twice. "
          "You can skip Form 1116 and claim the credit directly only if all your foreign income is passive (such as interest and dividends), it is reported on qualified payee statements such as Form 1099-DIV or 1099-INT, and your creditable foreign taxes are not more than USD 300, or USD 600 on a joint return. "
          "Otherwise the credit is worked out by category - mainly passive and general - and limited to the US tax on that foreign income; unused credit can generally be carried back 1 year and forward 10 years. "
          "Because India's tax year runs April to March, Indian tax must be matched to the US calendar year, and many filers use the accrual election in Part II of Form 1116. Income excluded under the foreign earned income exclusion gets no credit, and Indian tax later refunded must be adjusted. "
          "CA Durgesh Chavda's team prepares Form 1116 with the matching Indian return, so the US credit and India's own Form 67 claims stay consistent.</strong>"),
    sections=[
        ("/ When you need Form 1116 and how the credit works", "Election, categories, limit, carryovers.",
         table(["Point", "Rule", "Practical note for Indian income"], [
             ["Skip Form 1116 (election)", "All foreign income passive, on qualified payee statements, creditable taxes up to USD 300 / 600 joint", "Indian bank interest without a US payee statement usually means Form 1116 is still needed"],
             ["Categories", "Separate limits mainly for passive and general category income", "Indian salary and business income are usually general; interest and dividends usually passive"],
             ["Limit", "Credit cannot exceed the US tax on the foreign-source taxable income in that category", "High Indian rates on capital gains can leave excess credit"],
             ["Carryover", "Unused credit: back 1 year, forward 10 years (IRS Publication 514)", "Track carryovers year by year on Schedule B (Form 1116)"],
             ["Credit or deduction", "Choose a credit or an itemised deduction for all foreign taxes in a year", "The credit is usually worth more, but compare both"],
             ["FEIE interaction", "No credit for tax on income excluded under the foreign earned income exclusion", "Model FEIE vs credit for Indian salary before choosing - see " + L("uscit", "US citizen living in India taxes")]])
         + ul("<strong>Creditable tax:</strong> only a legal, non-refundable foreign income tax counts. Indian TDS that will be refunded when you file the Indian return is not creditable to that extent.",
              "<strong>Which year:</strong> the IRS says the tax year is the year of your US return, not the foreign return. Indian tax for April to March has to be split or accrued into the right US year.",
              "<strong>Accrual election:</strong> a cash-basis filer can choose to claim foreign taxes in the year they accrue by ticking the box in Part II of Form 1116; once made, it generally applies to later years.",
              "<strong>Refunds and changes:</strong> if Indian tax is later refunded or changed, the US credit must be redetermined, using Schedule C (Form 1116) where required.")),
        ("/ Common Indian situations and the reverse case", "Where filers get it wrong.",
         ul("<strong>Selling Indian property or shares:</strong> Indian capital gains tax (often withheld as TDS on a non-resident seller) goes into Form 1116; the US gain is computed in US dollars under US rules - see " + L("prop", "US citizen selling property in India") + ".",
            "<strong>NRO interest and FDs:</strong> TDS is usually passive category; check whether a lower rate applies under the India-US treaty and whether part is refundable in India.",
            "<strong>Indian salary while living in India:</strong> compare the foreign earned income exclusion and the credit - see " + L("gc", "green card holder India tax") + ".",
            "<strong>Missed credits:</strong> a refund claim based on foreign taxes can be made by amended return within 10 years - see " + L("x", "Form 1040-X amended return") + ". Years of missed returns may need " + L("sfcp", "Streamlined procedures") + ".",
            "<strong>Reverse case:</strong> an Indian resident claiming credit in India for US tax files Form 67 - see " + L("f67", "Form 67 foreign tax credit in India") + ".")
         + call_box("Form 1116 foreign tax credit for Indian taxes", ["Whether the USD 300 / 600 election applies", "Passive vs general category split", "Matching Indian April-March tax to the US year", "FEIE vs credit comparison", "Carryovers and refunds of Indian tax"],
                    "US and Indian returns, Form 16 / 16A, 26AS or AIS, sale deeds or broker statements.")
         + sources("IRS Instructions for Form 1116 (election to skip Form 1116 - passive income on qualified payee statements, creditable taxes up to USD 300 or USD 600 joint, not for estates or trusts; tax year means the US tax year; accrual election in Part II; Schedule C for redeterminations); IRS pages Foreign Tax Credit - How to figure the credit and Choosing to take credit or deduction; Treas. Reg. 1.905-1 (accrual-basis timing); IRS Publication 514 (carryback 1 year, carryforward 10 years, 10-year refund claim period); India Rule 128, Form 67 and Form 44 for the India side.")),
    ],
    faqs=[
        ("What is Form 1116?", "It is the IRS form a US citizen, green card holder or US resident uses to claim a credit for income tax paid to a foreign country, such as India, on foreign-source income, limited to the US tax on that income."),
        ("When can I skip Form 1116?", "Only if all your foreign income is passive (such as interest and dividends), it is reported on qualified payee statements like Form 1099-DIV or 1099-INT, and your creditable foreign taxes are not more than USD 300, or USD 600 on a joint return."),
        ("How do I handle India's April to March tax year?", "The US return year controls. Indian tax has to be allocated to the right US calendar year, and many filers make the accrual election in Part II of Form 1116 so tax is claimed in the year it accrues."),
        ("Can I claim a credit for Indian TDS that will be refunded?", "No, only the non-refundable part of a legal income tax liability is creditable. If Indian tax is later refunded or changed, the US credit must be redetermined."),
        ("What happens to unused foreign tax credit?", "It can generally be carried back 1 year and forward 10 years, tracked on Schedule B (Form 1116), subject to the limit in each year."),
        ("How do I start?", C),
    ],
    related=[(P["uscit"], "US citizen living in India taxes"), (P["f67"], "Form 67 foreign tax credit in India"), (P["x"], "Form 1040-X amended return"), (P["dual"], "CA for US citizen NRIs")],
    cta_h="Stop paying tax twice on Indian income",
    cta_b="CA Durgesh Chavda's team prepares Form 1116 alongside the Indian return so the credit, timing and refunds line up in both countries.",
    keywords="form 1116, foreign tax credit indian taxes, form 1116 not required 300 600, passive vs general category, india tax year mismatch foreign tax credit, accrual election form 1116, foreign tax credit carryover, us citizen india double taxation, ca durgesh chavda",
    desc="Form 1116 for Indian taxes 2026: when you can skip it (USD 300 / 600), passive vs general categories, the credit limit, India April-March vs US calendar year, accrual election, refunds, and 1-year back / 10-year forward carryovers.",
    howto={"name": "How to claim a US foreign tax credit for Indian taxes", "description": "Check, classify, match, claim.", "steps": [
        {"name": "Check the election", "text": "See whether all foreign income is passive, on payee statements, with creditable tax up to USD 300 / 600; if not, use Form 1116."},
        {"name": "Classify", "text": "Split Indian income and tax into passive and general categories and compute foreign-source taxable income."},
        {"name": "Match the year", "text": "Allocate Indian April-March tax to the US calendar year, or use the accrual election, and exclude refundable TDS."},
        {"name": "Claim and track", "text": "Complete Form 1116 for each category, track carryovers on Schedule B and redetermine if Indian tax changes."}]},
)]

for p in PAGES:
    html = page(slug=p["slug"], title=p["title"], description=p["desc"], keywords=p["keywords"], hero_kicker=p["kicker"],
                hero_title_html=f'{p["title"]}, <em>{p["em"]}</em>', hero_lead=p["lead"], sections=p["sections"], faqs=p["faqs"],
                related=[(h, "Related", t) for h, t in p["related"]], cta_headline=p["cta_h"], cta_body=p["cta_b"], howto=p["howto"])
    write_page(p["slug"], html)
print("Batch ZA7 complete")
