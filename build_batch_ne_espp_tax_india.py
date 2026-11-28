# -*- coding: utf-8 -*-
"""Batch NE (29 Nov 2026): ESPP (employee stock purchase plan) tax in India for resident employees of foreign companies - the
purchase discount as a salary perquisite (section 17(2)(vi): fair market value minus price paid, TDS by the Indian employer),
holding period and capital gains on sale (foreign shares not listed in India: long-term after 24 months, 12.5% for transfers
from 23 July 2024; short-term at slab rates), cost of acquisition, dividends, Schedule FA / FSI reporting, foreign tax credit in
Form 67, remittances under the overseas investment rules and LRS, and why 'qualified vs non-qualified' (US section 423) matters
only for US tax.
Demand: sweep ac294 (29 Nov 2026), all 7 markets: 'employee stock purchase plan tax treatment' (coverage 0.50), 'employee stock
purchase plan when to sell', 'employee stock purchase plan qualified or nonqualified' (0.33), 'employee stock purchase plan worth
it', 'employee stock purchase plan calculator' (0.40), 'employee stock purchase plan' (0.50). The site has ESOP pages and a
FAST-DS page touching ESPP, but no ESPP tax page. Employees of US and other MNCs in India need return, Schedule FA and credit
help. User steer 26 Nov 2026.
Facts (verified by web search 29 Nov 2026 - Income Tax Department ESOP taxation note, ICICI Bank NRI ESOP guide, TaxGuru, ICMAI,
Paasa and Treelife ESPP guides): the discount on ESPP purchase is a perquisite under section 17(2)(vi) - fair market value on the
purchase (exercise) date minus the amount paid - taxed as salary in that year; the holding period runs from the purchase date;
shares of a foreign company not listed on a recognised stock exchange in India are long-term after 24 months, with long-term
gains taxed at 12.5% without indexation for transfers from 23 July 2024 and short-term gains at slab rates (listing on a foreign
exchange does not give the 12-month period); the cost for capital gains is the fair market value taxed as perquisite; residents
report foreign shares in Schedule FA. Form 67 for foreign tax credit (rule 128) and acquisition of employee scheme shares under
the overseas investment rules with remittances under LRS are standard rules stated generally. US 'qualified' (section 423) vs
'non-qualified' status changes only US tax treatment. No TCS or LRS limit figures, no fees, no portal menu paths.
advisory_lib.contact() is not used."""
import advisory_lib as A
from advisory_lib import ul, table, call_box, sources
from build_lib import page, write_page

A.UPDATED = "Last updated: 29 November 2026."
SLUG = "espp-tax-india-employee-stock-purchase-plan-perquisite-discount-capital-gains-24-months-schedule-fa-form-67-2026"

C = ("WhatsApp +91 78018 87130 or email info@bharatquantumprospera.com with your employer and plan name, purchase dates, price "
     "paid and fair market value at each purchase, any sales (dates and amounts), dividends and foreign tax withheld, payslips "
     "showing the perquisite, and whether you have reported the shares in Schedule FA before. Or book a call directly.")
