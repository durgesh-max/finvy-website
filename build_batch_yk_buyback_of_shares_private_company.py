# -*- coding: utf-8 -*-
"""Batch YK (6 Dec 2026): buyback of shares by a private company - demand sweep ac350 (6 Dec) found 'process of buy back of shares of private
company', 'buyback of shares by private company under companies act 2013', 'board resolution for buyback ...' in all 7 markets; site had
capital-back (foreign parent) and ESOP buyback tax pages but no Companies Act process page.
Verified (2+ sources): section 68 Companies Act 2013 - authorised by articles; up to 10% of paid-up equity capital and free reserves by board
resolution; up to 25% with a special resolution; equity buyback in a year capped at 25% of paid-up equity capital; post-buyback debt not more
than twice paid-up capital and free reserves; only fully paid shares; completed within 12 months of the resolution; one year gap between offers
(sub-clause cited differently - not stated); shares extinguished within 7 days of completion (TaxGuru; KSandK; ICSI WIRC material; iPleaders;
Global Law Experts); forms SH-8 letter of offer, SH-9 declaration of solvency, SH-10 register, SH-11 return (TaxGuru; KSandK). Tax: Budget 2026 /
Finance Act 2026 moved buyback proceeds to capital gains for shareholders from tax year 2026-27, with an additional levy for promoters taking the
effective rate to about 22% (corporate) or 30% (non-corporate) as announced (Business Standard; Taxscan; Business Today; TaxGuru; Outlook Business;
site budget page) - promoter definition not stated (unverified). Foreign shareholders - FEMA pricing and FC-TRS (site pages). No fees."""
import advisory_lib as A
from advisory_lib import ul, table, call_box, sources
from build_lib import page, write_page

A.UPDATED = "Last updated: 6 December 2026."
SLUG = "buyback-of-shares-by-private-company-india-2026-section-68-process-board-special-resolution-10-25-percent-sh-8-sh-9-sh-11-tax-capital-gains"

P = {
    "capital": "get-capital-back-from-indian-subsidiary-dividend-buyback-capital-reduction-tax-2026.html",
    "esop": "esop-buyback-taxation-india-2026-capital-gains-vested-options-salary-employees-founders.html",
    "budget": "budget-2026-finance-act-2026-income-tax-rules-2026-what-changed-for-individuals-slabs-unchanged-new-act-buyback-dividend-perquisites-pan-hub.html",
    "fctrs": "form-fc-trs-filing-checklist-india-2026.html",
    "val": "fema-valuation-report-india-foreign-investment-fair-value-validity-90-days-2026.html",
}
def L(k, t):
    return f'<a href="{P[k]}">{t}</a>'

C = ("WhatsApp +91 78018 87130 or email info@bharatquantumprospera.com with the paid-up capital and free reserves band, how many shares you want "
     "to buy back, from whom (founders, investors, employees, foreign shareholders) and the reason. Or book a call directly.")
