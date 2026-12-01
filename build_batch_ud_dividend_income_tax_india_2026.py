# -*- coding: utf-8 -*-
"""Batch UD (1 Dec 2026): Is dividend income taxable in India (2026)? Verified from 2+ sources: dividends are taxed in the shareholder's hands
at applicable slab / tax rates (Motilal Oswal; ClearTax; IndiaFilings); TDS on dividends to resident individuals at 10% where dividends from a
company exceed INR 10,000 in a year - threshold raised from INR 5,000 from 1 April 2025 (Taxscan; taxguru; ClearTax; Business Today; India
Briefing) - wording of the cut-off differs slightly between sources, attributed; non-residents: 20% plus surcharge and cess or the lower treaty
rate (RSM chart; Motilal Oswal); Budget 2026 / Finance Act 2026: no deduction of expenditure against dividend income or mutual fund unit income
from 1 April 2026 (earlier interest up to 20% of dividend), and share buyback proceeds move from dividend to capital gains treatment from
tax year 2026-27 (EY, Cyril Amarchand, inc42; site ESOP buyback page). Site TDS chart: dividends 10% under section 393. Form 15G / 15H and
Form 10F (now Form 41) per site pages. No fees; no other amounts."""
import advisory_lib as A
from advisory_lib import ul, table, call_box, sources
from build_lib import page, write_page

A.UPDATED = "Last updated: 1 December 2026."
SLUG = "is-dividend-income-taxable-in-india-2026-slab-rate-tds-10-percent-above-10000-nri-20-percent-dtaa-no-interest-deduction-buyback-capital-gains"

P = {
    "tds": "tds-rate-chart-fy-2026-27-section-393-income-tax-act-2025-old-sections-194c-194j-194i-thresholds.html",
    "15g": "form-15g-15h-no-tds-declaration-india-2026.html",
    "10f": "how-to-file-form-10f-electronic-india-nri-no-pan-step-by-step.html",
    "buy": "esop-buyback-taxation-india-2026-capital-gains-vested-options-salary-employees-founders.html",
    "mf": "mutual-fund-taxation-india-2026-equity-debt-hybrid-ltcg-12-5-stcg-20-examples.html",
    "cg": "capital-gains-tax-hub-india-2026-ltcg-12-5-percent-stcg-property-section-54-now-82-54ec-now-85-mutual-funds-losses-nri.html",
    "nri": "nri-taxation-india-complete-guide.html",
    "fsal": "founder-salary-vs-dividend-india-private-limited-company-tax-director-remuneration-deemed-dividend-nri-founder-2026.html",
}
def L(k, t):
    return f'<a href="{P[k]}">{t}</a>'

C = ("WhatsApp +91 78018 87130 or email info@bharatquantumprospera.com with your dividend statements, TDS shown in AIS / Form 26AS, your "
     "residential status and, for NRIs, your country of residence. Or book a call directly.")
