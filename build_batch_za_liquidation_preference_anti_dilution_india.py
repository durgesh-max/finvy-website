# -*- coding: utf-8 -*-
"""Batch ZA (6 Dec 2026): liquidation preference and anti-dilution in Indian startup deals - demand sweep ac362 (6 Dec) found 'liquidation preference
meaning / waterfall / stack / explained / clause' and 'anti dilution clause meaning / example / for founders / in sha / template' in all 7 markets;
site's VC term sheet page mentions these only briefly.
Verified (2+ sources): in India investor rights are usually carried by compulsorily convertible preference shares (CCPS), with anti-dilution
implemented as an adjustment to the conversion ratio (KSandK; Mondaq down-round article; Treelife; law.asia); broad-based weighted average is the
market norm and full ratchet is rare (Mondaq; law.asia - worked example Rs 100 to about Rs 93.33 under BBWA vs Rs 60 under full ratchet); for
non-resident investors the price or conversion formula must be fixed upfront and conversion cannot be at a price below fair value at the time of
issue under FEMA pricing rules (ICSI FDI presentation; Taxmann; KSandK) - how a ratchet below that floor is enforced is not settled - attributed;
Companies Act section 53 bars issue below face value (Taxmann); liquidation preference - 1x non-participating common, participating and seniority
variations; preference shares carry a preferential right to capital on winding up (Companies Act preference share definition) - commonly described.
No fees."""
import advisory_lib as A
from advisory_lib import ul, table, call_box, sources
from build_lib import page, write_page

A.UPDATED = "Last updated: 6 December 2026."
SLUG = "liquidation-preference-and-anti-dilution-india-2026-meaning-1x-non-participating-waterfall-broad-based-weighted-average-full-ratchet-ccps-fema-floor"

P = {
    "ts": "vc-term-sheet-india-key-terms.html",
    "conv": "convertible-instruments-india-ccd-ccps.html",
    "drag": "drag-along-tag-along-rights-india-2026-meaning-difference-clause-enforceability-shareholders-agreement-articles-section-58-fema-pricing.html",
    "val": "fema-valuation-report-india-foreign-investment-fair-value-validity-90-days-2026.html",
    "seed": "seed-vs-series-a.html",
}
def L(k, t):
    return f'<a href="{P[k]}">{t}</a>'

C = ("WhatsApp +91 78018 87130 or email info@bharatquantumprospera.com with the round, the instrument (CCPS, CCD, SAFE-style note), the "
     "term sheet clauses on preference and anti-dilution, and whether investors are outside India. Or book a call directly.")
