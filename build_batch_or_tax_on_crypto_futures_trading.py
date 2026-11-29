# -*- coding: utf-8 -*-
"""Batch OR (29 Nov 2026): Tax on crypto futures and perpetuals trading in India (2026) - the position is unsettled: no specific
CBDT clarification on crypto derivatives; conservative view treats gains as VDA income at 30% with 1% TDS and no loss set-off
(old sections 115BBH and 194S, continued under the Income-tax Act, 2025); the other view treats INR-settled futures as speculative
business income at slab rates with loss set-off within speculation; settlement currency matters (USDT-settled perpetuals involve
transfer of a VDA, and old section 194S has been read to cover such contracts); offshore exchanges - FIU-IND registration, LRS /
FEMA questions and foreign asset reporting; GST on exchange fees; records and ITR disclosure.
Demand: sweep ac308 (29 Nov 2026), all 7 markets: 'tax on crypto futures trading in india' (coverage 0.50). The site's crypto VDA
page does not mention futures or derivatives. Crypto traders using futures and perpetuals need advice before filing. User steer 26
Nov 2026.
Facts (verified by web search 29 Nov 2026 - CoinSwitch on crypto F&O tax, KoinX on two filing systems, TradeBrains, CA in Delhi,
TradeSteady, Vizzve, Crypto Times (July 2026)): no official clarification; conservative 30% VDA approach vs speculative business
income view; settlement currency distinction; some exchanges say INR-settled futures carry no 30% or 1% TDS - not relied on. FIU-IND
registration of offshore exchanges, GST at 18% on exchange fees and Schedule FA reporting stated generally. No new section numbers
invented. No prices or fees, no portal menu paths. advisory_lib.contact() is not used."""
import advisory_lib as A
from advisory_lib import ul, table, call_box, sources
from build_lib import page, write_page

A.UPDATED = "Last updated: 29 November 2026."
SLUG = "tax-on-crypto-futures-perpetuals-trading-india-30-percent-vda-or-speculative-business-income-1-percent-tds-usdt-inr-settled-2026"

C = ("WhatsApp +91 78018 87130 or email info@bharatquantumprospera.com with the exchanges you trade on (Indian or offshore), "
     "whether contracts are INR-settled or USDT-settled, your profit and loss statements, TDS deducted, spot crypto holdings, "
     "and the assessment year you are filing for. Or book a call directly.")
