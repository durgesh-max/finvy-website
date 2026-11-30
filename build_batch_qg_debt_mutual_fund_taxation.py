# -*- coding: utf-8 -*-
"""Batch QG (30 Nov 2026): Taxation of debt mutual funds in India after Budgets 2023, 2024 and 2025 - units of a 'specified mutual
fund' acquired on or after 1 April 2023 are always treated as short-term capital gains taxed at slab rates, whatever the holding period
(old section 50AA); from FY 2025-26 the specified fund definition was narrowed to funds investing more than 65% in debt and money market
instruments, and fund-of-funds investing 65% or more in such funds (Finance (No.2) Act 2024) - so gold ETFs, gold FoFs, international
funds and hybrid funds that are not more than 65% debt moved out and are taxed under the normal capital gains rules; units bought
before 1 April 2023 keep normal treatment - long-term after 24 months for non-equity units, taxed at 12.5% without indexation for
transfers on or after 23 July 2024; equity-oriented funds follow the equity rules; dividends are taxed at slab with TDS; no reinvestment
relief for gains deemed short-term; losses set off and carried forward under the normal rules; a further clause substitution in section
50AA was shown w.e.f. 1 April 2026 on the Income Tax Department page - under the Income-tax Act, 2025 the rule continues under new
section numbers (exact changes to be checked).
Demand: sweep ac324 (30 Nov 2026), all 7 markets: 'taxation on debt mutual funds after budget 2025', 'after budget 2024', 'for fy
2024 25' (coverage 0.57). Site has LTCG 12.5% and gold pages but no debt mutual fund taxation page. HNIs, retirees and treasury
investors hire CAs. User steer 26 Nov 2026.
Facts (verified by web search 30 Nov 2026 - Income Tax Department page on section 50AA, ICICI Prudential AMC Tax Reckoner 2025-26,
Mahindra Manulife tax page, Angel One on debt fund taxation after budget changes, Business Insider on Budget 2024 MF changes, Finnovate
(January 2026), Freefincal on Budget 2024 and 54F, Taxguru, Business Today (Deepak Shenoy on new Act treatment), AMFI budget
suggestions 2026-27). 12.5% / 24-month rule follows the Finance (No.2) Act 2024 as widely published; no prices or fees; no portal menu
paths. advisory_lib.contact() is not used."""
import advisory_lib as A
from advisory_lib import ul, table, call_box, sources
from build_lib import page, write_page

A.UPDATED = "Last updated: 30 November 2026."
SLUG = "debt-mutual-fund-taxation-india-after-budget-2025-section-50aa-specified-mutual-fund-65-percent-debt-units-before-april-2023-ltcg-12-5-2026"

C = ("WhatsApp +91 78018 87130 or email info@bharatquantumprospera.com with your mutual fund capital gains statement, the funds held "
     "(debt, hybrid, gold, international, fund-of-funds), purchase dates around 1 April 2023, planned redemptions and your other "
     "income. Or book a call directly.")
