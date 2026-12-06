# -*- coding: utf-8 -*-
"""Batch ZZB (7 Dec 2026): UK dividends paid to Indian-resident shareholders - US / UK priority sweep ac378 (7 Dec) found 'uk dividend tax for
non residents', 'uk dividend withholding tax non resident', 'do non residents pay tax on uk dividends' in all 7 markets; user priority UK
incorporation; no site page on taking profits out of a UK Ltd to India.
Verified (2+ sources): the UK does not withhold tax on dividends paid by UK companies (Chambers International Tax 2026 UK guide; HMRC
International Manual INTM164020 context); a November 2025 HM Treasury / HMRC policy paper abolishes the notional dividend tax credit for non-UK
residents, bringing them in line with residents and affecting fewer than 1,000 non-resident individuals a year who also have UK rental or
partnership income (GOV.UK policy paper) - stated as announced, enactment to be checked; dividends can only be paid out of distributable
profits under UK company law (Companies Act 2006 Part 23) - stated generally; India: a resident and ordinarily resident shareholder is taxed on
foreign dividends in India, foreign tax credit only for foreign tax paid, and foreign shares go in Schedule FA (site foreign income and Schedule
FA pages); overseas investment rules require dues such as dividends to be realised and repatriated within the prescribed time (FEMA
400/2022-RB regulation 9 - time limit NOT stated). No fees."""
import advisory_lib as A
from advisory_lib import ul, table, call_box, sources
from build_lib import page, write_page

A.UPDATED = "Last updated: 7 December 2026."
SLUG = "uk-dividends-to-indian-resident-shareholders-2026-no-uk-withholding-tax-non-resident-tax-credit-change-taxed-in-india-schedule-fa-odi-repatriation"

P = {
    "comp": "uk-ltd-annual-accounts-corporation-tax-companies-house-compliance-for-indian-founders-2026-ct600-deadlines-19-25-percent-late-filing-penalties.html",
    "dtaa": "india-uk-tax-treaty-dtaa.html",
    "foreign": "foreign-income-tax-india-2026-taxable-for-residents-rnor-nri-schedule-fsi-fa-foreign-tax-credit.html",
    "fa": "do-i-need-to-report-foreign-assets-itr-schedule-fa-who-must-file-penalty-2026.html",
    "odi": "best-ca-fema-odi-us-subsidiary-india.html",
    "form": "uk-incorporation-indian-founder.html",
    "poem": "place-of-effective-management-poem-india-foreign-company-tax-residency-aboi-test-50-crore-indian-founder-2026.html",
}
def L(k, t):
    return f'<a href="{P[k]}">{t}</a>'

C = ("WhatsApp +91 78018 87130 or email info@bharatquantumprospera.com with your UK company profits and reserves, who the shareholders are and where "
     "they live, how you take money out today (salary, dividend, loan) and your ODI filings. Or book a call directly.")
