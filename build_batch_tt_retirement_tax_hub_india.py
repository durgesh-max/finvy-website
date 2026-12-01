# -*- coding: utf-8 -*-
"""Batch TT (1 Dec 2026): Retirement tax hub - one page linking the site's guides on taxes at retirement or exit. Facts repeated only from
site page titles / builders (each built from statute text or 2+ sources): gratuity - government fully exempt, others least of actual, formula
and INR 20 lakh, lifetime cap (builder ts); leave encashment - section 10(10AA) INR 25 lakh limit (page slug); VRS compensation - section
10(10C) INR 5 lakh exemption (page slug); pension - monthly taxable as salary with standard deduction, commuted pension exemption, family
pension, no-ITR rule for senior citizens aged 75+ (pension page title); PF withdrawal - five-year rule and 10% TDS (PF page title);
superannuation - section 10(13), INR 7.5 lakh employer contribution limit (superannuation page title); senior citizen health insurance
deduction (80D page). Section numbers are 1961 Act references as on those pages. No new facts; no fees."""
import advisory_lib as A
from advisory_lib import ul, table, call_box, sources
from build_lib import page, write_page

A.UPDATED = "Last updated: 1 December 2026."
SLUG = "retirement-tax-hub-india-2026-gratuity-leave-encashment-vrs-pension-pf-withdrawal-superannuation-senior-citizen-75-no-itr"

P = {
    "grat": "gratuity-tax-exemption-india-2026-20-lakh-limit-section-10-10-government-private-employees-formula-lifetime-cap-income-tax-act-2025.html",
    "calc": "gratuity-calculator-new-labour-codes-2026.html",
    "le": "leave-encashment-tax-exemption-section-10-10aa-25-lakh-new-regime-retirement-resignation-2026.html",
    "vrs": "vrs-compensation-tax-india-5-lakh-exemption-section-10-10c-commuted-pension-gratuity-retirement-benefits-2026.html",
    "pen": "is-income-tax-applicable-on-pension-india-2026-standard-deduction-commuted-pension-exemption-family-pension-senior-citizen-75-no-itr.html",
    "pf": "pf-withdrawal-tax-rules-2026-epf-taxable-or-not-5-years-tds-10-percent-which-head.html",
    "sup": "superannuation-fund-tax-india-withdrawal-taxability-section-10-13-commutation-transfer-to-nps-7-5-lakh-limit-2026.html",
    "nps": "employer-contribution-to-nps-tax-deduction-india-14-percent-new-regime-10-percent-old-regime-80ccd-2-7-5-lakh-limit-corporate-nps-2026.html",
    "80d": "section-80d-health-insurance-tax-benefit-2026-25000-50000-parents-senior-citizens-section-126.html",
    "nrisen": "nri-senior-citizen-tax-india-2026-exemption-limit-80ttb-advance-tax-15h-pension-retire-to-india.html",
    "fnf": "full-and-final-settlement-two-working-days-code-on-wages-2026-resignation-dismissal-retrenchment-section-17-employer-exit-policy.html",
}
def L(k, t):
    return f'<a href="{P[k]}">{t}</a>'

C = ("WhatsApp +91 78018 87130 or email info@bharatquantumprospera.com with your retirement or exit date, the benefits statement (gratuity, "
     "leave encashment, PF, pension, VRS) and your age. Or book a call directly.")
