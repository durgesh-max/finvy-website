# -*- coding: utf-8 -*-
"""Batch ZE (6 Dec 2026): capital gains on rights issue shares and rights entitlements - demand sweep ac363 (6 Dec) found 'how to calculate capital
gain on right issue of shares', 'what happens to shares after merger' and related queries in all 7 markets; site's bonus / split page mentions
rights issues once; merger and demerger pages cover company-level process.
Verified (2+ sources): cost of rights shares subscribed is the amount paid to the company, and their holding period runs from the date of allotment
(EZTax; tax ready-reckoner via Tax Management India; Income Tax Department section text); cost of a rights entitlement renounced by the shareholder is
nil, and its holding period runs from the date of offer to the date of renouncement - so a gain on selling the entitlement is usually short-term
(Income Tax Department section 55 text; TaxTMI / manual summaries); purchaser of a renounced entitlement - cost commonly described as the price paid
for the entitlement plus the amount paid to the company - stated as commonly described (not separately verified); shares received in an
amalgamation or demerger in exchange - generally not treated as a transfer for the shareholder, with cost and holding period carried from the old
shares, apportioned in a demerger (site amalgamation and demerger pages) - old section references only as given on those pages, new-Act numbers
NOT stated. STT / exchange-traded entitlement treatment NOT stated. No fees."""
import advisory_lib as A
from advisory_lib import ul, table, call_box, sources
from build_lib import page, write_page

A.UPDATED = "Last updated: 6 December 2026."
SLUG = "capital-gains-on-rights-issue-shares-and-rights-entitlements-india-2026-cost-holding-period-renouncement-nil-cost-merger-demerger-shares"

P = {
    "bonus": "capital-gains-on-bonus-shares-stock-split-gifted-inherited-shares-india-2026-cost-nil-holding-period-from-allotment-previous-owner-cost.html",
    "amalg": "amalgamation-in-india-merger-of-companies-process-nclt-section-233-fast-track-tax-neutral-section-2-1b-47-vi-72a-losses-2026.html",
    "demerger": "demerger-in-india-meaning-process-nclt-section-230-232-tax-neutral-section-2-19aa-47-vib-72a-cost-of-shares-examples-2026.html",
    "fmv": "fair-market-value-of-shares-as-on-31-january-2018-grandfathering-ltcg-listed-shares-mutual-funds-highest-price-nav-cost-formula-2026.html",
    "loss": "set-off-and-carry-forward-of-capital-losses-india-short-term-long-term-8-years-file-by-due-date-new-regime-tax-loss-harvesting-2026.html",
}
def L(k, t):
    return f'<a href="{P[k]}">{t}</a>'

C = ("WhatsApp +91 78018 87130 or email info@bharatquantumprospera.com with the company, dates of the rights offer, allotment or renouncement, "
     "amounts paid or received, and any merger or demerger the shares went through. Or book a call directly.")
