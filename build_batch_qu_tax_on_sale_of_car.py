# -*- coding: utf-8 -*-
"""Batch QU (30 Nov 2026): Tax on sale of car by an individual in India - 'capital asset' excludes personal effects, i.e. movable property
(including wearing apparel and furniture) held for personal use (old section 2(14)); a car used personally is generally a personal
effect, so no capital gains tax arises on its sale and no capital loss can be claimed; jewellery, archaeological collections, drawings,
paintings, sculptures and works of art are expressly not personal effects; use decides - Bombay High Court in Narendra I. Bhuva v. ACIT
(2025) held a vintage car taxable as a capital asset where no personal use was shown; tribunals have said 'pride of possession' is not
personal use; a car used in business or profession is a depreciable asset in the block of assets - gain on sale is computed under the
block rules (old section 50) and treated as short-term; TCS at 1% on sale of a motor vehicle above 10 lakh (old section 206C(1F)) is
collected by 'sellers' covered by the TCS provisions (businesses / dealers), tested per vehicle, and the buyer claims credit - a private
individual selling a personal car generally does not collect TCS; GST on used cars applies to registered persons (separate page); from
1 April 2026 these provisions continue under new section numbers of the Income-tax Act, 2025.
Demand: sweep ac328 (30 Nov 2026), all 7 markets: 'tax on sale of car by individual in india' (0.50); no site page covers personal-effects
treatment. Car owners, collectors of vintage cars and business owners selling company cars need advice. User steer 26 Nov 2026.
Facts (verified by web search 30 Nov 2026 - Taxmann opinion on vintage cars as capital asset or personal effect citing Bombay HC Narendra
I. Bhuva v. ACIT (2025), Income Tax Department pages on capital gains and TCS, Quicko on income tax on sale and purchase of motor vehicles,
Taxaj on TCS on motor vehicles above 10 lakh, Business Today (May 2026) on TCS refund for car buyers, KPMG flash news on TCS, Indian
Kanoon ITAT order). No prices or fees; no new section numbers asserted; no portal menu paths. advisory_lib.contact() is not used."""
import advisory_lib as A
from advisory_lib import ul, table, call_box, sources
from build_lib import page, write_page

A.UPDATED = "Last updated: 30 November 2026."
SLUG = "tax-on-sale-of-car-by-individual-india-personal-effects-not-capital-asset-no-capital-gains-vintage-car-business-car-block-of-assets-tcs-2026"

C = ("WhatsApp +91 78018 87130 or email info@bharatquantumprospera.com with the purchase and sale details of the car, how it was used "
     "(personal, business, collection), whether depreciation was claimed, any TCS collected on purchase or sale, and Form 26AS / AIS. "
     "Or book a call directly.")
