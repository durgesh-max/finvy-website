# -*- coding: utf-8 -*-
"""Batch UO (1 Dec 2026): Tax on SWP, STP and mutual fund switches. Verified from 2+ sources: each SWP instalment is a redemption of units;
only the capital gain portion is taxable, units redeemed on FIFO, holding period per batch (DSP, INDmoney, Upstox, Shriram, Bajaj AMC);
equity-oriented funds - STCG 20% for 12 months or less, LTCG 12.5% above the annual INR 1.25 lakh exemption shared across equity gains
(INDmoney, Upstox, Nippon, DSP); debt funds - no INR 1.25 lakh exemption; units of specified debt funds bought on or after 1 April 2023 taxed
at slab regardless of holding (INDmoney; site mutual fund page); switch between schemes is a redemption and taxable on holding period
(m.Stock, Upstox, Angel One); STP is a series of switches, each transfer taxable (Policybazaar, m.Stock); regular-to-direct switch is a
redemption under the switch rule (inference - stated as such). Policybazaar / Angel One figures that conflict with the 12.5% rate were
disregarded. No fees."""
import advisory_lib as A
from advisory_lib import ul, table, call_box, sources
from build_lib import page, write_page

A.UPDATED = "Last updated: 1 December 2026."
SLUG = "swp-stp-mutual-fund-switch-tax-india-2026-only-gain-taxable-fifo-equity-12-5-ltcg-1-25-lakh-20-stcg-debt-slab-regular-to-direct"

P = {
    "mf": "mutual-fund-taxation-india-2026-equity-debt-hybrid-ltcg-12-5-stcg-20-examples.html",
    "cg": "capital-gains-tax-hub-india-2026-ltcg-12-5-percent-stcg-property-section-54-now-82-54ec-now-85-mutual-funds-losses-nri.html",
    "loss": "set-off-and-carry-forward-of-capital-losses-india-short-term-long-term-8-years-file-by-due-date-new-regime-tax-loss-harvesting-2026.html",
    "ret": "retirement-tax-hub-india-2026-gratuity-leave-encashment-vrs-pension-pf-withdrawal-superannuation-senior-citizen-75-no-itr.html",
    "div": "is-dividend-income-taxable-in-india-2026-slab-rate-tds-10-percent-above-10000-nri-20-percent-dtaa-no-interest-deduction-buyback-capital-gains.html",
}
def L(k, t):
    return f'<a href="{P[k]}">{t}</a>'

C = ("WhatsApp +91 78018 87130 or email info@bharatquantumprospera.com with your mutual fund capital gains statement, SWP or STP details "
     "and your other income. Or book a call directly.")
