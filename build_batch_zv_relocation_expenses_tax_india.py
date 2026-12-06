# -*- coding: utf-8 -*-
"""Batch ZV (6 Dec 2026): are relocation expenses taxable in India - demand sweep ac377 (6 Dec, employee compensation seeds) found 'relocation
expenses taxable', 'relocation expenses taxable or not', 'relocation expenses taxable to employee', 'relocation expenses tax free' in all 7
markets; no site page on relocation allowance or reimbursement.
Verified (2+ sources): allowance to meet the cost of travel on tour or on transfer, including sums paid in connection with transfer, packing and
transportation of personal effects, is a prescribed exempt allowance to the extent actually spent (old Rule 2BB with section 10(14); Income Tax
Department rule text and appendix; Porter guide on excess being taxable); Notification 38/2020 kept the tour / transfer allowance among the few
exemptions available to employees in the new (concessional) regime (TaxGuru; IndiaFilings; Deloitte alert; TaxHeal); a lump-sum relocation
allowance for personal and incidental costs, not tied to transfer travel and shifting, is commonly treated as taxable salary (TaxTMI opinion -
attributed as commonly treated); hotel accommodation provided on transfer for not more than 15 days in aggregate is not a taxable perquisite,
and beyond that the whole stay is valued at the lower of 24% of salary or actual charges (Income Tax Department Rule 3 text; KPMG flash; ClearTax)
- old rule numbers as old references, Income-tax Rules 2026 numbers NOT stated. No fees."""
import advisory_lib as A
from advisory_lib import ul, table, call_box, sources
from build_lib import page, write_page

A.UPDATED = "Last updated: 6 December 2026."
SLUG = "are-relocation-expenses-taxable-in-india-2026-transfer-allowance-exempt-actual-cost-new-regime-hotel-15-days-lump-sum-taxable-expats"

P = {
    "ctc": "ctc-breakup-salary-structure-india-2026-new-labour-codes-50-percent-wages-rule-basic-hra-pf-gratuity-take-home-new-tax-regime.html",
    "bonus": "tax-on-bonus-india-how-to-save-tax-on-annual-bonus-joining-bonus-retention-bonus-repaid-joining-bonus-employer-nps-regime-2026.html",
    "expat": "expat-tax-india-foreign-employee-residency-rnor-salary-pf-dtaa-2026.html",
    "salhub": "salaried-employee-tax-hub-india-2026-form-130-tds-section-392-form-124-hra-home-loan-80c-80d-80e-80g-esop-employer-nps-new-vs-old-regime.html",
}
def L(k, t):
    return f'<a href="{P[k]}">{t}</a>'

C = ("WhatsApp +91 78018 87130 or email info@bharatquantumprospera.com with your offer or transfer letter, how relocation is paid (reimbursement, "
     "allowance or lump sum), the bills you have, any hotel stay provided, and your tax regime. Employers: send the relocation policy. Or book a call directly.")
