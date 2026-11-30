# -*- coding: utf-8 -*-
"""Batch PH (30 Nov 2026): Income tax on housing society redevelopment for flat owners in India - hardship / corpus compensation
from the builder held a capital receipt (not income) by the Mumbai ITAT in several rulings, with some views that it reduces the cost
of the flat; rent / transit rent compensation from the builder is contested (some ITAT rulings capital receipt, other views taxable as
income from other sources when recurring); the new flat in exchange for the old one - transfer, cost, holding period and section 54
type relief depend on the facts and tribunals have differed; a 2026 Moneylife report on an ITAT ruling that capital gains from members'
redevelopment rights are not taxed in the society's hands; the department challenges these receipts, so the agreement, society
resolution and bank records matter; FY 2025-26 is under the Income-tax Act, 1961 and from 1 April 2026 the rules continue under new
section numbers of the Income-tax Act, 2025. Flat owners, including NRIs, need advice.
Demand: sweep ac313 (30 Nov 2026), all 7 markets: 'tax on compensation received from builder', 'tax on rent received from builder'
(coverage 0.50). No redevelopment page on the site. User steer 26 Nov 2026 (high-intent: people must hire a CA).
Facts (verified by web search 30 Nov 2026 - Business Standard 'Redevelopment compensation isn't taxed', Taxscan on compensation for
vacating flat as capital receipt, ITAT Mumbai orders (itat.gov.in), Jurishour on hardship compensation, Moneylife (2026) on society
not taxable for members' redevelopment rights, Free Press Journal and Business Standard (February 2026) on Mumbai ITAT relief for
redevelopment, itatonline digest on redevelopment taxation, calcguru and esamskriti notes). No section numbers of the new Act are
quoted. No case amounts, prices or fees, no portal menu paths. advisory_lib.contact() is not used."""
import advisory_lib as A
from advisory_lib import ul, table, call_box, sources
from build_lib import page, write_page

A.UPDATED = "Last updated: 30 November 2026."
SLUG = "income-tax-on-housing-society-redevelopment-india-hardship-corpus-compensation-rent-from-builder-new-flat-capital-gains-section-54-2026"

C = ("WhatsApp +91 78018 87130 or email info@bharatquantumprospera.com with the redevelopment agreement or offer letter, "
     "the society resolution, what the builder pays you (hardship or corpus amount, monthly rent, shifting allowance, extra area), "
     "when you bought the old flat and whether you are resident or NRI. Or book a call directly.")