PAGES = [dict(
    slug=SLUG,
    title="Is Dividend Income Taxable in India? (2026) Slab Rate, 10% TDS Above INR 10,000, NRIs at 20% or Treaty Rate, No Interest Deduction and Buybacks Now Capital Gains",
    em="taxed at your slab rate - and from 2026, with no expense deduction against it.",
    kicker="/ Shareholders, mutual fund investors, NRIs and company founders &middot; Income tax &middot; Updated 2026-12-01",
    lead=("<strong>Dividends from Indian companies and mutual funds are taxed in the hands of the shareholder at their applicable tax rate. "
          "Companies deduct 10% TDS from resident individuals once dividends from that company cross INR 10,000 in a year (the threshold went up from INR 5,000 from 1 April 2025), while non-residents face 20% plus surcharge and cess, or a lower treaty rate. "
          "From 1 April 2026, no expense - including interest - can be deducted against dividend income, and share buybacks are taxed as capital gains instead of dividends.</strong>"),
    sections=[
        ("/ The rules at a glance", "Residents and NRIs.",
         table(["Point", "Position (as reported)"], [
             ["How dividends are taxed", "At the shareholder's applicable slab or tax rate"],
             ["TDS - resident individuals", "10% where dividends from a company exceed INR 10,000 in the year"],
             ["Threshold change", "Raised from INR 5,000 from 1 April 2025"],
             ["TDS - non-residents", "20% plus surcharge and cess, or lower treaty rate"],
             ["Expenses against dividends", "Not deductible from 1 April 2026 (earlier, interest up to 20%)"],
             ["Share buybacks", "Capital gains, not dividend, from tax year 2026-27"],
             ["New Act", "Dividend TDS listed under section 393 - see " + L("tds", "TDS rate chart")]])
         + ul("<strong>Avoid TDS if eligible:</strong> residents with income below taxable limits can submit " + L("15g", "Form 15G / 15H") + ".",
              "<strong>NRIs claiming treaty rates:</strong> keep a tax residency certificate and file " + L("10f", "Form 10F (now Form 41)") + ".",
              "<strong>Threshold wording:</strong> sources phrase the cut-off slightly differently - check how your company applies it.")),
        ("/ Planning around dividends", "Practical points.",
         ul("<strong>Report every dividend:</strong> match your return with AIS and the TDS credit shown.",
            "<strong>Buybacks:</strong> treatment changed on 1 April 2026 - see " + L("buy", "buyback taxation") + ".",
            "<strong>Mutual funds:</strong> IDCW payouts are dividends; growth options give capital gains - see " + L("mf", "mutual fund tax") + ".",
            "<strong>Founders:</strong> compare salary and dividend - see " + L("fsal", "founder salary vs dividend") + ".",
            "<strong>NRIs:</strong> claim treaty relief and credit abroad - see the " + L("nri", "NRI taxation guide") + ".",
            "<strong>Advance tax:</strong> large dividends can create advance tax liability for the quarter received.")
         + call_box("dividend income tax", ["Dividend and TDS reconciliation",
                                            "Form 15G / 15H eligibility",
                                            "NRI treaty rate claims",
                                            "Buyback tax treatment",
                                            "Return filing"],
                    "Dividend statements, AIS / 26AS, residential status, country.")
         + sources("Income-tax Act, 1961 section 194 and Income-tax Act, 2025 section 393 (as on the site TDS chart); Finance Act 2025 (dividend TDS threshold); Budget 2026 / Finance Act 2026 (expense disallowance, buyback change); Taxscan, taxguru, ClearTax, Business Today, India Briefing, RSM, Motilal Oswal, EY, Cyril Amarchand Mangaldas, inc42.")),
    ],
    faqs=[("Is dividend income taxable in India?", "Yes. Dividends are taxed in the shareholder's hands at the applicable tax rate."),
          ("When is TDS deducted on dividends?", "At 10% for resident individuals when dividends from a company exceed INR 10,000 in a year."),
          ("What is the TDS rate on dividends for NRIs?", "20% plus surcharge and cess, or the lower rate under the applicable tax treaty."),
          ("Can I deduct interest paid against dividend income?", "Not from 1 April 2026 - no expenditure is deductible against dividend income."),
          ("How are share buybacks taxed now?", "From tax year 2026-27, buyback proceeds are taxed as capital gains rather than dividends."),
          ("What should I send to start?", "WhatsApp +91 78018 87130 or email info@bharatquantumprospera.com with dividend statements and AIS. Or book a call directly.")],
    related=[(P["tds"], "TDS rate chart FY 2026-27"),
             (P["15g"], "Form 15G / 15H"),
             (P["buy"], "Buyback taxation from 1 April 2026"),
             (P["cg"], "Capital gains tax hub")],
    cta_h="Earning dividends?", cta_b=C,
    keywords="is dividend income taxable in india, dividend tax india 2026, tds on dividend 10000, dividend tds threshold, nri dividend tax 20 percent, dividend dtaa rate, interest deduction against dividend removed, buyback tax capital gains 2026, idcw tax, dividend income itr",
    desc="Is dividend income taxable in India? Yes, at your slab rate; 10% TDS for residents above INR 10,000 a year (from 1 April 2025); NRIs 20% plus surcharge or treaty rate; no expense deduction from 1 April 2026; buybacks taxed as capital gains from tax year 2026-27.",
    howto={"name": "How to handle dividend income in your return", "description": "Collect, check, claim, file.", "steps": [
        {"name": "Collect", "text": "Dividend statements from companies and funds."},
        {"name": "Check TDS", "text": "Match with AIS and Form 26AS."},
        {"name": "Claim relief", "text": "Form 15G / 15H or treaty rate where eligible."},
        {"name": "File", "text": "Report dividends; no expense deduction from 2026."}]})]

for p in PAGES:
    html = page(slug=p["slug"], title=p["title"], description=p["desc"], keywords=p["keywords"], hero_kicker=p["kicker"],
                hero_title_html=f'{p["title"]}, <em>{p["em"]}</em>', hero_lead=p["lead"], sections=p["sections"], faqs=p["faqs"],
                related=[(h, "Related", t) for h, t in p["related"]], cta_headline=p["cta_h"], cta_body=p["cta_b"], howto=p["howto"])
    write_page(p["slug"], html)
print("Batch UD complete")
