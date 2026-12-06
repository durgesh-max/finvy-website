# -*- coding: utf-8 -*-
"""Batch ZH (6 Dec 2026): US citizen living in India - taxes in both countries - demand sweep ac366 (6 Dec, foreign-company / expat seeds) found
'us citizen living in india taxes', 'us citizen working in india taxes' in all 7 markets; site has a short service page on NRI / US citizen dual
tax and an expat-employee page, but no full guide for Americans living in India.
Verified (2+ sources): US taxes citizens on worldwide income wherever they live; foreign earned income exclusion maximum for tax year 2026 is
USD 132,900 per person (IRS 'Figuring the foreign earned income exclusion'; IRS Notice 2026-25 via KPMG flash alert and CPA Practice Advisor);
taxpayers living abroad get an automatic extension to file to June 15 (next business day if weekend), which is not an extension to pay (IRS
newsroom); FBAR due where aggregate foreign accounts exceed USD 10,000 at any time in the year, due April 15 with automatic extension to
October 15 (IRS / FinCEN guidance, expat guides); Form 8938 thresholds are higher for taxpayers living abroad, starting at USD 200,000 at year-end
for single filers (IRS comparison page; expat guides) - stated as 'starting at'; no US-India social security totalization agreement in force
(SSA list via reports; KPMG / NRIGlobe 2026; India proposed one in November 2025) - attributed as 'as of the latest reports'.
India side per site pages: residents (ROR) taxed on worldwide income, RNOR generally not on foreign income, Schedule FA for foreign assets of
residents, India tax year April to March; residency tests linked to site calculator, no day-count variants stated. Treaty saving clause stated
generally. No fees."""
import advisory_lib as A
from advisory_lib import ul, table, call_box, sources
from build_lib import page, write_page

A.UPDATED = "Last updated: 6 December 2026."
SLUG = "us-citizen-living-in-india-taxes-2026-file-in-both-countries-feie-132900-foreign-tax-credit-fbar-fatca-pfic-schedule-fa-rnor"

P = {
    "dual": "ca-for-nri-us-citizen-dual-tax-india-us-coordinated.html",
    "expat": "expat-tax-india-foreign-employee-residency-rnor-salary-pf-dtaa-2026.html",
    "pfic": "what-is-pfic.html",
    "res": "residential-status-calculator-india-nri-rnor-section-6.html",
    "fa": "do-i-need-to-report-foreign-assets-itr-schedule-fa-who-must-file-penalty-2026.html",
    "dtaa": "india-us-dtaa-withholding-rates.html",
    "prop": "us-citizen-buy-own-property-india-oci-fema-tax-fbar-2026.html",
    "bank": "can-foreigner-open-bank-account-in-india-resident-nro-nre-snrr-oci-tourist-company-2026.html",
}
def L(k, t):
    return f'<a href="{P[k]}">{t}</a>'

C = ("WhatsApp +91 78018 87130 or email info@bharatquantumprospera.com with your days in India for the last few years, your income types "
     "(salary, business, rent, investments), where each is earned, your Indian and US accounts, and your last returns in both countries. Or book a call directly.")
