# -*- coding: utf-8 -*-
"""Batch MX (29 Nov 2026): Slump sale in India - what a slump sale is (section 2(42C)), how it is taxed (section 50B: net worth
as cost, long-term if the undertaking is held for more than 36 months, fair market value as deemed consideration, accountant's
report in Form 3CEA), the 12.5% long-term rate for transfers from 23 July 2024, the GST exemption for transfer of a going
concern, and slump sale vs itemised asset sale vs share sale.
Demand: sweep ac292 (29 Nov 2026), all 7 markets: 'slump sale taxability' (coverage 0.33), 'slump sale tax implications', 'slump
sale tax treatment', 'slump sale tax benefits' (0.50). The site mentions slump sales only in passing on M&A pages. Owners selling
or hiving off a business, and buyers, need structuring and computation help. User steer 26 Nov 2026: more call bookings.
Facts (Income-tax Act, 1961; Income Tax Department section 50B page and Taxmann / Deloitte 2024 capital gains notes, checked 29
Nov 2026): 'slump sale' means the transfer of one or more undertakings, by any means, for a lump sum consideration without values
being assigned to individual assets and liabilities (section 2(42C), 'by any means' since Finance Act 2021); gains are capital
gains under section 50B, long-term where the undertaking was held for more than 36 months and short-term otherwise; the net worth
of the undertaking is its cost of acquisition, with no indexation; since Finance Act 2021 the fair market value of the capital
assets determined under the rules (rule 11UAE) is taken as full value of consideration where higher; an accountant's report in
Form 3CEA is required; long-term capital gains on transfers from 23 July 2024 are taxed at 12.5% under section 112; services by
way of transfer of a going concern, as a whole or an independent part, are exempt from GST (entry 2 of Notification 12/2017-CT(R)).
The same concepts continue in the Income-tax Act, 2025 under new section numbers. No stamp duty figures, no fees, no portal menu
paths. advisory_lib.contact() is not used."""
import advisory_lib as A
from advisory_lib import ul, table, call_box, sources
from build_lib import page, write_page

A.UPDATED = "Last updated: 29 November 2026."
SLUG = "slump-sale-india-tax-section-50b-net-worth-form-3cea-rule-11uae-going-concern-gst-exemption-vs-share-sale-2026"

C = ("WhatsApp +91 78018 87130 or email info@bharatquantumprospera.com with what is being sold (whole business or a division), "
     "when the undertaking was set up or acquired, the latest balance sheet of the undertaking, the agreed or expected price, "
     "who the buyer is, and whether a share sale or asset sale is also being considered. Or book a call directly.")
