# -*- coding: utf-8 -*-
"""Batch ZF (6 Dec 2026): tax on lottery won abroad (Dubai Big Ticket and similar) - demand sweep ac364 (6 Dec) found 'do i need to pay tax
in india if i win lottery in dubai', 'do i need to pay tax in india if i win lottery outside india', 'do i have to pay tax in india if i receive
money from abroad' in all 7 markets; site lottery page covers Indian winnings and TDS only.
Verified (2+ sources): residents are taxed in India on global income, and lottery winnings are taxed at a flat 30% plus surcharge and cess with
no deduction for expenses or ticket cost and no basic exemption or rebate set-off (Income Tax Department section 115BB pages; ClearTax; TaxBuddy;
Kanakkupillai; site lottery page) - old section number as old reference only, new-Act number NOT stated; foreign payer deducts no Indian TDS so
advance tax applies (general rule; specific interest relief NOT stated); remittance for purchase of lottery tickets, sweepstakes and football
pools, and remittance out of lottery winnings, are prohibited under the FEMA Current Account Transactions Rules 2000 (RBI rules text; RBI FAQ;
RBI Master Direction says remittances in any form towards participation in lottery schemes are prohibited); non-residents are taxed only on
income received or accruing in India - stated as the general scope rule, with receipt in India flagged as a risk; foreign tax credit only where
foreign tax is actually paid (UAE levies no personal income tax) - linked to site Form 67 page; Schedule FA for residents holding winnings
abroad - linked to site page. No fees."""
import advisory_lib as A
from advisory_lib import ul, table, call_box, sources
from build_lib import page, write_page

A.UPDATED = "Last updated: 6 December 2026."
SLUG = "tax-on-lottery-won-abroad-dubai-big-ticket-india-2026-resident-30-percent-nri-not-taxable-fema-ban-on-buying-tickets-schedule-fa"

P = {
    "lottery": "tax-on-lottery-winnings-india-2026-30-percent-section-115bb-tds-194b-10000-game-show-prize.html",
    "foreign": "foreign-income-tax-india-2026-taxable-for-residents-rnor-nri-schedule-fsi-fa-foreign-tax-credit.html",
    "ftc": "form-67-foreign-tax-credit-india-2026.html",
    "fa": "do-i-need-to-report-foreign-assets-itr-schedule-fa-who-must-file-penalty-2026.html",
    "res": "residential-status-calculator-india-nri-rnor-section-6.html",
    "rnor": "rnor-status-india-how-many-years-conditions-729-days-9-of-10-years-returning-nri-tax-2026.html",
}
def L(k, t):
    return f'<a href="{P[k]}">{t}</a>'

C = ("WhatsApp +91 78018 87130 or email info@bharatquantumprospera.com with where you won, the draw date, your days in India for the last "
     "few years, where the prize was or will be paid, and any tax deducted abroad. Or book a call directly.")
