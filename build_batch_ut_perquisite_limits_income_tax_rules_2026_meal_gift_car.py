# -*- coding: utf-8 -*-
"""Batch UT (1 Dec 2026): New perquisite limits under the Income-tax Rules, 2026 - meal vouchers, gifts, company car. Verified from 2+
sources: Income-tax Rules 2026 notified 20 March 2026, effective tax year 2026-27 / 1 April 2026 (EY alert; KPMG flash alert 2026-051);
gifts, vouchers or tokens from employer treated as nil value where aggregate does not exceed INR 15,000 in the tax year (earlier INR 5,000)
(KPMG; Tribune / NewsVoir; Lokmat); meal vouchers / free meals limit raised from INR 50 to INR 200 per meal subject to conditions (Tribune /
NewsVoir; zaggle; taxscan on draft) - one source ties it to the old regime, so regime not asserted; motor car perquisite monthly values up to
1.6 litre INR 5,000 (was 1,800) and above 1.6 litre INR 7,000 (was 2,400), chauffeur INR 3,000 (was 900) (Mondaq; Lokmat / NewsVoir) - draft
figures were lower (studycafe), attributed; final rules clarified EV car valuation (KPMG) - detail not stated. No fees."""
import advisory_lib as A
from advisory_lib import ul, table, call_box, sources
from build_lib import page, write_page

A.UPDATED = "Last updated: 1 December 2026."
SLUG = "perquisite-limits-income-tax-rules-2026-meal-vouchers-200-gifts-15000-company-car-5000-7000-chauffeur-3000-salary-structure"

P = {
    "sal": "salaried-employee-tax-hub-india-2026-form-130-tds-section-392-form-124-hra-home-loan-80c-80d-80e-80g-esop-employer-nps-new-vs-old-regime.html",
    "f124": "form-124-old-form-12bb-investment-declaration-employer-hra-landlord-details-lta-home-loan-80c-proof-submission-tax-year-2026-27.html",
    "diw": "diwali-2026-bonus-perquisite-tax-india.html",
    "bon": "tax-on-bonus-india-how-to-save-tax-on-annual-bonus-joining-bonus-retention-bonus-repaid-joining-bonus-employer-nps-regime-2026.html",
    "gstg": "gst-on-notice-period-recovery-canteen-charges-gifts-to-employees-50000-perquisites-director-remuneration-reverse-charge-circular-178-172-140-2026.html",
    "tdss": "tds-on-salary-section-392-old-192-rates-limit-calculation-form-130-2026-27.html",
}
def L(k, t):
    return f'<a href="{P[k]}">{t}</a>'

C = ("WhatsApp +91 78018 87130 or email info@bharatquantumprospera.com with your salary structure, perquisite details and Form 130 / "
     "payslips. Or book a call directly.")
