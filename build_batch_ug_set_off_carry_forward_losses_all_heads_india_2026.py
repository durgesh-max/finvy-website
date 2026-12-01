# -*- coding: utf-8 -*-
"""Batch UG (1 Dec 2026): Set off and carry forward of losses - all heads (2026). Verified from 2+ sources: Income-tax Act, 2025 Chapter VII
headings per Income Tax Department section pages and eztax - section 109 set off against other heads with the INR 2,00,000 house property cap,
110 house property loss, 111 capital gains loss, 112 business loss, 113 speculation business (mapping to old 71 / 71B / 74 / 72 / 73 per eztax
and commentary - attributed); business loss 8 years, return by due date (caclubindia, taxguru, ClearTax, ITD page); speculative loss 4 years
only against speculative income (taxguru, ClearTax); house property INR 2 lakh inter-head, balance 8 years, not lost on late return
(taxguru, taxmann); unabsorbed depreciation no time limit (ITD page); ITD FAQ: 1961 Act losses carry forward under the 2025 Act within the
original eight years (section 536). New regime: house property loss cannot be set off against other heads (site HP page); carry-forward
treatment differs between sources - attributed. Capital loss rules per site capital-loss page. No fees."""
import advisory_lib as A
from advisory_lib import ul, table, call_box, sources
from build_lib import page, write_page

A.UPDATED = "Last updated: 1 December 2026."
SLUG = "set-off-and-carry-forward-of-losses-india-2026-business-loss-8-years-speculative-4-years-house-property-2-lakh-section-109-113-income-tax-act-2025"

P = {
    "cap": "set-off-and-carry-forward-of-capital-losses-india-short-term-long-term-8-years-file-by-due-date-new-regime-tax-loss-harvesting-2026.html",
    "hp": "income-from-house-property-calculation-deductions-30-percent-home-loan-interest-new-regime-2026.html",
    "fo": "intraday-fo-trading-income-tax-itr-3-business-code-21009-21010-turnover-audit-loss-carry-forward-2026.html",
    "miss": "missed-itr-due-date-21-november-2026-audit-case-what-you-lose-loss-carry-forward-10-iea-80ac.html",
    "biz": "business-owner-professional-tax-hub-india-2026-presumptive-44ad-44ada-44ae-books-44aa-tax-audit-form-26-doctors-lawyers-shop-owners.html",
    "cond": "condonation-of-delay-income-tax-section-119-2-b-itr-refund-loss-application-2026.html",
}
def L(k, t):
    return f'<a href="{P[k]}">{t}</a>'

C = ("WhatsApp +91 78018 87130 or email info@bharatquantumprospera.com with your last few returns, loss schedules, profit and loss "
     "statements and capital gains statements. Or book a call directly.")
