# -*- coding: utf-8 -*-
"""Batch UP (1 Dec 2026): Capital gains on bonus shares, stock splits and gifted / inherited shares - cost and holding period. Verified from
2+ sources: bonus shares - cost of acquisition nil (old section 55(2)(aa); ITAT Bangalore Zash Traders; studycafe; Geojit; eztax), holding
period from date of allotment (Income Tax Department guidance; Business Today on RIL bonus 2025); for bonus shares allotted before 1 February
2018 the 31 January 2018 market value can be used (site LTCG page); stock split - original cost spread across the larger number of shares
(Upstox; eztax) - holding period from original purchase stated as commonly described (no statutory citation found - attributed); gifted or
inherited shares - cost and holding period of the previous owner (Income Tax Department page on gift / will; eztax), gift from a relative
not taxed in recipient hands (site gifts page). Listed equity rates per site LTCG page: over 12 months 12.5% above INR 1.25 lakh, else 20%.
Rights entitlement rules not detailed (sources thin). No fees."""
import advisory_lib as A
from advisory_lib import ul, table, call_box, sources
from build_lib import page, write_page

A.UPDATED = "Last updated: 1 December 2026."
SLUG = "capital-gains-on-bonus-shares-stock-split-gifted-inherited-shares-india-2026-cost-nil-holding-period-from-allotment-previous-owner-cost"

P = {
    "ltcg": "ltcg-12-5-percent-new-capital-gains-india-2026.html",
    "gift": "are-gifts-taxable-in-india-2026-50000-rule-gift-from-relatives-exempt-marriage-will-inheritance-section-56-2-x-section-92-2-m.html",
    "inh": "nri-inherited-shares-mutual-funds-india-transmission-nominee-legal-heir-tax-on-sale-repatriation-2026.html",
    "cg": "capital-gains-tax-hub-india-2026-ltcg-12-5-percent-stcg-property-section-54-now-82-54ec-now-85-mutual-funds-losses-nri.html",
    "loss": "set-off-and-carry-forward-of-capital-losses-india-short-term-long-term-8-years-file-by-due-date-new-regime-tax-loss-harvesting-2026.html",
    "clb": "clubbing-of-income-india-spouse-minor-child-section-64-gift-to-wife-1500-exemption-huf-2026.html",
}
def L(k, t):
    return f'<a href="{P[k]}">{t}</a>'

C = ("WhatsApp +91 78018 87130 or email info@bharatquantumprospera.com with your demat holding statement, the corporate action details "
     "and, for gifted or inherited shares, the previous owner's purchase records. Or book a call directly.")
