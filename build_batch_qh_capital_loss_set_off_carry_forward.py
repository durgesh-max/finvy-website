# -*- coding: utf-8 -*-
"""Batch QH (30 Nov 2026): Set off and carry forward of capital losses in India - short-term capital loss can be set off against
short-term and long-term capital gains; long-term capital loss only against long-term capital gains; capital losses cannot be set off
against salary, business or other heads; unadjusted capital loss can be carried forward for 8 assessment years and set off only against
capital gains of those years - but only if the return for the loss year is filed on or before the due date (old sections 74 / 80 with
139(1)); the new tax regime does not take away capital loss set-off or carry forward (its restrictions concern house property loss
against other heads and losses linked to deductions not allowed); the equity long-term gains exemption (1.25 lakh a year from 23 July
2024) interacts with set-off - planning the order and timing matters; tax-loss harvesting is used in practice, India has no specific
wash-sale rule, but transactions must be genuine (general anti-avoidance and sham-transaction principles apply); speculative (intraday)
and F&O losses follow business-loss rules with their own set-off limits (site F&O page); losses must be reported in the return's
carry-forward schedule each year; Income-tax Act, 2025 from 1 April 2026 - provisions continue under new section numbers.
Demand: sweep ac324 (30 Nov 2026), all 7 markets: 'capital loss carry forward how many years', 'capital loss carry forward in new regime'
(coverage 0.50). Site mentions carry forward only on the F&O and missed-due-date pages. Investors hire CAs for loss planning. User steer
26 Nov 2026.
Facts (verified by web search 30 Nov 2026 - Income Tax Department pages on carry forward and set-off of capital loss, set-off and carry
forward of losses tutorial (May 2026 document), section 74 pages; ClearTax glossary, Tax2win, Navi, Flattrade, TaxTMI manual). New regime
and 1.25 lakh exemption stated from the statute as widely published; no prices or fees; no portal menu paths. advisory_lib.contact() is
not used."""
import advisory_lib as A
from advisory_lib import ul, table, call_box, sources
from build_lib import page, write_page

A.UPDATED = "Last updated: 30 November 2026."
SLUG = "set-off-and-carry-forward-of-capital-losses-india-short-term-long-term-8-years-file-by-due-date-new-regime-tax-loss-harvesting-2026"

C = ("WhatsApp +91 78018 87130 or email info@bharatquantumprospera.com with your capital gains statements (shares, mutual funds, property, "
     "other assets) for this year, the losses carried forward in your last returns, whether those returns were filed on time, and any "
     "F&O or intraday activity. Or book a call directly.")