PAGES = [dict(
    slug=SLUG,
    title="Buyback of Shares by a Private Company in India (2026): Section 68 Process, Board vs Special Resolution, 10% and 25% Limits, SH-8 to SH-11, and Tax as Capital Gains",
    em="a buyback can return cash to founders, investors or employees - if the limits, forms and tax are lined up first.",
    kicker="/ Private companies, founders, investors and Indian subsidiaries of foreign groups &middot; Company law and tax &middot; Updated 2026-12-06",
    lead=("<strong>A private company can buy back its own shares under section 68 of the Companies Act 2013 if its articles allow it. "
          "Up to 10% of paid-up equity capital and free reserves needs only a board resolution; up to 25% needs a special resolution of shareholders, and equity bought back in a year cannot exceed 25% of paid-up equity capital. "
          "After the buyback, debt cannot be more than twice paid-up capital and free reserves, only fully paid shares qualify, the buyback must finish within 12 months, and the shares are extinguished within 7 days of completion. "
          "From tax year 2026-27, Budget 2026 moved buyback proceeds to capital gains for shareholders, with an extra levy for promoters - announced as an effective rate of about 22% for corporate promoters and 30% for others.</strong>"),
    sections=[
        ("/ Limits and approvals", "Section 68 at a glance.",
         table(["Point", "Position"], [
             ["Authority", "Articles of association must allow buyback"],
             ["Up to 10%", "Board resolution - of paid-up equity capital and free reserves"],
             ["Up to 25%", "Special resolution of shareholders"],
             ["Equity cap in a year", "25% of paid-up equity capital"],
             ["Debt after buyback", "Not more than twice paid-up capital and free reserves"],
             ["Shares", "Only fully paid shares"],
             ["Timeline", "Complete within 12 months of the resolution; one-year gap between offers"],
             ["After completion", "Extinguish shares within 7 days; file the return"]])
         + ul("<strong>Foreign parent taking money out:</strong> see " + L("capital", "dividend vs buyback vs capital reduction") + ".",
              "<strong>Employee and ESOP buybacks:</strong> see " + L("esop", "ESOP buyback taxation") + ".",
              "<strong>Budget 2026 changes:</strong> see " + L("budget", "what Budget 2026 changed, including buybacks") + ".")),
        ("/ The process step by step", "Forms and filings.",
         ul("<strong>1. Check articles, reserves and debt:</strong> confirm the limits work before any resolution.",
            "<strong>2. Board meeting:</strong> approve the buyback (and call a general meeting if above 10%).",
            "<strong>3. Letter of offer (SH-8) and declaration of solvency (SH-9):</strong> filed with the Registrar, then sent to shareholders.",
            "<strong>4. Offer period and payment:</strong> accept tenders and pay from permitted sources.",
            "<strong>5. Register (SH-10), extinguish shares, file the return (SH-11):</strong> within the time limits.",
            "<strong>Foreign shareholders:</strong> FEMA pricing and reporting apply - see " + L("val", "FEMA valuation report") + " and " + L("fctrs", "Form FC-TRS checklist") + ".")
         + call_box("share buybacks", ["Limits, reserves and debt check",
                                       "Board and special resolutions, SH-8 to SH-11",
                                       "Valuation and FEMA pricing for foreign holders",
                                       "Capital gains and promoter tax computation",
                                       "Buyback vs dividend vs capital reduction comparison"],
                    "Capital and reserves band, shares, shareholders.")
         + sources("Companies Act 2013 section 68 and the Companies (Share Capital and Debentures) Rules (forms SH-8, SH-9, SH-10, SH-11); TaxGuru; KSandK; ICSI WIRC material; iPleaders; Global Law Experts; Budget 2026 / Finance Act 2026 coverage (Business Standard, Taxscan, Business Today, TaxGuru, Outlook Business).")),
    ],
    faqs=[("Can a private company buy back its shares?", "Yes - under section 68 of the Companies Act 2013, if its articles allow it and the limits on size, debt and timing are met."),
          ("How much can a private company buy back?", "Up to 10% of paid-up equity capital and free reserves with a board resolution, or up to 25% with a special resolution; equity bought back in a year cannot exceed 25% of paid-up equity capital."),
          ("Which forms are filed for a buyback?", "Letter of offer in SH-8, declaration of solvency in SH-9, the register in SH-10 and the return of buyback in SH-11."),
          ("How is a buyback taxed from 2026-27?", "Budget 2026 moved buyback proceeds to capital gains for shareholders; promoters pay an extra levy, announced as an effective rate of about 22% for corporate and 30% for non-corporate promoters."),
          ("Can foreign shareholders take part?", "Yes - with FEMA pricing rules and FC-TRS reporting for the transfer back to the company."),
          ("What should I send to start?", "WhatsApp +91 78018 87130 or email info@bharatquantumprospera.com with the capital band and who is selling. Or book a call directly.")],
    related=[(P["capital"], "Dividend vs buyback vs capital reduction"),
             (P["esop"], "ESOP buyback taxation"),
             (P["budget"], "Budget 2026 changes including buybacks"),
             (P["fctrs"], "Form FC-TRS checklist")],
    cta_h="Planning a buyback?", cta_b=C,
    keywords="buyback of shares by private company, process of buy back of shares of private company, buyback of shares companies act 2013 section 68, board resolution for buyback of shares, buyback 10 percent 25 percent limit, sh-8 sh-9 sh-11 buyback forms, buyback tax 2026 capital gains, promoter buyback tax 22 30 percent, private company buyback debt equity 2:1, buyback foreign shareholder fc-trs",
    desc="Buyback of shares by a private company (2026): section 68 - articles must allow; up to 10% by board resolution, 25% by special resolution; debt not above twice capital and reserves; finish in 12 months; SH-8, SH-9, SH-10, SH-11; from 2026-27 taxed as capital gains, extra levy for promoters.",
    howto={"name": "How a private company buys back its shares", "description": "Check, approve, offer, pay, close.", "steps": [
        {"name": "Check", "text": "Confirm the articles allow it and the size, reserve and debt limits work."},
        {"name": "Approve", "text": "Pass a board resolution, plus a special resolution above 10%."},
        {"name": "Offer", "text": "File the letter of offer (SH-8) and declaration of solvency (SH-9) and send the offer."},
        {"name": "Pay", "text": "Accept tenders and pay shareholders within the timeline."},
        {"name": "Close", "text": "Update the register (SH-10), extinguish shares within 7 days and file SH-11."}]})]

for p in PAGES:
    html = page(slug=p["slug"], title=p["title"], description=p["desc"], keywords=p["keywords"], hero_kicker=p["kicker"],
                hero_title_html=f'{p["title"]}, <em>{p["em"]}</em>', hero_lead=p["lead"], sections=p["sections"], faqs=p["faqs"],
                related=[(h, "Related", t) for h, t in p["related"]], cta_headline=p["cta_h"], cta_body=p["cta_b"], howto=p["howto"])
    write_page(p["slug"], html)
print("Batch YK complete")