PAGES = [dict(
    slug=SLUG,
    title="Are Relocation Expenses Taxable in India (2026)? Transfer Allowance Exempt up to Actual Cost, Also in the New Regime, Hotel Stay up to 15 Days, and When a Lump Sum Is Taxed",
    em="pay for the actual move and it can be tax-free - pay a round number and it is salary.",
    kicker="/ Employees changing city or country, expats moving to India and HR / payroll teams &middot; Salary tax &middot; Updated 2026-12-06",
    lead=("<strong>Relocation support from an employer can be tax-free in India if it is tied to the actual move. An allowance or reimbursement to meet the cost of travel on transfer - including packing and transporting personal effects - is an exempt allowance to the extent actually spent, and this transfer exemption is one of the few still available to employees in the new tax regime. "
          "Hotel accommodation provided on transfer is not a taxable perquisite if it does not exceed 15 days in aggregate; longer stays are valued at the lower of 24% of salary or the actual charges. "
          "A lump-sum relocation bonus that is not linked to actual transfer costs is generally treated as taxable salary, and any excess over actual expenses is taxable too. "
          "Bills, the transfer letter and the employer policy decide how much stays tax-free.</strong>"),
    sections=[
        ("/ What is taxed and what is not", "As commonly applied.",
         table(["Relocation item", "Tax position"], [
             ["Travel cost on transfer (tickets for employee and family)", "Exempt to the extent actually spent"],
             ["Packing and transport of personal effects", "Exempt to the extent actually spent"],
             ["Excess allowance over actual expenses", "Taxable as salary"],
             ["Lump-sum relocation bonus not linked to costs", "Generally taxable as salary"],
             ["Hotel stay on transfer up to 15 days in aggregate", "Not a taxable perquisite"],
             ["Hotel stay beyond 15 days", "Whole stay valued at lower of 24% of salary or actual charges"],
             ["New tax regime", "Transfer travel allowance exemption still available"]])
         + ul("<strong>Salary structure:</strong> see " + L("ctc", "CTC breakup and salary structure") + ".",
              "<strong>Joining and retention bonuses:</strong> see " + L("bonus", "tax on bonus, including repaid joining bonus") + ".",
              "<strong>Moving to India from abroad:</strong> see " + L("expat", "expat tax in India") + ".")),
        ("/ Practical steps", "For employees and employers.",
         ul("<strong>Keep bills:</strong> tickets, packers and movers invoices and transport receipts support the exemption.",
            "<strong>Reimburse, do not round off:</strong> paying against actual bills keeps the amount exempt; flat amounts invite tax.",
            "<strong>Transfer letter:</strong> keep the letter showing the move is on transfer or joining at a new station.",
            "<strong>Hotel days:</strong> track the days of company-paid hotel stay; plan housing before day 15 where possible.",
            "<strong>Payroll reporting:</strong> employers should show exempt and taxable parts correctly in the salary certificate.",
            "<strong>Other salary questions:</strong> see the " + L("salhub", "salaried employee tax hub") + ".")
         + call_box("relocation and salary tax", ["Relocation policy review for employers",
                                                  "Exempt vs taxable split",
                                                  "Expat moves and residency",
                                                  "Return filing with correct exemptions",
                                                  "Replies to salary mismatch notices"],
                    "Letter, payment mode, bills, regime.")
         + sources("Income Tax Department - Rule 2BB text and appendix on transfer allowance, Rule 3 text on hotel accommodation; CBDT Notification 38/2020 on allowances in the new regime (TaxGuru, IndiaFilings, Deloitte, TaxHeal); KPMG flash news and ClearTax on hotel stays beyond 15 days; TaxTMI practitioner opinion on lump-sum relocation allowances; Porter relocation guide.")),
    ],
    faqs=[("Are relocation expenses taxable in India?", "Allowances or reimbursements for travel on transfer, including packing and moving personal effects, are exempt to the extent actually spent; lump sums or excess amounts are taxable."),
          ("Is relocation allowance exempt in the new tax regime?", "Yes - the transfer travel allowance is one of the few allowance exemptions kept for the new regime by Notification 38/2020, to the extent actually spent."),
          ("Is hotel stay provided on transfer taxable?", "Not if it is up to 15 days in aggregate; beyond that the whole stay is valued at the lower of 24% of salary or the actual charges."),
          ("Is a one-time relocation bonus taxable?", "Generally yes - a lump sum not linked to actual transfer costs is treated as salary."),
          ("What proof do I need for the exemption?", "Bills for tickets, packing and transport, plus the transfer or joining letter, and the employer reimbursement record."),
          ("What should I send to start?", "WhatsApp +91 78018 87130 or email info@bharatquantumprospera.com with your letter and how relocation is paid. Or book a call directly.")],
    related=[(P["ctc"], "CTC breakup and salary structure"),
             (P["bonus"], "Tax on bonus"),
             (P["expat"], "Expat tax in India"),
             (P["salhub"], "Salaried employee tax hub")],
    cta_h="Relocating for work?", cta_b=C,
    keywords="are relocation expenses taxable in india, relocation allowance taxable or not, relocation expenses tax free india, transfer allowance exemption, relocation reimbursement income tax, relocation allowance new tax regime, hotel accommodation on transfer 15 days, relocation bonus taxable, expat relocation tax india, packing and moving expenses tax",
    desc="Relocation expenses tax in India (2026): transfer travel and moving costs exempt to the extent actually spent, also in the new regime; hotel stay on transfer up to 15 days not taxed; lump-sum relocation bonuses and excess amounts taxable as salary.",
    howto={"name": "How to keep relocation support tax-efficient", "description": "Link, bill, track, report.", "steps": [
        {"name": "Link", "text": "Tie the payment to an actual transfer or joining at a new station."},
        {"name": "Bill", "text": "Reimburse against tickets, packing and transport bills."},
        {"name": "Track", "text": "Track company-paid hotel days against the 15-day limit."},
        {"name": "Report", "text": "Show exempt and taxable parts correctly in payroll and the return."}]})]

for p in PAGES:
    html = page(slug=p["slug"], title=p["title"], description=p["desc"], keywords=p["keywords"], hero_kicker=p["kicker"],
                hero_title_html=f'{p["title"]}, <em>{p["em"]}</em>', hero_lead=p["lead"], sections=p["sections"], faqs=p["faqs"],
                related=[(h, "Related", t) for h, t in p["related"]], cta_headline=p["cta_h"], cta_body=p["cta_b"], howto=p["howto"])
    write_page(p["slug"], html)
print("Batch ZV complete")