PAGES = [dict(
    slug=SLUG,
    title="US Citizen Living in India: Taxes in Both Countries (2026) - Indian Residency, Foreign Earned Income Exclusion or Foreign Tax Credit, FBAR and FATCA, PFIC and Schedule FA",
    em="two tax systems, one income - the order of credits decides what you actually pay.",
    kicker="/ Americans, OCI-holding US citizens and green-card holders living or working in India &middot; Cross-border tax &middot; Updated 2026-12-06",
    lead=("<strong>A US citizen living in India usually files in both countries. The US taxes its citizens on worldwide income wherever they live, and India taxes a resident on worldwide income once they are resident and ordinarily resident under the Indian day-count rules. "
          "Double tax is avoided through the foreign earned income exclusion (up to USD 132,900 per person for tax year 2026) or the US foreign tax credit, together with the India-US tax treaty and India's own credit rules - but the treaty's saving clause lets the US tax its citizens anyway, so the order of credits matters. "
          "On top of the returns come reporting forms: FBAR and Form 8938 in the US for Indian accounts, Schedule FA in India for US accounts once you are an ordinarily resident, and PFIC rules that make Indian mutual funds costly on the US side. "
          "The tax years also differ - India runs April to March, the US runs January to December.</strong>"),
    sections=[
        ("/ How each country taxes you", "As commonly applied.",
         table(["Point", "India", "United States"], [
             ["Who is taxed on worldwide income", "Residents who are ordinarily resident", "All citizens, wherever they live"],
             ["Newly arrived or recently returned", "RNOR - foreign income generally not taxed", "No change - still worldwide"],
             ["Tax year", "1 April to 31 March", "Calendar year"],
             ["Main relief", "Treaty and foreign tax credit rules", "Foreign earned income exclusion (USD 132,900 for 2026) or foreign tax credit"],
             ["Filing deadline for those abroad", "Indian return for the April-March tax year", "Automatic extension to 15 June; extension to file, not to pay"],
             ["Foreign account reporting", "Schedule FA for US accounts (ordinarily residents)", "FBAR above USD 10,000 aggregate; Form 8938 from USD 200,000 at year-end for single filers abroad"],
             ["Indian mutual funds", "Normal Indian capital gains rules", "Usually PFIC - punitive unless elections are made"],
             ["Social security", "EPF rules for employees in India", "No US-India totalization agreement in force as of the latest reports"]])
         + ul("<strong>Check your Indian status first:</strong> use the " + L("res", "residential status calculator") + ".",
              "<strong>Employees of foreign companies posted to India:</strong> see " + L("expat", "expat tax in India") + ".",
              "<strong>Treaty withholding rates:</strong> see " + L("dtaa", "India-US treaty rates") + ".")),
        ("/ Getting the two returns to agree", "Where most mistakes happen.",
         ul("<strong>Exclusion or credit:</strong> with Indian tax rates often comparable to US rates, the foreign tax credit can work better than the exclusion - model both before choosing.",
            "<strong>Timing mismatch:</strong> Indian tax paid for April-March has to be mapped to the US calendar year for the credit.",
            "<strong>Indian investments:</strong> mutual funds and some insurance-linked products are usually PFICs for US purposes - see " + L("pfic", "what is a PFIC") + ".",
            "<strong>Reporting both ways:</strong> Indian accounts on FBAR and Form 8938, US accounts in Schedule FA - see " + L("fa", "Indian foreign asset reporting") + ".",
            "<strong>Property and banking:</strong> see " + L("prop", "US citizens owning property in India") + " and " + L("bank", "bank accounts for foreigners in India") + ".",
            "<strong>One coordinated adviser team:</strong> an Indian CA and a US preparer working from the same numbers - see " + L("dual", "coordinated India-US tax") + ".")
         + call_box("US citizens in India", ["Indian residency and RNOR planning",
                                            "Indian return with foreign tax credit",
                                            "Schedule FA and foreign income schedules",
                                            "Coordination with your US preparer",
                                            "PFIC exposure review of Indian investments"],
                    "Days in India, income types, accounts.")
         + sources("IRS - Figuring the foreign earned income exclusion (2026 maximum) and newsroom guidance on the June filing extension for taxpayers abroad; IRS comparison of Form 8938 and FBAR requirements; KPMG GMS flash alert 2026 on Notice 2026-25; reports on US-India totalization talks (Business Standard, KPMG, NRIGlobe); site guides on residential status, Schedule FA, PFIC and the India-US treaty.")),
    ],
    faqs=[("Does a US citizen living in India have to pay tax in both countries?", "Usually both countries tax the income, but the foreign earned income exclusion or foreign tax credit, the treaty and Indian credit rules are used so the same income is not fully taxed twice."),
          ("What is the foreign earned income exclusion for 2026?", "Up to USD 132,900 per person for tax year 2026, under IRS guidance."),
          ("When is a US citizen taxed in India on worldwide income?", "Once resident and ordinarily resident under the Indian day-count rules; in the RNOR years foreign income is generally not taxed in India."),
          ("Do I need to file FBAR for my Indian bank accounts?", "Yes, if the total of your foreign accounts exceeded USD 10,000 at any time in the year; Form 8938 may also apply at higher thresholds."),
          ("Are Indian mutual funds a problem for US citizens?", "Usually yes - they are generally treated as PFICs, which carry harsh US tax and reporting unless elections are made."),
          ("What should I send to start?", "WhatsApp +91 78018 87130 or email info@bharatquantumprospera.com with your days in India and income types. Or book a call directly.")],
    related=[(P["dual"], "Coordinated India-US tax for US citizens"),
             (P["expat"], "Expat tax in India"),
             (P["pfic"], "What is a PFIC"),
             (P["res"], "Residential status calculator")],
    cta_h="American living in India?", cta_b=C,
    keywords="us citizen living in india taxes, us citizen working in india taxes, american expat india tax, feie 2026 132900, foreign tax credit india us citizen, fbar indian bank account, form 8938 india, pfic indian mutual funds, us citizen india residency rnor, schedule fa us accounts, india us totalization agreement",
    desc="US citizen living in India (2026): both countries tax worldwide income once you are ordinarily resident in India; use the FEIE (USD 132,900 for 2026) or foreign tax credit with the treaty; file FBAR, Form 8938 and Schedule FA; Indian mutual funds are usually PFICs.",
    howto={"name": "How a US citizen in India should handle taxes", "description": "Status, relief, report, coordinate.", "steps": [
        {"name": "Status", "text": "Work out your Indian residential status - resident, RNOR or non-resident - for each April-March year."},
        {"name": "Relief", "text": "Choose between the foreign earned income exclusion and foreign tax credit after modelling both."},
        {"name": "Report", "text": "File FBAR and Form 8938 for Indian accounts and Schedule FA for US accounts where required."},
        {"name": "Coordinate", "text": "Align the Indian return and US return so credits match across the different tax years."}]})]

for p in PAGES:
    html = page(slug=p["slug"], title=p["title"], description=p["desc"], keywords=p["keywords"], hero_kicker=p["kicker"],
                hero_title_html=f'{p["title"]}, <em>{p["em"]}</em>', hero_lead=p["lead"], sections=p["sections"], faqs=p["faqs"],
                related=[(h, "Related", t) for h, t in p["related"]], cta_headline=p["cta_h"], cta_body=p["cta_b"], howto=p["howto"])
    write_page(p["slug"], html)
print("Batch ZH complete")
