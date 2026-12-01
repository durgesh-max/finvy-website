# -*- coding: utf-8 -*-
"""Batch TV (1 Dec 2026): Salaried employee tax hub - one page linking the site's guides for employees. Facts repeated only from site page
titles / slugs / builders (each built from statute text or 2+ sources): TDS on salary under section 392 (old 192) with Form 130 replacing Form
16; Form 124 (old Form 12BB) investment declaration; HRA exemption for metro cities at 50% under the old regime (HRA pages); home loan
interest INR 2 lakh under section 24(b) and principal under 80C (home loan page); health insurance 80D now section 126; education loan 80E now
section 129 with no limit for 8 years; donations 80G now section 133 old regime only (builder tu); employer NPS 14% deduction in the new
regime (NPS page); ESOP perquisite at exercise; bonus and perquisites; retirement hub (builder tt); bogus deduction notices. No new facts; no
fees; no slab amounts."""
import advisory_lib as A
from advisory_lib import ul, table, call_box, sources
from build_lib import page, write_page

A.UPDATED = "Last updated: 1 December 2026."
SLUG = "salaried-employee-tax-hub-india-2026-form-130-tds-section-392-form-124-hra-home-loan-80c-80d-80e-80g-esop-employer-nps-new-vs-old-regime"

P = {
    "tds": "tds-on-salary-section-392-old-192-rates-limit-calculation-form-130-2026-27.html",
    "f124": "form-124-old-form-12bb-investment-declaration-employer-hra-landlord-details-lta-home-loan-80c-proof-submission-tax-year-2026-27.html",
    "hra": "hra-exemption-2026-formula-calculation-8-metro-cities-50-percent-new-regime-section-10-13a.html",
    "hracalc": "hra-exemption-calculator-2026-27-formula-metro-50-percent-8-cities-rent-old-regime.html",
    "home": "home-loan-tax-benefit-india-2026-section-24b-2-lakh-80c-principal-new-regime-joint-loan-calculation.html",
    "80d": "section-80d-health-insurance-tax-benefit-2026-25000-50000-parents-senior-citizens-section-126.html",
    "80e": "education-loan-tax-benefit-section-80e-now-section-129-interest-deduction-8-years-no-limit-2026.html",
    "80g": "section-80g-donation-deduction-now-section-133-income-tax-act-2025-new-regime-not-allowed-cash-2000-limit-50-100-percent-form-10be-2026.html",
    "nps": "employer-contribution-to-nps-tax-deduction-india-14-percent-new-regime-10-percent-old-regime-80ccd-2-7-5-lakh-limit-corporate-nps-2026.html",
    "esop": "esop-taxation-india-2026-perquisite-at-exercise-capital-gains-startup-deferral-foreign-esop-rsu.html",
    "bonus": "diwali-2026-bonus-perquisite-tax-india.html",
    "high": "how-to-save-tax-on-high-salary-india-fy-2026-27-above-15-20-30-50-lakh-1-crore-new-regime-employer-nps-14-percent-surcharge-old-regime.html",
    "ret": "retirement-tax-hub-india-2026-gratuity-leave-encashment-vrs-pension-pf-withdrawal-superannuation-senior-citizen-75-no-itr.html",
    "notice": "income-tax-notice-salaried-employees-bogus-deduction-hra-80g-80ggc-nudge-campaign-revised-return-2026.html",
}
def L(k, t):
    return f'<a href="{P[k]}">{t}</a>'

C = ("WhatsApp +91 78018 87130 or email info@bharatquantumprospera.com with your salary slips or Form 130, investment proofs, rent "
     "receipts, and the regime you chose with your employer. Or book a call directly.")