PAGES = [dict(
    slug=SLUG,
    title="New Perquisite Limits under the Income-tax Rules 2026: Meal Vouchers INR 200 a Meal, Gifts up to INR 15,000, Company Car INR 5,000 / 7,000 a Month and Chauffeur INR 3,000",
    em="higher tax-free limits from tax year 2026-27 - time to rework salary structures.",
    kicker="/ Salaried employees, HR and payroll teams, employers &middot; Income tax &middot; Updated 2026-12-01",
    lead=("<strong>The Income-tax Rules, 2026, notified on 20 March 2026 and effective from tax year 2026-27, raised several perquisite limits. "
          "Gifts, vouchers and tokens from an employer are now treated as nil if they total up to INR 15,000 in the year (earlier INR 5,000), and the meal voucher limit rose from INR 50 to INR 200 per meal, subject to conditions. "
          "The monthly taxable value of a company car used partly for personal purposes went up to INR 5,000 (engines up to 1.6 litre) and INR 7,000 (above 1.6 litre), plus INR 3,000 if a chauffeur is provided, as reported.</strong>"),
    sections=[
        ("/ The new limits at a glance", "Old vs new (as reported).",
         table(["Perquisite", "Earlier", "Income-tax Rules 2026"], [
             ["Gifts, vouchers, tokens (aggregate per year)", "INR 5,000", "INR 15,000 - nil value up to this"],
             ["Meal vouchers / free meals", "INR 50 per meal", "INR 200 per meal, subject to conditions"],
             ["Company car up to 1.6 litre (monthly value)", "INR 1,800", "INR 5,000"],
             ["Company car above 1.6 litre (monthly value)", "INR 2,400", "INR 7,000"],
             ["Chauffeur (monthly value)", "INR 900", "INR 3,000"],
             ["Effective from", "-", "Tax year 2026-27 (1 April 2026)"]])
         + ul("<strong>Draft vs final:</strong> some articles quote lower car figures from the draft rules - the final values above are as reported by later sources.",
              "<strong>Electric cars:</strong> the final rules clarified EV car valuation - check the rule for your case.",
              "<strong>Regime:</strong> confirm how each perquisite applies under the regime you choose.")),
        ("/ What employers and employees should do", "Practical points.",
         ul("<strong>Rework salary structures:</strong> higher limits can make meal cards and gift vouchers more useful.",
            "<strong>Car perquisite rises:</strong> the taxable value of a mixed-use company car is higher - check TDS - see " + L("tdss", "TDS on salary") + ".",
            "<strong>Diwali gifts:</strong> the earlier INR 5,000 limit on the " + L("diw", "Diwali gift page") + " applied to earlier years.",
            "<strong>GST on gifts:</strong> GST has its own employee-gift rule - see " + L("gstg", "GST on gifts to employees") + ".",
            "<strong>Declarations:</strong> update Form 124 (old 12BB) - see " + L("f124", "Form 124") + ".",
            "<strong>Bigger picture:</strong> see the " + L("sal", "salaried employee tax hub") + ".")
         + call_box("perquisite planning", ["Salary structure review",
                                            "Perquisite valuation",
                                            "Payroll TDS check",
                                            "Old vs new regime comparison",
                                            "Return filing"],
                    "Salary structure, perquisite details, Form 130 / payslips.")
         + sources("Income-tax Rules, 2026 (notified 20 March 2026); EY tax alert on the Income-tax Rules 2026; KPMG GMS flash alert 2026-051; Mondaq compliance note; Tribune / Lokmat (NewsVoir); zaggle; studycafe and taxscan on the draft rules.")),
    ],
    faqs=[("What is the tax-free limit for gifts from employer in 2026?", "Gifts, vouchers and tokens totalling up to INR 15,000 in the tax year are treated as nil, under the Income-tax Rules 2026."),
          ("What is the meal voucher limit under the new rules?", "INR 200 per meal, up from INR 50, subject to conditions."),
          ("What is the perquisite value of a company car now?", "INR 5,000 a month up to 1.6 litre and INR 7,000 above, plus INR 3,000 for a chauffeur, as reported."),
          ("From when do the new perquisite limits apply?", "From tax year 2026-27, starting 1 April 2026."),
          ("Does the INR 5,000 gift limit still apply?", "Not from tax year 2026-27; it applied to earlier years."),
          ("What should I send to start?", "WhatsApp +91 78018 87130 or email info@bharatquantumprospera.com with your salary structure. Or book a call directly.")],
    related=[(P["sal"], "Salaried employee tax hub"),
             (P["tdss"], "TDS on salary"),
             (P["f124"], "Form 124 declarations"),
             (P["bon"], "Tax on bonus")],
    cta_h="Restructuring salary for 2026-27?", cta_b=C,
    keywords="perquisite limits income tax rules 2026, meal voucher limit 200, gift voucher limit 15000 employer, company car perquisite 2026, car perquisite 5000 7000, chauffeur perquisite 3000, income tax rules 2026 salary changes, tax free gifts from employer 2026, meal card tax 2026, perquisite valuation rule 2026",
    desc="New perquisite limits under the Income-tax Rules 2026 (notified 20 March 2026, from tax year 2026-27): employer gifts and vouchers nil up to INR 15,000; meal vouchers INR 200 per meal; company car INR 5,000 / 7,000 a month and chauffeur INR 3,000, as reported.",
    howto={"name": "How to use the new perquisite limits", "description": "Review, restructure, declare, check.", "steps": [
        {"name": "Review", "text": "List current perquisites and their values."},
        {"name": "Restructure", "text": "Use the higher meal and gift limits where useful."},
        {"name": "Declare", "text": "Update employer declarations for the year."},
        {"name": "Check", "text": "Confirm TDS reflects the new car values."}]})]

for p in PAGES:
    html = page(slug=p["slug"], title=p["title"], description=p["desc"], keywords=p["keywords"], hero_kicker=p["kicker"],
                hero_title_html=f'{p["title"]}, <em>{p["em"]}</em>', hero_lead=p["lead"], sections=p["sections"], faqs=p["faqs"],
                related=[(h, "Related", t) for h, t in p["related"]], cta_headline=p["cta_h"], cta_body=p["cta_b"], howto=p["howto"])
    write_page(p["slug"], html)
print("Batch UT complete")
