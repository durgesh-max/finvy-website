# -*- coding: utf-8 -*-
"""Batch UN (1 Dec 2026): Interest on income tax refund - rate and taxability. Verified from 2+ sources: section 437 'Interest on refunds'
of the Income-tax Act, 2025 replaces section 244A (Income Tax Department section 437 page; taxsutra Act copy; Angel One); interest at 0.5%
per month or part of a month (Angel One on s.437(1); Income Tax Department summary of 244A); interest on refund is taxable under income
from other sources in the year of receipt, not the year the refund relates to; the refund itself is not taxable (ClearTax, Motilal Oswal,
Bajaj, Aditya Birla, tax2win, 5paisa; ITAT FIL India 2023 headnote on year of receipt); TDS may be deducted on the interest and credit claimed
in the return; check AIS / 26AS (ClearTax, TaxBuddy, 5paisa). Old-law proviso: no interest if refund is less than 10% of tax determined -
stated as old 244A only (new text not verified). Additional interest on delayed appeal-effect refunds per site page. No fees."""
import advisory_lib as A
from advisory_lib import ul, table, call_box, sources
from build_lib import page, write_page

A.UPDATED = "Last updated: 1 December 2026."
SLUG = "interest-on-income-tax-refund-taxable-india-2026-section-244a-now-section-437-0-5-percent-per-month-year-of-receipt-ais-tds"

P = {
    "ref": "itr-refund-delayed-2026-why-and-what-to-do.html",
    "aeo": "appeal-effect-order-income-tax-cit-a-itat-section-153-5-three-months-refund-additional-interest-3-percent-244a-1a-delay-what-to-do-2026.html",
    "ais": "form-26as-vs-ais-vs-tis-india-2026.html",
    "fd": "is-fd-interest-taxable-india-2026-tds-50000-senior-citizen-1-lakh-80tta-80ttb-now-section-153-savings-interest-form-15g-15h.html",
    "dem": "income-tax-outstanding-demand-what-to-do-section-245-refund-adjustment-disagree-rectification-2026.html",
}
def L(k, t):
    return f'<a href="{P[k]}">{t}</a>'

C = ("WhatsApp +91 78018 87130 or email info@bharatquantumprospera.com with the refund intimation, your AIS / Form 26AS and the return for "
     "the year the refund was received. Or book a call directly.")