PAGES = [dict(
    slug=SLUG,
    title="Retirement Tax in India (2026): A Hub for Gratuity, Leave Encashment, VRS, Pension, PF Withdrawal, Superannuation and Senior Citizen Rules",
    em="each retirement benefit has its own exemption - add them up before you file.",
    kicker="/ Retirees, employees leaving service, senior citizens and NRIs retiring to India &middot; Income tax &middot; Updated 2026-12-01",
    lead=("<strong>Retirement brings several payouts at once, and each has its own tax rule: gratuity is exempt up to INR 20 lakh for most employees (fully for government staff), leave encashment up to INR 25 lakh, and VRS compensation up to INR 5 lakh. "
          "Pension is taxed as salary with the standard deduction, while commuted pension, PF withdrawals and superannuation follow their own tests. "
          "This hub maps each benefit to a detailed guide.</strong>"),
    sections=[
        ("/ Benefit by benefit", "Find your payout.",
         table(["Benefit", "Key rule (as on the linked guide)", "Guide"], [
             ["Gratuity", "Government fully exempt; others up to INR 20 lakh lifetime", L("grat", "Gratuity tax") + " &middot; " + L("calc", "calculator")],
             ["Leave encashment", "Exempt up to INR 25 lakh on retirement", L("le", "Leave encashment")],
             ["VRS compensation", "Exempt up to INR 5 lakh", L("vrs", "VRS tax")],
             ["Pension", "Taxed as salary with standard deduction; commuted pension exemption; family pension rules", L("pen", "Pension tax")],
             ["PF withdrawal", "Five-year rule; TDS in some cases", L("pf", "PF withdrawal")],
             ["Superannuation", "Exemptions on retirement; employer contribution limit", L("sup", "Superannuation")],
             ["Employer NPS", "Deduction for employer contribution within limits", L("nps", "Employer NPS")]])
         + ul("<strong>Aged 75 or more?</strong> The no-ITR rule for pension and interest from the same bank - see " + L("pen", "pension guide") + ".",
              "<strong>Health cover:</strong> senior citizen deduction for health insurance - see " + L("80d", "section 80D") + ".",
              "<strong>Retiring to India from abroad?</strong> See " + L("nrisen", "NRI senior citizen tax") + ".")),
        ("/ Planning the year you retire", "Practical points.",
         ul("<strong>List every payout:</strong> gratuity, leave, PF, superannuation, VRS and pension arrears.",
            "<strong>Check lifetime caps:</strong> exemptions claimed with earlier employers reduce what is left.",
            "<strong>Regime choice:</strong> compare old and new regimes for the retirement year.",
            "<strong>Arrears relief:</strong> lump sums taxed in one year may qualify for relief.",
            "<strong>Settlement timing:</strong> employers must settle dues on exit - see " + L("fnf", "full and final settlement") + ".",
            "<strong>Advance tax:</strong> senior citizens without business income have relaxations - see the linked guides.")
         + call_box("retirement tax", ["Benefit-by-benefit tax check",
                                       "Regime comparison",
                                       "Arrears relief",
                                       "Pension and interest planning",
                                       "Retirement-year return filing"],
                    "Exit date, benefits statement, age.")
         + sources("Income-tax Act, 1961 and Income-tax Act, 2025 as summarised on the linked Bharat Quantum Prospera guides (each built from statute text, Department material or two or more sources).")),
    ],
    faqs=[("Is gratuity taxable on retirement?", "Government employees are fully exempt; others are exempt up to the least of actual gratuity, the formula amount and INR 20 lakh."),
          ("How much leave encashment is tax-free?", "Up to INR 25 lakh on retirement, as the leave encashment guide explains."),
          ("Is VRS compensation taxable?", "It is exempt up to INR 5 lakh, subject to conditions."),
          ("Is pension taxable?", "Monthly pension is taxed as salary with the standard deduction; commuted pension has its own exemption."),
          ("Do senior citizens aged 75+ need to file an ITR?", "Not if the conditions of the no-ITR rule for pension and interest are met - see the pension guide."),
          ("What should I send to start?", "WhatsApp +91 78018 87130 or email info@bharatquantumprospera.com with your exit date, benefits statement and age. Or book a call directly.")],
    related=[(P["grat"], "Gratuity tax exemption"),
             (P["le"], "Leave encashment exemption"),
             (P["pen"], "Is pension taxable?"),
             (P["vrs"], "VRS compensation tax")],
    cta_h="Retiring this year?", cta_b=C,
    keywords="retirement tax india, tax on retirement benefits, gratuity leave encashment vrs tax, pension tax india, pf withdrawal tax, superannuation tax, senior citizen tax 75 no itr, retirement benefits exemption, tax planning at retirement, retirement income tax 2026",
    desc="Retirement tax in India: hub for gratuity (INR 20 lakh), leave encashment (INR 25 lakh), VRS (INR 5 lakh), pension and commuted pension, PF withdrawal, superannuation, employer NPS and senior citizen rules including the 75+ no-ITR rule.",
    howto={"name": "How to plan tax in the year you retire", "description": "List, apply, compare, file.", "steps": [
        {"name": "List payouts", "text": "Every retirement benefit and its date."},
        {"name": "Apply exemptions", "text": "Benefit-specific limits and lifetime caps."},
        {"name": "Compare regimes", "text": "Old vs new for the retirement year."},
        {"name": "File", "text": "Report exempt and taxable parts; claim arrears relief."}]})]

for p in PAGES:
    html = page(slug=p["slug"], title=p["title"], description=p["desc"], keywords=p["keywords"], hero_kicker=p["kicker"],
                hero_title_html=f'{p["title"]}, <em>{p["em"]}</em>', hero_lead=p["lead"], sections=p["sections"], faqs=p["faqs"],
                related=[(h, "Related", t) for h, t in p["related"]], cta_headline=p["cta_h"], cta_body=p["cta_b"], howto=p["howto"])
    write_page(p["slug"], html)
print("Batch TT complete")
