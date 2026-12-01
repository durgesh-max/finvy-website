# -*- coding: utf-8 -*-
"""Batch UX (1 Dec 2026): Online gaming winnings tax after the Promotion and Regulation of Online Gaming Act, 2025. Verified from 2+ sources:
Act received Presidential assent on 22 August 2025 (India Code text; PRS; JGU; Drishti); Chapter III / section 5 prohibits offering online
money games and related services (India Code; PRS bill summary; Nishith Desai / Mondaq analysis); winnings from online games taxed at 30% on
net winnings as income from other sources (old section 115BBJ) with TDS on net winnings before release (old section 194BA) (Income Tax
Department section 194BA page; digit.in; 5paisa; site lottery page) - provisions carried into the Income-tax Act, 2025 per site lottery page,
new section numbers not stated; TDS listed under section 393 per site chart. How the ban interacts with 194BA in 2026 is not confirmed -
stated as such. Player penalties NOT stated. No fees; no amounts beyond the 30% rate."""
import advisory_lib as A
from advisory_lib import ul, table, call_box, sources
from build_lib import page, write_page

A.UPDATED = "Last updated: 1 December 2026."
SLUG = "online-gaming-winnings-tax-india-2026-online-gaming-act-2025-real-money-games-banned-30-percent-net-winnings-tds-past-winnings-itr"

P = {
    "lot": "tax-on-lottery-winnings-india-2026-30-percent-section-115bb-tds-194b-10000-game-show-prize.html",
    "tds": "tds-rate-chart-fy-2026-27-section-393-income-tax-act-2025-old-sections-194c-194j-194i-thresholds.html",
    "ais": "form-26as-vs-ais-vs-tis-india-2026.html",
    "gam": "best-ca-gaming-esports-india-2026.html",
    "crypto": "tax-on-crypto-futures-perpetuals-trading-india-30-percent-vda-or-speculative-business-income-1-percent-tds-usdt-inr-settled-2026.html",
    "ref": "itr-refund-delayed-2026-why-and-what-to-do.html",
}
def L(k, t):
    return f'<a href="{P[k]}">{t}</a>'

C = ("WhatsApp +91 78018 87130 or email info@bharatquantumprospera.com with your gaming platform statements, TDS shown in AIS / Form 26AS "
     "and any notice received. Or book a call directly.")
