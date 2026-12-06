# -*- coding: utf-8 -*-
"""Batch ZR (6 Dec 2026): is goodwill taxable / how is goodwill taxed in India - demand sweep ac373 (6 Dec, 'income tax on' seeds) found 'is goodwill
taxable', 'how is goodwill taxed' in all 7 markets; site mentions goodwill only in passing (depreciation rates, LLP conversion).
Verified (2+ sources): from AY 2021-22 (FY 2020-21) goodwill of a business or profession is not a depreciable asset - Finance Act 2021 amended the
block of assets and depreciation provisions, overturning the 2012 Supreme Court position (International Tax Review; BDO; ClearTax; Lakshmikumaran
and Sridharan); tribunals hold the change prospective (Taxscan ITAT report); CBDT rules adjust capital gains and WDV where depreciation was claimed
earlier (Grant Thornton note) - stated without rule numbers; cost of self-generated goodwill is nil for capital gains under the old section
55(2)(a) since AY 1988-89, so the whole consideration is gain (Bhatt and Joshi commentary; CBDT instruction; case-law digests) - old section as old
reference only, new-Act number NOT stated; GST: transfer of a business as a going concern is exempt, but goodwill or brand sold on its own
generally does not qualify (advance rulings; practitioner commentary) - rate for standalone goodwill NOT stated. LTCG rate per site pages, not
restated. No fees."""
import advisory_lib as A
from advisory_lib import ul, table, call_box, sources
from build_lib import page, write_page

A.UPDATED = "Last updated: 6 December 2026."
SLUG = "is-goodwill-taxable-in-india-2026-sale-of-goodwill-capital-gains-self-generated-nil-cost-no-depreciation-from-2021-gst-going-concern"

P = {
    "dep": "income-tax-depreciation-rates-india-block-of-assets-wdv-building-5-10-furniture-10-plant-machinery-15-computer-40-intangible-25-2026.html",
    "slump": "slump-sale-india-tax-section-50b-net-worth-form-3cea-rule-11uae-going-concern-gst-exemption-vs-share-sale-2026.html",
    "llp": "convert-llp-to-private-limited-company-india-tax-free-conditions-section-47-xiii-capital-gains-losses-2026.html",
    "dd": "due-diligence-checklist-for-buying-a-business-india-2026-small-business-private-company-financial-tax-gst-legal-hr-share-vs-business-purchase.html",
    "prop": "convert-proprietorship-to-private-limited-company-india-business-transfer-section-47-xiv-gst-itc-02-2026.html",
}
def L(k, t):
    return f'<a href="{P[k]}">{t}</a>'

C = ("WhatsApp +91 78018 87130 or email info@bharatquantumprospera.com with whether the goodwill is self-generated or purchased, how and when it "
     "arose (acquisition, amalgamation, partner admission), the proposed sale structure and any depreciation claimed earlier. Or book a call directly.")
