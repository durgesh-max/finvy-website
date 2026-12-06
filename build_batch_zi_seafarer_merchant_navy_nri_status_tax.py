# -*- coding: utf-8 -*-
"""Batch ZI (6 Dec 2026): NRI status and tax for seafarers / merchant navy - demand sweep ac367 (6 Dec, NRI verb seeds) found 'nri status for
merchant navy', 'nri requirements for seafarers' in all 7 markets; site mentions seafarers only on the NRI salary page.
Verified (2+ sources): residential status is decided separately for each tax year (April to March); for Indian citizens leaving India for
employment or as crew of an Indian ship the 182-day test is the practical test (Income Tax Department residence page; site residential status
pages); the period from the CDC sign-on date to the CDC sign-off date on an eligible voyage (to or from India, not coastal runs) is excluded
from days in India - Rule 126 of the 1962 Rules, now Rule 8 of the Income-tax Rules 2026 (Income Tax Department Rule 126 and Rule 8 pages;
TaxGuru; TaxClue; Patron Accounting) - new-Act section subsection NOT stated; CBDT Circular 13/2017 (11 April 2017, corrigendum 17/2017):
remuneration of a non-resident seafarer for services outside India on a foreign ship is not included in total income merely because it is
credited to an NRE account in India (TaxGuru; ITAT orders; PwC alert; TaxHeal); ITAT Jaipur reportedly held foreign-ship salary not taxable
where stay was under 182 days - not cited by name. Filing every year commonly advised (Upstox article) - stated as commonly advised.
Indian-ship salary and coastal voyages flagged for separate review, no rule stated. No fees."""
import advisory_lib as A
from advisory_lib import ul, table, call_box, sources
from build_lib import page, write_page

A.UPDATED = "Last updated: 6 December 2026."
SLUG = "nri-status-for-seafarers-merchant-navy-2026-182-day-rule-cdc-eligible-voyage-rule-8-salary-nre-account-not-taxable-itr"

P = {
    "calc": "residential-status-calculator-india-nri-rnor-section-6.html",
    "rnor": "rnor-status-india-how-many-years-conditions-729-days-9-of-10-years-returning-nri-tax-2026.html",
    "salary": "nri-salary-taxable-in-india-remote-work-indian-employer-tds-2026.html",
    "status": "nri-residential-status-rnor-india.html",
    "foreign": "foreign-income-tax-india-2026-taxable-for-residents-rnor-nri-schedule-fsi-fa-foreign-tax-credit.html",
}
def L(k, t):
    return f'<a href="{P[k]}">{t}</a>'

C = ("WhatsApp +91 78018 87130 or email info@bharatquantumprospera.com with your CDC sign-on and sign-off dates for the year, passport entry and exit "
     "stamps, the ship type (foreign or Indian) and voyages, where your salary is credited, and any Indian income such as interest or rent. Or book a call directly.")