PAGES = [dict(
    slug=SLUG,
    title="Capital Gains on Bonus Shares, Stock Splits and Gifted or Inherited Shares (2026): Nil Cost for Bonus, Holding Period from Allotment and the Previous Owner Rule",
    em="selling bonus shares soon after allotment can mean short-term tax on the full price.",
    kicker="/ Shareholders, investors and families receiving shares &middot; Income tax &middot; Updated 2026-12-01",
    lead=("<strong>Bonus shares have a cost of nil for capital gains, and their holding period starts on the date of allotment - so selling them within 12 months can make the whole sale price a short-term gain. "
          "In a stock split, your original cost is spread over the larger number of shares. "
          "Shares received as a gift or inheritance take the previous owner's cost and holding period, and a gift from a relative is not taxed when received.</strong>"),
    sections=[
        ("/ The rules at a glance", "Cost and holding period.",
         table(["How you got the shares", "Cost for capital gains", "Holding period from"], [
             ["Bonus issue", "Nil", "Date of allotment"],
             ["Bonus allotted before 1 February 2018", "31 January 2018 market value may apply", "Date of allotment"],
             ["Stock split", "Original cost spread across new shares", "Original purchase (as commonly described)"],
             ["Gift from a relative", "Previous owner's cost", "Previous owner's purchase date"],
             ["Inheritance", "Previous owner's cost", "Previous owner's purchase date"],
             ["Ordinary purchase", "Price paid", "Purchase date"]])
         + ul("<strong>Rates:</strong> listed shares held over 12 months - 12.5% above INR 1.25 lakh a year; otherwise 20% - see " + L("ltcg", "LTCG rules") + ".",
              "<strong>Gift tax:</strong> gifts from relatives are not taxed on receipt - see " + L("gift", "gift tax") + ".",
              "<strong>Rights shares:</strong> rules depend on whether the entitlement is used, renounced or sold - check before selling.")),
        ("/ Planning a sale", "Practical points.",
         ul("<strong>Sell original shares first?</strong> the order you sell in changes the gain - original shares carry cost and an older holding date.",
            "<strong>Wait 12 months on bonus shares:</strong> to move from short-term to long-term treatment.",
            "<strong>Keep records:</strong> for gifted or inherited shares, get the previous owner's purchase details - see " + L("inh", "inherited shares") + ".",
            "<strong>Gifts to spouse:</strong> income from shares gifted to a spouse can be clubbed - see " + L("clb", "clubbing") + ".",
            "<strong>Losses:</strong> offset gains with capital losses - see " + L("loss", "capital loss set-off") + ".",
            "<strong>Bigger picture:</strong> see the " + L("cg", "capital gains hub") + ".")
         + call_box("shares from bonus, split, gift or inheritance", ["Cost and holding period working",
                                                                      "Sale order planning",
                                                                      "Grandfathering check",
                                                                      "Capital gains reporting",
                                                                      "Return filing"],
                    "Demat statement, corporate action details, previous owner records.")
         + sources("Income-tax Act, 1961 sections 2(42A), 49 and 55; Income Tax Department guidance on holding period and on gift / will; ITAT Bangalore - Zash Traders; Business Today, studycafe, Geojit, eztax, Upstox.")),
    ],
    faqs=[("What is the cost of bonus shares for capital gains?", "Nil. The whole sale price is the gain, except bonus shares allotted before 1 February 2018 where the 31 January 2018 value may apply."),
          ("When does the holding period of bonus shares start?", "From the date of allotment of the bonus shares."),
          ("How is cost calculated after a stock split?", "The original cost is spread across the larger number of shares."),
          ("What is the cost of shares received as a gift?", "The cost to the previous owner, and the holding period includes the previous owner's period."),
          ("Is a gift of shares from a relative taxable?", "No, not when received; tax arises only when the shares are sold."),
          ("What should I send to start?", "WhatsApp +91 78018 87130 or email info@bharatquantumprospera.com with your demat statement and corporate action details. Or book a call directly.")],
    related=[(P["ltcg"], "LTCG at 12.5%"),
             (P["gift"], "Are gifts taxable?"),
             (P["inh"], "Inherited shares and mutual funds"),
             (P["cg"], "Capital gains tax hub")],
    cta_h="Selling bonus, split or gifted shares?", cta_b=C,
    keywords="bonus shares capital gains, cost of bonus shares nil, holding period bonus shares, stock split capital gains cost, gifted shares capital gains, inherited shares cost of acquisition, previous owner holding period shares, bonus shares short term capital gain, bonus shares before 2018 grandfathering, gift of shares tax india",
    desc="Capital gains on bonus shares, splits and gifted or inherited shares: bonus shares cost nil and holding period from allotment; split spreads original cost; gifted or inherited shares take previous owner's cost and holding period; gifts from relatives not taxed on receipt.",
    howto={"name": "How to compute gains on bonus or gifted shares", "description": "Identify, cost, date, compute.", "steps": [
        {"name": "Identify", "text": "How each lot of shares was received."},
        {"name": "Cost", "text": "Nil for bonus; spread for splits; previous owner's for gifts."},
        {"name": "Date", "text": "Allotment date for bonus; previous owner's date for gifts."},
        {"name": "Compute", "text": "Apply short- or long-term rates and report."}]})]

for p in PAGES:
    html = page(slug=p["slug"], title=p["title"], description=p["desc"], keywords=p["keywords"], hero_kicker=p["kicker"],
                hero_title_html=f'{p["title"]}, <em>{p["em"]}</em>', hero_lead=p["lead"], sections=p["sections"], faqs=p["faqs"],
                related=[(h, "Related", t) for h, t in p["related"]], cta_headline=p["cta_h"], cta_body=p["cta_b"], howto=p["howto"])
    write_page(p["slug"], html)
print("Batch UP complete")