PAGES = [dict(
    slug=SLUG,
    title="ESPP Tax in India (2026): Employee Stock Purchase Plan Discount as Perquisite, Capital Gains on Sale (24-Month Rule, 12.5%), When to Sell, Schedule FA and Foreign Tax Credit",
    em="taxed twice - at purchase and at sale - unless you plan.",
    kicker="/ Indian employees of US and other multinational companies buying shares through an ESPP &middot; Salary perquisites and foreign shares &middot; Updated 2026-11-29",
    lead=("<strong>For a resident employee in India, an ESPP is taxed at two points. "
          "At purchase, the discount - fair market value on the purchase date minus the price you pay - is a salary perquisite under section 17(2)(vi), and your Indian employer deducts TDS on it. "
          "At sale, the gain over that fair market value is capital gains: foreign shares not listed in India become long-term after 24 months and are then taxed at 12.5% (transfers from 23 July 2024), while shorter holdings are taxed at your slab rate. "
          "You must also report the shares in Schedule FA every year, and claim any foreign tax withheld through Form 67.</strong>"),
    sections=[
        ("/ How an ESPP is taxed in India", "Section 17(2)(vi), capital gains and reporting.",
         table(["Stage", "Indian tax treatment"], [
             ["Enrolment and payroll contributions", "No tax event; contributions come from post-tax salary"],
             ["Purchase", "Discount (fair market value on purchase date minus price paid) taxed as salary perquisite; TDS by the Indian employer"],
             ["Holding period", "Runs from the purchase date"],
             ["Sale within 24 months", "Short-term capital gains at your slab rate"],
             ["Sale after 24 months", "Long-term capital gains at 12.5% without indexation (transfers from 23 July 2024)"],
             ["Cost for capital gains", "The fair market value already taxed as perquisite"],
             ["Dividends", "Taxable at slab rates; foreign tax withheld can be claimed as credit"],
             ["Reporting", "Schedule FA (foreign assets) and Schedule FSI / TR where foreign income or credit arises"]])
         + ul("<strong>Listing abroad does not help:</strong> the shorter 12-month period applies only to shares listed on a recognised stock exchange in India, so US-listed ESPP shares still need 24 months.",
              "<strong>New Act:</strong> the same concepts continue in the Income-tax Act, 2025 under new section numbers.")),
        ("/ Practical points: when to sell, US plans and compliance", "Avoid the common mistakes.",
         ul("<strong>When to sell:</strong> from an Indian tax angle, holding beyond 24 months moves gains from slab rates to 12.5%; weigh that against concentration risk in your employer's shares.",
            "<strong>Qualified vs non-qualified:</strong> whether a US plan is 'qualified' under US section 423 changes only US tax treatment for US taxpayers - for an Indian resident who is not a US taxpayer, Indian rules above apply either way.",
            "<strong>Foreign tax credit:</strong> where tax is withheld abroad (commonly on dividends), file Form 67 before the return to claim credit under the tax treaty.",
            "<strong>Schedule FA every year:</strong> report ESPP shares and the broker account for each year you hold them, even without a sale; missing it can attract penalties under the Black Money Act.",
            "<strong>Remittances:</strong> acquiring shares under an employee scheme of a foreign company is permitted under the overseas investment rules, with remittances generally made under the Liberalised Remittance Scheme; sale proceeds should be brought back or reinvested as the rules allow.",
            "<strong>Check Form 16 and AIS:</strong> confirm the perquisite in your salary matches the purchase records so the cost base is right when you sell.")
         + call_box("ESPP and foreign share taxation", ["Perquisite and cost base reconciliation",
                                                       "Capital gains on ESPP and RSU sales",
                                                       "Schedule FA and FSI reporting",
                                                       "Form 67 foreign tax credit",
                                                       "Correcting past omissions"],
                    "Employer and plan, purchase and sale records, dividends and foreign tax, payslips, past Schedule FA filings.")
         + sources("Income-tax Act, 1961 (sections 2(42A), 17(2)(vi), 49, 112 and 115A as applicable) and the corresponding provisions of the Income-tax Act, 2025; Income-tax Rules (rule 3(8), rule 128 / Form 67); Income Tax Department ESOP taxation note; ICICI Bank, TaxGuru and ICMAI guides; FEMA overseas investment rules; site ESOP taxation, RSU / ESPP FAST-DS and Schedule FA pages.")),
    ],
    faqs=[("How is an ESPP taxed in India?", "Twice. The discount at purchase (fair market value on the purchase date minus the price paid) is a salary perquisite with TDS by your employer. When you sell, the gain over that fair market value is capital gains - short-term at slab rates if held up to 24 months, long-term at 12.5% after 24 months for transfers from 23 July 2024."),
          ("When should I sell ESPP shares to save tax in India?", "Holding for more than 24 months from the purchase date makes the gain long-term, taxed at 12.5% instead of your slab rate. The tax saving should be balanced against the risk of holding a large position in one company."),
          ("Does it matter if my ESPP is qualified or non-qualified?", "Only for US tax. Qualified (US section 423) status changes how the plan is taxed for US taxpayers; for an Indian resident who is not a US taxpayer, the Indian perquisite and capital gains rules apply either way."),
          ("What is the cost of ESPP shares for capital gains?", "The fair market value on the purchase date that was taxed as a perquisite in your salary - not the discounted price you paid."),
          ("Do I need to report ESPP shares in Schedule FA?", "Yes. Resident taxpayers must report foreign shares and the broker account in Schedule FA for every year they are held, even if nothing is sold. Missing it can lead to penalties under the Black Money Act."),
          ("What should I send to start?", "WhatsApp +91 78018 87130 or email info@bharatquantumprospera.com with your plan details, purchase and sale records, dividends and foreign tax, payslips and past Schedule FA filings. Or book a call directly.")],
    related=[("esop-taxation-india-2026-perquisite-at-exercise-capital-gains-startup-deferral-foreign-esop-rsu.html", "ESOP taxation in India"),
             ("fast-ds-rsu-espp-us-shares-401k-which-category.html", "FAST-DS for RSUs, ESPP shares and 401(k)"),
             ("esop-vs-rsu-vs-phantom-stock-india-us.html", "ESOP vs RSU vs phantom stock"),
             ("esop-perquisite-tax-calculator.html", "ESOP perquisite tax calculator")],
    cta_h="Holding ESPP or RSU shares from your employer?", cta_b=C,
    keywords="espp tax india, employee stock purchase plan tax treatment, employee stock purchase plan when to sell, espp qualified or nonqualified, espp perquisite section 17(2)(vi), espp capital gains india, foreign shares 24 months long term, espp schedule fa, form 67 foreign tax credit espp, employee stock purchase plan worth it",
    desc="ESPP tax in India: purchase discount (FMV minus price) taxed as salary perquisite with TDS; sale gains long-term after 24 months at 12.5% (from 23 July 2024) or short-term at slab; cost is the FMV taxed; Schedule FA every year, Form 67 credit, LRS, and qualified vs non-qualified explained.",
    howto={"name": "How to handle ESPP shares in your Indian tax return", "description": "Perquisite, cost, gains, reporting.", "steps": [
        {"name": "Check the perquisite", "text": "Match the discount taxed in Form 16 with your purchase records."},
        {"name": "Record the cost", "text": "Use the fair market value on each purchase date as cost."},
        {"name": "Compute gains on sale", "text": "Short-term up to 24 months, long-term at 12.5% after that."},
        {"name": "Report and claim credit", "text": "Schedule FA every year, Schedule FSI / TR and Form 67 for foreign tax."}]})]

for p in PAGES:
    html = page(slug=p["slug"], title=p["title"], description=p["desc"], keywords=p["keywords"], hero_kicker=p["kicker"],
                hero_title_html=f'{p["title"]}, <em>{p["em"]}</em>', hero_lead=p["lead"], sections=p["sections"], faqs=p["faqs"],
                related=[(h, "Related", t) for h, t in p["related"]], cta_headline=p["cta_h"], cta_body=p["cta_b"], howto=p["howto"])
    write_page(p["slug"], html)
print("Batch NE complete")
