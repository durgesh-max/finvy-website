# -*- coding: utf-8 -*-
"""Batch TU (1 Dec 2026): Donation deduction - section 80G of the 1961 Act, section 133 of the Income-tax Act, 2025. Verified: section 133 of
the 2025 Act is the donation deduction provision, and a donation above INR 2,000 is allowed only if paid otherwise than in cash (Income Tax
Department section 133 text; one secondary source maps 80G to 133); donation deductions are not available under the new tax regime (ClearTax,
Bal Raksha Bharat, CRY, Angel One, Business Today); donations fall into 100% or 50% categories, some subject to a qualifying limit of 10% of
adjusted gross total income (ClearTax, BankBazaar, Angel One - commonly described); donees file a statement of donations and issue a
certificate to donors (Form 10BD / Form 10BE under the 1961 rules - commonly described; new form numbers not asserted). No fees; no amounts
beyond the statutory INR 2,000 cash limit."""
import advisory_lib as A
from advisory_lib import ul, table, call_box, sources
from build_lib import page, write_page

A.UPDATED = "Last updated: 1 December 2026."
SLUG = "section-80g-donation-deduction-now-section-133-income-tax-act-2025-new-regime-not-allowed-cash-2000-limit-50-100-percent-form-10be-2026"

P = {
    "notice": "income-tax-notice-salaried-employees-bogus-deduction-hra-80g-80ggc-nudge-campaign-revised-return-2026.html",
    "trust": "trust-registration-12ab-section-332-80g-ngo-provisional-regular-renewal-form-104-105-2026.html",
    "sec8": "section-8-company-registration-india-non-profit-licence-12a-80g-csr-1-compliance-2026.html",
    "f124": "form-124-old-form-12bb-investment-declaration-employer-hra-landlord-details-lta-home-loan-80c-proof-submission-tax-year-2026-27.html",
    "high": "how-to-save-tax-on-high-salary-india-fy-2026-27-above-15-20-30-50-lakh-1-crore-new-regime-employer-nps-14-percent-surcharge-old-regime.html",
    "map": "income-tax-act-2025-section-mapping-old-vs-new-54-is-82-80c-is-123-nri.html",
}
def L(k, t):
    return f'<a href="{P[k]}">{t}</a>'

C = ("WhatsApp +91 78018 87130 or email info@bharatquantumprospera.com with your donation receipts or certificates, the payment mode, "
     "the organisation details and your tax regime. Or book a call directly.")