PAGES = [dict(
    slug=SLUG,
    title="Tax on SWP, STP and Mutual Fund Switches in India (2026): Only the Gain Is Taxed, FIFO, Equity LTCG 12.5% Above INR 1.25 Lakh, STCG 20%, Debt at Slab and Regular-to-Direct Switches",
    em="every withdrawal and every switch is a sale - but only the gain inside it is taxed.",
    kicker="/ Retirees using SWP, investors using STP, anyone switching funds &middot; Income tax &middot; Updated 2026-12-01",
    lead=("<strong>A systematic withdrawal plan (SWP) does not make your whole withdrawal taxable. Each instalment redeems units, and only the capital gain inside it is taxed, with the oldest units redeemed first. "
          "For equity funds, gains on units held over 12 months are taxed at 12.5% above the yearly INR 1.25 lakh exemption, and shorter holdings at 20%; specified debt fund units bought from 1 April 2023 are taxed at your slab rate. "
          "Switches between schemes - and each instalment of an STP - are redemptions too, so they can trigger tax.</strong>"),
    sections=[
        ("/ The rules at a glance", "What is taxed.",
         table(["Transaction", "Treatment (as reported)"], [
             ["SWP instalment", "Redemption; only the gain portion is taxed"],
             ["Order of units", "First in, first out (oldest units first)"],
             ["Equity fund, held over 12 months", "LTCG 12.5% above INR 1.25 lakh a year"],
             ["Equity fund, held 12 months or less", "STCG 20%"],
             ["Specified debt fund units bought from 1 April 2023", "Slab rate, any holding period"],
             ["Switch between schemes", "Redemption and fresh purchase; taxable"],
             ["STP instalment", "Each transfer is a switch; taxable"],
             ["Regular to direct plan", "A switch, so treated as a redemption"]])
         + ul("<strong>Shared exemption:</strong> the INR 1.25 lakh limit covers all your listed equity gains for the year, not each fund.",
              "<strong>No exemption for debt:</strong> debt fund gains do not get the INR 1.25 lakh relief.",
              "<strong>Full rules:</strong> see " + L("mf", "mutual fund taxation") + ".")),
        ("/ Planning withdrawals", "Practical points.",
         ul("<strong>SWP vs dividend option:</strong> SWP taxes only the gain; IDCW payouts are fully taxable as dividends - see " + L("div", "dividend tax") + ".",
            "<strong>Use the exemption:</strong> spread equity redemptions to stay within INR 1.25 lakh a year where possible.",
            "<strong>Time your switches:</strong> wait past 12 months on equity units before switching where the gain is large.",
            "<strong>Losses:</strong> book losses to offset gains - see " + L("loss", "capital loss set-off") + ".",
            "<strong>Retirees:</strong> SWP can be a tax-efficient income stream - see the " + L("ret", "retirement tax hub") + ".",
            "<strong>Report correctly:</strong> use the capital gains statement from your fund house or registrar when filing.")
         + call_box("SWP and mutual fund tax", ["SWP and STP tax planning",
                                                "Switch and rebalancing review",
                                                "Capital gains statement reconciliation",
                                                "Loss harvesting",
                                                "Return filing"],
                    "Capital gains statement, SWP / STP details, other income.")
         + sources("Income-tax Act, 2025 capital gains provisions as summarised on the site mutual fund and capital gains pages; DSP Mutual Fund, INDmoney, Upstox, Nippon India Mutual Fund, Bajaj AMC, Shriram Finance, m.Stock, Policybazaar, Angel One.")),
    ],
    faqs=[("Is the whole SWP amount taxable?", "No. Only the capital gain portion of each withdrawal is taxed."),
          ("How is SWP from an equity fund taxed?", "Gains on units held over 12 months at 12.5% above INR 1.25 lakh a year; shorter holdings at 20%."),
          ("Is switching between mutual funds taxable?", "Yes. A switch is a redemption and capital gains tax applies based on holding period."),
          ("Is STP taxable?", "Yes. Each STP instalment is a switch out of the source fund and can be taxable."),
          ("Is switching from regular to direct plan taxable?", "It is a switch, so it is treated as a redemption and the gain can be taxed."),
          ("What should I send to start?", "WhatsApp +91 78018 87130 or email info@bharatquantumprospera.com with your capital gains statement. Or book a call directly.")],
    related=[(P["mf"], "Mutual fund taxation"),
             (P["cg"], "Capital gains tax hub"),
             (P["loss"], "Capital loss set-off"),
             (P["ret"], "Retirement tax hub")],
    cta_h="Withdrawing or switching mutual funds?", cta_b=C,
    keywords="swp tax, swp taxation india 2026, is swp taxable, stp tax mutual fund, mutual fund switch tax, regular to direct switch tax, swp capital gains fifo, equity fund ltcg 1.25 lakh swp, debt fund swp tax slab, swp vs idcw tax",
    desc="Tax on SWP, STP and mutual fund switches: only the gain in each SWP instalment is taxed (FIFO); equity LTCG 12.5% above INR 1.25 lakh, STCG 20%; specified debt units bought from 1 April 2023 at slab; switches, STP instalments and regular-to-direct moves are redemptions.",
    howto={"name": "How to work out tax on an SWP", "description": "Identify, match, classify, report.", "steps": [
        {"name": "Identify", "text": "Units redeemed in each instalment."},
        {"name": "Match", "text": "Apply first in, first out to find cost and holding period."},
        {"name": "Classify", "text": "Short-term or long-term; equity or debt."},
        {"name": "Report", "text": "Use the capital gains statement in your return."}]})]

for p in PAGES:
    html = page(slug=p["slug"], title=p["title"], description=p["desc"], keywords=p["keywords"], hero_kicker=p["kicker"],
                hero_title_html=f'{p["title"]}, <em>{p["em"]}</em>', hero_lead=p["lead"], sections=p["sections"], faqs=p["faqs"],
                related=[(h, "Related", t) for h, t in p["related"]], cta_headline=p["cta_h"], cta_body=p["cta_b"], howto=p["howto"])
    write_page(p["slug"], html)
print("Batch UO complete")