PAGES = [dict(
    slug=SLUG,
    title="Taxation of Debt Mutual Funds in India After Budget 2025 (2026): Specified Mutual Funds, the 65% Debt Test, Units Bought Before 1 April 2023 and 12.5% LTCG",
    em="when you bought and what the fund holds decide the tax.",
    kicker="/ Debt fund investors, retirees, HNIs and treasury investors &middot; Investment tax &middot; Updated 2026-11-30",
    lead=("<strong>Units of a 'specified mutual fund' bought on or after 1 April 2023 are always taxed as short-term gains at your slab rate, however long you hold them. "
          "From FY 2025-26 that category covers funds investing more than 65% in debt and money market instruments (and fund-of-funds investing 65% or more in them) - so gold ETFs, gold fund-of-funds, international funds and many hybrid funds moved back to normal capital gains rules. "
          "Units bought before 1 April 2023 are long-term after 24 months and taxed at 12.5% without indexation.</strong>"),
    sections=[
        ("/ How each type is taxed now", "Purchase date and portfolio decide it.",
         table(["Situation", "Tax treatment"], [
             ["Debt fund (more than 65% debt) units bought on or after 1 April 2023", "Short-term at slab rate, any holding period"],
             ["Same units bought before 1 April 2023", "Long-term after 24 months: 12.5% without indexation (sales from 23 July 2024); short-term at slab otherwise"],
             ["Gold ETFs, gold fund-of-funds, international funds (from FY 2025-26)", "Normal capital gains rules - long-term after the applicable period"],
             ["Hybrid funds not more than 65% in debt", "Outside the specified-fund rule; taxed by holding period and equity share"],
             ["Equity-oriented funds", "Equity capital gains rules"],
             ["Dividends (IDCW)", "Taxed at slab with TDS above the threshold"]])
         + ul("<strong>Check the fund's own classification:</strong> AMCs publish the tax treatment of each scheme for the year - portfolio changes can move a fund across the 65% line.",
              "<strong>Law in force:</strong> from 1 April 2026 the Income-tax Act, 2025 applies; the specified-fund rule continues under new section numbers - check any change in definition.")),
        ("/ Practical points", "Planning redemptions and switches.",
         ul("<strong>Old units are valuable:</strong> pre-April 2023 debt fund units can still give long-term treatment - redeem new units first only after comparing tax.",
            "<strong>Switches are sales:</strong> switching between schemes is a transfer, and new units restart the clock under current rules.",
            "<strong>Reconsider gold and international funds:</strong> after the FY 2025-26 change they can again qualify for long-term rates.",
            "<strong>No reinvestment relief:</strong> gains deemed short-term cannot use reinvestment exemptions meant for long-term gains.",
            "<strong>Losses:</strong> short-term losses can be set off against short- and long-term gains and carried forward for eight years if the return is filed on time.",
            "<strong>Alternatives:</strong> compare after-tax returns with fixed deposits, bonds, target maturity funds and arbitrage funds for your slab.")
         + call_box("Mutual fund tax help", ["Capital gains statement review",
                                             "Redemption and switch planning",
                                             "Specified fund classification check",
                                             "Loss set-off and carry forward",
                                             "ITR capital gains schedules"],
                    "Capital gains statement, funds, purchase dates, plans, other income.")
         + sources("Income-tax Act, 1961 and Income-tax Act, 2025; Finance Acts 2023 and (No.2) 2024; Income Tax Department page on section 50AA; ICICI Prudential AMC Tax Reckoner 2025-26; Mahindra Manulife, Angel One, Business Insider, Finnovate, Freefincal, Taxguru and Business Today notes; AMFI budget suggestions 2026-27; site LTCG 12.5%, gold tax and capital loss pages.")),
    ],
    faqs=[("How are debt mutual funds taxed after Budget 2025?", "Units of funds investing more than 65% in debt bought on or after 1 April 2023 are taxed as short-term gains at slab rate, whatever the holding period. Units bought before 1 April 2023 are long-term after 24 months at 12.5% without indexation."),
          ("What is a specified mutual fund?", "From FY 2025-26, a fund investing more than 65% of its proceeds in debt and money market instruments, or a fund-of-funds investing 65% or more in such funds."),
          ("Are gold ETFs and international funds still taxed like debt funds?", "No. From FY 2025-26 they fall outside the specified-fund definition and follow normal capital gains rules, so long-term treatment is available after the applicable holding period."),
          ("Is indexation available on debt funds?", "No for sales on or after 23 July 2024. Long-term gains on eligible units are taxed at 12.5% without indexation."),
          ("Can I carry forward a loss on debt funds?", "Yes. Capital losses can be set off as allowed and carried forward for eight years if the return is filed by the due date."),
          ("What should I send to start?", "WhatsApp +91 78018 87130 or email info@bharatquantumprospera.com with your capital gains statement, funds, purchase dates, plans and other income. Or book a call directly.")],
    related=[("ltcg-12-5-percent-new-capital-gains-india-2026.html", "LTCG at 12.5% - new capital gains rules"),
             ("tax-on-gold-india-2026-jewellery-digital-gold-etf-sovereign-gold-bond-ltcg-12-5-percent.html", "Tax on gold, gold ETFs and SGBs"),
             ("reit-invit-taxation-india-distribution-interest-dividend-repayment-of-debt-194lba-capital-gains-nri-2026.html", "REIT and InvIT taxation"),
             ("how-to-save-tax-on-high-salary-india-fy-2026-27-above-15-20-30-50-lakh-1-crore-new-regime-employer-nps-14-percent-surcharge-old-regime.html", "Save tax on a high salary")],
    cta_h="Holding debt or hybrid funds?", cta_b=C,
    keywords="taxation on debt mutual funds after budget 2025, debt mutual fund taxation, section 50aa, specified mutual fund 65 percent debt, debt fund units before april 2023 ltcg, debt fund 12.5 percent without indexation, gold etf tax fy 2025-26, hybrid fund taxation, debt fund indexation removed, mutual fund capital gains india",
    desc="Debt mutual fund taxation after Budget 2025: specified funds (more than 65% debt) bought from 1 April 2023 taxed at slab regardless of holding; gold ETFs, international and many hybrid funds moved out from FY 2025-26; pre-April 2023 units long-term after 24 months at 12.5% without indexation.",
    howto={"name": "How to work out tax on debt fund redemptions", "description": "Classify, date, compute, plan.", "steps": [
        {"name": "Classify the fund", "text": "Specified (more than 65% debt), hybrid, gold, international or equity-oriented."},
        {"name": "Check purchase dates", "text": "Before or after 1 April 2023, and holding over 24 months."},
        {"name": "Compute the gain", "text": "Slab rate for deemed short-term; 12.5% without indexation for eligible long-term."},
        {"name": "Plan redemptions", "text": "Order redemptions, use losses and compare alternatives."}]})]

for p in PAGES:
    html = page(slug=p["slug"], title=p["title"], description=p["desc"], keywords=p["keywords"], hero_kicker=p["kicker"],
                hero_title_html=f'{p["title"]}, <em>{p["em"]}</em>', hero_lead=p["lead"], sections=p["sections"], faqs=p["faqs"],
                related=[(h, "Related", t) for h, t in p["related"]], cta_headline=p["cta_h"], cta_body=p["cta_b"], howto=p["howto"])
    write_page(p["slug"], html)
print("Batch QG complete")
