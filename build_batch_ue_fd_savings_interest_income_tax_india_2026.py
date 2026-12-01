# -*- coding: utf-8 -*-
"""Batch UE (1 Dec 2026): Is FD and savings account interest taxable in India (2026)? Verified from 2+ sources: TDS on interest (old section
194A) thresholds raised from 1 April 2025 - INR 50,000 (from INR 40,000) for banks, co-operative banks and post office for non-senior payees and
INR 1,00,000 (from INR 50,000) for senior citizens; threshold is per payer and does not make the interest exempt (Business Standard, taxguru,
Business Today, Angel One, Outlook Money); one Business Standard article gives 1 April 2026 - attributed. Income-tax Act, 2025 section 153
'Deduction for interest on deposits' consolidates old sections 80TTA and 80TTB (Income Tax Department section 153 page; caclubindia; ebizfiling);
old limits INR 10,000 savings interest (individuals other than senior citizens and HUFs) and INR 50,000 deposit interest for resident senior
citizens (site 80C list page; Paytm; Aditya Birla) - sources say limits largely unchanged, attributed. Not available in the new regime (site
pages). Interest TDS listed under section 393 on the site TDS chart. Form 15G / 15H per site page. NRI points link to existing site pages. No
fees; no other amounts."""
import advisory_lib as A
from advisory_lib import ul, table, call_box, sources
from build_lib import page, write_page

A.UPDATED = "Last updated: 1 December 2026."
SLUG = "is-fd-interest-taxable-india-2026-tds-50000-senior-citizen-1-lakh-80tta-80ttb-now-section-153-savings-interest-form-15g-15h"

P = {
    "tds": "tds-rate-chart-fy-2026-27-section-393-income-tax-act-2025-old-sections-194c-194j-194i-thresholds.html",
    "15g": "form-15g-15h-no-tds-declaration-india-2026.html",
    "80c": "section-80c-complete-list-india-2026.html",
    "nsen": "nri-senior-citizen-tax-india-2026-exemption-limit-80ttb-advance-tax-15h-pension-retire-to-india.html",
    "nro": "nri-nro-interest-tds-refund-calculator-treaty-rate-by-country-2026.html",
    "nre": "is-nre-fd-interest-taxable-in-uk-usa-canada-australia-singapore-uae-2026.html",
    "pen": "is-income-tax-applicable-on-pension-india-2026-standard-deduction-commuted-pension-exemption-family-pension-senior-citizen-75-no-itr.html",
    "div": "is-dividend-income-taxable-in-india-2026-slab-rate-tds-10-percent-above-10000-nri-20-percent-dtaa-no-interest-deduction-buyback-capital-gains.html",
}
def L(k, t):
    return f'<a href="{P[k]}">{t}</a>'

C = ("WhatsApp +91 78018 87130 or email info@bharatquantumprospera.com with your bank interest certificates, AIS / Form 26AS, your age "
     "and residential status, and which tax regime you use. Or book a call directly.")
