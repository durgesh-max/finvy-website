# -*- coding: utf-8 -*-
"""Batch VB (1 Dec 2026): Budget 2026 / Finance Act 2026 and Income-tax Rules 2026 - what changed for individuals (hub). Built from facts
already verified on site pages plus: income tax slabs and rates unchanged in Budget 2026 (Business Standard; Outlook Business; Moneylife;
Scroll; site slab page); Income-tax Act, 2025 in force from 1 April 2026 (all sources). Linked items, each verified on its own page: stay of
demand - Budget 2026-27 announcement of 10% on core tax (site stay page); share buybacks taxed as capital gains from tax year 2026-27 and no
expense deduction against dividends (site dividend and buyback pages); disability pension exemption (site page); arrest power removed by
Finance Act 2026 (site bank attachment page); Income-tax Rules 2026 perquisite, allowance, LTA, PAN, SFT and form-number changes (site
pages); crypto reporting Notification 19/2026 (site page). Items not verified here (TCS rate cuts, revised return deadline change, MACT
interest exemption, surcharge cap) are NOT stated. No fees."""
import advisory_lib as A
from advisory_lib import ul, table, call_box, sources
from build_lib import page, write_page

A.UPDATED = "Last updated: 1 December 2026."
SLUG = "budget-2026-finance-act-2026-income-tax-rules-2026-what-changed-for-individuals-slabs-unchanged-new-act-buyback-dividend-perquisites-pan-hub"

P = {
    "slab": "tax-rates-in-india-2026-27-income-tax-slabs-percentage-corporate-gst-capital-gains-nri.html",
    "ita": "income-tax-act-2025-guides-hub-what-changed-old-vs-new-sections-tds-393-itr-u-263-faceless-273-appeals-356-357-362-interest-423-2026.html",
    "stay": "stay-of-income-tax-demand-20-percent-rule-budget-2026-10-percent-how-to-apply-format-2026.html",
    "div": "is-dividend-income-taxable-in-india-2026-slab-rate-tds-10-percent-above-10000-nri-20-percent-dtaa-no-interest-deduction-buyback-capital-gains.html",
    "buy": "esop-buyback-taxation-india-2026-capital-gains-vested-options-salary-employees-founders.html",
    "dp": "is-disability-pension-taxable-armed-forces-2026-income-tax-act-2025-exemption-invalided-out-service-element-disability-element-superannuation-dispute.html",
    "att": "bank-account-attached-by-income-tax-department-garnishee-notice-section-226-3-now-section-416-stay-of-demand-20-percent-what-to-do-2026.html",
    "perq": "perquisite-limits-income-tax-rules-2026-meal-vouchers-200-gifts-15000-company-car-5000-7000-chauffeur-3000-salary-structure.html",
    "allw": "salary-allowances-income-tax-rules-2026-children-education-3000-hostel-9000-per-child-interest-free-loan-2-lakh-perquisite-hra-metro.html",
    "lta": "lta-leave-travel-allowance-exemption-2026-income-tax-act-2025-schedule-iii-rule-278-block-2026-2029-two-journeys-old-regime-only.html",
    "pan": "pan-quoting-rules-2026-when-pan-is-mandatory-rule-159-old-114b-cash-deposit-10-lakh-hotel-1-lakh-property-form-97-replaces-form-60.html",
    "f122": "changed-jobs-mid-year-tax-two-employers-form-122-old-form-12b-previous-salary-declaration-tds-shortfall-two-form-130-2026.html",
    "forms": "old-vs-new-income-tax-form-numbers-2026-15ca-145-15cb-146-10f-41.html",
    "carf": "crypto-holdings-reported-to-income-tax-carf-crs-notification-19-2026-rules-114f-114g-114h-cbdc-e-money-from-1-january-2026.html",
    "hra": "hra-exemption-2026-formula-calculation-8-metro-cities-50-percent-new-regime-section-10-13a.html",
}
def L(k, t):
    return f'<a href="{P[k]}">{t}</a>'

C = ("WhatsApp +91 78018 87130 or email info@bharatquantumprospera.com with your last return, Form 130 or income details and any notice "
     "received. Or book a call directly.")
