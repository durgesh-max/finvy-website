# -*- coding: utf-8 -*-
"""Batch NR (29 Nov 2026): Section 44AE presumptive taxation for transporters (goods carriage owners) in India - eligibility (not
more than 10 goods carriages at any time in the year), deemed income (INR 1,000 per ton of gross vehicle weight per month for
heavy goods vehicles above 12,000 kg; INR 7,500 per vehicle per month for others; or higher actual income), no separate deduction
for expenses and depreciation, partners' salary and interest for firms, using 44AD and 44AE together for different businesses,
records, ITR, and the move to the Income-tax Act, 2025.
Demand: sweep ac301 (29 Nov 2026), all 7 markets: 'can 44ad and 44ae be claimed together' (coverage 0.25), 'presumptive taxation
under 44ae' (0.50). The site's presumptive tax page covers 44AD and 44ADA but not 44AE. Truck owners and small transport
businesses need return and planning help. User steer 26 Nov 2026.
Facts (verified by web search 29 Nov 2026 - Income Tax Department pages on section 44AE and presumptive taxation, ClearTax, Bajaj
Finserv, Paytm, TaxTMI, TaxGuru): the assessee must not own more than 10 goods carriages at any time during the year; income for
goods carriages other than heavy goods vehicles (gross vehicle weight up to 12,000 kg) is INR 7,500 per vehicle per month or part
of a month, or higher actual income; deductions under sections 30 to 38 are deemed allowed and not claimed separately; the
presumptive schemes continue in the Income-tax Act, 2025 under a new section number (secondary sources describe them as merged -
not relied on for a specific number). The heavy goods vehicle rate of INR 1,000 per ton of gross vehicle weight per month (Finance
Act, 2018), the exclusion of goods carriage businesses from section 44AD's eligible business (so 44AD and 44AE can apply to
different businesses), and the proviso allowing firms to deduct partners' salary and interest are standard law stated generally.
No fees, no portal menu paths. advisory_lib.contact() is not used."""
import advisory_lib as A
from advisory_lib import ul, table, call_box, sources
from build_lib import page, write_page

A.UPDATED = "Last updated: 29 November 2026."
SLUG = "section-44ae-presumptive-taxation-transporters-goods-carriage-10-vehicles-1000-per-ton-7500-per-month-44ad-and-44ae-together-2026"

C = ("WhatsApp +91 78018 87130 or email info@bharatquantumprospera.com with how many goods vehicles you owned during the year and "
     "their gross vehicle weight, purchase and sale dates, whether you also run another business, whether you are an individual, "
     "HUF, firm or company, loans on the vehicles, and your last filed return. Or book a call directly.")