PAGES = [dict(
    slug=SLUG,
    title="Interest on Income Tax Refund (2026): Is It Taxable? Section 244A, Now Section 437 - 0.5% per Month, Taxed in the Year You Receive It",
    em="the refund is tax-free, the interest on it is not.",
    kicker="/ Salaried taxpayers, pensioners, businesses and NRIs receiving refunds &middot; Income tax &middot; Updated 2026-12-01",
    lead=("<strong>When the income tax department pays a refund late, it adds interest - 0.5% for every month or part of a month under section 437 of the Income-tax Act, 2025, which replaced section 244A. "
          "The refund itself is not income, but the interest on it is taxable as income from other sources in the year you receive it, not the year the refund relates to. "
          "Tax may be deducted from the interest, so check AIS and Form 26AS and report it in your next return.</strong>"),
    sections=[
        ("/ The rules at a glance", "Rate and tax.",
         table(["Point", "Position (as reported)"], [
             ["Law", "Section 437 (Interest on refunds), Income-tax Act 2025; old section 244A"],
             ["Rate", "0.5% per month or part of a month"],
             ["Refund amount", "Not taxable"],
             ["Interest on refund", "Taxable as income from other sources"],
             ["Year of tax", "Year in which the interest is received"],
             ["TDS", "May be deducted on the interest; credit claimed in the return"],
             ["Small refunds (old law)", "No interest where the refund was below 10% of tax determined"]])
         + ul("<strong>Check AIS:</strong> refund interest appears in AIS / Form 26AS - see " + L("ais", "26AS vs AIS") + ".",
              "<strong>Appeal-effect refunds:</strong> extra interest can apply where an appeal order is given effect late - see " + L("aeo", "appeal effect orders") + ".",
              "<strong>New-law proviso:</strong> confirm the small-refund rule under section 437 before relying on it.")),
        ("/ Getting it right", "Practical points.",
         ul("<strong>Report it once:</strong> include refund interest in the return for the year of receipt only.",
            "<strong>Separate from refund:</strong> show the refund as non-taxable and only the interest as income.",
            "<strong>Delayed refund?</strong> see " + L("ref", "refund delays") + ".",
            "<strong>Refund adjusted against a demand?</strong> see " + L("dem", "outstanding demand") + ".",
            "<strong>Other interest:</strong> bank and FD interest rules are in " + L("fd", "FD interest tax") + ".",
            "<strong>Mismatch notices:</strong> unreported refund interest can trigger a mismatch - fix it promptly.")
         + call_box("refund interest", ["Refund and interest check",
                                        "AIS / 26AS reconciliation",
                                        "Correct reporting in the return",
                                        "Appeal-effect interest claims",
                                        "Mismatch notice replies"],
                    "Refund intimation, AIS / 26AS, return.")
         + sources("Income-tax Act, 1961 section 244A; Income-tax Act, 2025 section 437 (Income Tax Department section page; taxsutra); ITAT FIL India Business and Research Services (2023); Angel One, ClearTax, Motilal Oswal, Bajaj Finserv, Aditya Birla Capital, tax2win, 5paisa, TaxBuddy.")),
    ],
    faqs=[("Is interest on an income tax refund taxable?", "Yes. It is taxable as income from other sources; the refund itself is not taxable."),
          ("In which year is refund interest taxed?", "In the year you receive it, not the year the refund relates to."),
          ("What is the interest rate on income tax refunds?", "0.5% per month or part of a month under section 437 (old section 244A)."),
          ("Which section of the Income-tax Act 2025 covers refund interest?", "Section 437, Interest on refunds."),
          ("Is TDS deducted on refund interest?", "It may be; check AIS / Form 26AS and claim the credit in your return."),
          ("What should I send to start?", "WhatsApp +91 78018 87130 or email info@bharatquantumprospera.com with the refund intimation and AIS. Or book a call directly.")],
    related=[(P["ref"], "ITR refund delayed"),
             (P["aeo"], "Appeal effect orders and refund interest"),
             (P["ais"], "Form 26AS vs AIS vs TIS"),
             (P["fd"], "Is FD interest taxable?")],
    cta_h="Received a refund with interest?", cta_b=C,
    keywords="interest on income tax refund taxable, refund interest section 244a, section 437 income tax act 2025, interest on refund 0.5 percent per month, refund interest year of receipt, income tax refund interest itr, tds on refund interest, refund interest ais, is income tax refund taxable, refund interest other sources",
    desc="Interest on income tax refund: 0.5% per month under section 437 of the Income-tax Act 2025 (old 244A); the refund is not taxable but the interest is, as income from other sources in the year of receipt; check AIS / 26AS for TDS.",
    howto={"name": "How to report interest on an income tax refund", "description": "Find, separate, report, claim.", "steps": [
        {"name": "Find", "text": "Check the refund intimation and AIS for interest."},
        {"name": "Separate", "text": "Refund is not income; interest is."},
        {"name": "Report", "text": "Show interest under other sources in the year received."},
        {"name": "Claim", "text": "Claim any TDS deducted on the interest."}]})]

for p in PAGES:
    html = page(slug=p["slug"], title=p["title"], description=p["desc"], keywords=p["keywords"], hero_kicker=p["kicker"],
                hero_title_html=f'{p["title"]}, <em>{p["em"]}</em>', hero_lead=p["lead"], sections=p["sections"], faqs=p["faqs"],
                related=[(h, "Related", t) for h, t in p["related"]], cta_headline=p["cta_h"], cta_body=p["cta_b"], howto=p["howto"])
    write_page(p["slug"], html)
print("Batch UN complete")