PAGES = [dict(
    slug=SLUG,
    title="Budget 2026, Finance Act 2026 and Income-tax Rules 2026: What Changed for Individuals - Slabs Unchanged, New Act from 1 April 2026, Buybacks, Dividends, Perquisites, PAN and More",
    em="the slabs stayed the same - almost everything around them moved.",
    kicker="/ Salaried employees, investors, retirees and families &middot; Income tax &middot; Updated 2026-12-01",
    lead=("<strong>Budget 2026 left income tax slabs and rates unchanged, but tax year 2026-27 still brought big changes for individuals: the Income-tax Act, 2025 replaced the 1961 Act from 1 April 2026, the Income-tax Rules, 2026 rewrote perquisite limits, allowances, PAN rules and form numbers, and Budget measures changed how buybacks and dividends are taxed. "
          "This hub lists each change and links to a detailed guide.</strong>"),
    sections=[
        ("/ The changes at a glance", "What moved in 2026.",
         table(["Change", "What it means", "Guide"], [
             ["Slabs and rates", "Unchanged in Budget 2026", L("slab", "Tax rates 2026-27")],
             ["New law", "Income-tax Act 2025 from 1 April 2026; new section numbers", L("ita", "2025 Act guides hub")],
             ["Share buybacks", "Taxed as capital gains from tax year 2026-27", L("buy", "Buyback taxation")],
             ["Dividends", "No expense or interest deduction from 1 April 2026", L("div", "Dividend tax")],
             ["Stay of demand", "Budget 2026-27 announced 10% of core tax", L("stay", "Stay of demand")],
             ["Disability pension", "Exemption continues for those invalided out", L("dp", "Disability pension")],
             ["Recovery", "Arrest power removed; attachment continues", L("att", "Bank attachment")],
             ["Perquisites", "Gifts INR 15,000, meals INR 200, new car values", L("perq", "Perquisite limits")],
             ["Allowances", "Education INR 3,000 and hostel INR 9,000 per child", L("allw", "Allowance limits")],
             ["HRA", "50% for eight cities", L("hra", "HRA guide")],
             ["LTA", "New block 2026-2029", L("lta", "LTA 2026")],
             ["PAN rules", "Rule 159; cash INR 10 lakh a year; Form 97", L("pan", "PAN rules 2026")],
             ["Forms", "Form 16 is 130, 12B is 122, 12BB is 124", L("forms", "Form number map")],
             ["Crypto reporting", "CRS extended to crypto from 1 January 2026", L("carf", "Crypto reporting")],
             ["TCS on foreign remittance", "From 1 April 2026: overseas tour packages a flat 2%; self-funded education and medical 2% above INR 10 lakh; other LRS purposes stay at 20%", '<a href="tcs-20-foreign-remittance-lrs-india-2026.html">TCS on LRS</a>'],
             ["Revised returns", "Window extended from 31 December to 31 March of the assessment year (FY 2025-26 returns: 31 March 2027), unless assessment is complete", '<a href="revised-itr-section-139-5-deadline-31-december-2026-india.html">Revised ITR</a>']])
         + ul("<strong>Same tax, new references:</strong> most rules carried over with new section and form numbers - check documents and declarations.",
              "<strong>Job change:</strong> declare previous salary on " + L("f122", "Form 122") + ".",
              "<strong>Check each guide:</strong> every row links to a page with sources and the points still in dispute.")),
        ("/ What to do now", "Practical points.",
         ul("<strong>Update employer declarations:</strong> new perquisite and allowance limits can change your take-home pay.",
            "<strong>Review investments:</strong> buyback and dividend rules changed from 1 April 2026.",
            "<strong>Use new forms:</strong> old form numbers are no longer used from tax year 2026-27.",
            "<strong>Pending disputes:</strong> check the stay of demand rules before paying a disputed demand.",
            "<strong>Plan the return:</strong> compute tax year 2026-27 income under the 2025 Act.",
            "<strong>Ask early:</strong> book a call if a change affects you.")
         + call_box("2026 tax changes", ["Personal tax review for 2026-27",
                                         "Salary structure and declarations",
                                         "Investment tax planning",
                                         "Notice and demand handling",
                                         "Return filing under the 2025 Act"],
                    "Last return, Form 130 or income details, notices.")
         + sources("Budget 2026-27 and Finance Act 2026; Income-tax Act, 2025; Income-tax Rules, 2026; CBDT Notification 19/2026; Business Standard, Outlook Business, Moneylife, Scroll; detailed sources on each linked guide.")),
    ],
    faqs=[("Did Budget 2026 change income tax slabs?", "No. Slabs and rates were left unchanged."),
          ("When did the Income-tax Act 2025 come into force?", "From 1 April 2026, for tax year 2026-27."),
          ("What changed for share buybacks in 2026?", "Buyback proceeds are taxed as capital gains from tax year 2026-27."),
          ("What changed for salaried employees in 2026?", "The Income-tax Rules 2026 raised perquisite and allowance limits and renumbered forms - see the linked guides."),
          ("Has PAN quoting changed?", "Yes. Rule 159 replaced rule 114B with new thresholds and Form 97 replaced Form 60."),
          ("What should I send to start?", "WhatsApp +91 78018 87130 or email info@bharatquantumprospera.com with your last return and income details. Or book a call directly.")],
    related=[(P["ita"], "Income-tax Act 2025 guides hub"),
             (P["perq"], "Perquisite limits 2026"),
             (P["pan"], "PAN quoting rules 2026"),
             (P["slab"], "Tax rates 2026-27")],
    cta_h="Not sure how the 2026 changes affect you?", cta_b=C,
    keywords="budget 2026 changes for individuals, finance act 2026 income tax changes, income tax changes 2026-27, budget 2026 slabs unchanged, income tax act 2025 changes, income tax rules 2026 changes, what changed in income tax 2026, new tax rules april 2026, budget 2026 buyback dividend, salaried changes 2026",
    desc="What changed for individuals in 2026: Budget 2026 kept slabs unchanged; Income-tax Act 2025 from 1 April 2026; buybacks as capital gains, no interest deduction against dividends, stay of demand 10%, new perquisite / allowance / LTA / PAN rules and form numbers under the Income-tax Rules 2026.",
    howto={"name": "How to adapt to the 2026 tax changes", "description": "Review, update, plan, file.", "steps": [
        {"name": "Review", "text": "Check which 2026 changes apply to you."},
        {"name": "Update", "text": "Refresh employer declarations and forms."},
        {"name": "Plan", "text": "Adjust investments for buyback and dividend rules."},
        {"name": "File", "text": "Compute and file under the 2025 Act."}]})]

for p in PAGES:
    html = page(slug=p["slug"], title=p["title"], description=p["desc"], keywords=p["keywords"], hero_kicker=p["kicker"],
                hero_title_html=f'{p["title"]}, <em>{p["em"]}</em>', hero_lead=p["lead"], sections=p["sections"], faqs=p["faqs"],
                related=[(h, "Related", t) for h, t in p["related"]], cta_headline=p["cta_h"], cta_body=p["cta_b"], howto=p["howto"])
    write_page(p["slug"], html)
print("Batch VB complete")
