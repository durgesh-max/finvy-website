# -*- coding: utf-8 -*-
"""Batch ZZZA (7 Dec 2026): UK corporation tax payment dates - normal 9 months and 1 day, quarterly instalment payments for large and very large
companies, associated companies, first-year relief - for Indian-owned UK companies - priority sweep ac392 (7 Dec) found 'uk corporate estimated tax
payment due dates' in all 7 markets (coverage 0.43); site UK CT page gives only the 9 months and 1 day rule (user priority: UK incorporation).
Verified / sourced: companies with taxable profits between GBP 1.5 million and GBP 20 million ('large') normally pay in 4 quarterly instalments for a
12-month period, 2 before the period ends (GOV.UK 'Pay Corporation Tax if you're a large company'); months 7, 10, 13 and 16 from the start of the
period - stated per GOV.UK guidance; 'very large' companies (over GBP 20 million) pay 4 months earlier for periods beginning on or after 1 April 2019,
i.e. months 3, 6, 9 and 12 (GOV.UK 'Corporation Tax: payments for very large companies'; CTM92800); thresholds are shared between associated
companies (stated generally); a company is protected from instalments in its first period of being large unless growth is very substantial
(Regulation 3; CTM92520), with a GBP 10 million limit referred to in HMRC manuals - sources describe its role differently, so stated as 'very
substantial profits' and attributed; other companies pay 9 months and 1 day after the period end and file CT600 within 12 months (site UK CT page);
interest on late or underpaid instalments (stated generally). No fees."""
import advisory_lib as A
from advisory_lib import ul, table, call_box, sources
from build_lib import page, write_page

A.UPDATED = "Last updated: 7 December 2026."
SLUG = "uk-corporation-tax-payment-due-dates-2026-9-months-1-day-quarterly-instalment-payments-large-very-large-companies-associated-companies-indian-owned"

P = {
    "comp": "uk-ltd-annual-accounts-corporation-tax-companies-house-compliance-for-indian-founders-2026-ct600-deadlines-19-25-percent-late-filing-penalties.html",
    "vatr": "uk-vat-returns-for-indian-owned-uk-companies-2026-deadline-1-month-7-days-making-tax-digital-late-submission-points-200-penalty.html",
    "div": "uk-dividends-to-indian-resident-shareholders-2026-no-uk-withholding-tax-non-resident-tax-credit-change-taxed-in-india-schedule-fa-odi-repatriation.html",
    "form": "uk-incorporation-indian-founder.html",
    "dormant": "how-to-file-dormant-company-accounts-with-companies-house-from-india-2026-aa02-eligibility-9-month-deadline-when-to-file-late-penalties-software-filing-2028.html",
    "dtaa": "india-uk-tax-treaty-dtaa.html",
}
def L(k, t):
    return f'<a href="{P[k]}">{t}</a>'

C = ("WhatsApp +91 78018 87130 or email info@bharatquantumprospera.com with the UK company's accounting period, expected taxable profits, the "
     "number of associated companies in the group (including the Indian parent), and last year's profits. Or book a call directly.")
