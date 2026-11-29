# -*- coding: utf-8 -*-
"""Batch NS (29 Nov 2026): Income tax depreciation rates in India - block of assets and written-down value method, main block
rates (residential buildings 5%, other buildings 10%, furniture and fittings 10%, general plant and machinery including motor cars
not used for hire 15%, computers and software 40%, intangible assets 25%), goodwill excluded from depreciation, the 40% cap for
taxpayers in concessional regimes (sections 115BA, 115BAA, 115BAB, 115BAC, 115BAD), half depreciation for assets used for less
than 180 days, additional depreciation for manufacturing (rate not quoted), Companies Act vs income tax depreciation, and the
Income-tax Act, 2025.
Demand: sweep ac301 (29 Nov 2026), all 7 markets: 'depreciation rate for tax purposes' (coverage 0.50), 'depreciation rate income
tax ay 2024 25' (0.57). No depreciation rates page on the site. Businesses, professionals and accountants preparing returns and
tax audits need the current rates and rules. User steer 26 Nov 2026.
Facts (verified by web search 29 Nov 2026 - Income Tax Department Appendix I and depreciation pages, Tally, IndiaFilings, GoDigit):
WDV method; residential buildings other than hotels and boarding houses 5% (from AY 2018-19); furniture and fittings including
electrical fittings 10%; general plant and machinery and motor cars (not used for hire) 15%; computers including software 40%;
intangible assets 25%; goodwill excluded from the block of assets so not depreciable; where a concessional regime under sections
115BA / 115BAA / 115BAB / 115BAC / 115BAD is opted, depreciation on any block is capped at 40%; additional depreciation is allowed
for eligible new plant and machinery in manufacturing / production / power (rate not confirmed - not quoted); one source states
depreciation is in section 33 of the Income-tax Act, 2025 (stated as reported). Buildings other than residential at 10% and the
half-rate rule for assets put to use for less than 180 days are long-standing provisions stated generally. No fees, no portal
menu paths. advisory_lib.contact() is not used."""
import advisory_lib as A
from advisory_lib import ul, table, call_box, sources
from build_lib import page, write_page

A.UPDATED = "Last updated: 29 November 2026."
SLUG = "income-tax-depreciation-rates-india-block-of-assets-wdv-building-5-10-furniture-10-plant-machinery-15-computer-40-intangible-25-2026"

C = ("WhatsApp +91 78018 87130 or email info@bharatquantumprospera.com with your fixed asset register, additions and sales "
     "during the year with dates put to use, the tax regime you follow (normal or concessional), whether you are a manufacturer, "
     "and last year's tax written-down values. Or book a call directly.")
