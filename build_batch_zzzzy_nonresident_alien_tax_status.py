# -*- coding: utf-8 -*-
"""Batch ZZZZY (8 Dec 2026): Who is a nonresident alien for US tax purposes - green card test, substantial presence test (31 days and
183 weighted days), exempt individuals (F / J / M / Q students, J / Q teachers and trainees) and Form 8843, closer connection exception and
Form 8840, dual-status years, and what a nonresident alien files (Form 1040-NR) - for Indians on F-1, J-1, H-1B, L-1 and business visits.
Priority sweep ac415 (8 Dec) found 'who is a nonresident alien for tax purposes' (coverage 0.40) and 'cpa for non resident aliens' (0.50)
in all 7 markets; site has F-1, H-1B, ITIN and green card pages but no dedicated residency-status page (user priority: US taxation).
Sourced: IRS Substantial presence test page (31 days current year; 183 days counting all current-year days, one-third of prior-year days
and one-sixth of days two years before; exempt individuals' days not counted; closer connection exception under IRC 7701(b)(1)(B));
IRS Form 8843 and instructions (must file to exclude days; attach to Form 1040-NR); IRS Form 8840 (closer connection statement); IRS Tax
Topic 851 (green card test; dual-status year when status changes); Vanderbilt and university international offices (F, J, M, Q students
exempt for five calendar years; J / Q teachers and trainees two years - IRS look-back details in Publication 519, not restated). No fees."""
import advisory_lib as A
from advisory_lib import ul, table, call_box, sources
from build_lib import page, write_page

A.UPDATED = "Last updated: 8 December 2026."
SLUG = "who-is-a-nonresident-alien-for-us-tax-purposes-2026-substantial-presence-test-183-days-green-card-test-f1-j1-exempt-form-8843-8840-dual-status-1040-nr-indians"

P = {
    "f1": "f1-student-india-us-tax-treaty-article-21-standard-deduction-form-8843-fica-indian-tax-2026.html",
    "h1b": "h1b-holders-returning-to-india-tax-rnor-401k-2026.html",
    "itin": "itin-for-non-residents-indian-founders-2026-form-w-7-who-needs-it-1040-nr-treaty-claims-spouse-certifying-acceptance-agent-ein-without-itin.html",
    "gc": "us-green-card-holder-india-tax-complete-2026.html",
    "fica": "social-security-tax-refund-for-h1b-leaving-usa-india-2026-fica-no-totalization-agreement-40-credits-form-843-8316-f1-opt-wrongly-withheld.html",
    "state": "do-nonresidents-pay-us-state-income-tax-2026-nri-h1b-leaving-mid-year-us-rental-property-llc-owner-nonresident-part-year-state-return-treaty-not-honored.html",
    "fbar": "how-to-file-fbar.html",
    "5071": "irs-letter-5071c-identity-verification-for-nris-and-h1b-returnees-2026-cp5071-4883c-5747c-5447c-verify-from-india-what-to-keep-ready-did-not-file.html",
}
def L(k, t):
    return f'<a href="{P[k]}">{t}</a>'

C = ("WhatsApp +91 78018 87130 or email info@bharatquantumprospera.com with your visa type and dates, days in the US for this year and the two "
     "years before, US and Indian income, and any Form 8843 or 1040-NR filed earlier. Or book a call directly.")