PAGES = [dict(
    slug=SLUG,
    title="Income Tax on Housing Society Redevelopment in India (2026): Hardship and Corpus Compensation, Rent From the Builder, the New Flat and Capital Gains",
    em="the corpus is usually not income; the rent and the new flat need care.",
    kicker="/ Flat owners in redevelopment projects, residents and NRIs &middot; Redevelopment tax &middot; Updated 2026-11-30",
    lead=("<strong>When a housing society is redeveloped, the builder usually pays members hardship or corpus compensation, monthly rent for alternate accommodation and a shifting allowance, and gives a new, often larger, flat. "
          "The Mumbai ITAT has held in several rulings that hardship or corpus compensation is a capital receipt, not income. "
          "Rent compensation is more contested, and the new flat raises questions of transfer, cost, holding period and capital gains relief that depend on your agreement.</strong>"),
    sections=[
        ("/ How each receipt is treated", "What the builder gives you.",
         table(["Receipt", "Position"], [
             ["Hardship or corpus compensation", "Held a capital receipt, not income, by the Mumbai ITAT in several rulings; some views reduce it from the cost of the flat"],
             ["Rent or transit rent for alternate accommodation", "Contested: some ITAT rulings treat it as a capital receipt; another view taxes it as income from other sources when recurring"],
             ["Shifting allowance", "Usually argued as reimbursement of displacement costs; depends on the agreement"],
             ["New flat in place of the old one", "Transfer, cost, holding period and capital gains relief depend on the facts; tribunals have differed"],
             ["Society level", "A 2026 ITAT ruling (reported by Moneylife) held that gains from members' redevelopment rights are not taxed in the society's hands"]])
         + ul("<strong>Department challenges:</strong> assessing officers do question these receipts, so the description in the agreement and the bank trail matter.",
              "<strong>Law in force:</strong> FY 2025-26 is under the Income-tax Act, 1961; from 1 April 2026 the same rules continue under new section numbers of the Income-tax Act, 2025.")),
        ("/ Practical points", "Before you sign and when you file.",
         ul("<strong>Read the agreement:</strong> describe payments clearly - hardship or corpus compensation, rent for alternate accommodation, shifting allowance - and keep the society resolution.",
            "<strong>Rent compensation:</strong> decide with an adviser whether to offer it as income or treat it as a capital receipt, and disclose your position in the return.",
            "<strong>New flat:</strong> keep the purchase date and cost of the old flat; the date you get the new flat and any extra area bought from the builder affect later capital gains.",
            "<strong>Selling soon after:</strong> if you sell the new flat, holding period and cost are computed on the facts - take advice before agreeing a sale.",
            "<strong>Extra area paid for:</strong> payment for additional carpet area is a fresh purchase cost for that portion.",
            "<strong>NRIs:</strong> TDS by the payer, the NRO account route and reporting abroad add extra steps; see the NRI property pages.")
         + call_box("Redevelopment tax review", ["Agreement and payment wording review",
                                                 "Tax position on corpus and rent",
                                                 "Cost and holding period of the new flat",
                                                 "Capital gains planning on later sale",
                                                 "Notice support if the receipt is questioned"],
                    "Agreement, society resolution, payments, old flat purchase date, residency.")
         + sources("Income-tax Act, 1961 and Income-tax Act, 2025; ITAT Mumbai orders on hardship compensation (itat.gov.in); Business Standard, Taxscan, Jurishour, Moneylife (2026), Free Press Journal and Business Standard (February 2026) reports; itatonline digest on redevelopment taxation; site property sale, section 54 and NRI property pages.")),
    ],
    faqs=[("Is hardship compensation from the builder taxable?", "The Mumbai ITAT has held in several rulings that hardship or corpus compensation paid on redevelopment is a capital receipt, not income. Some views reduce it from the cost of the flat. The department can still question it, so keep the agreement and bank records."),
          ("Is rent received from the builder during redevelopment taxable?", "This is contested. Some ITAT rulings treat transit rent as a capital receipt; another view taxes recurring rent compensation as income from other sources. Take advice and disclose your position in the return."),
          ("Do I pay capital gains tax when I get the new flat?", "It depends on the agreement and facts. Tribunals have differed on transfer, cost and holding period in redevelopment, and on relief similar to section 54 - review your case before filing."),
          ("Is the housing society taxed on redevelopment?", "A 2026 ITAT ruling, reported by Moneylife, held that gains from members' redevelopment rights are considered in the members' hands, not the society's."),
          ("Does the new Income-tax Act change this?", "FY 2025-26 is under the Income-tax Act, 1961. From 1 April 2026 the same rules continue under new section numbers of the Income-tax Act, 2025."),
          ("What should I send to start?", "WhatsApp +91 78018 87130 or email info@bharatquantumprospera.com with the agreement, society resolution, payment details, old flat purchase date and residency. Or book a call directly.")],
    related=[("tax-on-property-sale-india-2026-residents-ltcg-12-5-or-20-indexation-calculation-tds-save-tax.html", "Tax on property sale"),
             ("best-ca-nri-property-sale-section-54-reinvestment.html", "Section 54 reinvestment"),
             ("capital-gains-account-scheme-cgas-1988-time-limit-account-a-b-withdrawal-closure-nri-2026.html", "Capital gains account scheme"),
             ("nri-sell-property-in-india-from-abroad-power-of-attorney-tds-repatriation-2026.html", "NRI selling property from abroad")],
    cta_h="Is your society going for redevelopment?", cta_b=C,
    keywords="tax on compensation received from builder, tax on rent received from builder, redevelopment hardship compensation taxable, corpus fund redevelopment tax, housing society redevelopment income tax, transit rent redevelopment tax, new flat redevelopment capital gains, section 54 redevelopment flat, redevelopment tax nri",
    desc="Income tax on housing society redevelopment: hardship or corpus compensation held a capital receipt by the Mumbai ITAT; rent from the builder contested; new flat cost, holding period and capital gains depend on facts; society not taxed on members' rights (2026 ruling).",
    howto={"name": "How to handle tax on a redevelopment", "description": "Agreement, receipts, new flat, return.", "steps": [
        {"name": "Review the agreement", "text": "Describe hardship, rent and shifting payments clearly; keep the society resolution."},
        {"name": "Classify each receipt", "text": "Corpus as capital receipt; decide the position on rent with an adviser."},
        {"name": "Record the new flat", "text": "Keep old flat cost and dates, new flat possession date and extra area cost."},
        {"name": "Disclose in the return", "text": "Report your position and keep records ready for any query."}]})]

for p in PAGES:
    html = page(slug=p["slug"], title=p["title"], description=p["desc"], keywords=p["keywords"], hero_kicker=p["kicker"],
                hero_title_html=f'{p["title"]}, <em>{p["em"]}</em>', hero_lead=p["lead"], sections=p["sections"], faqs=p["faqs"],
                related=[(h, "Related", t) for h, t in p["related"]], cta_headline=p["cta_h"], cta_body=p["cta_b"], howto=p["howto"])
    write_page(p["slug"], html)
print("Batch PH complete")