PAGES = [dict(
    slug=SLUG,
    title="Capital Gains on Rights Issue Shares and Rights Entitlements in India (2026): Cost and Holding Period, Selling or Renouncing Your Rights, and Shares Received in Mergers",
    em="each layer - original shares, rights shares, entitlements - has its own cost and its own clock.",
    kicker="/ Investors, employees and shareholders of companies doing rights issues, mergers or demergers &middot; Capital gains &middot; Updated 2026-12-06",
    lead=("<strong>Rights shares you subscribe for are a separate holding: their cost is what you paid the company and their holding period starts on the date of allotment, not when you bought the original shares. "
          "If you renounce or sell your rights entitlement instead, its cost is nil and its holding period runs only from the offer date to the renouncement date, so the gain is usually short-term. "
          "Someone who buys a renounced entitlement is commonly treated as having a cost equal to the price paid for the entitlement plus the amount paid to the company. "
          "Shares received in exchange in a merger or demerger are generally not taxed at that point - the cost and holding period carry over from the old shares, split between companies in a demerger. "
          "Getting these layers right matters most when you finally sell.</strong>"),
    sections=[
        ("/ Cost and holding period at a glance", "As commonly applied.",
         table(["Holding", "Cost of acquisition", "Holding period starts"], [
             ["Original shares", "Price paid (grandfathering if bought before February 2018 and listed)", "Date of purchase"],
             ["Rights shares subscribed", "Amount paid to the company", "Date of allotment"],
             ["Rights entitlement renounced / sold", "Nil", "Date of offer, ending on renouncement"],
             ["Rights entitlement bought from someone else", "Commonly: price paid plus amount paid to the company", "Allotment of the shares, as commonly treated"],
             ["Bonus shares", "Nil (special rules for pre-2018 bonus)", "Date of allotment"],
             ["Shares received in a merger", "Cost of old shares carried over", "Includes the old holding period"],
             ["Shares received in a demerger", "Cost of old shares apportioned between companies", "Includes the old holding period"]])
         + ul("<strong>Bonus, split, gifted and inherited shares:</strong> see " + L("bonus", "capital gains on bonus and split shares") + ".",
              "<strong>Shares bought before February 2018:</strong> see " + L("fmv", "the 31 January 2018 fair market value rule") + ".",
              "<strong>Mergers and demergers:</strong> see " + L("amalg", "amalgamation") + " and " + L("demerger", "demerger") + ".")),
        ("/ Practical points", "Avoiding common mistakes.",
         ul("<strong>Track rights shares separately:</strong> do not merge their cost or dates with the original lot.",
            "<strong>Selling the entitlement:</strong> the whole sale price is usually short-term gain, as the cost is nil.",
            "<strong>Short-term or long-term:</strong> each lot's own holding period decides the rate.",
            "<strong>After a merger:</strong> carry over the old cost and dates - do not use the market price on the record date.",
            "<strong>After a demerger:</strong> apportion cost using the ratio the company announces.",
            "<strong>Losses:</strong> short-term losses on entitlements can be set off - see " + L("loss", "set-off of capital losses") + ".")
         + call_box("corporate-action capital gains", ["Lot-by-lot cost and holding working",
                                                       "Rights, bonus, split and buyback history",
                                                       "Merger and demerger cost apportionment",
                                                       "Schedule CG / 112A preparation",
                                                       "NRI TDS and lower deduction"],
                    "Company, dates, amounts, corporate actions.")
         + sources("Income Tax Department section text and tutorials on cost of acquisition and rights renouncement; tax ready-reckoner summaries (Tax Management India, TaxTMI); EZTax; site guides on amalgamation, demerger, bonus shares and grandfathering.")),
    ],
    faqs=[("How is capital gain calculated on rights issue shares?", "Cost is the amount paid to the company and the holding period starts on the allotment date; the gain is sale price minus that cost."),
          ("What is the tax on selling rights entitlements?", "The cost of a renounced entitlement is nil and its holding period runs from the offer date to renouncement, so the gain is usually short-term."),
          ("What is the cost for someone who buys a rights entitlement?", "Commonly treated as the price paid for the entitlement plus the amount paid to the company for the shares."),
          ("What happens to my shares after a merger?", "Shares received in exchange are generally not taxed then; the old cost and holding period carry over to the new shares."),
          ("How is cost split after a demerger?", "The cost of the original shares is apportioned between the two companies using the ratio prescribed for the demerger."),
          ("What should I send to start?", "WhatsApp +91 78018 87130 or email info@bharatquantumprospera.com with dates and amounts. Or book a call directly.")],
    related=[(P["bonus"], "Bonus, split, gifted and inherited shares"),
             (P["fmv"], "31 January 2018 fair market value rule"),
             (P["amalg"], "Amalgamation - merger of companies"),
             (P["demerger"], "Demerger in India")],
    cta_h="Rights issue or merger in your portfolio?", cta_b=C,
    keywords="capital gain on rights issue shares, how to calculate capital gain on right issue of shares, rights entitlement tax india, renounce rights shares tax, cost of rights shares, holding period rights shares, shares after merger tax, demerger cost apportionment, rights entitlement short term capital gain, corporate action capital gains india",
    desc="Capital gains on rights issue shares and entitlements (2026): rights shares cost what you paid with holding from allotment; renounced entitlements have nil cost and are usually short-term; merger shares carry over old cost and holding, apportioned in demergers.",
    howto={"name": "How to compute gains on rights shares and entitlements", "description": "Separate, cost, period, report.", "steps": [
        {"name": "Separate", "text": "Track original shares, rights shares and entitlements as separate lots."},
        {"name": "Cost", "text": "Use the amount paid for rights shares and nil for renounced entitlements."},
        {"name": "Period", "text": "Measure each lot from its own start date to decide short or long term."},
        {"name": "Report", "text": "Report each lot correctly in the capital gains schedules of the return."}]})]

for p in PAGES:
    html = page(slug=p["slug"], title=p["title"], description=p["desc"], keywords=p["keywords"], hero_kicker=p["kicker"],
                hero_title_html=f'{p["title"]}, <em>{p["em"]}</em>', hero_lead=p["lead"], sections=p["sections"], faqs=p["faqs"],
                related=[(h, "Related", t) for h, t in p["related"]], cta_headline=p["cta_h"], cta_body=p["cta_b"], howto=p["howto"])
    write_page(p["slug"], html)
print("Batch ZE complete")
