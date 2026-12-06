# -*- coding: utf-8 -*-
"""Batch ZK (6 Dec 2026): tax on forex trading in India and whether it is legal - demand sweep ac369b (6 Dec, income-type seeds) found 'tax on
forex trading in india', 'tax rate on forex trading in india', 'is there tax on forex trading in india', 'how to avoid tax on forex trading in
india' and related queries in all 7 markets; site had no forex trading page.
Verified (2+ sources): RBI Alert List names entities neither authorised to deal in forex under FEMA nor authorised to run forex ETPs - list
updated 19 November 2025 with seven more names, about 95 in all, including well-known global platforms - and says it is not exhaustive (RBI press
releases; Gulf News; Tribune); residents undertaking forex transactions on unauthorised ETPs or for non-permitted purposes are liable for action
under FEMA (RBI FAQ on unauthorised forex trading; RBI press releases); LRS cannot be used to remit margin or margin calls to overseas exchanges
or counterparties (RBI LRS / forex FAQ); permitted route is exchange-traded currency derivatives on recognised Indian exchanges or RBI-authorised
ETPs, subject to RBI rules (RBI FAQ; TaxGuru) - underlying-exposure detail NOT stated, 'check with broker' instead; exchange-traded currency
derivatives on a recognised stock exchange are commonly treated as non-speculative business income (old section 43(5)(d) exception, carried into
the 2025 Act per commentary), reported in ITR-3, while OTC currency trades have been held speculative in some ITAT orders and some officers have
disputed set-off (ITAT orders; TaxGuru; Business Today) - attributed; income from unauthorised platforms is still taxable - general principle.
Tax audit thresholds NOT stated - linked to site F&O page. No fees."""
import advisory_lib as A
from advisory_lib import ul, table, call_box, sources
from build_lib import page, write_page

A.UPDATED = "Last updated: 6 December 2026."
SLUG = "tax-on-forex-trading-in-india-2026-is-it-legal-rbi-alert-list-currency-derivatives-business-income-itr-3-fema-lrs-margin-ban"

P = {
    "fo": "intraday-fo-trading-income-tax-itr-3-business-code-21009-21010-turnover-audit-loss-carry-forward-2026.html",
    "fema": "fema-penalty-india-2026-section-13-violation-compounding-late-submission-fee-nri-company.html",
    "comp": "best-ca-fema-compounding-voluntary-india.html",
    "crypto": "tax-on-crypto-futures-perpetuals-trading-india-30-percent-vda-or-speculative-business-income-1-percent-tds-usdt-inr-settled-2026.html",
    "lrs": "tcs-20-foreign-remittance-lrs-india-2026.html",
}
def L(k, t):
    return f'<a href="{P[k]}">{t}</a>'

C = ("WhatsApp +91 78018 87130 or email info@bharatquantumprospera.com with where you traded (Indian exchange or overseas platform), how money "
     "moved in and out, your yearly trading statements, and any bank, tax or ED notice. Or book a call directly.")
