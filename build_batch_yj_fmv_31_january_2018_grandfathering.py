# -*- coding: utf-8 -*-
"""Batch YJ (6 Dec 2026): fair market value of shares as on 31 January 2018 (grandfathering) - demand sweep ac350 (6 Dec) found 'fair market
value of shares as on 31 january 2018' (+ nse excel download, moneycontrol, pdf, for capital gain) in all 7 markets; site mentions the date on
two pages but has no dedicated page.
Verified (2+ sources): for listed equity shares, equity-oriented fund units and business trust units acquired before 1 February 2018, the cost
of acquisition is the higher of actual cost and the lower of (a) FMV on 31 January 2018 and (b) sale value (Kotak; TaxGuru; ClearTax; Geojit;
Bajaj Finserv); FMV for listed shares = highest price quoted on a recognised stock exchange on 31 January 2018 (Kotak; Business Standard; ClearTax)
- one source says closing price - attributed; if not traded that day, the highest price on the last earlier trading day (old law text as
commonly summarised); units = NAV on 31 January 2018 (Business Standard; Navi); shares unlisted on 31 January 2018 but listed later / acquired
through specified reorganisations - indexed cost using CII for 2017-18 (Kotak; TaxGuru) - stated as commonly described; the rule carries into
the Income-tax Act 2025 unchanged (Khaitan & Co) - new section number NOT stated. Bonus shares allotted before 31 Jan 2018 use that date's FMV
(Geojit / site bonus page). 12.5% LTCG and annual exemption per site LTCG page - not restated. No fees."""
import advisory_lib as A
from advisory_lib import ul, table, call_box, sources
from build_lib import page, write_page

A.UPDATED = "Last updated: 6 December 2026."
SLUG = "fair-market-value-of-shares-as-on-31-january-2018-grandfathering-ltcg-listed-shares-mutual-funds-highest-price-nav-cost-formula-2026"

P = {
    "ltcg": "ltcg-12-5-percent-new-capital-gains-india-2026.html",
    "bonus": "capital-gains-on-bonus-shares-stock-split-gifted-inherited-shares-india-2026-cost-nil-holding-period-from-allotment-previous-owner-cost.html",
    "stock": "how-to-invest-in-indian-stock-market-from-usa-uk-uae-nri-oci-foreigner-demat-pis-tax-2026.html",
    "inherit": "nri-inherited-shares-mutual-funds-india-transmission-nominee-legal-heir-tax-on-sale-repatriation-2026.html",
}
def L(k, t):
    return f'<a href="{P[k]}">{t}</a>'

C = ("WhatsApp +91 78018 87130 or email info@bharatquantumprospera.com with the shares or funds sold, purchase dates and prices, sale details and "
     "your residential status. Or book a call directly.")