PAGES = [dict(
    slug=SLUG,
    title="NRI Status for Seafarers and Merchant Navy (2026): the 182-Day Test, CDC Dates and Eligible Voyages under Rule 8, Salary in an NRE Account, and Filing Your Return",
    em="your CDC dates, not just your passport, decide whether your sea salary is taxed in India.",
    kicker="/ Merchant navy officers, ratings, cruise and offshore crew and their families &middot; NRI tax &middot; Updated 2026-12-06",
    lead=("<strong>A seafarer is a non-resident (NRI) for a tax year when the days spent in India stay below the 182-day threshold - and status is checked afresh for every April-March year. "
          "For crew on an eligible voyage (a voyage to or from India, not a coastal run), the days between the sign-on and sign-off dates in the Continuous Discharge Certificate (CDC) are excluded from days in India, under Rule 8 of the Income-tax Rules 2026 (formerly Rule 126). "
          "A non-resident seafarer's salary for work on a foreign ship outside India is not taxed in India merely because it is credited to an NRE account in India, as the CBDT clarified in Circular 13/2017. "
          "Fall short of the days, and the whole year's global salary can become taxable - so day-counting and documentation matter more than anything else.</strong>"),
    sections=[
        ("/ How NRI status works at sea", "As commonly applied.",
         table(["Point", "Position"], [
             ["Test period", "Each tax year, 1 April to 31 March, separately"],
             ["Practical test for Indian citizen crew", "Non-resident if days in India are below 182 in the year"],
             ["Days on an eligible voyage", "CDC sign-on to sign-off excluded from days in India (Rule 8, formerly Rule 126)"],
             ["Coastal voyages within India", "Not eligible voyages - those days generally count as days in India"],
             ["Contracts crossing 31 March", "Split between the two tax years"],
             ["Foreign-ship salary of a non-resident", "Not taxable merely because credited to an NRE account (CBDT Circular 13/2017)"],
             ["Indian income (NRO interest, rent, gains)", "Taxable in India even when non-resident"],
             ["Year with too many days in India", "Resident - global salary can be taxable, subject to RNOR rules"]])
         + ul("<strong>Count your days:</strong> use the " + L("calc", "residential status calculator") + " alongside CDC dates.",
              "<strong>Returning to shore jobs in India:</strong> see " + L("rnor", "RNOR status for returning NRIs") + ".",
              "<strong>Other NRI salary questions:</strong> see " + L("salary", "is NRI salary taxable in India") + ".")),
        ("/ Practical steps for seafarers", "Avoiding notices and refunds stuck.",
         ul("<strong>Keep records:</strong> CDC copies, passport stamps, contracts and the employer salary certificate for every year.",
            "<strong>Salary route:</strong> salary paid by a foreign employer for service outside India, credited to an NRE account, is the cleanest trail.",
            "<strong>File a return:</strong> many seafarers file every year, including NRI years, to document status and claim refunds of TDS on Indian income.",
            "<strong>Short years:</strong> if a long leave pushes you over the day threshold, plan the next contract dates early and check whether RNOR applies - see " + L("status", "NRI and RNOR status") + ".",
            "<strong>Indian ships and coastal work:</strong> salary for service on Indian ships or coastal runs needs a separate review before filing.",
            "<strong>Foreign income in resident years:</strong> see " + L("foreign", "how foreign income is taxed for residents") + ".")
         + call_box("seafarer tax", ["Day count with CDC and passport dates",
                                     "NRI or resident status for each year",
                                     "Income-tax return for seafarers",
                                     "Notice replies on NRE salary",
                                     "Refund of TDS on Indian income"],
                    "CDC dates, ship type, salary account.")
         + sources("Income Tax Department - residence in India page, Rule 126 of the Income-tax Rules 1962 and Rule 8 of the Income-tax Rules 2026 (crew of ships); CBDT Circular 13/2017 dated 11 April 2017 and corrigendum 17/2017; TaxGuru, TaxClue, Patron Accounting, TaxHeal and PwC commentary; ITAT orders applying the circular; site residential status guides.")),
    ],
    faqs=[("What is the NRI rule for seafarers?", "A seafarer is non-resident for a tax year if days in India are below 182; days between CDC sign-on and sign-off on an eligible voyage are excluded from days in India."),
          ("Is merchant navy salary taxable in India?", "For a non-resident, salary for service on a foreign ship outside India is not taxable in India merely because it is credited to an NRE account, per CBDT Circular 13/2017."),
          ("Which rule decides seafarer days from 2026?", "Rule 8 of the Income-tax Rules 2026, which replaced Rule 126 of the 1962 Rules, sets how the eligible voyage period is excluded."),
          ("Do coastal voyages count as days outside India?", "Generally no - coastal voyages within India are not eligible voyages, so those days count as days in India."),
          ("Should seafarers file an income-tax return every year?", "It is commonly advised, to document NRI status and claim refunds of tax deducted on Indian income."),
          ("What should I send to start?", "WhatsApp +91 78018 87130 or email info@bharatquantumprospera.com with CDC and passport dates and salary details. Or book a call directly.")],
    related=[(P["calc"], "Residential status calculator"),
             (P["salary"], "Is NRI salary taxable in India"),
             (P["status"], "NRI and RNOR residential status"),
             (P["rnor"], "RNOR status for returning NRIs")],
    cta_h="Seafarer with an NRI status question?", cta_b=C,
    keywords="nri status for seafarers, nri status merchant navy, seafarer 182 days rule, cdc days income tax, eligible voyage rule 8 income tax rules 2026, rule 126 seafarer, merchant navy salary taxable india, seafarer salary nre account circular 13/2017, seafarer itr filing, merchant navy income tax 2026",
    desc="NRI status for seafarers and merchant navy (2026): non-resident if days in India are below 182; CDC sign-on to sign-off on eligible voyages excluded (Rule 8, formerly 126); foreign-ship salary credited to NRE not taxable merely for that reason (Circular 13/2017).",
    howto={"name": "How a seafarer checks NRI status for a year", "description": "Collect, count, check, file.", "steps": [
        {"name": "Collect", "text": "Gather CDC entries, passport stamps and contracts for the April-March year."},
        {"name": "Count", "text": "Count days in India, excluding CDC sign-on to sign-off on eligible voyages."},
        {"name": "Check", "text": "Compare with the 182-day threshold and review any coastal or Indian-ship service."},
        {"name": "File", "text": "File the return showing the correct status and only Indian-source income if non-resident."}]})]

for p in PAGES:
    html = page(slug=p["slug"], title=p["title"], description=p["desc"], keywords=p["keywords"], hero_kicker=p["kicker"],
                hero_title_html=f'{p["title"]}, <em>{p["em"]}</em>', hero_lead=p["lead"], sections=p["sections"], faqs=p["faqs"],
                related=[(h, "Related", t) for h, t in p["related"]], cta_headline=p["cta_h"], cta_body=p["cta_b"], howto=p["howto"])
    write_page(p["slug"], html)
print("Batch ZI complete")
