# -*- coding: utf-8 -*-
"""Batch YR (6 Dec 2026): marginal relief above INR 12 lakh in the new regime - demand sweep ac352 (6 Dec) found 'marginal relief if taxable
income exceeds 12 lakh', 'marginal relief in income tax above 12 lakhs', '87a rebate new regime' in all 7 markets; site mentions marginal relief
only inside calculators.
Verified (2+ sources): new regime slabs nil to 4 lakh, 5% 4-8 lakh, 10% 8-12 lakh, 15% 12-16 lakh, 20% 16-20 lakh, 25% 20-24 lakh, 30% above;
rebate up to INR 60,000 makes tax nil up to INR 12 lakh taxable income; marginal relief caps tax at the income above 12 lakh; e.g. 12.10 lakh -
slab tax 61,500, tax after relief 10,000; 12.50 lakh - 67,500 vs 50,000; breakeven about 12,70,588 above which normal slab tax applies (Business
Today; Business Standard; Upstox; Angel One; HDFC Bank; Paytm); salaried standard deduction 75,000 lifts the nil point to about 12.75 lakh gross
(same sources); slabs unchanged by Budget 2026 for tax year 2026-27 (site budget page); special-rate capital gains - sources differ on whether the
rebate / relief interact with them - attributed, no position (Business Today; allindiaitr); 4% cess applies on tax payable - commonly stated,
not quantified here; NRIs get no rebate (site NRI slab page); new section numbers NOT stated. No fees."""
import advisory_lib as A
from advisory_lib import ul, table, call_box, sources
from build_lib import page, write_page

A.UPDATED = "Last updated: 6 December 2026."
SLUG = "marginal-relief-above-12-lakh-new-tax-regime-2026-27-rebate-60000-how-calculated-12-1-lakh-12-5-lakh-breakeven-12-70-lakh-salaried-12-75-lakh"

P = {
    "high": "how-to-save-tax-on-high-salary-india-fy-2026-27-above-15-20-30-50-lakh-1-crore-new-regime-employer-nps-14-percent-surcharge-old-regime.html",
    "free": "freelancer-tax-calculator-india-2026-27-section-44ada-new-old-regime-87a-advance-tax.html",
    "budget": "budget-2026-finance-act-2026-income-tax-rules-2026-what-changed-for-individuals-slabs-unchanged-new-act-buyback-dividend-perquisites-pan-hub.html",
    "nri": "nri-income-tax-slab-india-2026-27-new-old-regime-no-87a-rebate-basic-exemption-surcharge-tds.html",
}
def L(k, t):
    return f'<a href="{P[k]}">{t}</a>'

C = ("WhatsApp +91 78018 87130 or email info@bharatquantumprospera.com with your salary or business income, other income such as interest or "
     "capital gains, and which regime you plan to use. Or book a call directly.")