PAGES = [dict(
    slug=SLUG,
    title="UK Corporation Tax Payment Due Dates (2026): 9 Months and 1 Day, Quarterly Instalment Payments for Large and Very Large Companies, Associated Companies and First-Year Relief - for Indian-Owned UK Companies",
    em="most UK companies pay nine months and a day after year end - profitable groups may have to pay before the year even ends.",
    kicker="/ Indian groups with UK subsidiaries, Indian founders of profitable UK companies &middot; UK incorporation and tax &middot; Updated 2026-12-07",
    lead=("<strong>Most UK companies pay corporation tax 9 months and 1 day after the end of their accounting period and file the CT600 return within 12 months. Larger companies pay earlier, in quarterly instalments. "
          "A 'large' company - taxable profits between GBP 1.5 million and GBP 20 million - normally pays four instalments for a 12-month period, two of them before the period ends (in months 7, 10, 13 and 16 from the start of the period). A 'very large' company - over GBP 20 million - pays four months earlier, in months 3, 6, 9 and 12. "
          "The thresholds are shared between associated companies, so a UK subsidiary of an Indian group can cross them sooner than its own profits suggest. A company is generally protected from instalments in the first period it becomes large, unless its profits are very substantial; late or underpaid instalments attract interest. "
          "CA Durgesh Chavda's team forecasts profits, counts associated companies and schedules UK tax payments alongside the accounts and CT600.</strong>"),
    sections=[
        ("/ Payment dates at a glance", "For 12-month accounting periods, as described by GOV.UK and HMRC.",
         table(["Company", "Taxable profits", "When tax is paid"], [
             ["Most companies", "Up to GBP 1.5 million", "9 months and 1 day after the period ends"],
             ["Large", "GBP 1.5 million to GBP 20 million", "4 instalments: months 7, 10, 13 and 16 from period start"],
             ["Very large", "Over GBP 20 million", "4 instalments: months 3, 6, 9 and 12 from period start"]])
         + ul("<strong>Thresholds are shared:</strong> divide the limits between associated companies, including group companies outside the UK.",
              "<strong>First year of being large:</strong> generally no instalments, unless profits are very substantial - check HMRC guidance.",
              "<strong>Return deadline:</strong> the CT600 is still due 12 months after the period end - see " + L("comp", "UK Ltd accounts and corporation tax") + ".")),
        ("/ Practical points for Indian-owned UK companies", "Plan cash before the year end.",
         ul("<strong>Count the group:</strong> an Indian parent and its other subsidiaries can be associated companies and reduce the UK thresholds.",
            "<strong>Forecast early:</strong> large-company instalments start in month 7 - the first two fall before the accounts are closed.",
            "<strong>Shorter periods:</strong> thresholds and instalment timing change for accounting periods shorter than 12 months.",
            "<strong>Other UK filings:</strong> VAT runs separately - see " + L("vatr", "UK VAT returns") + ".",
            "<strong>Profits to India:</strong> dividends after tax - see " + L("div", "UK dividends to Indian shareholders") + " and the " + L("dtaa", "India-UK tax treaty") + ".",
            "<strong>Not trading:</strong> see " + L("dormant", "filing dormant company accounts") + ".")
         + call_box("UK corporation tax planning", ["Profit forecasts and instalment schedules",
                                                     "Associated company analysis",
                                                     "CT600 and statutory accounts",
                                                     "Interest and penalty prevention",
                                                     "Dividend planning to India"],
                    "Period, profits, group, last year.")
         + sources("GOV.UK - Pay Corporation Tax if you are a large company; GOV.UK - Corporation Tax payments for very large companies; HMRC Company Taxation Manual CTM92520 and CTM92800 and Corporation Tax (Instalment Payments) Regulations 1998; site guide on UK Ltd accounts and corporation tax.")),
    ],
    faqs=[("When is UK corporation tax due?", "For most companies, 9 months and 1 day after the end of the accounting period; large and very large companies pay in quarterly instalments."),
          ("What is a large company for corporation tax instalments?", "One with taxable profits between GBP 1.5 million and GBP 20 million, with the limits shared between associated companies."),
          ("When are quarterly instalments due?", "For a 12-month period, large companies pay in months 7, 10, 13 and 16 from the start of the period; very large companies in months 3, 6, 9 and 12."),
          ("Does an Indian parent affect the UK thresholds?", "It can - associated companies share the thresholds, so group companies outside the UK can reduce the limit for the UK subsidiary."),
          ("Is there relief in the first year of being large?", "Generally yes - instalments are not required for the first period a company is large, unless its profits are very substantial."),
          ("What should I send to start?", "WhatsApp +91 78018 87130 or email info@bharatquantumprospera.com with the accounting period, profit forecast and group structure. Or book a call directly.")],
    related=[(P["comp"], "UK Ltd accounts and corporation tax"),
             (P["vatr"], "UK VAT returns"),
             (P["div"], "UK dividends to Indian shareholders"),
             (P["form"], "UK company formation from India")],
    cta_h="Planning UK corporation tax payments?", cta_b=C,
    keywords="uk corporate estimated tax payment due dates, uk corporation tax payment deadline, corporation tax quarterly instalment payments, large company corporation tax instalments, very large company instalments uk, corporation tax 9 months and 1 day, associated companies corporation tax threshold, quarterly instalment months 7 10 13 16, uk subsidiary indian parent corporation tax, ct600 deadline",
    desc="UK corporation tax payment due dates (2026): 9 months and 1 day for most companies; quarterly instalments for large companies (GBP 1.5m to 20m: months 7, 10, 13, 16) and very large companies (over GBP 20m: months 3, 6, 9, 12); associated companies share thresholds; first-year relief.",
    howto={"name": "How an Indian-owned UK company plans corporation tax payments", "description": "Count, forecast, schedule, pay.", "steps": [
        {"name": "Count", "text": "Count associated companies across the group, including the Indian parent."},
        {"name": "Forecast", "text": "Forecast taxable profits for the period and compare with the shared thresholds."},
        {"name": "Schedule", "text": "Set the payment dates - 9 months and 1 day, or quarterly instalments."},
        {"name": "Pay", "text": "Pay on time, adjust instalments as forecasts change, and file the CT600 within 12 months."}]})]

for p in PAGES:
    html = page(slug=p["slug"], title=p["title"], description=p["desc"], keywords=p["keywords"], hero_kicker=p["kicker"],
                hero_title_html=f'{p["title"]}, <em>{p["em"]}</em>', hero_lead=p["lead"], sections=p["sections"], faqs=p["faqs"],
                related=[(h, "Related", t) for h, t in p["related"]], cta_headline=p["cta_h"], cta_body=p["cta_b"], howto=p["howto"])
    write_page(p["slug"], html)
print("Batch ZZZA complete")