PAGES = [dict(
    slug=SLUG,
    title="Tax on Sale of Car by an Individual in India (2026): Personal Effects, No Capital Gains, Vintage Cars, Business Cars and TCS Above 10 Lakh",
    em="a family car is a personal effect - a business car or a collector's piece is not.",
    kicker="/ Car owners, vintage car collectors, business owners &middot; Capital gains &middot; Updated 2026-11-30",
    lead=("<strong>A car you use personally is a personal effect, which the law excludes from 'capital asset' - so selling it does not attract capital gains tax, and a loss cannot be claimed either. "
          "Use decides the answer: a car used in business is a depreciable asset taxed under the block-of-assets rules, and the Bombay High Court has taxed a vintage car where no personal use was shown. "
          "TCS on cars above 10 lakh is collected by dealers and business sellers, not by private individuals selling their own car.</strong>"),
    sections=[
        ("/ How a car sale is taxed", "It depends on use.",
         table(["Situation", "Tax position"], [
             ["Car used personally", "Personal effect - not a capital asset; no capital gains, no capital loss"],
             ["Vintage / collector car not personally used", "Can be a capital asset - capital gains (Bombay HC, 2025)"],
             ["Car used in business or profession", "Depreciable asset in the block; gain is short-term under block rules"],
             ["Jewellery, art, drawings, sculptures", "Expressly not personal effects - capital assets"],
             ["TCS on vehicle above 10 lakh", "1% collected by covered sellers (dealers / businesses); buyer claims credit"],
             ["From 1 April 2026", "Continues under new section numbers of the Income-tax Act, 2025"]])
         + ul("<strong>Personal use is a fact:</strong> keep evidence - registration, insurance, usage - especially for high-value or vintage cars; 'pride of possession' alone has not been accepted as personal use.",
              "<strong>Business cars:</strong> where depreciation was claimed, the sale price reduces the block; if the block turns negative or ceases, short-term gain arises.")),
        ("/ Practical points", "Before you sell.",
         ul("<strong>Personal car:</strong> no tax return entry for gains is needed as it is not a capital asset, but keep the sale papers.",
            "<strong>Company or firm car:</strong> account for the sale in the block of assets and consider GST on the sale - see the GST used car page.",
            "<strong>Collectors:</strong> vintage and luxury cars held as investments can be taxed - plan holding period and documentation.",
            "<strong>Buying above 10 lakh:</strong> TCS paid to the dealer appears in AIS / Form 26AS and is adjusted against your tax or refunded.",
            "<strong>Gift of a car:</strong> the gift-tax list of movable property covers items like shares, jewellery and art, not cars - a gifted car is generally not taxed as a gift; check the gift tax page for other assets.",
            "<strong>Loss on sale:</strong> no capital loss can be set off on a personal car.")
         + call_box("Car sale tax help", ["Personal effect vs capital asset review",
                                          "Business car block-of-assets computation",
                                          "Vintage / collector car planning",
                                          "TCS credit and AIS reconciliation",
                                          "GST on sale of used business vehicles"],
                    "Purchase and sale details, use, depreciation, TCS, AIS.")
         + sources("Income-tax Act, 1961 and Income-tax Act, 2025 (capital asset definition, block of assets, TCS on motor vehicles); Bombay High Court in Narendra I. Bhuva v. ACIT (2025) as discussed by Taxmann; Income Tax Department pages on capital gains and TCS; Quicko, Taxaj, Business Today (May 2026) and KPMG notes; site GST on used cars, depreciation rates and capital loss pages.")),
    ],
    faqs=[("Is there tax on selling a personal car in India?", "Generally no. A car used personally is a personal effect, excluded from capital asset, so no capital gains tax arises on its sale."),
          ("Can I claim a loss on selling my car?", "No. Since a personal car is not a capital asset, no capital loss arises or can be set off."),
          ("Is a vintage car a personal effect?", "Only if it is actually used personally. The Bombay High Court in 2025 held a vintage car taxable as a capital asset where no personal use was shown."),
          ("How is sale of a business car taxed?", "It is a depreciable asset. The sale price is reduced from the block of assets, and any gain under the block rules is short-term."),
          ("Does TCS apply when I sell my car?", "TCS on vehicles above 10 lakh is collected by covered sellers such as dealers and businesses. A private individual selling a personal car generally does not collect TCS."),
          ("What should I send to start?", "WhatsApp +91 78018 87130 or email info@bharatquantumprospera.com with purchase and sale details, use, depreciation, TCS and AIS. Or book a call directly.")],
    related=[("gst-on-sale-of-used-car-by-company-registered-person-margin-scheme-18-percent-depreciated-value-notification-8-2018-2026.html", "GST on sale of used cars"),
             ("income-tax-depreciation-rates-india-block-of-assets-wdv-building-5-10-furniture-10-plant-machinery-15-computer-40-intangible-25-2026.html", "Depreciation rates and block of assets"),
             ("set-off-and-carry-forward-of-capital-losses-india-short-term-long-term-8-years-file-by-due-date-new-regime-tax-loss-harvesting-2026.html", "Set-off of capital losses"),
             ("tax-on-gold-india-2026-jewellery-digital-gold-etf-sovereign-gold-bond-ltcg-12-5-percent.html", "Tax on gold and jewellery")],
    cta_h="Selling a car or a collector's piece?", cta_b=C,
    keywords="tax on sale of car by individual in india, is sale of car taxable, personal effects capital asset, capital gains on sale of car, vintage car capital gains, sale of business car tax, tcs on car above 10 lakh, car sale income tax, loss on sale of car, personal car not capital asset",
    desc="Tax on sale of car by an individual: personal-use car is a personal effect, not a capital asset - no capital gains or loss; vintage car without personal use taxed (Bombay HC 2025); business car under block-of-assets rules as short-term; TCS 1% above 10 lakh by covered sellers; continues under the Income-tax Act, 2025.",
    howto={"name": "How to check tax on selling a car", "description": "Use, records, compute, report.", "steps": [
        {"name": "Establish use", "text": "Personal, business or investment / collection."},
        {"name": "Keep records", "text": "Purchase and sale papers, usage evidence, depreciation claimed."},
        {"name": "Compute if taxable", "text": "Business car under block rules; collector car as capital gain."},
        {"name": "Report and reconcile", "text": "Report taxable gains; match any TCS in AIS / 26AS."}]})]

for p in PAGES:
    html = page(slug=p["slug"], title=p["title"], description=p["desc"], keywords=p["keywords"], hero_kicker=p["kicker"],
                hero_title_html=f'{p["title"]}, <em>{p["em"]}</em>', hero_lead=p["lead"], sections=p["sections"], faqs=p["faqs"],
                related=[(h, "Related", t) for h, t in p["related"]], cta_headline=p["cta_h"], cta_body=p["cta_b"], howto=p["howto"])
    write_page(p["slug"], html)
print("Batch QU complete")