PAGES = [dict(
    slug=SLUG,
    title="Is Goodwill Taxable in India (2026)? Sale of Goodwill as Capital Gains, Nil Cost for Self-Generated Goodwill, No Depreciation Since 2021, and GST",
    em="the seller is taxed on almost the whole price - and the buyer gets no depreciation on it.",
    kicker="/ Business owners selling a firm or brand, buyers, partners and founders restructuring &middot; Capital gains and GST &middot; Updated 2026-12-06",
    lead=("<strong>Yes - money received for goodwill is taxable in India, usually as capital gains. Self-generated goodwill (built up by the business itself) has a cost of nil for capital gains purposes, so practically the whole sale price is gain; purchased goodwill uses the price paid, with adjustments where depreciation was claimed in earlier years. "
          "On the buyer's side, goodwill of a business or profession has not been a depreciable asset since the Finance Act 2021 (from assessment year 2021-22), so paying for goodwill no longer reduces taxable profit through depreciation. "
          "For GST, selling a business as a going concern is exempt, but goodwill or a brand sold on its own generally does not get that exemption. "
          "Structure - share sale, slump sale or asset sale - changes all of this, so decide it before the price is split.</strong>"),
    sections=[
        ("/ How goodwill is taxed", "As commonly applied.",
         table(["Situation", "Tax position"], [
             ["Seller - self-generated goodwill sold", "Capital gains with cost nil - the whole consideration is gain"],
             ["Seller - purchased goodwill sold", "Capital gains on price paid, adjusted where depreciation was claimed earlier"],
             ["Holding period", "Decides short or long term, as for other capital assets"],
             ["Buyer - goodwill paid for", "No depreciation since AY 2021-22 (Finance Act 2021)"],
             ["Years before AY 2021-22", "Tribunals treat the change as prospective"],
             ["Whole business sold as a going concern", "GST exempt; goodwill inside the slump sale price - see slump sale"],
             ["Goodwill or brand sold on its own", "Generally outside the going-concern exemption - GST needs review"]])
         + ul("<strong>Depreciation rules:</strong> see " + L("dep", "income-tax depreciation rates and blocks") + ".",
              "<strong>Selling the whole business:</strong> see " + L("slump", "slump sale tax and GST") + ".",
              "<strong>Converting an LLP or proprietorship:</strong> see " + L("llp", "LLP to company conversion") + " and " + L("prop", "proprietorship to company") + ".")),
        ("/ Planning points", "Before you sign.",
         ul("<strong>Structure first:</strong> a share sale, slump sale and asset sale tax goodwill very differently.",
            "<strong>Price allocation:</strong> how the price is split between goodwill, non-compete, brand and assets affects both buyer and seller.",
            "<strong>Non-compete fees:</strong> are taxed on their own terms - keep them separate from goodwill in the agreement.",
            "<strong>Partners and firms:</strong> goodwill on admission or retirement of partners has its own rules - get advice on the specific deed.",
            "<strong>Valuation:</strong> support the goodwill figure with a valuation report, especially between related parties.",
            "<strong>Buyer checks:</strong> see the " + L("dd", "due diligence checklist for buying a business") + ".")
         + call_box("goodwill and business sales", ["Deal structure - shares, slump sale or assets",
                                                    "Capital gains on goodwill",
                                                    "Price allocation and agreements",
                                                    "GST on goodwill and brand transfers",
                                                    "Valuation coordination"],
                    "Self-generated or purchased, structure, history.")
         + sources("Finance Act 2021 amendments removing goodwill from depreciable assets (International Tax Review, BDO, ClearTax, Lakshmikumaran and Sridharan commentary); ITAT rulings on prospective effect (Taxscan); Income-tax Act 1961 section 55(2)(a) on cost of self-generated goodwill as carried into the 2025 Act (commentary and CBDT instruction); GST going-concern exemption and advance rulings; site guides on depreciation and slump sale.")),
    ],
    faqs=[("Is goodwill taxable in India?", "Yes. Consideration received for goodwill is taxable, usually as capital gains, and self-generated goodwill has a nil cost."),
          ("How is self-generated goodwill taxed when a business is sold?", "Its cost is nil for capital gains, so practically the whole amount received for it is taxable gain."),
          ("Can a buyer claim depreciation on goodwill?", "Not since the Finance Act 2021 - goodwill of a business or profession is not depreciable from assessment year 2021-22."),
          ("Is GST payable on sale of goodwill?", "If the whole business is sold as a going concern, the transfer is exempt; goodwill or a brand sold on its own generally does not get the exemption."),
          ("Does it matter how the sale price is split?", "Yes - the split between goodwill, non-compete, brand and assets changes tax for both sides, so agree it carefully."),
          ("What should I send to start?", "WhatsApp +91 78018 87130 or email info@bharatquantumprospera.com with the goodwill history and deal structure. Or book a call directly.")],
    related=[(P["slump"], "Slump sale - tax and GST"),
             (P["dep"], "Income-tax depreciation rates"),
             (P["dd"], "Due diligence checklist for buying a business"),
             (P["llp"], "LLP to private company conversion")],
    cta_h="Selling or buying goodwill?", cta_b=C,
    keywords="is goodwill taxable in india, how is goodwill taxed, sale of goodwill capital gains, self generated goodwill cost nil, depreciation on goodwill finance act 2021, goodwill not depreciable ay 2021-22, gst on sale of goodwill, goodwill going concern gst exemption, goodwill slump sale tax, goodwill price allocation india",
    desc="Is goodwill taxable in India (2026)? Yes - usually capital gains; self-generated goodwill has nil cost so the whole price is gain; no depreciation on goodwill since AY 2021-22; going-concern business transfers are GST exempt but goodwill sold alone generally is not.",
    howto={"name": "How to work out tax on goodwill", "description": "Classify, structure, compute, document.", "steps": [
        {"name": "Classify", "text": "Identify whether the goodwill is self-generated or purchased and its history."},
        {"name": "Structure", "text": "Choose between share sale, slump sale and asset sale."},
        {"name": "Compute", "text": "Compute capital gains with nil or actual cost and the holding period."},
        {"name": "Document", "text": "Record the price allocation and support goodwill with a valuation."}]})]

for p in PAGES:
    html = page(slug=p["slug"], title=p["title"], description=p["desc"], keywords=p["keywords"], hero_kicker=p["kicker"],
                hero_title_html=f'{p["title"]}, <em>{p["em"]}</em>', hero_lead=p["lead"], sections=p["sections"], faqs=p["faqs"],
                related=[(h, "Related", t) for h, t in p["related"]], cta_headline=p["cta_h"], cta_body=p["cta_b"], howto=p["howto"])
    write_page(p["slug"], html)
print("Batch ZR complete")