PAGES = [dict(
    slug=SLUG,
    title="Marginal Relief Above INR 12 Lakh in the New Tax Regime (2026-27): How the INR 60,000 Rebate and Relief Work, Worked Examples, and the Breakeven Point",
    em="earning a little over 12 lakh does not mean a big jump in tax - the relief caps it.",
    kicker="/ Salaried employees, freelancers and small business owners near the 12 lakh line &middot; Income tax &middot; Updated 2026-12-06",
    lead=("<strong>In the new tax regime, taxable income up to INR 12 lakh pays no tax because of a rebate of up to INR 60,000 - and for salaried people the INR 75,000 standard deduction takes that to about INR 12.75 lakh of gross salary. "
          "Just above INR 12 lakh, marginal relief stops a cliff: the tax cannot be more than the income above INR 12 lakh. "
          "At INR 12.10 lakh, slab tax would be INR 61,500 but relief limits it to INR 10,000; at INR 12.50 lakh, INR 67,500 falls to INR 50,000. "
          "Relief runs out at about INR 12,70,588, where both figures meet; above that, normal slab tax applies. "
          "Slabs are unchanged for tax year 2026-27, but capital gains taxed at special rates and NRI status change the answer.</strong>"),
    sections=[
        ("/ The numbers", "New regime, tax year 2026-27, before cess - as commonly worked.",
         table(["Taxable income", "Slab tax", "Tax after rebate / relief"], [
             ["Up to INR 12,00,000", "Up to INR 60,000", "Nil (rebate)"],
             ["INR 12,10,000", "INR 61,500", "INR 10,000 (marginal relief)"],
             ["INR 12,50,000", "INR 67,500", "INR 50,000 (marginal relief)"],
             ["About INR 12,70,588", "About INR 70,588", "Same - relief ends"],
             ["Above that", "Slab tax", "Slab tax (no relief)"]])
         + ul("<strong>Slabs:</strong> nil to INR 4 lakh, 5% to 8 lakh, 10% to 12 lakh, 15% to 16 lakh, 20% to 20 lakh, 25% to 24 lakh, 30% above.",
              "<strong>Salaried:</strong> the INR 75,000 standard deduction means gross salary up to about INR 12.75 lakh is tax-free.",
              "<strong>Budget 2026:</strong> slabs unchanged - see " + L("budget", "what Budget 2026 changed") + ".")),
        ("/ Where people go wrong", "Points to check.",
         ul("<strong>Capital gains at special rates:</strong> sources differ on how the rebate and relief interact with them - get your case checked.",
            "<strong>NRIs:</strong> the rebate is not available - see " + L("nri", "NRI tax slabs 2026-27") + ".",
            "<strong>Old regime:</strong> a different, smaller rebate applies; compare regimes before choosing.",
            "<strong>TDS by employers:</strong> payroll may over-deduct near the line - claim it back in the return.",
            "<strong>Freelancers:</strong> presumptive income can land near the line - see " + L("free", "freelancer tax calculator") + ".",
            "<strong>Higher salaries:</strong> see " + L("high", "how to save tax on a high salary") + ".")
         + call_box("tax near the 12 lakh line", ["Regime comparison",
                                                  "Rebate and marginal relief working",
                                                  "Capital gains and special-rate income",
                                                  "Advance tax and TDS reconciliation",
                                                  "ITR filing"],
                    "Income sources, regime choice.")
         + sources("Income-tax Act 2025 (new regime slabs, rebate, marginal relief) as carried from Finance Act 2025; Budget 2026 (slabs unchanged); Business Today; Business Standard; Upstox; Angel One; HDFC Bank; Paytm; allindiaitr.")),
    ],
    faqs=[("What is marginal relief above INR 12 lakh?", "In the new regime, it caps your tax at the amount by which taxable income exceeds INR 12 lakh, so a small rise above 12 lakh does not trigger the full slab tax."),
          ("How much tax on INR 12.5 lakh income in the new regime?", "Slab tax would be INR 67,500, but marginal relief limits it to INR 50,000 before cess."),
          ("Up to what income does marginal relief apply?", "Up to about INR 12,70,588 of taxable income; above that, normal slab tax applies."),
          ("Is salary up to INR 12.75 lakh tax-free?", "Generally yes in the new regime - the INR 75,000 standard deduction brings taxable income down to INR 12 lakh."),
          ("Does the rebate apply to NRIs or to capital gains?", "NRIs do not get the rebate; for special-rate capital gains, sources differ on the interaction, so get the case checked."),
          ("What should I send to start?", "WhatsApp +91 78018 87130 or email info@bharatquantumprospera.com with your income sources and regime. Or book a call directly.")],
    related=[(P["budget"], "What Budget 2026 changed"),
             (P["nri"], "NRI tax slabs 2026-27"),
             (P["free"], "Freelancer tax calculator"),
             (P["high"], "How to save tax on a high salary")],
    cta_h="Income just above 12 lakh?", cta_b=C,
    keywords="marginal relief above 12 lakh, marginal relief new tax regime, marginal relief if taxable income exceeds 12 lakh, 87a rebate new regime 2026-27, rebate 60000 new regime, tax on 12.5 lakh new regime, tax on 12.1 lakh, 12.75 lakh tax free salary, marginal relief calculation, breakeven 12.70 lakh",
    desc="Marginal relief above INR 12 lakh (new regime, 2026-27): rebate up to INR 60,000 makes tax nil to 12 lakh (about 12.75 lakh salary); relief caps tax at income above 12 lakh - 12.1 lakh pays 10,000 not 61,500; 12.5 lakh pays 50,000 not 67,500; relief ends near 12,70,588.",
    howto={"name": "How to work out marginal relief above 12 lakh", "description": "Taxable income, slab tax, compare, pay the lower.", "steps": [
        {"name": "Taxable income", "text": "Work out taxable income after the standard deduction and allowed deductions."},
        {"name": "Slab tax", "text": "Compute tax at new regime slab rates."},
        {"name": "Compare", "text": "Compare slab tax with income above INR 12 lakh."},
        {"name": "Pay the lower", "text": "Tax is the lower of the two, plus cess, up to the breakeven point."}]})]

for p in PAGES:
    html = page(slug=p["slug"], title=p["title"], description=p["desc"], keywords=p["keywords"], hero_kicker=p["kicker"],
                hero_title_html=f'{p["title"]}, <em>{p["em"]}</em>', hero_lead=p["lead"], sections=p["sections"], faqs=p["faqs"],
                related=[(h, "Related", t) for h, t in p["related"]], cta_headline=p["cta_h"], cta_body=p["cta_b"], howto=p["howto"])
    write_page(p["slug"], html)
print("Batch YR complete")