PAGES = [dict(
    slug=SLUG,
    title="Online Gaming Winnings Tax in India (2026): Real-Money Games Banned by the Online Gaming Act 2025, 30% Tax on Net Winnings, TDS and Reporting Past Winnings",
    em="the games are banned - but tax on what you already won is still due.",
    kicker="/ Online gamers, fantasy and card game players, esports players &middot; Income tax &middot; Updated 2026-12-01",
    lead=("<strong>The Promotion and Regulation of Online Gaming Act, 2025 - assented to on 22 August 2025 - prohibits offering online money games in India. "
          "Winnings you earned from online games are still taxable: they are taxed at a flat 30% on net winnings as income from other sources, with TDS deducted by the platform on net winnings, under provisions carried into the Income-tax Act, 2025. "
          "Report all winnings and the TDS shown in AIS in your return.</strong>"),
    sections=[
        ("/ The position at a glance", "Law and tax.",
         table(["Point", "Position (as reported)"], [
             ["Online Gaming Act 2025", "Presidential assent 22 August 2025"],
             ["Real-money games", "Offering online money games prohibited (section 5)"],
             ["Tax on online game winnings", "30% on net winnings, income from other sources (old 115BBJ)"],
             ["TDS", "On net winnings before release (old 194BA; listed under section 393)"],
             ["Deductions", "No expenses or basic exemption against these winnings - see " + L("lot", "lottery and game winnings")],
             ["2026 operation of TDS", "How the ban interacts with platform TDS is not confirmed"]])
         + ul("<strong>Past winnings:</strong> winnings from before the ban remain taxable in the year earned.",
              "<strong>Free and skill games:</strong> the Act distinguishes money games from other online games - check what you played.",
              "<strong>TDS rates:</strong> see the " + L("tds", "TDS rate chart") + ".")),
        ("/ What to do", "Practical points.",
         ul("<strong>Collect statements:</strong> download winnings and TDS records from platforms while still available.",
            "<strong>Match AIS:</strong> platform TDS shows in AIS / Form 26AS - see " + L("ais", "26AS vs AIS") + ".",
            "<strong>Report correctly:</strong> show winnings under other sources at the special rate.",
            "<strong>Refunds:</strong> excess TDS can be refunded through the return - see " + L("ref", "refund delays") + ".",
            "<strong>Crypto games:</strong> virtual digital assets follow separate rules - see " + L("crypto", "crypto trading tax") + ".",
            "<strong>Gaming businesses:</strong> see " + L("gam", "gaming and esports advisory") + ".")
         + call_box("online gaming winnings tax", ["Winnings and TDS reconciliation",
                                                   "Correct reporting in the return",
                                                   "Notice replies on gaming income",
                                                   "Refund claims",
                                                   "Gaming business compliance"],
                    "Platform statements, AIS / 26AS, notices.")
         + sources("Promotion and Regulation of Online Gaming Act, 2025 (India Code text; PRS bill summary); Income-tax Act, 1961 sections 115BBJ and 194BA (Income Tax Department section page), carried into the Income-tax Act, 2025; digit.in, 5paisa, Nishith Desai Associates, Mondaq, JGU, Drishti IAS.")),
    ],
    faqs=[("Are online money games banned in India?", "Yes. The Promotion and Regulation of Online Gaming Act, 2025 prohibits offering online money games."),
          ("Are my past online gaming winnings still taxable?", "Yes. Winnings earned are taxable in the year earned at 30% on net winnings."),
          ("Is TDS deducted on online game winnings?", "Yes, platforms deduct TDS on net winnings before release; check AIS for the amounts."),
          ("Can I claim expenses against online gaming winnings?", "No. The special 30% rate applies without deductions or basic exemption."),
          ("When did the Online Gaming Act get assent?", "On 22 August 2025."),
          ("What should I send to start?", "WhatsApp +91 78018 87130 or email info@bharatquantumprospera.com with platform statements and AIS. Or book a call directly.")],
    related=[(P["lot"], "Tax on lottery and game winnings"),
             (P["tds"], "TDS rate chart FY 2026-27"),
             (P["ais"], "Form 26AS vs AIS vs TIS"),
             (P["crypto"], "Crypto trading tax")],
    cta_h="Have online gaming winnings to report?", cta_b=C,
    keywords="online gaming winnings tax india 2026, online gaming act 2025 ban, real money games banned india, tax on online game winnings 30 percent, 115bbj online gaming, 194ba tds online games, dream11 winnings tax, fantasy game winnings itr, past online gaming winnings tax, online gaming tds ais",
    desc="Online gaming winnings tax in India 2026: the Online Gaming Act 2025 (assent 22 August 2025) bans offering real-money games; winnings earned remain taxable at 30% on net winnings with TDS (old 115BBJ / 194BA, carried into the 2025 Act); report winnings and TDS from AIS.",
    howto={"name": "How to report online gaming winnings", "description": "Collect, match, report, claim.", "steps": [
        {"name": "Collect", "text": "Download platform winnings and TDS statements."},
        {"name": "Match", "text": "Check TDS in AIS / Form 26AS."},
        {"name": "Report", "text": "Show net winnings at the special 30% rate."},
        {"name": "Claim", "text": "Claim TDS credit and any refund."}]})]

for p in PAGES:
    html = page(slug=p["slug"], title=p["title"], description=p["desc"], keywords=p["keywords"], hero_kicker=p["kicker"],
                hero_title_html=f'{p["title"]}, <em>{p["em"]}</em>', hero_lead=p["lead"], sections=p["sections"], faqs=p["faqs"],
                related=[(h, "Related", t) for h, t in p["related"]], cta_headline=p["cta_h"], cta_body=p["cta_b"], howto=p["howto"])
    write_page(p["slug"], html)
print("Batch UX complete")