PAGES = [dict(
    slug=SLUG,
    title="Section 44AE Presumptive Taxation for Transporters (2026): Up to 10 Goods Carriages, INR 1,000 per Ton or INR 7,500 per Vehicle per Month, 44AD and 44AE Together, and Income-tax Act 2025",
    em="tax on vehicles, not on books.",
    kicker="/ Truck owners, transport contractors and small goods-carriage businesses &middot; Presumptive taxation &middot; Updated 2026-11-29",
    lead=("<strong>Section 44AE lets an individual, HUF, firm or company that owns not more than 10 goods carriages at any time in the year declare income on a presumptive basis instead of keeping full books. "
          "Income is deemed at INR 1,000 per ton of gross vehicle weight per month for heavy goods vehicles (above 12,000 kg) and INR 7,500 per vehicle per month for other goods carriages, for each month or part of a month owned - or a higher amount if actually earned. "
          "Expenses and depreciation are treated as already allowed. A person with another business can use section 44AD for that business alongside 44AE for the transport business.</strong>"),
    sections=[
        ("/ How section 44AE works", "Presumptive income for goods carriages.",
         table(["Point", "Position"], [
             ["Who can use it", "Individual, HUF, firm or company owning not more than 10 goods carriages at any time in the year"],
             ["Heavy goods vehicle (gross vehicle weight above 12,000 kg)", "INR 1,000 per ton of gross vehicle weight per month or part of a month"],
             ["Other goods carriages", "INR 7,500 per vehicle per month or part of a month"],
             ["Higher actual income", "Can be declared instead of the deemed amount"],
             ["Expenses and depreciation", "Deemed allowed under sections 30 to 38 - not claimed separately"],
             ["Firms", "Partners' salary and interest can be deducted within the limits"],
             ["Eleven or more vehicles at any time", "Not eligible - regular books and, where applicable, tax audit"]])
         + ul("<strong>Written-down value:</strong> depreciation is deemed allowed, so the written-down value of vehicles is reduced as if it had been claimed.",
              "<strong>New Act:</strong> presumptive schemes continue in the Income-tax Act, 2025 under a new section number; the concepts are the same.")),
        ("/ 44AD and 44AE together, and practical points", "Common transporter questions.",
         ul("<strong>Can 44AD and 44AE be claimed together?</strong> Yes, for different businesses. Section 44AD excludes the business of plying, hiring or leasing goods carriages, so a person running, say, a shop and a transport business can use 44AD for the shop and 44AE for the vehicles.",
            "<strong>Count vehicles carefully:</strong> owned vehicles include those taken on hire purchase or instalments; crossing 10 at any point in the year takes the whole business out of 44AE.",
            "<strong>Part months count:</strong> a vehicle owned for part of a month is counted for the full month.",
            "<strong>Return form:</strong> presumptive income is reported in the presumptive return form where eligible, with vehicle-wise details.",
            "<strong>Advance tax:</strong> presumptive taxpayers generally pay advance tax in a single instalment by 15 March.",
            "<strong>Lower income:</strong> declaring income below the deemed amount generally requires books and an audit where income exceeds the basic exemption limit.")
         + call_box("presumptive tax for transporters", ["44AE eligibility and vehicle count",
                                                         "44AD and 44AE for multiple businesses",
                                                         "Return filing and advance tax",
                                                         "Moving to regular books and audit",
                                                         "Notices on transport income"],
                    "Vehicles and weights, purchase / sale dates, other businesses, entity type, loans, last return.")
         + sources("Income-tax Act, 1961 (sections 44AD and 44AE) and the corresponding provisions of the Income-tax Act, 2025; Income Tax Department pages on section 44AE and presumptive taxation; ClearTax, Bajaj Finserv, TaxTMI and TaxGuru explainers; site presumptive taxation (44AD / 44ADA), advance tax and tax audit pages.")),
    ],
    faqs=[("What is presumptive taxation under section 44AE?", "A scheme for owners of not more than 10 goods carriages at any time in the year, under which income is deemed at INR 1,000 per ton of gross vehicle weight per month for heavy goods vehicles and INR 7,500 per vehicle per month for others, without maintaining full books."),
          ("Can 44AD and 44AE be claimed together?", "Yes, for different businesses. Section 44AD does not cover the business of plying, hiring or leasing goods carriages, so 44AD can be used for another business while 44AE is used for the transport business."),
          ("What is a heavy goods vehicle under section 44AE?", "A goods carriage with a gross vehicle weight of more than 12,000 kg. For these, income is deemed at INR 1,000 per ton of gross vehicle weight per month or part of a month."),
          ("Can I claim depreciation and expenses under section 44AE?", "No separate claim is allowed - expenses and depreciation are deemed already allowed. Firms can still deduct partners' salary and interest within the limits."),
          ("What if I own more than 10 trucks?", "If you own more than 10 goods carriages at any time during the year, section 44AE is not available and you must keep regular books, with a tax audit where the limits are crossed."),
          ("What should I send to start?", "WhatsApp +91 78018 87130 or email info@bharatquantumprospera.com with your vehicles and weights, purchase and sale dates, other businesses, entity type, loans and last return. Or book a call directly.")],
    related=[("best-ca-section-44ad-44ada-presumptive-scheme-india.html", "Section 44AD and 44ADA presumptive scheme"),
             ("audit-applicability-india-company-llp-partnership-proprietorship-trust-statutory-tax-audit-limits-2026.html", "Audit applicability"),
             ("gst-on-rent-a-cab-renting-motor-vehicle-india-5-percent-18-percent-rcm-body-corporate-itc-section-17-5-22-september-2025.html", "GST on rent a cab"),
             ("tax-rates-in-india-2026-27-income-tax-slabs-percentage-corporate-gst-capital-gains-nri.html", "Tax rates in India 2026-27")],
    cta_h="Running trucks or a transport business?", cta_b=C,
    keywords="section 44ae, presumptive taxation under 44ae, can 44ad and 44ae be claimed together, 44ae heavy goods vehicle 1000 per ton, 44ae 7500 per month, presumptive tax for transporters, truck owner income tax, goods carriage presumptive income, 44ae 10 vehicles limit, income tax act 2025 presumptive",
    desc="Section 44AE presumptive tax for transporters: up to 10 goods carriages; INR 1,000 per ton GVW per month for heavy vehicles (above 12,000 kg), INR 7,500 per vehicle per month for others; expenses and depreciation deemed allowed; 44AD and 44AE together for different businesses; Income-tax Act 2025.",
    howto={"name": "How to use section 44AE", "description": "Count, compute, compare, file.", "steps": [
        {"name": "Count vehicles", "text": "Not more than 10 goods carriages at any time in the year, including those on instalments."},
        {"name": "Compute deemed income", "text": "INR 1,000 per ton GVW per month (heavy) or INR 7,500 per vehicle per month (others), part months as full."},
        {"name": "Compare with actual", "text": "Declare the higher figure; lower income needs books and audit where required."},
        {"name": "File and pay", "text": "Presumptive return form and advance tax by 15 March."}]})]

for p in PAGES:
    html = page(slug=p["slug"], title=p["title"], description=p["desc"], keywords=p["keywords"], hero_kicker=p["kicker"],
                hero_title_html=f'{p["title"]}, <em>{p["em"]}</em>', hero_lead=p["lead"], sections=p["sections"], faqs=p["faqs"],
                related=[(h, "Related", t) for h, t in p["related"]], cta_headline=p["cta_h"], cta_body=p["cta_b"], howto=p["howto"])
    write_page(p["slug"], html)
print("Batch NR complete")
