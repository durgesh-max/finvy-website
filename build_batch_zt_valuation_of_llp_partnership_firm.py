# -*- coding: utf-8 -*-
"""Batch ZT (6 Dec 2026): valuation of an LLP or partnership firm - demand sweep ac375c (6 Dec, valuation seeds) found 'valuation of llp',
'valuation report of partnership firm', 'net worth of partnership firm', 'valuation of goodwill of partnership firm' in all 7 markets; site has an
early-stage startup valuation page but nothing on LLP or firm valuation.
Verified (2+ sources): FDI in an LLP and transfers of capital contribution or profit share between residents and non-residents must be priced
with reference to a fair price worked out under an internationally accepted valuation norm / market practice - resident to non-resident at not
less than fair price, non-resident to resident at not more than fair price - certified by a Chartered Accountant, a practising Cost Accountant or
an approved valuer from the Central Government panel; transfers reported within 60 days of receipt of funds (RBI FEMA notification and Master
Direction text; ICSI FDI material; India Briefing) - form name NOT stated, 'reported to the RBI' instead; Finance Act 2021 taxes the firm (including
an LLP) when a partner receives money or assets on reconstitution in excess of capital balance (old section 45(4), formula A = B + C - D) and on
distribution of capital assets / stock to partners (old section 9B), with attribution to remaining assets under the rules (Income Tax Department
section 9B page; Taxmann; Lakshmikumaran and Sridharan; ICAI seminar material) - old section numbers as old references only. Valuation methods
(NAV, DCF, market) described generally. No fees."""
import advisory_lib as A
from advisory_lib import ul, table, call_box, sources
from build_lib import page, write_page

A.UPDATED = "Last updated: 6 December 2026."
SLUG = "valuation-of-llp-or-partnership-firm-india-2026-fdi-fair-price-ca-valuer-partner-retirement-reconstitution-tax-goodwill-methods"

P = {
    "startup": "how-to-value-early-stage-startup.html",
    "llpvs": "llp-vs-partnership-firm-india-2026-liability-tax-compliance-registration-fdi-conversion.html",
    "llpco": "convert-llp-to-private-limited-company-india-tax-free-conditions-section-47-xiii-capital-gains-losses-2026.html",
    "goodwill": "is-goodwill-taxable-in-india-2026-sale-of-goodwill-capital-gains-self-generated-nil-cost-no-depreciation-from-2021-gst-going-concern.html",
    "llpreg": "llp-registration-india-2026-process-documents-fillip-designated-partner-nri-foreign-partner.html",
}
def L(k, t):
    return f'<a href="{P[k]}">{t}</a>'

C = ("WhatsApp +91 78018 87130 or email info@bharatquantumprospera.com with the purpose of the valuation (foreign partner, partner exit, sale, "
     "conversion, dispute), the last two years of accounts, the partnership or LLP agreement and the valuation date. Or book a call directly.")
