# -*- coding: utf-8 -*-
"""Batch YE (6 Dec 2026): Roth IRA taxability in India - demand sweep ac348 (6 Dec) found 'roth ira taxability in india' and '401k india
taxation' in all 7 markets; site had a Form 40 (old Form 10-EE) page for 401(k) / IRA / UK pension / RRSP / super but nothing on Roth IRAs.
Verified: deferral relief for retirement accounts in notified countries (old section 89A + Rule 21AAA, Form 10-EE; now section 158 of the
Income-tax Act 2025, rule 74, Form 40 per site page and official FAQ) taxes the income in India when it is taxed abroad on withdrawal; account
must have been opened while non-resident (Rule 21AAA; EY; Taxmann; ClearTax); whether a Roth IRA qualifies is UNSETTLED - strict view: qualified
Roth withdrawals are never taxed in the US so the trigger never arrives and annual growth may be taxed in India on accrual once resident and
ordinarily resident; broader view: some CAs claim the relief for Roth accounts on the purpose of the provision (getbelong; toolisky; TaxTMI
forum) - both attributed, no position taken. NRI / RNOR years: foreign income not taxed in India (site pages). US: qualified Roth
distributions tax-free (IRS - generally after age 59 and a half and five years). Schedule FA reporting every year as resident (site pages).
No fees."""
import advisory_lib as A
from advisory_lib import ul, table, call_box, sources
from build_lib import page, write_page

A.UPDATED = "Last updated: 6 December 2026."
SLUG = "roth-ira-taxability-in-india-returning-nri-resident-rnor-form-40-10ee-section-158-89a-accrual-vs-withdrawal-schedule-fa-2026"

P = {
    "form40": "form-40-foreign-retirement-account-401k-ira-uk-pension-rrsp-super-defer-tax-india.html",
    "h1b": "h1b-holders-returning-to-india-tax-rnor-401k-2026.html",
    "foreign": "foreign-income-tax-india-2026-taxable-for-residents-rnor-nri-schedule-fsi-fa-foreign-tax-credit.html",
    "rnor": "nri-residential-status-rnor-india.html",
}
def L(k, t):
    return f'<a href="{P[k]}">{t}</a>'

C = ("WhatsApp +91 78018 87130 or email info@bharatquantumprospera.com with when you moved to India, the accounts you hold (Roth IRA, traditional "
     "IRA, 401(k)), when each was opened and your plans to withdraw. Or book a call directly.")