PAGES = [dict(
    slug=SLUG,
    title="UK Dividends to Indian-Resident Shareholders (2026): No UK Withholding Tax, the Non-Resident Tax Credit Change, Tax in India, Schedule FA and ODI Repatriation",
    em="the UK takes its share as corporation tax - the dividend itself is mainly taxed in India.",
    kicker="/ Indian founders, NRIs who returned to India and Indian companies owning a UK Ltd &middot; UK and Indian tax &middot; Updated 2026-12-07",
    lead=("<strong>When a UK Ltd pays a dividend to a shareholder living in India, the UK does not deduct withholding tax - the UK's tax on those profits has already been collected as corporation tax. "
          "A November 2025 UK policy paper abolishes the old notional dividend tax credit for non-UK residents, which mainly matters for the small group of non-residents who also have UK rental or partnership income. "
          "In India, a resident and ordinarily resident shareholder is taxed on the dividend as income, with foreign tax credit available only for foreign tax actually paid, and the UK shares and dividend are reported in Schedule FA and the foreign income schedules. "
          "Under the overseas investment rules, dividends due from the UK company must be realised and brought to India within the prescribed time. "
          "CA Durgesh Chavda's team plans salary, dividends and timing across both countries.</strong>"),
    sections=[
        ("/ How a UK dividend to India is taxed", "As commonly applied.",
         table(["Point", "Position"], [
             ["UK withholding tax on dividends", "None"],
             ["UK tax already paid", "Corporation tax on company profits (19% to 25%)"],
             ["Non-resident dividend tax credit", "Abolished under a November 2025 UK policy paper; mainly affects non-residents with UK rental or partnership income"],
             ["Paying a dividend", "Only out of distributable profits under UK company law"],
             ["Tax in India (resident shareholder)", "Taxable as income; credit only for foreign tax actually paid"],
             ["Reporting in India", "Schedule FA for the UK shares; foreign income schedules for the dividend"],
             ["FEMA (Indian-resident owner)", "Realise and repatriate dividends within the prescribed time under the ODI rules"]])
         + ul("<strong>UK company tax and accounts:</strong> see " + L("comp", "UK Ltd accounts and corporation tax") + ".",
              "<strong>India-UK treaty:</strong> see the " + L("dtaa", "India-UK tax treaty") + ".",
              "<strong>Foreign income in India:</strong> see " + L("foreign", "how foreign income is taxed in India") + ".")),
        ("/ Planning points", "Before declaring a dividend.",
         ul("<strong>Check reserves:</strong> confirm distributable profits in the latest accounts before declaring.",
            "<strong>Salary vs dividend:</strong> director salary and dividends are taxed differently in both countries - model both.",
            "<strong>Indian tax timing:</strong> pay advance tax in India on the dividend in the year it is received.",
            "<strong>Report correctly:</strong> " + L("fa", "Schedule FA") + " for the shares and the dividend in the return.",
            "<strong>Repatriation:</strong> bring the dividend into India within the ODI time limits - see " + L("odi", "ODI and FEMA reporting") + ".",
            "<strong>Where the company is run from:</strong> board control from India can make the UK company Indian-resident - see " + L("poem", "place of effective management") + ".")
         + call_box("UK profits to India", ["Dividend vs salary planning",
                                           "Distributable profits check",
                                           "Indian tax and advance tax on the dividend",
                                           "Schedule FA and foreign income reporting",
                                           "ODI repatriation and annual reporting"],
                    "Profits, shareholders, extraction route, ODI.")
         + sources("Chambers International Tax 2026 (United Kingdom); HMRC International Manual on dividend articles; GOV.UK policy paper on abolition of the notional dividend tax credit for non-UK residents (November 2025); Companies Act 2006 Part 23 on distributions; RBI FEMA 400/2022-RB Overseas Investment Regulations (regulation 9); site guides on foreign income, Schedule FA, ODI and POEM.")),
    ],
    faqs=[("Does the UK deduct tax on dividends paid to an Indian resident?", "No. The UK does not withhold tax on dividends; the UK tax on the profits has been collected as corporation tax."),
          ("Do non-residents pay UK tax on UK dividends?", "Generally there is no further UK tax for most non-residents; a November 2025 change abolishing the notional tax credit mainly affects non-residents who also have UK rental or partnership income."),
          ("Is a UK dividend taxable in India?", "Yes, for a resident and ordinarily resident shareholder; foreign tax credit is available only for foreign tax actually paid."),
          ("Do I need to report UK shares in my Indian return?", "Yes - the shares go in Schedule FA and the dividend in the foreign income schedules."),
          ("Do I have to bring the dividend to India?", "Under the overseas investment rules, dividends due from the foreign company must be realised and repatriated within the prescribed time."),
          ("What should I send to start?", "WhatsApp +91 78018 87130 or email info@bharatquantumprospera.com with profits, shareholders and ODI details. Or book a call directly.")],
    related=[(P["comp"], "UK Ltd accounts and corporation tax"),
             (P["dtaa"], "India-UK tax treaty"),
             (P["fa"], "Schedule FA foreign asset reporting"),
             (P["form"], "UK company formation from India")],
    cta_h="Taking profits out of your UK company?", cta_b=C,
    keywords="uk dividend tax for non residents, uk dividend withholding tax non resident, do non residents pay tax on uk dividends, uk ltd dividend to indian shareholder, uk dividend taxable in india, non resident dividend tax credit abolished, schedule fa uk shares, odi dividend repatriation, uk company profits to india, india uk dtaa dividends",
    desc="UK dividends to Indian-resident shareholders (2026): no UK withholding tax; notional tax credit for non-residents abolished (Nov 2025 paper), mainly affecting those with UK rental or partnership income; taxable in India with credit only for tax paid; Schedule FA; repatriate under ODI rules.",
    howto={"name": "How to take UK company profits to India", "description": "Check, decide, report, repatriate.", "steps": [
        {"name": "Check", "text": "Confirm distributable profits in the latest UK accounts."},
        {"name": "Decide", "text": "Choose salary, dividend or a mix after modelling UK and Indian tax."},
        {"name": "Report", "text": "Report the dividend and UK shares in the Indian return, including Schedule FA."},
        {"name": "Repatriate", "text": "Bring the dividend to India within the ODI time limits and file ODI reports."}]})]

for p in PAGES:
    html = page(slug=p["slug"], title=p["title"], description=p["desc"], keywords=p["keywords"], hero_kicker=p["kicker"],
                hero_title_html=f'{p["title"]}, <em>{p["em"]}</em>', hero_lead=p["lead"], sections=p["sections"], faqs=p["faqs"],
                related=[(h, "Related", t) for h, t in p["related"]], cta_headline=p["cta_h"], cta_body=p["cta_b"], howto=p["howto"])
    write_page(p["slug"], html)
print("Batch ZZB complete")