PAGES = [dict(
    slug=SLUG,
    title="Salaried Employee Tax in India (2026): A Hub for Form 130 and TDS, Form 124 Declaration, HRA, Home Loan, 80C / 80D / 80E / 80G, ESOPs, Employer NPS and Regime Choice",
    em="your employer deducts the tax - you still decide how much of it you keep.",
    kicker="/ Salaried employees, new joiners, high earners and job-changers &middot; Income tax &middot; Updated 2026-12-01",
    lead=("<strong>For salaried employees, tax runs through three documents: the Form 124 declaration you give your employer (old Form 12BB), the TDS your employer deducts under section 392, and the Form 130 certificate you receive (replacing Form 16). "
          "What you can claim depends on your regime - HRA, home loan, 80C, 80D, 80E and donations matter mainly in the old regime, while employer NPS helps in both. "
          "This hub links each topic to a detailed guide.</strong>"),
    sections=[
        ("/ Topic by topic", "Find your answer.",
         table(["Topic", "Key point (as on the linked guide)", "Guide"], [
             ["TDS and certificate", "Section 392 (old 192); Form 130 replaces Form 16", L("tds", "TDS on salary")],
             ["Declaration to employer", "Form 124 (old Form 12BB)", L("f124", "Form 124")],
             ["HRA", "Metro cities 50% formula, old regime", L("hra", "HRA exemption") + " &middot; " + L("hracalc", "calculator")],
             ["Home loan", "Interest under 24(b), principal under 80C", L("home", "Home loan benefit")],
             ["Health insurance", "80D, now section 126", L("80d", "Section 80D")],
             ["Education loan", "80E, now section 129 - interest for 8 years", L("80e", "Section 80E")],
             ["Donations", "80G, now section 133 - old regime only", L("80g", "Donation deduction")],
             ["Employer NPS", "14% deduction in the new regime", L("nps", "Employer NPS")],
             ["ESOPs and RSUs", "Perquisite at exercise, capital gains on sale", L("esop", "ESOP tax")],
             ["Bonus and perquisites", "Taxed as salary", L("bonus", "Bonus and perquisites")]])
         + ul("<strong>Retiring or leaving?</strong> See the " + L("ret", "retirement tax hub") + ".",
              "<strong>High salary?</strong> See " + L("high", "how to save tax on a high salary") + ".")),
        ("/ Avoid common mistakes", "What trips employees up.",
         ul("<strong>Pick the regime deliberately:</strong> compare both before declaring to your employer.",
            "<strong>Match Form 130 with AIS:</strong> mismatches trigger notices.",
            "<strong>Two employers in a year:</strong> declare previous salary so TDS is right.",
            "<strong>Genuine claims only:</strong> the Department has targeted bogus HRA and deduction claims - see " + L("notice", "notices to salaried employees") + ".",
            "<strong>Keep proofs:</strong> rent receipts, landlord details, policy and loan certificates.",
            "<strong>Foreign ESOPs:</strong> report foreign assets where required.")
         + call_box("salaried tax", ["Regime comparison",
                                     "Form 124 and proofs review",
                                     "HRA, home loan and deductions",
                                     "ESOP and RSU tax",
                                     "Return filing and notice replies"],
                    "Salary slips or Form 130, proofs, rent receipts, regime.")
         + sources("Income-tax Act, 1961 and Income-tax Act, 2025 as summarised on the linked Bharat Quantum Prospera guides (each built from statute text, Department material or two or more sources).")),
    ],
    faqs=[("What replaced Form 16?", "Form 130, as explained in the TDS on salary guide."),
          ("Which form do I submit to my employer for deductions?", "Form 124, which replaced Form 12BB."),
          ("Can I claim HRA in the new regime?", "HRA exemption is relevant in the old regime - see the HRA guide."),
          ("Is employer NPS deductible in the new regime?", "Yes, up to 14% as the employer NPS guide explains."),
          ("When are ESOPs taxed?", "As a perquisite at exercise, and as capital gains on sale."),
          ("What should I send to start?", "WhatsApp +91 78018 87130 or email info@bharatquantumprospera.com with Form 130, proofs and your regime. Or book a call directly.")],
    related=[(P["tds"], "TDS on salary and Form 130"),
             (P["f124"], "Form 124 investment declaration"),
             (P["hra"], "HRA exemption"),
             (P["ret"], "Retirement tax hub")],
    cta_h="Want your salary tax checked?", cta_b=C,
    keywords="salaried employee tax india, salary income tax guide 2026, form 130 form 16, form 124 form 12bb, hra exemption, home loan tax benefit salaried, 80c 80d 80e deductions, employer nps 14 percent, esop tax employee, new vs old regime salaried",
    desc="Salaried employee tax in India: hub for TDS on salary (section 392, Form 130), Form 124 declaration, HRA, home loan, 80D (126), 80E (129), 80G (133), employer NPS, ESOPs, bonus, high-salary planning and retirement.",
    howto={"name": "How to manage tax as a salaried employee", "description": "Choose, declare, check, file.", "steps": [
        {"name": "Choose regime", "text": "Compare old and new before declaring."},
        {"name": "Declare", "text": "Submit Form 124 with proofs to your employer."},
        {"name": "Check", "text": "Match Form 130 with AIS and Form 26AS (now Form 168)."},
        {"name": "File", "text": "Claim eligible deductions and file on time."}]})]

for p in PAGES:
    html = page(slug=p["slug"], title=p["title"], description=p["desc"], keywords=p["keywords"], hero_kicker=p["kicker"],
                hero_title_html=f'{p["title"]}, <em>{p["em"]}</em>', hero_lead=p["lead"], sections=p["sections"], faqs=p["faqs"],
                related=[(h, "Related", t) for h, t in p["related"]], cta_headline=p["cta_h"], cta_body=p["cta_b"], howto=p["howto"])
    write_page(p["slug"], html)
print("Batch TV complete")