PAGES = [dict(
    slug=SLUG,
    title="Slump Sale in India (2026): Meaning, Tax Under Section 50B, Net Worth, Form 3CEA, Fair Market Value Rule, GST on Transfer of a Going Concern, and Slump Sale vs Share Sale",
    em="one price for the whole undertaking.",
    kicker="/ Business owners selling or hiving off a division, and buyers of Indian businesses &middot; Business transfers and capital gains &middot; Updated 2026-11-29",
    lead=("<strong>A slump sale is the transfer of a business undertaking as a going concern for a lump sum, without separate values for individual assets and liabilities. "
          "The gain is taxed as capital gains under section 50B: sale consideration minus the undertaking's net worth, long-term if the undertaking was held for more than 36 months - taxed at 12.5% for transfers from 23 July 2024 - with no indexation. "
          "A chartered accountant's report in Form 3CEA is required, and the transfer of a going concern is exempt from GST.</strong>"),
    sections=[
        ("/ How a slump sale is taxed", "Sections 2(42C) and 50B of the Income-tax Act.",
         table(["Point", "Position"], [
             ["What qualifies", "Transfer of one or more undertakings, by any means, for a lump sum without values assigned to individual assets and liabilities"],
             ["Nature of gain", "Capital gains under section 50B"],
             ["Holding period", "Long-term if the undertaking was held for more than 36 months; otherwise short-term"],
             ["Cost", "Net worth of the undertaking (assets minus liabilities as computed under the rules); no indexation"],
             ["Consideration", "Actual price, or the fair market value of the capital assets under the rules if higher"],
             ["Long-term rate", "12.5% (plus surcharge and cess) for transfers from 23 July 2024"],
             ["Report", "Accountant's report in Form 3CEA on the net worth computation"],
             ["GST", "Transfer of a going concern, whole or an independent part, is exempt"]])
         + ul("<strong>Net worth basics:</strong> depreciable assets are taken at their tax written-down value, other assets at book value, and revaluation is ignored.",
              "<strong>New Act:</strong> the same concepts continue in the Income-tax Act, 2025 under new section numbers.")),
        ("/ Slump sale, asset sale or share sale?", "Choose the structure before signing a term sheet.",
         ul("<strong>Slump sale:</strong> one price for the undertaking; simpler tax computation and GST exemption for a going concern, but stamp duty on transferred assets and contracts, employees and licences moving across.",
            "<strong>Itemised asset sale:</strong> separate prices per asset; gains taxed asset by asset (including depreciation recapture), and GST can apply on movable assets.",
            "<strong>Share sale:</strong> the company stays intact and the shareholders are taxed on their share gains; preferred where licences and contracts are hard to transfer, but the buyer inherits past liabilities.",
            "<strong>Seller's view:</strong> compare the post-tax proceeds under each structure, including where the money lands (company or shareholders).",
            "<strong>Buyer's view:</strong> in a slump sale the buyer allocates the price to assets for its own books and tax, and should run due diligence on what liabilities come across.")
         + call_box("slump sales and business transfers", ["Structure comparison: slump, asset or share sale",
                                                           "Net worth computation and Form 3CEA",
                                                           "Fair market value and consideration review",
                                                           "Business transfer agreement tax clauses",
                                                           "GST, employee and registration transfers"],
                    "What is sold, when acquired, undertaking balance sheet, expected price, buyer, alternative structures.")
         + sources("Income-tax Act, 1961 (sections 2(42C), 50B and 112) and Income-tax Rules (rule 11UAE, Form 3CEA), and the corresponding provisions of the Income-tax Act, 2025; Income Tax Department section 50B note; Taxmann and Deloitte notes on the July 2024 capital gains changes; Notification 12/2017-Central Tax (Rate), entry 2; site M&A, acquisition and sell-side due diligence pages.")),
    ],
    faqs=[("What is a slump sale?", "The transfer of one or more business undertakings, by any means, for a lump sum consideration without values being assigned to individual assets and liabilities - selling a business or division as a going concern for one price."),
          ("How is a slump sale taxed in India?", "As capital gains under section 50B: the consideration (or the fair market value under the rules, if higher) minus the net worth of the undertaking. It is long-term if the undertaking was held for more than 36 months, taxed at 12.5% plus surcharge and cess for transfers from 23 July 2024, with no indexation."),
          ("What is Form 3CEA?", "The chartered accountant's report on the computation of the net worth of the undertaking, which the seller must obtain and furnish for a slump sale."),
          ("Is GST payable on a slump sale?", "Services by way of transfer of a going concern, as a whole or an independent part, are exempt from GST. An itemised sale of assets is treated differently and GST can apply."),
          ("Is a slump sale better than a share sale?", "It depends. A slump sale lets a company sell one division and gives a clean transfer of the business, while a share sale keeps licences and contracts intact but passes all past liabilities to the buyer. Compare post-tax proceeds and transfer costs for both."),
          ("What should I send to start?", "WhatsApp +91 78018 87130 or email info@bharatquantumprospera.com with what is being sold, when it was acquired, the undertaking's balance sheet, the expected price, the buyer and any alternative structures. Or book a call directly.")],
    related=[("ma-transactions.html", "M&A transaction support"),
             ("sell-side-due-diligence-india-selling-indian-company-to-foreign-buyer-2026.html", "Sell-side due diligence"),
             ("how-to-acquire-a-company-in-india-foreign-buyer-process-fema-cci-tax-2026.html", "How to acquire a company in India"),
             ("convert-private-limited-company-to-llp-india-rules-form-18-section-47-xiiib-tax-free-conditions-60-lakh-5-crore-2026.html", "Convert a company into an LLP")],
    cta_h="Selling a business or a division?", cta_b=C,
    keywords="slump sale, slump sale taxability, slump sale tax implications, slump sale tax treatment, section 50b, slump sale net worth, form 3cea, rule 11uae slump sale, transfer of going concern gst exemption, slump sale vs share sale, business transfer agreement tax",
    desc="Slump sale in India: transfer of an undertaking for a lump sum, taxed under section 50B on consideration minus net worth, long-term after 36 months at 12.5% (from 23 July 2024), fair market value rule, Form 3CEA, GST exemption for a going concern, and slump vs asset vs share sale.",
    howto={"name": "How to plan a slump sale", "description": "Structure, compute, document, transfer.", "steps": [
        {"name": "Compare structures", "text": "Slump sale, itemised asset sale or share sale - post-tax proceeds for each."},
        {"name": "Compute net worth", "text": "Tax WDV for depreciable assets, book value for others; get Form 3CEA."},
        {"name": "Check consideration", "text": "Compare the price with fair market value under the rules."},
        {"name": "Transfer cleanly", "text": "Business transfer agreement, employees, licences, GST and contracts."}]})]

for p in PAGES:
    html = page(slug=p["slug"], title=p["title"], description=p["desc"], keywords=p["keywords"], hero_kicker=p["kicker"],
                hero_title_html=f'{p["title"]}, <em>{p["em"]}</em>', hero_lead=p["lead"], sections=p["sections"], faqs=p["faqs"],
                related=[(h, "Related", t) for h, t in p["related"]], cta_headline=p["cta_h"], cta_body=p["cta_b"], howto=p["howto"])
    write_page(p["slug"], html)
print("Batch MX complete")