PAGES = [dict(
    slug=SLUG,
    title="Is FD Interest Taxable in India? (2026) TDS Above INR 50,000 (INR 1 Lakh for Seniors), Savings Interest Deduction (80TTA / 80TTB Now Section 153) and Form 15G / 15H",
    em="fully taxable at your slab rate - TDS is only an advance, not the final tax.",
    kicker="/ Depositors, senior citizens, retirees and families &middot; Income tax &middot; Updated 2026-12-01",
    lead=("<strong>Interest on fixed deposits, recurring deposits and savings accounts is taxable in India at your applicable slab rate, whether or not TDS is deducted. "
          "From 1 April 2025, banks, co-operative banks and the post office deduct TDS only once interest paid to you in a year crosses INR 50,000 (INR 1 lakh for senior citizens), counted per payer. "
          "In the old regime, the savings interest deduction (old section 80TTA) and the senior citizen deposit interest deduction (old section 80TTB) continue under section 153 of the Income-tax Act, 2025; neither is available in the new regime.</strong>"),
    sections=[
        ("/ The rules at a glance", "Interest, TDS and deductions.",
         table(["Point", "Position (as reported)"], [
             ["How interest is taxed", "At your applicable slab rate, as income from other sources"],
             ["TDS threshold - bank, co-op bank, post office", "INR 50,000 a year per payer (was INR 40,000)"],
             ["TDS threshold - senior citizens", "INR 1,00,000 a year per payer (was INR 50,000)"],
             ["Effective from", "1 April 2025 (one report says 1 April 2026)"],
             ["Savings interest deduction", "Old 80TTA - up to INR 10,000 (individuals other than seniors, and HUFs)"],
             ["Senior citizen deduction", "Old 80TTB - up to INR 50,000 on bank, co-op and post office deposit interest"],
             ["Income-tax Act, 2025", "Both deductions now in section 153 (old regime only)"],
             ["TDS section", "Interest TDS listed under section 393 - see " + L("tds", "TDS rate chart")]])
         + ul("<strong>No TDS does not mean no tax:</strong> interest below the threshold is still taxable and must be reported.",
              "<strong>Avoid TDS if eligible:</strong> submit " + L("15g", "Form 15G or 15H") + " to each bank at the start of the year.",
              "<strong>Limits under section 153:</strong> sources describe them as largely unchanged - check the section text for your case.")),
        ("/ Planning around interest income", "Practical points.",
         ul("<strong>Match AIS:</strong> banks report interest in AIS even where no TDS is cut - match it before filing.",
            "<strong>Claim TDS credit:</strong> TDS deducted is adjusted against your tax; excess is refunded through the return.",
            "<strong>Regime choice:</strong> the deductions apply only in the old regime - compare using the " + L("80c", "deductions list") + ".",
            "<strong>Retirees:</strong> pension and interest together decide your tax - see " + L("pen", "pension tax") + ".",
            "<strong>NRIs:</strong> NRO interest has its own TDS - see " + L("nro", "NRO interest TDS") + "; for NRE deposits see " + L("nre", "NRE FD interest") + ".",
            "<strong>Large deposits:</strong> interest can create advance tax liability during the year.")
         + call_box("interest income tax", ["AIS and TDS reconciliation",
                                            "Form 15G / 15H eligibility",
                                            "Old vs new regime comparison",
                                            "Senior citizen tax planning",
                                            "Return filing and refunds"],
                    "Interest certificates, AIS / 26AS, age, residential status, regime.")
         + sources("Income-tax Act, 1961 sections 80TTA, 80TTB and 194A; Income-tax Act, 2025 section 153 (Income Tax Department section page) and section 393 (as on the site TDS chart); Finance Act 2025 (TDS thresholds); Business Standard, taxguru, Business Today, Angel One, Outlook Money, caclubindia, ebizfiling.")),
    ],
    faqs=[("Is FD interest taxable in India?", "Yes. It is taxed at your applicable slab rate, whether or not TDS is deducted."),
          ("When does a bank deduct TDS on FD interest?", "From 1 April 2025, when interest from that bank crosses INR 50,000 in a year, or INR 1 lakh for senior citizens."),
          ("Is savings account interest tax free?", "No. In the old regime, up to INR 10,000 can be deducted (old 80TTA, now section 153); the rest is taxable."),
          ("How much interest can senior citizens claim as a deduction?", "Up to INR 50,000 of deposit interest under old 80TTB, now section 153, in the old regime only."),
          ("Can I claim these deductions in the new tax regime?", "No. The interest deductions are available only in the old regime."),
          ("What should I send to start?", "WhatsApp +91 78018 87130 or email info@bharatquantumprospera.com with interest certificates and AIS. Or book a call directly.")],
    related=[(P["15g"], "Form 15G / 15H"),
             (P["tds"], "TDS rate chart FY 2026-27"),
             (P["nsen"], "NRI senior citizen tax"),
             (P["div"], "Is dividend income taxable?")],
    cta_h="Earning interest on deposits?", cta_b=C,
    keywords="is fd interest taxable in india, tds on fd interest 2026, tds limit fd 50000, senior citizen tds limit 1 lakh, 80tta section 153, 80ttb senior citizen 50000, savings account interest tax, fd interest new tax regime, form 15g 15h fd, interest income itr",
    desc="Is FD interest taxable in India? Yes, at your slab rate. TDS from 1 April 2025 only above INR 50,000 a year per bank (INR 1 lakh for seniors); savings interest deduction up to INR 10,000 and senior citizen deposit interest up to INR 50,000 (old 80TTA / 80TTB, now section 153) in the old regime only.",
    howto={"name": "How to handle interest income in your return", "description": "Collect, check, claim, file.", "steps": [
        {"name": "Collect", "text": "Interest certificates from every bank and post office."},
        {"name": "Check", "text": "Match with AIS and Form 26AS."},
        {"name": "Claim", "text": "Section 153 deduction in the old regime; TDS credit."},
        {"name": "File", "text": "Report all interest; claim any refund."}]})]

for p in PAGES:
    html = page(slug=p["slug"], title=p["title"], description=p["desc"], keywords=p["keywords"], hero_kicker=p["kicker"],
                hero_title_html=f'{p["title"]}, <em>{p["em"]}</em>', hero_lead=p["lead"], sections=p["sections"], faqs=p["faqs"],
                related=[(h, "Related", t) for h, t in p["related"]], cta_headline=p["cta_h"], cta_body=p["cta_b"], howto=p["howto"])
    write_page(p["slug"], html)
print("Batch UE complete")