PAGES = [dict(
    slug=SLUG,
    title="Tax on Lottery Won Abroad (Dubai Big Ticket and Others) in India 2026: Residents Pay a Flat 30%, NRIs Usually Do Not, the FEMA Ban on Buying Tickets, and Reporting",
    em="your residential status for the year decides almost everything.",
    kicker="/ Gulf NRIs, returning NRIs, resident Indians and families of winners &middot; Foreign income &middot; Updated 2026-12-06",
    lead=("<strong>Whether a lottery or raffle won abroad - Dubai Big Ticket, an Abu Dhabi draw, a US or UK lottery - is taxed in India depends on your residential status for that tax year. "
          "A resident of India is taxed on worldwide income, so the prize is taxed in India at a flat 30% plus surcharge and cess, with no deduction for ticket cost and no use of the basic exemption limit or rebate; the foreign organiser deducts no Indian TDS, so advance tax and correct reporting fall on the winner. "
          "A non-resident (NRI) is generally taxed in India only on income received or accruing in India, so a prize won and received abroad is usually outside Indian tax - even if the money is later brought home. "
          "Separately, Indian foreign exchange rules prohibit remitting money from India to buy lottery tickets or sweepstakes, so how the ticket was paid for matters too.</strong>"),
    sections=[
        ("/ Who pays what", "As commonly applied.",
         table(["Your status for the tax year", "Tax in India on a prize won abroad"], [
             ["Resident and ordinarily resident", "Taxable - flat 30% plus surcharge and cess, no deductions"],
             ["Resident but not ordinarily resident (RNOR)", "Generally not taxable if earned and received outside India"],
             ["Non-resident (NRI)", "Generally not taxable if won and received outside India"],
             ["NRI but prize paid straight into an Indian account", "Risky - receipt in India can bring it into Indian tax; get advice first"],
             ["Tax deducted by the foreign country", "Credit only for foreign tax actually paid, under the treaty and credit rules"],
             ["UAE draws (Big Ticket, Emirates Draw and similar)", "UAE levies no personal income tax, so there is no foreign tax to credit"],
             ["Ticket bought by remitting money from India", "Prohibited under the FEMA current account rules"]])
         + ul("<strong>Not sure of your status?</strong> use the " + L("res", "residential status calculator") + " and see " + L("rnor", "RNOR conditions") + ".",
              "<strong>Prizes won in India:</strong> see " + L("lottery", "tax on lottery winnings in India") + ".",
              "<strong>Other foreign income:</strong> see " + L("foreign", "how foreign income is taxed in India") + ".")),
        ("/ What a resident winner should do", "Steps that avoid notices.",
         ul("<strong>Advance tax:</strong> no Indian TDS is deducted on a foreign prize, so pay advance tax in the instalment after the win.",
            "<strong>Return:</strong> report the prize as income at the special rate in the income-tax return, with foreign income details.",
            "<strong>Foreign tax paid:</strong> claim credit only for tax actually withheld abroad, filing the credit form on time - see " + L("ftc", "foreign tax credit rules") + ".",
            "<strong>Money kept abroad:</strong> foreign bank balances held by a resident go into Schedule FA - see " + L("fa", "foreign asset reporting") + ".",
            "<strong>Bringing it to India:</strong> receiving the prize into India is allowed; keep the winner certificate and bank trail ready for the bank and any tax query.",
            "<strong>How the ticket was paid for:</strong> remittance from India for lottery tickets is prohibited, so tickets bought from salary or funds already held abroad avoid that issue.")
         + call_box("foreign lottery and prize winnings", ["Residential status check for the year",
                                                          "Tax working and advance tax",
                                                          "Foreign tax credit claim",
                                                          "Schedule FA and foreign income reporting",
                                                          "Bringing winnings into India"],
                    "Where you won, status, where paid, tax deducted.")
         + sources("Income Tax Department pages on the special rate for lottery winnings and scope of total income; RBI - Foreign Exchange Management (Current Account Transactions) Rules 2000 and FAQs; RBI Master Direction on liberalised remittances; ClearTax; TaxBuddy; Kanakkupillai; site guides on residential status, foreign income and foreign tax credit.")),
    ],
    faqs=[("Do I need to pay tax in India if I win a lottery in Dubai?", "If you are resident in India for that tax year, yes - at a flat 30% plus surcharge and cess. If you are an NRI and the prize is won and received abroad, it is generally not taxable in India."),
          ("Is lottery won outside India taxable for residents?", "Yes. Residents are taxed on worldwide income, and lottery winnings are taxed at a flat 30% with no deductions or basic exemption."),
          ("Can an NRI bring Big Ticket winnings to India tax-free?", "Generally yes, if the NRI won and received the prize abroad; bringing the money into India later does not make it income again. Keep the winner documents."),
          ("Can I buy a foreign lottery ticket from India?", "Remitting money from India to buy lottery tickets or sweepstakes is prohibited under the FEMA current account rules."),
          ("Is there a foreign tax credit for UAE lottery winnings?", "No foreign tax is levied in the UAE on individuals, so there is nothing to credit; a resident pays the full Indian tax."),
          ("What should I send to start?", "WhatsApp +91 78018 87130 or email info@bharatquantumprospera.com with the win details and your days in India. Or book a call directly.")],
    related=[(P["lottery"], "Tax on lottery winnings in India"),
             (P["foreign"], "Foreign income tax for residents, RNOR and NRIs"),
             (P["ftc"], "Foreign tax credit"),
             (P["fa"], "Schedule FA foreign asset reporting")],
    cta_h="Won a prize abroad?", cta_b=C,
    keywords="tax on lottery won abroad india, do i need to pay tax in india if i win lottery in dubai, big ticket winnings tax india, lottery won outside india taxable, nri lottery winnings tax, foreign lottery tax india resident, fema lottery ticket remittance prohibited, emirates draw tax india, foreign prize money tax india, lottery winnings schedule fa",
    desc="Lottery won abroad (Dubai Big Ticket and others), 2026: residents pay a flat 30% plus surcharge and cess in India with no TDS, so advance tax applies; NRIs generally pay nothing if won and received abroad; FEMA bars remitting from India to buy tickets.",
    howto={"name": "How to handle tax on a lottery won abroad", "description": "Status, tax, credit, report.", "steps": [
        {"name": "Status", "text": "Work out whether you are resident, RNOR or non-resident for the tax year of the win."},
        {"name": "Tax", "text": "If resident, compute 30% plus surcharge and cess and pay advance tax."},
        {"name": "Credit", "text": "Claim credit only for foreign tax actually withheld, with the credit form."},
        {"name": "Report", "text": "Report the prize and any money held abroad in the return, including Schedule FA."}]})]

for p in PAGES:
    html = page(slug=p["slug"], title=p["title"], description=p["desc"], keywords=p["keywords"], hero_kicker=p["kicker"],
                hero_title_html=f'{p["title"]}, <em>{p["em"]}</em>', hero_lead=p["lead"], sections=p["sections"], faqs=p["faqs"],
                related=[(h, "Related", t) for h, t in p["related"]], cta_headline=p["cta_h"], cta_body=p["cta_b"], howto=p["howto"])
    write_page(p["slug"], html)
print("Batch ZF complete")