PAGES = [dict(
    slug=SLUG,
    title="Set Off and Carry Forward of Losses in India (2026): Business Loss 8 Years, Speculative Loss 4 Years, House Property INR 2 Lakh, Capital Losses and Sections 109-113 of the Income-tax Act 2025",
    em="file on time, or most losses are gone for good.",
    kicker="/ Business owners, traders, property owners and investors &middot; Income tax &middot; Updated 2026-12-01",
    lead=("<strong>Losses can reduce tax in India only by following strict set-off and carry-forward rules. "
          "Business losses carry forward for 8 years, speculative losses for 4 years and only against speculative income, and a house property loss can reduce other income by up to INR 2 lakh a year with the balance carried forward for 8 years. "
          "Most losses can be carried forward only if the return is filed by the due date. Under the Income-tax Act, 2025, these rules sit in Chapter VII, sections 108 to 113.</strong>"),
    sections=[
        ("/ The rules at a glance", "Loss by loss.",
         table(["Loss", "Set off this year against", "Carry forward", "2025 Act section (as reported)"], [
             ["Business (non-speculative)", "Any head except salary", "8 years, against business income", "112 (old 72)"],
             ["Speculative business", "Only speculative income", "4 years", "113 (old 73)"],
             ["House property", "Other heads, up to INR 2 lakh a year", "8 years, against house property income", "109 and 110 (old 71 / 71B)"],
             ["Short-term capital loss", "Short- or long-term gains", "8 years", "111 (old 74)"],
             ["Long-term capital loss", "Only long-term gains", "8 years", "111 (old 74)"],
             ["Unabsorbed depreciation", "Any head except salary", "No time limit", "As per the Act"]])
         + ul("<strong>Due date matters:</strong> business, speculative and capital losses carry forward only if the return is filed on time; house property loss and unabsorbed depreciation are not lost for a late return.",
              "<strong>New regime:</strong> a house property loss cannot be set off against other heads; sources differ on its carry-forward - check your case.",
              "<strong>Old losses:</strong> the Income Tax Department says losses from the 1961 Act carry forward under the 2025 Act within the original eight years.",
              "<strong>Capital losses in detail:</strong> see " + L("cap", "capital loss set-off") + ".")),
        ("/ Using losses well", "Practical points.",
         ul("<strong>Report the loss:</strong> fill the loss schedules in every year's return, even with no income to set off.",
            "<strong>Traders:</strong> F&amp;O losses are non-speculative business losses; intraday equity is speculative - see " + L("fo", "trading income tax") + ".",
            "<strong>Property owners:</strong> home loan interest drives most house property losses - see " + L("hp", "house property tax") + ".",
            "<strong>Missed the due date?</strong> see " + L("miss", "what you lose") + " and " + L("cond", "condonation of delay") + ".",
            "<strong>Businesses:</strong> books and audit decide what loss you can claim - see the " + L("biz", "business owner tax hub") + ".",
            "<strong>No set-off against winnings:</strong> lottery and game show winnings cannot absorb losses.")
         + call_box("set off and carry forward of losses", ["Loss computation by head",
                                                            "Carry-forward schedules in the return",
                                                            "Trading and business loss review",
                                                            "Late return and condonation",
                                                            "Old regime vs new regime impact"],
                    "Past returns, loss schedules, P&amp;L, capital gains statements.")
         + sources("Income-tax Act, 1961 sections 70 to 80; Income-tax Act, 2025 Chapter VII sections 108 to 113 (Income Tax Department section pages) and section 536; Income Tax Department set off and carry forward guidance and FAQ; eztax, taxguru, caclubindia, ClearTax, taxmann.")),
    ],
    faqs=[("How many years can a business loss be carried forward?", "8 years, against business income, if the return is filed by the due date."),
          ("How much house property loss can be set off against salary?", "Up to INR 2 lakh a year in the old regime; the balance carries forward for 8 years."),
          ("Can speculative loss be set off against other income?", "No. It can be set off only against speculative income and carried forward for 4 years."),
          ("Can a long-term capital loss be set off against short-term gains?", "No. It can be set off only against long-term capital gains."),
          ("Which sections of the Income-tax Act 2025 deal with losses?", "Chapter VII, sections 108 to 113 - for example section 112 for business loss and 113 for speculation business."),
          ("What should I send to start?", "WhatsApp +91 78018 87130 or email info@bharatquantumprospera.com with your returns and loss details. Or book a call directly.")],
    related=[(P["cap"], "Capital loss set-off"),
             (P["hp"], "House property income"),
             (P["fo"], "F&amp;O and intraday tax"),
             (P["miss"], "Missed ITR due date")],
    cta_h="Carrying losses forward?", cta_b=C,
    keywords="set off and carry forward of losses, business loss carry forward 8 years, speculative loss 4 years, house property loss 2 lakh, section 112 income tax act 2025, section 113 speculation, unabsorbed depreciation, loss carry forward late return, new regime house property loss, carry forward losses itr",
    desc="Set off and carry forward of losses in India: business loss 8 years, speculative loss 4 years (only against speculative income), house property loss up to INR 2 lakh against other heads, capital loss rules, file by due date; Income-tax Act 2025 sections 108-113.",
    howto={"name": "How to carry forward a loss", "description": "Compute, set off, file, track.", "steps": [
        {"name": "Compute", "text": "Work out the loss under each head."},
        {"name": "Set off", "text": "Apply the same-head and inter-head rules for the year."},
        {"name": "File on time", "text": "File the return by the due date."},
        {"name": "Track", "text": "Report the balance in loss schedules each year."}]})]

for p in PAGES:
    html = page(slug=p["slug"], title=p["title"], description=p["desc"], keywords=p["keywords"], hero_kicker=p["kicker"],
                hero_title_html=f'{p["title"]}, <em>{p["em"]}</em>', hero_lead=p["lead"], sections=p["sections"], faqs=p["faqs"],
                related=[(h, "Related", t) for h, t in p["related"]], cta_headline=p["cta_h"], cta_body=p["cta_b"], howto=p["howto"])
    write_page(p["slug"], html)
print("Batch UG complete")