PAGES = [dict(
    slug=SLUG,
    title="Valuation of an LLP or Partnership Firm in India (2026): When You Need It, FDI Fair Price and Who Can Certify, Partner Retirement and Reconstitution Tax, Goodwill and Methods",
    em="the purpose decides the method, the valuer and the tax that follows.",
    kicker="/ LLP partners, family firms, foreign investors, retiring and incoming partners &middot; Valuation &middot; Updated 2026-12-06",
    lead=("<strong>An LLP or partnership firm needs a valuation when ownership changes hands - a foreign investor coming in, a partner retiring or joining, a sale, a conversion into a company, or a dispute. "
          "For foreign investment in an LLP and transfers between residents and non-residents, the FEMA rules require pricing at a fair price worked out under an internationally accepted valuation method - a resident selling to a non-resident at not less than fair price, and the reverse at not more - certified by a Chartered Accountant, a practising Cost Accountant or an approved valuer, with the transfer reported to the RBI within 60 days of receiving funds. "
          "On the tax side, since the Finance Act 2021 the firm or LLP itself can be taxed when a partner takes out money or assets above their capital balance on reconstitution, so the valuation of assets and goodwill feeds straight into the tax computation. "
          "Net asset value, discounted cash flow and market comparables are the usual methods, chosen to fit the purpose.</strong>"),
    sections=[
        ("/ When a valuation is needed", "As commonly applied.",
         table(["Purpose", "What matters", "Who typically values"], [
             ["Foreign investor buys into an LLP", "FEMA fair price - floor for resident sellers, cap for non-resident sellers", "CA, practising Cost Accountant or approved valuer"],
             ["Partner retires or is paid out", "Firm-level capital gains on excess over capital balance (Finance Act 2021 rules)", "CA or registered valuer, as agreed"],
             ["New partner joins with premium", "Goodwill and capital adjustments in the agreement", "CA or registered valuer"],
             ["Sale of the business", "Price allocation between goodwill, assets and non-compete", "CA or registered valuer"],
             ["Conversion into a company", "Conditions for tax neutrality; share swap values", "CA or registered valuer"],
             ["Dispute or family settlement", "Independent and defensible basis", "Registered valuer"]])
         + ul("<strong>LLP or firm - which structure?</strong> see " + L("llpvs", "LLP vs partnership firm") + ".",
              "<strong>Foreign partners in an LLP:</strong> see " + L("llpreg", "LLP registration with NRI or foreign partners") + ".",
              "<strong>Startups:</strong> see " + L("startup", "how to value an early-stage startup") + ".")),
        ("/ Methods and tax points", "Getting a defensible number.",
         ul("<strong>Net asset value:</strong> book or fair value of assets less liabilities - common for asset-heavy and family firms.",
            "<strong>Discounted cash flow:</strong> future cash flows discounted to today - common for service and growth businesses.",
            "<strong>Market approach:</strong> comparable transactions or multiples where reliable data exists.",
            "<strong>Goodwill on partner exit:</strong> a payout above the capital balance can be taxed in the firm - see " + L("goodwill", "how goodwill is taxed") + ".",
            "<strong>Distribution of assets to partners:</strong> the firm can be taxed on fair value of capital assets or stock given to partners.",
            "<strong>Conversion to a company:</strong> see " + L("llpco", "LLP to private limited conversion") + ".")
         + call_box("LLP and firm valuation", ["Valuation for FDI and FEMA pricing",
                                               "Partner retirement and admission working",
                                               "Reconstitution tax computation",
                                               "Sale and price allocation",
                                               "RBI reporting for foreign partners"],
                    "Purpose, accounts, agreement, valuation date.")
         + sources("RBI FEMA notification and Master Direction on foreign investment in LLPs (fair price, valuer, 60-day reporting); FEM (Non-Debt Instruments) Rules 2019; ICSI FDI material; India Briefing; Income Tax Department page and Taxmann, Lakshmikumaran and Sridharan and ICAI commentary on the Finance Act 2021 reconstitution rules; site guides on LLPs and goodwill.")),
    ],
    faqs=[("How is an LLP valued in India?", "Usually by net asset value, discounted cash flow or a market approach, chosen to fit the purpose - for foreign investment, the method must be internationally accepted."),
          ("Who can value an LLP for FDI?", "A Chartered Accountant, a practising Cost Accountant or an approved valuer from the Central Government panel, under the FEMA rules for LLPs."),
          ("What is the FEMA pricing rule for LLP transfers?", "A resident transferring to a non-resident must receive at least fair price; a non-resident transferring to a resident must receive no more than fair price."),
          ("Is a retiring partner payout taxable for the firm?", "Since the Finance Act 2021, money or assets received by a partner on reconstitution above the capital balance can be taxed as capital gains in the firm or LLP."),
          ("How is goodwill of a partnership firm valued?", "Commonly from future maintainable profits or as part of a DCF or net asset valuation, depending on the purpose and agreement."),
          ("What should I send to start?", "WhatsApp +91 78018 87130 or email info@bharatquantumprospera.com with the purpose, accounts and agreement. Or book a call directly.")],
    related=[(P["llpvs"], "LLP vs partnership firm"),
             (P["goodwill"], "Is goodwill taxable"),
             (P["llpco"], "LLP to private limited conversion"),
             (P["startup"], "How to value an early-stage startup")],
    cta_h="Need an LLP or firm valued?", cta_b=C,
    keywords="valuation of llp, valuation of partnership firm, net worth of partnership firm, valuation report of partnership firm, llp fdi fair price valuation, llp transfer to non resident valuation, partner retirement capital gains firm, reconstitution of firm tax 45(4), valuation of goodwill of partnership firm, llp valuation methods india",
    desc="Valuation of an LLP or partnership firm (2026): needed for foreign investment, partner exits, sales and conversions; FEMA fair price certified by a CA, Cost Accountant or approved valuer; Finance Act 2021 reconstitution tax on partner payouts; NAV, DCF and market methods.",
    howto={"name": "How to get an LLP or firm valued", "description": "Purpose, data, method, use.", "steps": [
        {"name": "Purpose", "text": "Define why the valuation is needed - FDI, partner exit, sale, conversion or dispute."},
        {"name": "Data", "text": "Collect accounts, the agreement, projections and asset details as at the valuation date."},
        {"name": "Method", "text": "Apply NAV, DCF or market methods suited to the purpose and get the report certified."},
        {"name": "Use", "text": "Apply the value for FEMA pricing, tax computation and the partner or sale agreement."}]})]

for p in PAGES:
    html = page(slug=p["slug"], title=p["title"], description=p["desc"], keywords=p["keywords"], hero_kicker=p["kicker"],
                hero_title_html=f'{p["title"]}, <em>{p["em"]}</em>', hero_lead=p["lead"], sections=p["sections"], faqs=p["faqs"],
                related=[(h, "Related", t) for h, t in p["related"]], cta_headline=p["cta_h"], cta_body=p["cta_b"], howto=p["howto"])
    write_page(p["slug"], html)
print("Batch ZT complete")
