# -*- coding: utf-8 -*-
"""Batch ZB2 (8 Dec 2026): US tax filing extensions for Americans abroad (including US citizens and green card holders in India) and
Form 1040-NR due dates for nonresident aliens - automatic 2-month extension to June 15 with a statement (Treas. Reg. 1.6081-5(a)),
interest from April 15, Form 4868 to October 15, (December 15 letter extension for citizens omitted - not confirmed by 2 sources), Form 2350 to
meet the foreign earned income exclusion tests, Form 1040-NR April 15 (wages subject to withholding) vs June 15 (no such wages), Form 4868
to October 15 / December 15 for 1040-NR, FBAR automatic extension to October 15. Tax year 2026 dates: 15 April 2027 (Thursday), 15 June
2027 (Tuesday), 15 October 2027 (Friday), 15 December 2027 (Wednesday).
Priority sweep ac419 (8 Dec) found 'us tax extension for expats' and 'form 1040 nr extended due date' (0.50) in all 7 markets; no
dedicated page exists (Glob 4868 / june-15 / expat extension returned nothing). User priority: US taxation, NRI tax.
Sourced: IRS 'U.S. citizens and resident aliens abroad - Automatic 2-month extension of time to file' (statement under Treas. Reg.
1.6081-5(a); no Form 4868 needed); IRS newsroom 'U.S. taxpayers living, working abroad must file ... by June 16' (Form 4868 to October 15;
interest on payments after April 15; FBAR automatic extension to October 15); IRS Taxation of nonresident aliens and Form 1040-NR
instructions via TaxBandits / Greenback / Drake (April 15 with withheld wages, otherwise 15th day of 6th month; Form 4868 line 9 for
June filers, extended to December 15); IRS Form 4868 instructions and Publication 54 (out-of-the-country box; Form 2350). No fees."""
import advisory_lib as A
from advisory_lib import ul, table, call_box, sources
from build_lib import page, write_page

A.UPDATED = "Last updated: 8 December 2026."
SLUG = "us-tax-extension-for-expats-2026-june-15-automatic-2-month-form-4868-october-15-december-15-form-2350-form-1040-nr-due-date-extended-indians-nris"

P = {
    "uscit": "us-citizen-living-in-india-taxes-2026-file-in-both-countries-feie-132900-foreign-tax-credit-fbar-fatca-pfic-schedule-fa-rnor.html",
    "nra": "who-is-a-nonresident-alien-for-us-tax-purposes-2026-substantial-presence-test-183-days-green-card-test-f1-j1-exempt-form-8843-8840-dual-status-1040-nr-indians.html",
    "f1": "f1-student-india-us-tax-treaty-article-21-standard-deduction-form-8843-fica-indian-tax-2026.html",
    "x": "form-1040-x-amended-tax-return-2026-instructions-where-to-mail-from-india-e-file-wheres-my-amended-return-deadline-1040-nr-amend-f1-h1b-indians.html",
    "fbar": "how-to-file-fbar.html",
    "pay": "how-to-pay-us-taxes-from-india.html",
    "f1116": "form-1116-foreign-tax-credit-for-indian-taxes-2026-who-must-file-300-600-election-passive-vs-general-india-april-march-year-mismatch-accrual-carryover-us-citizens-green-card.html",
    "dual": "ca-for-nri-us-citizen-dual-tax-india-us-coordinated.html",
}
def L(k, t):
    return f'<a href="{P[k]}">{t}</a>'

C = ("WhatsApp +91 78018 87130 or email info@bharatquantumprospera.com with your US status (citizen, green card, visa), where you lived "
     "and worked during the year, your US and Indian income, and any tax you expect to owe. Or book a call directly.")