PAGES = [dict(
    slug=SLUG,
    title="Donation Tax Deduction in India (2026): Section 80G, Now Section 133 of the Income-tax Act 2025 - New Regime, INR 2,000 Cash Limit, 50% / 100% and Form 10BE",
    em="only in the old regime, never in cash above INR 2,000 - and only with the certificate.",
    kicker="/ Individuals, families, businesses and donors to NGOs and trusts &middot; Income tax &middot; Updated 2026-12-01",
    lead=("<strong>Donations to eligible funds, trusts and institutions can reduce your taxable income - but only if you are in the old tax regime. "
          "Under the Income-tax Act, 2025 the deduction sits in section 133 (section 80G of the 1961 Act), and a donation above INR 2,000 qualifies only if it is paid by a mode other than cash. "
          "Depending on the recipient, 100% or 50% of the donation is deductible, sometimes capped at 10% of adjusted gross total income, and the claim should match the certificate the organisation issues.</strong>"),
    sections=[
        ("/ The rule at a glance", "Old and new.",
         table(["Point", "Position (as reported)"], [
             ["Provision", "Section 133, Income-tax Act 2025 (old section 80G)"],
             ["Tax regime", "Old regime only - not available in the new regime"],
             ["Cash donations", "Above INR 2,000 not allowed"],
             ["Deduction rate", "100% or 50%, depending on the recipient"],
             ["Qualifying limit", "Some donations capped at 10% of adjusted gross total income"],
             ["Proof", "Certificate from the organisation (Form 10BE under the earlier rules)"]])
         + ul("<strong>Donee side:</strong> organisations need valid registration and must report donations - see " + L("trust", "trust registration") + " and " + L("sec8", "section 8 companies") + ".",
              "<strong>Employees:</strong> declare donations with other deductions - see " + L("f124", "Form 124 declaration") + ".",
              "<strong>Section numbers:</strong> see the " + L("map", "old vs new mapping") + ".")),
        ("/ Claim it safely", "Avoid notices.",
         ul("<strong>Check the regime first:</strong> no deduction in the new regime, however large the donation.",
            "<strong>Pay by bank:</strong> cheque, transfer or UPI - not cash above INR 2,000.",
            "<strong>Get the certificate:</strong> the claim should match what the organisation reports.",
            "<strong>Verify the organisation:</strong> registration must be valid on the date of donation.",
            "<strong>Beware bogus claims:</strong> the Department has run campaigns on fake deductions - see " + L("notice", "bogus deduction notices") + ".",
            "<strong>High earners:</strong> compare regimes before relying on donations - see " + L("high", "tax on high salary") + ".")
         + call_box("donation deductions", ["Eligibility and regime check",
                                            "100% / 50% and limit computation",
                                            "Certificate and records review",
                                            "Notice replies on deductions",
                                            "Return filing"],
                    "Receipts, payment mode, organisation, regime.")
         + sources("Income-tax Act, 2025 section 133; Income-tax Act, 1961 section 80G; Income Tax Department section 133 text; ClearTax, BankBazaar, Angel One, Business Today, CRY and Bal Raksha Bharat explainers; site deduction and notice pages.")),
    ],
    faqs=[("Can I claim 80G in the new tax regime?", "No. Donation deductions are available only under the old tax regime."),
          ("Which section covers donations under the Income-tax Act 2025?", "Section 133, which replaces section 80G of the 1961 Act."),
          ("Are cash donations deductible?", "Only up to INR 2,000; a larger donation must be paid by another mode."),
          ("How much of a donation is deductible?", "100% or 50% depending on the recipient, with some donations capped at 10% of adjusted gross total income."),
          ("What proof do I need?", "The certificate issued by the organisation, matching the donation it reports."),
          ("What should I send to start?", "WhatsApp +91 78018 87130 or email info@bharatquantumprospera.com with receipts, payment mode and your regime. Or book a call directly.")],
    related=[(P["notice"], "Bogus deduction notices"),
             (P["trust"], "Trust registration and 80G"),
             (P["f124"], "Form 124 investment declaration"),
             (P["map"], "Income-tax Act 2025 section mapping")],
    cta_h="Claiming donations this year?", cta_b=C,
    keywords="section 80g deduction, 80g new tax regime, donation tax deduction india, section 133 income tax act 2025, cash donation 2000 limit, 80g 50 percent 100 percent, form 10be certificate, 80g qualifying limit 10 percent, donation receipt tax, 80g 2026",
    desc="Donation tax deduction in India: section 80G, now section 133 of the Income-tax Act 2025; old regime only; cash donations above INR 2,000 not allowed; 100% or 50% deduction, some capped at 10% of adjusted gross total income; certificate (Form 10BE) needed.",
    howto={"name": "How to claim a donation deduction", "description": "Regime, mode, proof, claim.", "steps": [
        {"name": "Check regime", "text": "Old regime only."},
        {"name": "Pay correctly", "text": "Non-cash for anything above INR 2,000."},
        {"name": "Get proof", "text": "Certificate from a validly registered organisation."},
        {"name": "Claim", "text": "Apply the 100% / 50% category and any limit."}]})]

for p in PAGES:
    html = page(slug=p["slug"], title=p["title"], description=p["desc"], keywords=p["keywords"], hero_kicker=p["kicker"],
                hero_title_html=f'{p["title"]}, <em>{p["em"]}</em>', hero_lead=p["lead"], sections=p["sections"], faqs=p["faqs"],
                related=[(h, "Related", t) for h, t in p["related"]], cta_headline=p["cta_h"], cta_body=p["cta_b"], howto=p["howto"])
    write_page(p["slug"], html)
print("Batch TU complete")