PAGES = [dict(
    slug=SLUG,
    title="Who Is a Nonresident Alien for US Tax Purposes (2026): Substantial Presence Test, Green Card Test and Exempt Visas",
    em="your visa does not decide your tax status - the day count and the green card do.",
    kicker="/ Indians on F-1, J-1, H-1B, L-1 and business visits &middot; US taxation &middot; Updated 2026-12-08",
    lead=("<strong>A nonresident alien, for US tax purposes, is a person who is not a US citizen and does not meet either the green card test or the substantial presence test for the year. "
          "You meet the green card test if you were a lawful permanent resident at any time in the calendar year. You meet the substantial presence test if you were physically in the US on at least 31 days in the current year and at least 183 days over three years, counting all days this year, one-third of last year's days and one-sixth of the days in the year before that. "
          "Days do not count while you are an exempt individual - most F, J, M and Q students for up to five calendar years and J or Q teachers and trainees for a shorter period - but only if you file Form 8843. Someone who meets the day count may still be treated as a nonresident under the closer connection exception by filing Form 8840. A nonresident alien generally files Form 1040-NR on US-source income, and a year in which status changes is usually a dual-status year. "
          "CA Durgesh Chavda's team works out US residency status for Indians on student, work and business visits and prepares the US and Indian returns that follow.</strong>"),
    sections=[
        ("/ The tests at a glance", "How the IRS decides resident or nonresident.",
         table(["Test or rule", "What it says", "Effect"], [
             ["Green card test", "Lawful permanent resident at any time in the calendar year", "Resident alien for that year"],
             ["Substantial presence test", "31 days this year, and 183 days using all days this year + 1/3 last year + 1/6 the year before", "Resident alien unless an exception applies"],
             ["Exempt individual", "Days as an F, J, M or Q student, a J or Q teacher or trainee, or certain government-related persons", "Days not counted - file Form 8843"],
             ["Closer connection exception", "Meets the day count but has a tax home in, and closer connection to, a foreign country (conditions in Publication 519)", "Treated as nonresident - file Form 8840"],
             ["Dual-status year", "Status changes during the year (arrival or departure)", "Part-year resident and part-year nonresident rules"],
             ["Nonresident alien", "Neither test met", "Form 1040-NR on US-source and effectively connected income"]])
         + ul("<strong>Worked example:</strong> 120 days in the US this year, 120 last year and 120 the year before gives 120 + 40 + 20 = 180 days - under 183, so the substantial presence test is not met.",
              "<strong>Form 8843 is the condition, not a formality:</strong> without it, exempt-individual days cannot be excluded - see " + L("f1", "F-1 student tax and the India-US treaty") + ".",
              "<strong>Teacher and trainee limits</strong> include look-back rules on earlier exempt years - check Publication 519 before relying on the exemption.")),
        ("/ What it means for Indians in the US", "Visas, returns and the India side.",
         ul("<strong>F-1 and J-1 students:</strong> usually nonresident aliens in the early years, filing Form 8843 and, with US income, Form 1040-NR; students are generally exempt from FICA while nonresident - see " + L("fica", "Social Security tax refunds for H-1B and F-1") + ".",
            "<strong>H-1B and L-1 workers:</strong> usually meet the substantial presence test in the first full year; the arrival or departure year is often dual-status - see " + L("h1b", "H-1B holders returning to India") + ".",
            "<strong>Green card holders:</strong> residents under the green card test while it is held, even when living in India - see " + L("gc", "US green card holder India tax") + ".",
            "<strong>Business visitors and founders:</strong> frequent trips can add up; count days for each of the three years before assuming nonresident status. Need a tax number to file? See " + L("itin", "ITIN for non-residents") + ".",
            "<strong>Residents report worldwide income</strong> and foreign accounts - see " + L("fbar", "how to file FBAR") + "; state residency is a separate question - see " + L("state", "state income tax for nonresidents") + ".",
            "<strong>India side:</strong> Indian residential status is decided separately under the Income-tax Act 2025, and a tax treaty may matter where both countries treat you as resident.")
         + call_box("US residency status and nonresident returns", ["Green card and substantial presence check",
                                                                 "Form 8843 and Form 8840",
                                                                 "Form 1040-NR and dual-status returns",
                                                                 "India-US treaty positions",
                                                                 "Indian return and foreign tax credit"],
                    "Visa history, day counts, income.")
         + sources("IRS, Substantial presence test; IRS Tax Topic 851, Resident and nonresident aliens; IRS Form 8843 and instructions; IRS Form 8840; IRS Publication 519, US Tax Guide for Aliens; Vanderbilt University and other university international tax offices on student and teacher exempt periods.")),
    ],
    faqs=[("Who is a nonresident alien for US tax purposes?", "A person who is not a US citizen and meets neither the green card test nor the substantial presence test for the year."),
          ("How is the substantial presence test calculated?", "You need at least 31 days in the US this year and 183 days over three years, counting all days this year, one-third of last year's days and one-sixth of the days two years ago."),
          ("Are F-1 students nonresident aliens?", "Usually yes in the early years. F, J, M and Q students are generally exempt individuals for up to five calendar years, so their days are not counted - provided they file Form 8843."),
          ("What is the closer connection exception?", "A way for someone who meets the day count to be treated as a nonresident, if they have a tax home in and a closer connection to a foreign country. It is claimed on Form 8840; Publication 519 sets the conditions."),
          ("What return does a nonresident alien file?", "Generally Form 1040-NR for US-source income and income effectively connected with a US business, with Form 8843 attached where days are excluded. A year when status changes is usually dual-status."),
          ("What should I send to start?", "WhatsApp +91 78018 87130 or email info@bharatquantumprospera.com with your visa history and US day counts for three years. Or book a call directly.")],
    related=[(P["f1"], "F-1 student US tax and Form 8843"),
             (P["h1b"], "H-1B holders returning to India"),
             (P["itin"], "ITIN for non-residents"),
             (P["gc"], "US green card holder India tax")],
    cta_h="Not sure if you are a US resident for tax?", cta_b=C,
    keywords="who is a nonresident alien for tax purposes, nonresident alien tax status, substantial presence test, substantial presence test calculator 183 days, green card test, exempt individual form 8843, f1 student nonresident alien, j1 nonresident alien tax, closer connection exception form 8840, dual status alien, form 1040-nr who must file, cpa for non resident aliens, h1b resident or nonresident tax, indian nonresident alien us tax",
    desc="Who is a nonresident alien for US tax purposes (2026): green card test, substantial presence test (31 days and 183 weighted days), exempt F, J, M and Q students and Form 8843, closer connection and Form 8840, dual-status years and Form 1040-NR for Indians on student, work and business visas.",
    howto={"name": "How to work out your US tax residency status", "description": "Check, count, exclude, file.", "steps": [
        {"name": "Check", "text": "If you held a green card at any time in the year, you are a resident alien for that year."},
        {"name": "Count", "text": "Count US days this year and the two years before and apply the 31-day and 183-day weighted test."},
        {"name": "Exclude", "text": "Exclude exempt-individual days (students, teachers, trainees) with Form 8843, or claim the closer connection exception on Form 8840."},
        {"name": "File", "text": "File Form 1040-NR as a nonresident, a resident return as a resident, or a dual-status return in a change year."}]})]

for p in PAGES:
    html = page(slug=p["slug"], title=p["title"], description=p["desc"], keywords=p["keywords"], hero_kicker=p["kicker"],
                hero_title_html=f'{p["title"]}, <em>{p["em"]}</em>', hero_lead=p["lead"], sections=p["sections"], faqs=p["faqs"],
                related=[(h, "Related", t) for h, t in p["related"]], cta_headline=p["cta_h"], cta_body=p["cta_b"], howto=p["howto"])
    write_page(p["slug"], html)
print("Batch ZZZZY complete")