PAGES = [dict(
    slug=SLUG,
    title="Roth IRA Taxability in India (2026): NRI and RNOR Years, the Form 40 Relief Question, Accrual vs Withdrawal, and Schedule FA for Returning Residents",
    em="tax-free in the US does not automatically mean tax-free in India - and the rules are not settled.",
    kicker="/ Returning NRIs and Indian residents with US retirement accounts &middot; Cross-border tax &middot; Updated 2026-12-06",
    lead=("<strong>While you are a non-resident or RNOR, income earned inside a US Roth IRA is foreign income and is not taxed in India. "
          "Once you become resident and ordinarily resident, India taxes global income - and a Roth IRA is where the rules get unclear. "
          "India's deferral relief for foreign retirement accounts (Form 40 under the Income-tax Act 2025, formerly Form 10-EE under section 89A) taxes the income in India when it is taxed abroad on withdrawal; qualified Roth withdrawals are never taxed in the US, so one view is the relief does not fit and annual growth may be taxed in India as it accrues, while another view is that the relief should still apply. "
          "There is no official ruling on Roth accounts yet, so the position you take, the paperwork and the yearly Schedule FA reporting need care.</strong>"),
    sections=[
        ("/ How a Roth IRA is treated at each stage", "As commonly described - the resident stage is unsettled.",
         table(["Stage", "India", "US"], [
             ["NRI years", "Not taxed in India - foreign income of a non-resident", "Qualified withdrawals tax-free"],
             ["RNOR years after return", "Foreign income generally not taxed in India", "Qualified withdrawals tax-free"],
             ["Resident and ordinarily resident - strict view", "Annual growth may be taxed in India as it accrues", "Tax-free if qualified"],
             ["Resident and ordinarily resident - broader view", "Some CAs claim Form 40 deferral relief", "Tax-free if qualified"],
             ["Reporting while resident", "Schedule FA every year, whatever the tax position", "-"],
             ["Account opened after becoming resident", "Outside the deferral relief", "-"]])
         + ul("<strong>401(k), traditional IRA, UK pension, RRSP, super:</strong> see " + L("form40", "Form 40 relief for foreign retirement accounts") + ".",
              "<strong>Working out your status:</strong> see " + L("rnor", "NRI, RNOR and resident status") + ".",
              "<strong>Moving back from the US:</strong> see " + L("h1b", "H-1B holders returning to India") + ".")),
        ("/ What to do about it", "Practical steps.",
         ul("<strong>Use the RNOR window:</strong> plan conversions, withdrawals and rebalancing before you become resident and ordinarily resident.",
            "<strong>Decide the position early:</strong> strict accrual taxation or a Form 40 claim - each needs consistent treatment year after year.",
            "<strong>Keep statements:</strong> year-end values and income inside the account support either approach.",
            "<strong>Report in Schedule FA:</strong> every year you are resident - see " + L("foreign", "foreign income and Schedule FA") + ".",
            "<strong>Claim foreign tax credit:</strong> where any US tax arises on a non-qualified withdrawal.",
            "<strong>Get advice in writing:</strong> the Roth position is unsettled, so document the reasoning.")
         + call_box("US retirement accounts in India", ["Residential status and RNOR planning",
                                                         "Roth IRA position and Form 40 review",
                                                         "Schedule FA and foreign income reporting",
                                                         "Foreign tax credit",
                                                         "Coordination with your US preparer"],
                    "Move date, accounts held, withdrawal plans.")
         + sources("Income-tax Act 2025 section 158 and Income-tax Rules 2026 rule 74 / Form 40 (official FAQ); earlier section 89A, Rule 21AAA and Form 10-EE; EY and Taxmann on Rule 21AAA; ClearTax; Bajaj Finserv; getbelong; TaxTMI forum; US IRS rules on qualified Roth IRA distributions.")),
    ],
    faqs=[("Is a Roth IRA taxable in India?", "Not while you are an NRI or RNOR. Once you are resident and ordinarily resident the position is unsettled - one view taxes the annual growth on accrual, another applies the Form 40 deferral relief."),
          ("Can I use Form 40 (old Form 10-EE) for a Roth IRA?", "Some CAs claim it; the strict view is that the relief does not fit because qualified Roth withdrawals are never taxed in the US. There is no official ruling yet."),
          ("Are Roth IRA withdrawals tax-free in the US?", "Qualified withdrawals - generally after age 59 and a half and once the account is five years old - are tax-free in the US."),
          ("Do I need to report my Roth IRA in India?", "Yes - in Schedule FA of your return every year you are resident, whatever the tax position."),
          ("Does the relief cover a Roth IRA opened after moving to India?", "No - the deferral relief covers accounts opened while you were a non-resident."),
          ("What should I send to start?", "WhatsApp +91 78018 87130 or email info@bharatquantumprospera.com with your move date and accounts. Or book a call directly.")],
    related=[(P["form40"], "Form 40 relief for foreign retirement accounts"),
             (P["h1b"], "H-1B holders returning to India"),
             (P["foreign"], "Foreign income and Schedule FA"),
             (P["rnor"], "NRI, RNOR and resident status")],
    cta_h="Moved back to India with a Roth IRA?", cta_b=C,
    keywords="roth ira taxability in india, is roth ira taxable in india, roth ira returning nri, roth ira section 89a, roth ira form 10ee, roth ira form 40, roth ira rnor, us retirement account india tax resident, roth ira schedule fa, 401k india taxation",
    desc="Roth IRA taxability in India (2026): not taxed while NRI or RNOR; once resident and ordinarily resident the position is unsettled - accrual taxation vs the Form 40 (old 10-EE) deferral relief; qualified withdrawals tax-free in the US; report in Schedule FA every year.",
    howto={"name": "How to handle a Roth IRA after returning to India", "description": "Status, RNOR window, position, reporting.", "steps": [
        {"name": "Status", "text": "Work out the years you are NRI, RNOR and resident and ordinarily resident."},
        {"name": "RNOR window", "text": "Plan withdrawals and changes before becoming resident and ordinarily resident."},
        {"name": "Position", "text": "Choose accrual taxation or a Form 40 claim with written advice, and apply it consistently."},
        {"name": "Reporting", "text": "Report the account in Schedule FA every year and claim foreign tax credit where US tax arises."}]})]

for p in PAGES:
    html = page(slug=p["slug"], title=p["title"], description=p["desc"], keywords=p["keywords"], hero_kicker=p["kicker"],
                hero_title_html=f'{p["title"]}, <em>{p["em"]}</em>', hero_lead=p["lead"], sections=p["sections"], faqs=p["faqs"],
                related=[(h, "Related", t) for h, t in p["related"]], cta_headline=p["cta_h"], cta_body=p["cta_b"], howto=p["howto"])
    write_page(p["slug"], html)
print("Batch YE complete")