PAGES = [dict(
    slug=SLUG,
    title="Liquidation Preference and Anti-Dilution in Indian Startup Deals (2026): Meaning, 1x Non-Participating, the Exit Waterfall, Weighted Average vs Full Ratchet, and the FEMA Price Floor",
    em="the two clauses that decide who gets paid first in an exit - and how much a down round hurts founders.",
    kicker="/ Founders raising seed to Series B, angel and VC investors, CFOs &middot; Fundraising terms &middot; Updated 2026-12-06",
    lead=("<strong>A liquidation preference says investors get their money back - usually 1x their investment - before founders and other shareholders share the rest when the company is sold or wound up; in a non-participating preference they take the higher of that 1x or their share as if converted, while a participating preference lets them take both. "
          "Anti-dilution protects investors if a later round is priced lower, by adjusting the conversion ratio of their preference shares - broad-based weighted average is the Indian market norm and full ratchet is rare. "
          "In India these rights usually sit in compulsorily convertible preference shares (CCPS), and for foreign investors FEMA pricing rules fix the conversion price or formula upfront and do not allow conversion below fair value at the time of issue - which limits how far an anti-dilution adjustment can go.</strong>"),
    sections=[
        ("/ How the terms work", "As commonly used in Indian deals.",
         table(["Term", "What it means"], [
             ["1x non-participating preference", "Investor takes the higher of its money back or its as-converted share"],
             ["Participating preference", "Investor takes its money back and also shares the rest"],
             ["Multiple (2x, 3x)", "Investor gets a multiple of its investment first - rare in balanced deals"],
             ["Seniority / stack", "Later investors paid before earlier ones, or all paid together (pari passu)"],
             ["Broad-based weighted average", "Conversion price lowered in proportion to the size and price of the down round"],
             ["Full ratchet", "Conversion price reset to the new lower price - rare in India"],
             ["FEMA floor (foreign investors)", "Conversion price or formula fixed upfront; not below fair value at issue"]])
         + ul("<strong>Example from commentary:</strong> a Rs 100 conversion price might move to about Rs 93 under weighted average but to Rs 60 under full ratchet after a Rs 60 down round.",
              "<strong>Other key terms:</strong> see " + L("ts", "VC term sheet key terms in India") + ".",
              "<strong>Instruments:</strong> see " + L("conv", "CCDs and CCPS explained") + ".")),
        ("/ What founders and CFOs should check", "Practical points.",
         ul("<strong>Model the waterfall:</strong> run exit values through the preference stack before signing.",
            "<strong>Push for 1x non-participating:</strong> it is the common balanced position.",
            "<strong>Prefer broad-based weighted average:</strong> and carve out ESOP grants and small issues.",
            "<strong>Check the FEMA floor:</strong> for foreign investors, confirm the conversion formula respects fair value at issue - see " + L("val", "FEMA valuation report") + ".",
            "<strong>Mirror in the articles:</strong> as with exit rights - see " + L("drag", "drag-along and tag-along rights") + ".",
            "<strong>Stage matters:</strong> see " + L("seed", "seed vs Series A") + " for how terms tighten as rounds grow.")
         + call_box("fundraising terms", ["Waterfall and cap table modelling",
                                          "CCPS and conversion formula review",
                                          "FEMA valuation and pricing",
                                          "FC-GPR and allotment filings",
                                          "Down-round planning"],
                    "Round, instrument, clauses, foreign investors.")
         + sources("Companies Act 2013 (preference shares, section 53); FEMA (Non-Debt Instruments) Rules 2019 pricing guidelines; KSandK on CCPS; Mondaq on down rounds in India; law.asia on anti-dilution; Treelife; Taxmann; ICSI FDI material; Nishith Desai.")),
    ],
    faqs=[("What is a liquidation preference?", "A term that lets investors get their money back - usually 1x - before others share the proceeds on a sale or winding up."),
          ("What is the difference between participating and non-participating preference?", "Non-participating investors take the higher of their preference or their as-converted share; participating investors take both."),
          ("What is an anti-dilution clause?", "A protection that adjusts investors' conversion ratio if a later round is priced lower; broad-based weighted average is common, full ratchet is rare."),
          ("How is anti-dilution done in India?", "Usually by adjusting the conversion ratio of compulsorily convertible preference shares held by investors."),
          ("Does FEMA limit anti-dilution for foreign investors?", "Yes - the conversion price or formula must be fixed upfront and conversion cannot be below fair value at the time of issue, which caps the adjustment."),
          ("What should I send to start?", "WhatsApp +91 78018 87130 or email info@bharatquantumprospera.com with the round and term sheet clauses. Or book a call directly.")],
    related=[(P["ts"], "VC term sheet key terms"),
             (P["conv"], "CCDs and CCPS"),
             (P["drag"], "Drag-along and tag-along rights"),
             (P["val"], "FEMA valuation report")],
    cta_h="Reviewing a term sheet?", cta_b=C,
    keywords="liquidation preference meaning, liquidation preference waterfall, 1x non participating liquidation preference, participating vs non participating preference, anti dilution clause meaning, broad based weighted average, full ratchet anti dilution, anti dilution india ccps, fema conversion price floor, liquidation preference stack",
    desc="Liquidation preference and anti-dilution in Indian startup deals (2026): 1x non-participating vs participating, seniority and the waterfall; broad-based weighted average is the norm, full ratchet rare; via CCPS conversion ratios; FEMA fixes conversion upfront and not below fair value at issue for foreign investors.",
    howto={"name": "How to review preference and anti-dilution terms", "description": "Model, negotiate, check, record.", "steps": [
        {"name": "Model", "text": "Run several exit values through the liquidation preference waterfall."},
        {"name": "Negotiate", "text": "Aim for 1x non-participating and broad-based weighted average with carve-outs."},
        {"name": "Check", "text": "For foreign investors, confirm the conversion formula meets the FEMA fair value floor."},
        {"name": "Record", "text": "Reflect the terms in the CCPS terms and the articles of association."}]})]

for p in PAGES:
    html = page(slug=p["slug"], title=p["title"], description=p["desc"], keywords=p["keywords"], hero_kicker=p["kicker"],
                hero_title_html=f'{p["title"]}, <em>{p["em"]}</em>', hero_lead=p["lead"], sections=p["sections"], faqs=p["faqs"],
                related=[(h, "Related", t) for h, t in p["related"]], cta_headline=p["cta_h"], cta_body=p["cta_b"], howto=p["howto"])
    write_page(p["slug"], html)
print("Batch ZA complete")