PAGES = [dict(
    slug=SLUG,
    title="Set Off and Carry Forward of Capital Losses in India (2026): Short-Term vs Long-Term Rules, 8 Years Only If You File on Time, New Regime and Tax-Loss Harvesting",
    em="file on time, or the loss is gone.",
    kicker="/ Investors in shares, mutual funds and property &middot; Capital gains planning &middot; Updated 2026-11-30",
    lead=("<strong>A short-term capital loss can be set off against both short-term and long-term gains, but a long-term capital loss only against long-term gains, and neither can reduce salary or business income. "
          "Unused capital losses can be carried forward for 8 years - but only if the return for the loss year was filed by the due date. "
          "The new tax regime does not take this away, and harvesting losses before the year ends is common - provided the transactions are genuine.</strong>"),
    sections=[
        ("/ The set-off and carry-forward rules", "What can be adjusted against what.",
         table(["Loss", "Can be set off against"], [
             ["Short-term capital loss", "Short-term and long-term capital gains"],
             ["Long-term capital loss", "Long-term capital gains only"],
             ["Any capital loss", "Not salary, business, house property or other income"],
             ["Unused capital loss", "Carried forward for 8 assessment years, against capital gains only"],
             ["Condition for carry forward", "Return for the loss year filed on or before the due date"],
             ["New tax regime", "Capital loss set-off and carry forward still available"]])
         + ul("<strong>Equity long-term exemption:</strong> long-term gains on listed equity are exempt up to 1.25 lakh a year; how losses and the exemption interact affects the tax saved - plan the order and timing.",
              "<strong>Law in force:</strong> from 1 April 2026 the Income-tax Act, 2025 applies; these rules continue under new section numbers.")),
        ("/ Practical points", "Using losses well.",
         ul("<strong>File on time:</strong> a belated return loses the right to carry forward capital losses for that year - mark the due date.",
            "<strong>Report every year:</strong> show brought-forward losses in the carry-forward schedule of each return until they are used or lapse.",
            "<strong>Harvest with care:</strong> booking losses before 31 March to offset gains is common; India has no specific wash-sale rule, but sham or circular trades can be challenged.",
            "<strong>Match the type:</strong> long-term losses are wasted if you only have short-term gains - time sales of long-term winners in the same years.",
            "<strong>Intraday and F&O:</strong> speculative and non-speculative business losses follow separate rules - see the F&O page.",
            "<strong>Property losses:</strong> indexation changes after 23 July 2024 affect whether property sales create gains or losses - review each sale.")
         + call_box("Capital loss planning", ["Loss set-off review",
                                              "Brought-forward loss reconciliation",
                                              "Year-end harvesting plan",
                                              "Equity exemption optimisation",
                                              "ITR capital gains and loss schedules"],
                    "Capital gains statements, brought-forward losses, filing dates, F&O.")
         + sources("Income-tax Act, 1961 and Income-tax Act, 2025; Income Tax Department pages and tutorial on set-off and carry forward of losses; ClearTax, Tax2win, Navi, Flattrade and TaxTMI notes; site F&O trading tax, missed due date, LTCG 12.5% and debt mutual fund pages.")),
    ],
    faqs=[("How many years can capital losses be carried forward?", "For 8 assessment years, and only against capital gains in those years - provided the return for the loss year was filed by the due date."),
          ("Can a long-term capital loss be set off against short-term gains?", "No. A long-term capital loss can be set off only against long-term capital gains. A short-term capital loss can be set off against both."),
          ("Can capital loss be carried forward under the new tax regime?", "Yes. The new regime does not take away capital loss set-off or carry forward; its restrictions concern house property loss against other heads and losses linked to deductions not allowed."),
          ("Can I set off capital loss against salary income?", "No. Capital losses can be adjusted only against capital gains."),
          ("Is tax-loss harvesting allowed in India?", "Booking genuine losses before the year end to offset gains is common, and there is no specific wash-sale rule, but sham or circular transactions can be challenged."),
          ("What should I send to start?", "WhatsApp +91 78018 87130 or email info@bharatquantumprospera.com with capital gains statements, brought-forward losses, filing dates and any F&O activity. Or book a call directly.")],
    related=[("intraday-fo-trading-income-tax-itr-3-business-code-21009-21010-turnover-audit-loss-carry-forward-2026.html", "Intraday and F&O trading tax"),
             ("missed-itr-due-date-21-november-2026-audit-case-what-you-lose-loss-carry-forward-10-iea-80ac.html", "Missed the ITR due date"),
             ("ltcg-12-5-percent-new-capital-gains-india-2026.html", "LTCG at 12.5%"),
             ("debt-mutual-fund-taxation-india-after-budget-2025-section-50aa-specified-mutual-fund-65-percent-debt-units-before-april-2023-ltcg-12-5-2026.html", "Debt mutual fund taxation")],
    cta_h="Sitting on capital losses?", cta_b=C,
    keywords="capital loss carry forward how many years, capital loss carry forward in new regime, set off of capital loss, short term capital loss set off against long term gain, long term capital loss set off, carry forward capital loss 8 years, belated return capital loss, tax loss harvesting india, capital loss against salary, section 74",
    desc="Set off and carry forward of capital losses in India: short-term loss against short- and long-term gains, long-term loss only against long-term gains; no set-off against other heads; carry forward 8 years only if the return is filed by the due date; available in the new regime; tax-loss harvesting.",
    howto={"name": "How to use capital losses", "description": "Classify, set off, carry, report.", "steps": [
        {"name": "Classify losses", "text": "Short-term or long-term for each sale."},
        {"name": "Set off within the year", "text": "Short-term loss against any capital gain; long-term loss only against long-term gain."},
        {"name": "File on time", "text": "File the return by the due date to carry forward the balance for 8 years."},
        {"name": "Track every year", "text": "Report brought-forward losses until used; plan harvesting genuinely."}]})]

for p in PAGES:
    html = page(slug=p["slug"], title=p["title"], description=p["desc"], keywords=p["keywords"], hero_kicker=p["kicker"],
                hero_title_html=f'{p["title"]}, <em>{p["em"]}</em>', hero_lead=p["lead"], sections=p["sections"], faqs=p["faqs"],
                related=[(h, "Related", t) for h, t in p["related"]], cta_headline=p["cta_h"], cta_body=p["cta_b"], howto=p["howto"])
    write_page(p["slug"], html)
print("Batch QH complete")