PAGES = [dict(
    slug=SLUG,
    title="US Tax Extension for Expats (2026): June 15, Form 4868 to October 15, December 15 and Form 1040-NR Due Dates",
    em="extensions give more time to file, not to pay - interest still starts in April.",
    kicker="/ US citizens and green card holders abroad, NRIs and nonresident aliens &middot; US taxation &middot; Updated 2026-12-08",
    lead=("<strong>US citizens and resident aliens whose home and main place of work are outside the United States on the April due date - including those living in India - get an automatic 2-month extension to file, to June 15, by attaching a statement to the return; no Form 4868 is needed for that. "
          "Interest still runs on any tax unpaid after April 15. Filing Form 4868 extends the filing date to October 15; Form 2350 gives more time when you are waiting to meet the foreign earned income exclusion tests. "
          "Nonresident aliens filing Form 1040-NR are due by April 15 if they had US wages subject to withholding, and otherwise by June 15; Form 4868 extends these to October 15 or December 15 respectively. "
          "For tax year 2026 the dates are 15 April 2027, 15 June 2027, 15 October 2027 and 15 December 2027. The FBAR is due on 15 April with an automatic extension to 15 October. "
          "CA Durgesh Chavda's team files US returns and extensions for Indians and US persons living in India, and lines them up with the Indian return.</strong>"),
    sections=[
        ("/ Which deadline applies to you", "Extensions by situation, tax year 2026.",
         table(["Situation", "Original due date", "Extension", "Notes"], [
             ["US citizen / green card holder living and working abroad", "15 April 2027, automatically 15 June 2027 with a statement", "Form 4868 to 15 October 2027 (tick the out-of-the-country box)", "Interest from 15 April on unpaid tax"],
             ["Waiting to qualify for the foreign earned income exclusion", "As above", "Form 2350 (time to meet the bona fide residence or physical presence test)", "Use when the qualifying period ends after the due date"],
             ["Form 1040-NR with US wages subject to withholding", "15 April 2027", "Form 4868 to 15 October 2027", "Common for H-1B and L-1 workers who left the US"],
             ["Form 1040-NR without such wages", "15 June 2027", "Form 4868 (tick line 9) to 15 December 2027", "Rental, interest or other US-source income"],
             ["FBAR (FinCEN 114)", "15 April 2027", "Automatic to 15 October 2027", "No request needed - see " + L("fbar", "how to file FBAR")]])
         + ul("<strong>The statement:</strong> for the June 15 extension, attach a statement saying you qualify under Treasury Regulation 1.6081-5(a) - living outside the US and Puerto Rico with your main place of business or post of duty outside them (or military service abroad).",
              "<strong>Payment:</strong> no extension delays payment. Estimate and pay by 15 April to limit interest and late-payment penalties - see " + L("pay", "how to pay US taxes from India") + ".",
              "<strong>Residency first:</strong> whether you file Form 1040 or 1040-NR depends on your residency status - see " + L("nra", "who is a nonresident alien") + ".")),
        ("/ Practical points for Indians and US persons in India", "Where extensions help and where they do not.",
         ul("<strong>India's tax year ends 31 March</strong> and Indian returns are usually filed months later; the June or October US date often allows Indian figures to be final before claiming credit - see " + L("f1116", "Form 1116 foreign tax credit for Indian taxes") + ".",
            "<strong>Students and trainees:</strong> F-1 and J-1 nonresidents with no wages still file Form 8843 and, where needed, Form 1040-NR - see " + L("f1", "F-1 student US tax") + ".",
            "<strong>US citizens living in India:</strong> combine the extension with the foreign earned income exclusion or foreign tax credit decision - see " + L("uscit", "US citizen living in India taxes") + ".",
            "<strong>Filed already and found an error?</strong> Use Form 1040-X rather than a new return - see " + L("x", "Form 1040-X amended return") + ".",
            "<strong>State returns</strong> have their own extension rules; check the state where you last lived or still have income.")
         + call_box("US tax extension and filing from abroad", ["Which due date and extension apply", "Estimating tax to pay by 15 April", "1040 vs 1040-NR and residency status", "FEIE, Form 2350 and foreign tax credit", "Coordinating with the Indian return"],
                    "US status and travel dates, W-2 / 1099s, Indian income details, last year US return.")
         + sources("IRS - U.S. citizens and resident aliens abroad, automatic 2-month extension of time to file (statement under Treas. Reg. 1.6081-5(a); no Form 4868 needed); IRS newsroom - U.S. taxpayers living and working abroad must file by the June deadline (Form 4868 to October 15; interest on payments after April 15; FBAR automatic extension to October 15); IRS Taxation of nonresident aliens and Instructions for Form 1040-NR and Form 4868 as summarised by TaxBandits, Greenback and Drake (April 15 with withheld wages, otherwise June 15; extended to October 15 or December 15); IRS Form 4868 instructions and Publication 54 (out-of-the-country box; Form 2350).")),
    ],
    faqs=[
        ("Do US citizens living abroad get an automatic tax extension?", "Yes. If your home and main place of work are outside the US and Puerto Rico on the April due date, you get an automatic 2-month extension to June 15 by attaching a statement to your return. Interest still runs from April 15 on unpaid tax."),
        ("How do I extend beyond June 15?", "File Form 4868 by June 15 and tick the out-of-the-country box to extend to October 15. Interest still runs from April 15. IRS Publication 54 has the full rules."),
        ("What is the Form 1040-NR due date?", "April 15 if you received US wages subject to withholding; otherwise June 15. For tax year 2026 that is 15 April 2027 or 15 June 2027."),
        ("What is the extended due date for Form 1040-NR?", "With Form 4868 filed by the original due date, 15 October for April filers and 15 December for June filers."),
        ("Does an extension give me more time to pay?", "No. Extensions cover filing only. Pay the estimated tax by April 15 to limit interest and late-payment penalties."),
        ("How do I start?", C),
    ],
    related=[(P["uscit"], "US citizen living in India taxes"), (P["nra"], "Who is a nonresident alien"), (P["fbar"], "How to file FBAR"), (P["dual"], "CA for US citizen NRIs")],
    cta_h="File on time from India - with the right extension",
    cta_b="CA Durgesh Chavda's team works out your due date, files the extension and return, and keeps the Indian side consistent.",
    keywords="us tax extension for expats, june 15 deadline americans abroad, form 4868 october 15, form 2350, form 1040 nr due date, form 1040 nr extended due date, us tax deadline living in india, ca durgesh chavda",
    desc="US tax extension for expats 2026: automatic June 15 for Americans abroad, Form 4868 to October 15, Form 2350, and Form 1040-NR due dates (April 15 or June 15) with extended dates - tax year 2026 dates included.",
    howto={"name": "How to extend a US tax return when living outside the US", "description": "Identify, estimate, extend, file.", "steps": [
        {"name": "Identify your due date", "text": "Confirm Form 1040 or 1040-NR and whether you qualify for the automatic June 15 extension or a 1040-NR June 15 due date."},
        {"name": "Estimate and pay", "text": "Estimate the tax due and pay by April 15 to limit interest and late-payment penalties."},
        {"name": "Extend", "text": "File Form 4868 by the original or June 15 due date, or Form 2350 if waiting to meet the FEIE tests."},
        {"name": "File", "text": "File the return with the June 15 statement where relevant, and the FBAR by October 15 at the latest."}]},
)]

for p in PAGES:
    html = page(slug=p["slug"], title=p["title"], description=p["desc"], keywords=p["keywords"], hero_kicker=p["kicker"],
                hero_title_html=f'{p["title"]}, <em>{p["em"]}</em>', hero_lead=p["lead"], sections=p["sections"], faqs=p["faqs"],
                related=[(h, "Related", t) for h, t in p["related"]], cta_headline=p["cta_h"], cta_body=p["cta_b"], howto=p["howto"])
    write_page(p["slug"], html)
print("Batch ZB2 complete")