PAGES = [dict(
    slug=SLUG,
    title="Income Tax Depreciation Rates in India (2026): Block of Assets, WDV Method, Buildings 5% / 10%, Furniture 10%, Plant and Machinery and Cars 15%, Computers 40%, Intangibles 25%, and the 180-Day Rule",
    em="block of assets, written-down value, current rates.",
    kicker="/ Businesses, professionals and accountants preparing returns and tax audits &middot; Depreciation under income tax &middot; Updated 2026-11-29",
    lead=("<strong>Under the Income-tax Act, depreciation is claimed on blocks of assets using the written-down value method. "
          "Main rates: residential buildings 5%, other buildings 10%, furniture and fittings 10%, general plant and machinery and motor cars (not used for hire) 15%, computers and software 40%, and intangible assets such as patents and licences 25%. "
          "Goodwill is no longer depreciable, an asset put to use for less than 180 days in the year gets half the rate, and taxpayers in concessional regimes such as section 115BAA are capped at 40% on any block.</strong>"),
    sections=[
        ("/ Main income tax depreciation rates", "Written-down value method, block of assets.",
         table(["Block of assets", "Rate"], [
             ["Residential buildings (other than hotels and boarding houses)", "5%"],
             ["Other buildings (office, factory, commercial)", "10%"],
             ["Furniture and fittings, including electrical fittings", "10%"],
             ["Plant and machinery (general)", "15%"],
             ["Motor cars (other than those used for hire)", "15%"],
             ["Computers including computer software", "40%"],
             ["Intangible assets (know-how, patents, copyrights, trademarks, licences)", "25%"],
             ["Goodwill", "Not depreciable - excluded from the block of assets"]])
         + ul("<strong>Specialised assets:</strong> some specified plant and machinery (for example certain energy-saving and pollution-control equipment) has higher rates in Appendix I; check the exact entry.",
              "<strong>Official schedule:</strong> the Income Tax Department publishes the full Appendix I table - use it for assets not listed here.")),
        ("/ Rules that change the claim", "180 days, concessional regimes, additional depreciation, Companies Act.",
         ul("<strong>Block of assets:</strong> assets of the same class and rate form one block; additions increase it and sale proceeds reduce it, and depreciation is computed on the block's written-down value.",
            "<strong>180-day rule:</strong> an asset acquired and put to use for less than 180 days in the year gets depreciation at half the normal rate in that year.",
            "<strong>Concessional regimes:</strong> taxpayers opting for regimes such as section 115BAA (companies) or 115BAC are capped at 40% on any block and cannot claim certain deductions such as additional depreciation.",
            "<strong>Additional depreciation:</strong> eligible new plant and machinery used in manufacturing, production or power generation can get an extra first-year allowance under the normal regime.",
            "<strong>Companies Act depreciation is different:</strong> books follow Schedule II useful lives; tax returns follow the income tax rates, so a reconciliation and deferred tax arise.",
            "<strong>Block sold or exhausted:</strong> when a whole block is sold, or sale proceeds exceed the block value, capital gains (generally short-term) can arise.",
            "<strong>New Act:</strong> depreciation continues in the Income-tax Act, 2025 (section 33 as reported in published commentary), with the same block concepts.")
         + call_box("depreciation and tax computation", ["Fixed asset register to tax block mapping",
                                                         "180-day and additional depreciation checks",
                                                         "Concessional regime impact",
                                                         "Books vs tax depreciation and deferred tax",
                                                         "Tax audit reporting"],
                    "Asset register, additions and sales with dates, regime, manufacturing status, last year's tax WDV.")
         + sources("Income-tax Act, 1961 (section 32, section 50) and Income-tax Rules (Appendix I), and the corresponding provisions of the Income-tax Act, 2025; Income Tax Department depreciation rate tables and depreciation note; Tally, IndiaFilings and GoDigit explainers; site corporate tax regime, tax audit and Ind AS pages.")),
    ],
    faqs=[("What are the income tax depreciation rates in India?", "Main rates under the written-down value method: residential buildings 5%, other buildings 10%, furniture and fittings 10%, general plant and machinery and motor cars not used for hire 15%, computers and software 40%, and intangible assets 25%. Goodwill is not depreciable."),
          ("What is the depreciation rate on computers for income tax?", "40% on the written-down value, covering computers including computer software."),
          ("What is the depreciation rate on a car for income tax?", "15% for motor cars other than those used in a business of running them on hire."),
          ("What if an asset is used for less than 180 days?", "If an asset is acquired and put to use for less than 180 days in the year, depreciation for that year is allowed at half the normal rate."),
          ("Can a company in the section 115BAA regime claim full depreciation?", "Depreciation is allowed but capped at 40% on any block, and additional depreciation is not available to companies that opt for section 115BAA."),
          ("What should I send to start?", "WhatsApp +91 78018 87130 or email info@bharatquantumprospera.com with your asset register, additions and sales with dates, tax regime, manufacturing status and last year's tax written-down values. Or book a call directly.")],
    related=[("audit-applicability-india-company-llp-partnership-proprietorship-trust-statutory-tax-audit-limits-2026.html", "Audit applicability"),
             ("tax-rates-in-india-2026-27-income-tax-slabs-percentage-corporate-gst-capital-gains-nri.html", "Tax rates in India 2026-27"),
             ("section-44ae-presumptive-taxation-transporters-goods-carriage-10-vehicles-1000-per-ton-7500-per-month-44ad-and-44ae-together-2026.html", "Section 44AE for transporters"),
             ("ind-as-vs-ifrs-differences-carve-outs-applicability-indian-subsidiary-foreign-parent-group-reporting-2026.html", "Ind AS vs IFRS")],
    cta_h="Working out depreciation for your return or audit?", cta_b=C,
    keywords="depreciation rate for tax purposes, income tax depreciation rates, depreciation rate income tax ay 2024-25, depreciation rate as per income tax act, depreciation on computer income tax 40, depreciation on car income tax 15, building depreciation 5 10 income tax, block of assets wdv, 180 days half depreciation, 115baa depreciation 40 cap",
    desc="Income tax depreciation rates in India: WDV on blocks of assets - residential buildings 5%, other buildings 10%, furniture 10%, plant and machinery and cars 15%, computers 40%, intangibles 25%; goodwill not depreciable; half rate under 180 days; 40% cap in concessional regimes; Income-tax Act 2025.",
    howto={"name": "How to compute income tax depreciation", "description": "Block, add, rate, claim.", "steps": [
        {"name": "Map assets to blocks", "text": "Group assets by class and rate from Appendix I."},
        {"name": "Update the block", "text": "Opening WDV plus additions minus sale proceeds."},
        {"name": "Apply the rate", "text": "Full rate, or half for assets used under 180 days; 40% cap in concessional regimes."},
        {"name": "Reconcile with books", "text": "Compare with Companies Act depreciation and report in the tax audit."}]})]

for p in PAGES:
    html = page(slug=p["slug"], title=p["title"], description=p["desc"], keywords=p["keywords"], hero_kicker=p["kicker"],
                hero_title_html=f'{p["title"]}, <em>{p["em"]}</em>', hero_lead=p["lead"], sections=p["sections"], faqs=p["faqs"],
                related=[(h, "Related", t) for h, t in p["related"]], cta_headline=p["cta_h"], cta_body=p["cta_b"], howto=p["howto"])
    write_page(p["slug"], html)
print("Batch NS complete")