PAGES = [dict(
    slug=SLUG,
    title="Tax on Forex Trading in India (2026): Is It Legal, the RBI Alert List, Currency Derivatives as Business Income in ITR-3, and the Ban on Sending Margin Abroad",
    em="where you trade decides both the legality and the tax - Indian exchanges are allowed, overseas apps generally are not.",
    kicker="/ Traders, salaried investors, students and anyone who has used a forex or CFD app &middot; Trading tax and FEMA &middot; Updated 2026-12-06",
    lead=("<strong>For residents of India, forex trading is legal only through permitted routes - mainly exchange-traded currency derivatives on recognised Indian exchanges, or electronic trading platforms authorised by the RBI, within RBI rules. "
          "Trading on overseas forex or CFD apps is not permitted: the RBI keeps an Alert List of unauthorised platforms (about 95 names after the November 2025 update, and not exhaustive), residents using them can face action under FEMA, and the Liberalised Remittance Scheme cannot be used to send margin to overseas exchanges or brokers. "
          "On tax, profits from exchange-traded currency derivatives are commonly treated as non-speculative business income reported in ITR-3, while off-exchange currency trades have been treated as speculative in some tribunal orders. "
          "Income from an unauthorised platform is still taxable - avoiding tax is not an option, but regularising the position is.</strong>"),
    sections=[
        ("/ Legal or not, and how it is taxed", "As commonly applied.",
         table(["Situation", "Legal position", "Tax treatment"], [
             ["Currency futures / options on NSE, BSE or MSE through an Indian broker", "Permitted, within RBI rules", "Commonly non-speculative business income, ITR-3"],
             ["RBI-authorised electronic trading platform", "Permitted", "Business income, depending on the product"],
             ["Overseas forex / CFD app (MetaTrader brokers and similar)", "Not permitted for residents; many named on the RBI Alert List", "Still taxable; off-exchange trades risk speculative treatment"],
             ["Margin sent abroad under LRS", "Not allowed under LRS", "Remittance trail visible to tax and bank systems"],
             ["Paid via cards, UPI agents or crypto to an overseas broker", "Not a permitted route; can attract FEMA action", "Taxable; facts reviewed case by case"],
             ["NRI trading forex abroad from a foreign account", "Governed by the country of residence", "Generally outside Indian tax if non-resident and foreign-source"]])
         + ul("<strong>Derivatives tax basics:</strong> see " + L("fo", "F&amp;O and intraday trading tax") + ".",
              "<strong>Crypto futures instead:</strong> see " + L("crypto", "tax on crypto futures") + ".",
              "<strong>Remittance limits and TCS:</strong> see " + L("lrs", "LRS and TCS on foreign remittance") + ".")),
        ("/ If you have already traded on an overseas app", "Steps that limit the damage.",
         ul("<strong>Stop new deposits:</strong> do not send further money to unauthorised platforms.",
            "<strong>Compute and report income:</strong> profits are taxable - report them in the return rather than leaving them out.",
            "<strong>Losses:</strong> losses on off-exchange trades may be treated as speculative, which limits set-off - keep full statements.",
            "<strong>FEMA exposure:</strong> contraventions can be regularised through compounding in suitable cases - see " + L("comp", "FEMA compounding") + " and " + L("fema", "FEMA penalties") + ".",
            "<strong>Notices:</strong> bank queries, tax notices or ED summons need a careful, documented reply - do not respond informally.",
            "<strong>Going forward:</strong> use recognised Indian exchanges through a registered broker and check product eligibility with the broker.")
         + call_box("forex trading tax and FEMA", ["Income computation from trading statements",
                                                  "ITR-3 and business income reporting",
                                                  "FEMA exposure review and compounding",
                                                  "Replies to tax and bank notices",
                                                  "Loss set-off and carry-forward review"],
                    "Platform, money trail, statements, notices.")
         + sources("RBI press releases updating the Alert List of unauthorised forex trading platforms (latest seen 19 November 2025) and the RBI alert-list page; RBI FAQs on unauthorised forex trading and on LRS (margin remittances not permitted); ITAT orders on currency derivative and OTC forex losses; TaxGuru, Business Today and other commentary; site guides on F&amp;O tax and FEMA penalties.")),
    ],
    faqs=[("Is forex trading legal in India?", "For residents, only through permitted routes such as exchange-traded currency derivatives on recognised Indian exchanges or RBI-authorised platforms; overseas forex apps are not permitted."),
          ("What is the tax on forex trading in India?", "Profits from exchange-traded currency derivatives are commonly taxed as non-speculative business income at slab rates and reported in ITR-3; off-exchange trades risk speculative treatment."),
          ("Is income from an overseas forex app taxable?", "Yes. Income is taxable even if the platform was unauthorised; separately, using such platforms can attract action under FEMA."),
          ("Can I send margin money abroad under LRS for forex trading?", "No. The RBI says remittances for margins or margin calls to overseas exchanges or counterparties are not permitted under LRS."),
          ("How can I avoid tax on forex trading?", "Tax cannot be legally avoided on profits, but genuine expenses and eligible losses can be claimed when reported correctly."),
          ("What should I send to start?", "WhatsApp +91 78018 87130 or email info@bharatquantumprospera.com with your platform, money trail and statements. Or book a call directly.")],
    related=[(P["fo"], "F&O and intraday trading tax"),
             (P["fema"], "FEMA penalties"),
             (P["comp"], "FEMA compounding"),
             (P["crypto"], "Tax on crypto futures")],
    cta_h="Traded forex and unsure where you stand?", cta_b=C,
    keywords="tax on forex trading in india, is forex trading legal in india, tax rate on forex trading in india, rbi alert list forex platforms, currency derivatives tax india, forex trading income itr 3, forex trading lrs margin not allowed, cfd trading app tax india, overseas forex app fema, how to avoid tax on forex trading in india",
    desc="Forex trading tax in India (2026): residents may trade currency derivatives on recognised Indian exchanges; overseas forex apps are not permitted and many are on the RBI Alert List; LRS margin remittance barred; exchange-traded profits are commonly business income in ITR-3.",
    howto={"name": "How to handle forex trading tax in India", "description": "Identify, compute, report, regularise.", "steps": [
        {"name": "Identify", "text": "Check whether trades were on a recognised Indian exchange or an overseas platform."},
        {"name": "Compute", "text": "Compute profit or loss for the year from full trading statements."},
        {"name": "Report", "text": "Report the income in ITR-3 under the correct head and nature."},
        {"name": "Regularise", "text": "For overseas platforms, stop deposits and review FEMA compounding with an adviser."}]})]

for p in PAGES:
    html = page(slug=p["slug"], title=p["title"], description=p["desc"], keywords=p["keywords"], hero_kicker=p["kicker"],
                hero_title_html=f'{p["title"]}, <em>{p["em"]}</em>', hero_lead=p["lead"], sections=p["sections"], faqs=p["faqs"],
                related=[(h, "Related", t) for h, t in p["related"]], cta_headline=p["cta_h"], cta_body=p["cta_b"], howto=p["howto"])
    write_page(p["slug"], html)
print("Batch ZK complete")