PAGES = [dict(
    slug=SLUG,
    title="Fair Market Value of Shares as on 31 January 2018 (2026): Grandfathering for Listed Shares and Equity Funds, Highest Price vs NAV, and the Cost Formula",
    em="old shareholdings get a stepped-up cost - if you apply the formula correctly in Schedule 112A.",
    kicker="/ Investors, NRIs and families selling shares or equity funds bought before February 2018 &middot; Capital gains &middot; Updated 2026-12-06",
    lead=("<strong>For listed equity shares, equity-oriented fund units and business trust units bought before 1 February 2018, the cost for long-term capital gains is the higher of what you actually paid and the lower of (a) the fair market value on 31 January 2018 and (b) the sale price. "
          "For listed shares the fair market value is the highest price quoted on a recognised stock exchange on 31 January 2018 (one source says closing price - most use the highest); for fund units it is the NAV on that date. "
          "Shares that were unlisted on 31 January 2018 and listed later follow a different, indexed-cost route. "
          "The rule continues under the Income-tax Act 2025 - but mistakes in Schedule 112A are common, especially with bonus shares, splits, mergers and inherited holdings.</strong>"),
    sections=[
        ("/ The grandfathering formula", "As commonly applied.",
         table(["Item", "Position"], [
             ["Covered", "Listed equity shares, equity-oriented fund units, business trust units bought before 1 February 2018"],
             ["Cost of acquisition", "Higher of actual cost and the lower of (FMV on 31 Jan 2018, sale value)"],
             ["FMV - listed shares", "Highest price quoted on a recognised stock exchange on 31 January 2018"],
             ["Not traded that day", "Highest price on the last trading day before 31 January 2018"],
             ["FMV - fund units", "NAV on 31 January 2018"],
             ["Unlisted on 31 Jan 2018, listed later", "Indexed cost using the 2017-18 cost inflation index, as commonly described"],
             ["Under the new Act", "The 31 January 2018 rule continues"]])
         + ul("<strong>Current LTCG rate and exemption:</strong> see " + L("ltcg", "LTCG at 12.5% and the new capital gains rules") + ".",
              "<strong>Bonus shares, splits, gifts and inheritance:</strong> see " + L("bonus", "capital gains on bonus, split, gifted and inherited shares") + ".",
              "<strong>Inherited holdings for NRIs:</strong> see " + L("inherit", "NRI inherited shares and mutual funds") + ".")),
        ("/ Worked logic and common mistakes", "How the formula plays out.",
         ul("<strong>Bought low, FMV higher, sold higher:</strong> cost becomes the 31 January 2018 FMV - gains before that date are not taxed.",
            "<strong>Sold below the FMV:</strong> cost is capped at the sale price if that is higher than actual cost - no artificial loss.",
            "<strong>Bought above the FMV:</strong> actual cost applies.",
            "<strong>Bonus shares before 31 January 2018:</strong> FMV on that date is generally used, not nil.",
            "<strong>Mergers and demergers:</strong> trace cost through the scheme before applying the formula.",
            "<strong>NRIs selling through PIS or demat:</strong> see " + L("stock", "investing in Indian shares from abroad") + ".")
         + call_box("capital gains on old holdings", ["Grandfathered cost working, scrip by scrip",
                                                      "Schedule 112A preparation",
                                                      "Bonus, split, merger and inherited share tracing",
                                                      "NRI TDS and lower deduction",
                                                      "Notice replies on capital gains"],
                    "Holdings sold, purchase dates, sale details.")
         + sources("Finance Act 2018 grandfathering provisions as carried into the Income-tax Act 2025 (Khaitan &amp; Co summary); Kotak; TaxGuru; ClearTax; Geojit; Bajaj Finserv; Business Standard; Navi; freefincal on splits and Schedule 112A.")),
    ],
    faqs=[("What is the fair market value of shares on 31 January 2018?", "For listed shares, the highest price quoted on a recognised stock exchange on that date; for equity fund units, the NAV on that date."),
          ("How is the cost calculated under grandfathering?", "The higher of actual cost and the lower of the 31 January 2018 fair market value and the sale price."),
          ("What if the share was not traded on 31 January 2018?", "The highest price on the last trading day before 31 January 2018 is generally used."),
          ("Does grandfathering apply to shares listed after 31 January 2018?", "Not in the same way - shares unlisted on that date and listed later follow an indexed-cost route using the 2017-18 cost inflation index, as commonly described."),
          ("Does the rule continue under the Income-tax Act 2025?", "Yes - the 31 January 2018 grandfathering continues under the new Act."),
          ("What should I send to start?", "WhatsApp +91 78018 87130 or email info@bharatquantumprospera.com with the holdings sold and purchase dates. Or book a call directly.")],
    related=[(P["ltcg"], "LTCG at 12.5% and the new rules"),
             (P["bonus"], "Bonus, split, gifted and inherited shares"),
             (P["inherit"], "NRI inherited shares and mutual funds"),
             (P["stock"], "Investing in Indian shares from abroad")],
    cta_h="Selling shares bought before 2018?", cta_b=C,
    keywords="fair market value of shares as on 31 january 2018, fmv 31 january 2018, grandfathering ltcg, grandfathering rule shares, nav 31 january 2018 mutual fund, highest price 31 january 2018 nse, schedule 112a grandfathering, cost of acquisition grandfathering formula, grandfathering income tax act 2025, ltcg on shares bought before 2018",
    desc="Fair market value of shares as on 31 January 2018: for listed shares bought before 1 February 2018, cost is the higher of actual cost and the lower of the 31 Jan 2018 FMV (highest quoted price; NAV for funds) and sale price; continues under the Income-tax Act 2025.",
    howto={"name": "How to compute grandfathered cost for shares", "description": "Check, FMV, formula, report.", "steps": [
        {"name": "Check", "text": "Confirm the shares or units were bought before 1 February 2018 and were listed on 31 January 2018."},
        {"name": "FMV", "text": "Find the highest quoted price (or NAV for funds) on 31 January 2018."},
        {"name": "Formula", "text": "Take the higher of actual cost and the lower of FMV and sale price."},
        {"name": "Report", "text": "Enter scrip-wise details in Schedule 112A of the return."}]})]

for p in PAGES:
    html = page(slug=p["slug"], title=p["title"], description=p["desc"], keywords=p["keywords"], hero_kicker=p["kicker"],
                hero_title_html=f'{p["title"]}, <em>{p["em"]}</em>', hero_lead=p["lead"], sections=p["sections"], faqs=p["faqs"],
                related=[(h, "Related", t) for h, t in p["related"]], cta_headline=p["cta_h"], cta_body=p["cta_b"], howto=p["howto"])
    write_page(p["slug"], html)
print("Batch YJ complete")