PAGES = [dict(
    slug=SLUG,
    title="Tax on Crypto Futures and Perpetuals Trading in India (2026): 30% VDA Tax or Business Income, 1% TDS, INR vs USDT Settlement, and Offshore Exchanges",
    em="the law is not settled - so the filing position needs a reasoned choice.",
    kicker="/ Crypto futures and perpetuals traders &middot; Crypto tax &middot; Updated 2026-11-29",
    lead=("<strong>India has no specific clarification on how crypto futures and perpetual contracts are taxed. "
          "The conservative view treats gains as virtual digital asset (VDA) income taxed at 30% with 1% TDS and no set-off of losses; another view treats INR-settled futures as speculative business income taxed at slab rates. "
          "Settlement currency matters: USDT-settled perpetuals involve a transfer of a VDA and are more likely to fall in the 30% regime. "
          "The VDA rules continue under the Income-tax Act, 2025, so traders should choose and document a position before filing.</strong>"),
    sections=[
        ("/ The two views", "How traders and advisers are filing.",
         table(["Point", "Position"], [
             ["Official clarification on crypto derivatives", "None - position unsettled"],
             ["Conservative view", "VDA income at 30%, 1% TDS on transfers, no loss set-off, no deductions except cost"],
             ["Alternative view (INR-settled futures)", "Speculative business income at slab rates; losses set off only against speculative income"],
             ["USDT-settled perpetuals", "USDT is itself a VDA, so settlement involves a VDA transfer - 30% regime more likely"],
             ["TDS on perpetual contracts", "The VDA TDS provision has been read to cover such contracts; check exchange statements"],
             ["Income-tax Act, 2025", "VDA regime continues under new section numbers"]])
         + ul("<strong>Why it matters:</strong> under the 30% view, losses cannot be set off or carried forward; under the business view, speculative losses can be set off against speculative gains and carried forward for limited years.",
              "<strong>Exchange claims:</strong> some exchanges state that their INR-settled futures carry no 30% tax or 1% TDS - this is the exchange's view, not a ruling; take your own advice.")),
        ("/ Practical points", "Filing, offshore exchanges and records.",
         ul("<strong>Choose and document a position:</strong> record the contract terms, settlement currency and reasoning; apply the same treatment consistently.",
            "<strong>Spot vs futures:</strong> spot crypto trades are VDA transfers at 30% with 1% TDS regardless of the futures position - keep them separate.",
            "<strong>Offshore exchanges:</strong> exchanges serving Indian users are required to register with FIU-IND, and unregistered platforms have faced blocking; remittances and foreign accounts raise FEMA and LRS questions.",
            "<strong>Foreign asset reporting:</strong> balances on foreign exchanges may need reporting in the foreign assets schedule of the return; omissions carry heavy penalties.",
            "<strong>GST on fees:</strong> exchanges charge GST on trading fees; this is a cost, not a tax on profits.",
            "<strong>Turnover and audit:</strong> if treated as business income, turnover is computed on derivative principles and may trigger tax audit - check before filing.",
            "<strong>Notices:</strong> the tax department matches exchange and TDS data; unreported futures income commonly leads to notices.")
         + call_box("Crypto futures tax help", ["Choosing the filing position",
                                                "VDA vs business income computation",
                                                "Offshore exchange and FEMA review",
                                                "Foreign asset reporting",
                                                "Notice replies"],
                    "Exchanges, settlement currency, P&L, TDS, spot holdings, assessment year.")
         + sources("Income-tax Act, 1961 (old sections 2(47A), 115BBH and 194S) and Income-tax Act, 2025 (VDA provisions continued); CoinSwitch, KoinX, TradeBrains, TradeSteady and Vizzve notes; Crypto Times report (July 2026); FIU-IND requirements for VDA service providers; site crypto VDA tax and foreign asset reporting pages.")),
    ],
    faqs=[("How are crypto futures taxed in India?", "There is no specific clarification. The conservative view taxes gains as VDA income at 30% with 1% TDS and no loss set-off; another view treats INR-settled futures as speculative business income at slab rates. Settlement currency and contract terms affect which view is stronger."),
          ("Are USDT-settled perpetuals taxed at 30%?", "They are more likely to fall in the 30% VDA regime, because USDT is itself a VDA and settlement involves a VDA transfer."),
          ("Can I set off crypto futures losses?", "Under the 30% VDA view, no. Under the speculative business income view, losses can be set off only against speculative income and carried forward for limited years."),
          ("Is 1% TDS deducted on crypto futures?", "The VDA TDS provision has been read to cover perpetual contracts on some exchanges; check your exchange statements and tax credit statement."),
          ("Do I need to report balances on foreign crypto exchanges?", "Balances and accounts held abroad may need reporting in the foreign assets schedule of your return, and FEMA rules apply to remittances. Take advice before filing."),
          ("What should I send to start?", "WhatsApp +91 78018 87130 or email info@bharatquantumprospera.com with your exchanges, settlement currency, P&L, TDS, spot holdings and assessment year. Or book a call directly.")],
    related=[("crypto-vda-tax-india-2026-complete.html", "Crypto VDA tax in India"),
             ("do-i-need-to-report-foreign-assets-itr-schedule-fa-who-must-file-penalty-2026.html", "Reporting foreign assets in Schedule FA"),
             ("best-ca-crypto-vda-tax-india-2026.html", "CA for crypto tax"),
             ("ca-for-web3-crypto-fema-odi-dubai-structuring.html", "Web3, crypto and FEMA structuring")],
    cta_h="Trading crypto futures or perpetuals?", cta_b=C,
    keywords="tax on crypto futures trading in india, crypto futures tax india, crypto perpetuals tax, crypto f&o tax india, 115bbh futures, 194s tds perpetual contracts, usdt settled futures tax, inr settled crypto futures tax, crypto derivatives speculative income, offshore crypto exchange tax india",
    desc="Tax on crypto futures and perpetuals in India: unsettled - conservative 30% VDA tax with 1% TDS and no loss set-off, or speculative business income for INR-settled futures; USDT-settled perpetuals more likely VDA; offshore exchanges, FIU-IND, FEMA and Schedule FA.",
    howto={"name": "How to file crypto futures income", "description": "Classify, decide, document, report.", "steps": [
        {"name": "Classify each contract", "text": "INR-settled futures, USDT-settled perpetuals or spot trades."},
        {"name": "Decide the position", "text": "30% VDA view or speculative business view, applied consistently."},
        {"name": "Document the basis", "text": "Keep contract terms, settlement currency and reasoning."},
        {"name": "Report fully", "text": "Report TDS, foreign exchange balances and all trading income."}]})]

for p in PAGES:
    html = page(slug=p["slug"], title=p["title"], description=p["desc"], keywords=p["keywords"], hero_kicker=p["kicker"],
                hero_title_html=f'{p["title"]}, <em>{p["em"]}</em>', hero_lead=p["lead"], sections=p["sections"], faqs=p["faqs"],
                related=[(h, "Related", t) for h, t in p["related"]], cta_headline=p["cta_h"], cta_body=p["cta_b"], howto=p["howto"])
    write_page(p["slug"], html)
print("Batch OR complete")
