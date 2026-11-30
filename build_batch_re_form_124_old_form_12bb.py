# -*- coding: utf-8 -*-
"""Batch RE (30 Nov 2026): Form 124 (earlier Form 12BB) - employee's statement of claims to the employer for TDS on salary; from Tax Year
2026-27 it is Form No. 124 under section 392(5)(b) of the Income-tax Act, 2025 read with Rule 205 of the Income-tax Rules, 2026 (official
Income Tax Department form page 'Form No. 124 (Earlier Form No. 12BB)'); for tax years before 1 April 2026 Form 12BB under old section
192 / rule 26C applied; some employers still use old templates labelled 12BB during transition - requirements are the same in substance;
covers HRA (rent, landlord details - Form 12BB required landlord PAN where annual rent exceeded 1 lakh; Form 124 reported to add more
landlord disclosure such as relationship with the landlord - draft-based sources, confirm against final form), leave travel concession,
interest on housing loan (lender details), Chapter VI-A style deductions (80C, 80CCC, 80CCD, 80D and others - continue under new section
numbers); mostly relevant to employees in the old regime - the new regime allows few deductions (employer NPS, standard deduction are
handled by payroll); employers set proof-submission deadlines late in the financial year; claims not given to the employer can still be
made in the ITR, but mismatches with Form 130 (old Form 16) and AIS trigger nudge notices - site page; false claims (bogus HRA / 80G /
80GGC) attract penalties.
Demand: sweep ac334 (30 Nov 2026), all 7 markets: 'form 12bb' (0.50), 'form 12bba', 'form 12bb kya hota hai'; site has HRA, TDS on salary and
bogus deduction notice pages but no Form 12BB / Form 124 page - timely as employers collect investment proofs from December to February.
Salaried employees and HR / payroll teams need help. User steer 26 Nov 2026.
Facts (verified by web search 30 Nov 2026 - Income Tax Department form page for Form 124, FAQs and guidance notes on forms under Income-tax
Rules, 2026, Upstox on six key forms that changed, TheMunim, LegalDev and IndianPayCalculator guides to Form 124, Business Today (March
2026) on renumbered forms, eztax and Tax2win comparisons). No prices or fees; no portal menu paths. advisory_lib.contact() is not used."""
import advisory_lib as A
from advisory_lib import ul, table, call_box, sources
from build_lib import page, write_page

A.UPDATED = "Last updated: 30 November 2026."
SLUG = "form-124-old-form-12bb-investment-declaration-employer-hra-landlord-details-lta-home-loan-80c-proof-submission-tax-year-2026-27"

C = ("WhatsApp +91 78018 87130 or email info@bharatquantumprospera.com with your salary structure, the regime you have chosen, rent "
     "agreement and landlord details, home loan certificate, investment and insurance proofs, and your employer's declaration format. "
     "Or book a call directly.")
PAGES = [dict(
    slug=SLUG,
    title="Form 124 (Old Form 12BB) for Tax Year 2026-27: Investment Declaration to Your Employer - HRA and Landlord Details, LTA, Home Loan, 80C Proofs",
    em="the form that decides how much TDS comes out of your salary.",
    kicker="/ Salaried employees, HR and payroll teams &middot; TDS on salary &middot; Updated 2026-11-30",
    lead=("<strong>Form 12BB is now Form 124 under the Income-tax Rules, 2026 - the statement you give your employer to claim HRA, leave travel, home loan interest and deductions so that less tax is deducted from salary. "
          "It matters mainly if you are in the old regime. "
          "Employers usually collect proofs late in the year; anything you miss can still be claimed in your return, but mismatches with Form 130 (old Form 16) often trigger notices.</strong>"),
    sections=[
        ("/ What Form 124 covers", "Claims and evidence.",
         table(["Claim", "What to give the employer"], [
             ["House rent allowance", "Rent paid and landlord details - landlord PAN was required in Form 12BB above 1 lakh rent; Form 124 reported to ask more"],
             ["Leave travel concession", "Travel proof for the eligible journey"],
             ["Interest on housing loan", "Lender name, address and PAN where required; interest certificate"],
             ["Chapter VI-A style deductions", "Proofs for 80C, 80CCD, 80D and similar - continue under new section numbers"],
             ["Legal basis", "Section 392(5)(b) of the Income-tax Act, 2025 with Rule 205 (old section 192 / rule 26C, Form 12BB)"]])
         + ul("<strong>New regime:</strong> most of these deductions are not available; payroll handles items like employer NPS and the standard deduction.",
              "<strong>Old templates:</strong> some employers still label it 12BB during the transition - the content requirements are what count.")),
        ("/ Practical points", "Submit right, avoid notices.",
         ul("<strong>Pick the regime first:</strong> compare old and new regimes before declaring - the declaration only helps in the old regime.",
            "<strong>HRA:</strong> keep a rent agreement and payment trail; rent to a close relative needs genuine payment and the relative must report the income.",
            "<strong>Missed the deadline:</strong> claim eligible deductions in your ITR - but keep proofs, as AIS / Form 130 mismatches are flagged.",
            "<strong>Never inflate claims:</strong> the department has run campaigns against bogus HRA, 80G and 80GGC claims - see the notice page.",
            "<strong>Job change:</strong> give your new employer details of the previous employer's salary and TDS to avoid short deduction.",
            "<strong>HR teams:</strong> update templates to Form 124 and collect the added landlord details.")
         + call_box("Salary tax help", ["Old vs new regime comparison",
                                        "Form 124 review before submission",
                                        "HRA and home loan claim checks",
                                        "ITR filing with missed deductions",
                                        "Reply to deduction mismatch notices"],
                    "Salary structure, regime, rent, home loan, investment proofs, employer format.")
         + sources("Income-tax Act, 2025 (section 392) and Income-tax Rules, 2026 (Rule 205, Form 124); Income Tax Department form page and FAQs / guidance notes on forms under the 2026 Rules; Business Today (March 2026) on renumbered forms; Upstox, TheMunim, LegalDev, IndianPayCalculator, eztax and Tax2win notes; site HRA, TDS on salary and bogus deduction notice pages.")),
    ],
    faqs=[("What is Form 124?", "The statement an employee gives the employer to claim HRA, leave travel, home loan interest and deductions for TDS on salary. It replaced Form 12BB from Tax Year 2026-27."),
          ("Is Form 12BB still valid?", "Form 12BB applied for tax years before 1 April 2026. From Tax Year 2026-27 the format is Form 124, though some employers still label their templates 12BB."),
          ("Do I need Form 124 in the new tax regime?", "Usually little is needed, since most deductions are not available in the new regime. It matters mainly for old-regime employees."),
          ("Is landlord PAN mandatory for HRA?", "Form 12BB required landlord PAN where annual rent exceeded 1 lakh. Form 124 is reported to ask for more landlord details - check your employer's final format."),
          ("What if I miss the proof submission deadline?", "You can claim eligible deductions in your ITR, but keep proofs - mismatches with Form 130 and AIS often lead to notices."),
          ("What should I send to start?", "WhatsApp +91 78018 87130 or email info@bharatquantumprospera.com with salary structure, regime, rent, home loan and investment proofs. Or book a call directly.")],
    related=[("hra-exemption-calculator-2026-27-formula-metro-50-percent-8-cities-rent-old-regime.html", "HRA exemption calculator"),
             ("tds-on-salary-section-392-old-192-rates-limit-calculation-form-130-2026-27.html", "TDS on salary and Form 130"),
             ("income-tax-notice-salaried-employees-bogus-deduction-hra-80g-80ggc-nudge-campaign-revised-return-2026.html", "Notices for bogus deductions"),
             ("how-to-save-tax-on-high-salary-india-fy-2026-27-above-15-20-30-50-lakh-1-crore-new-regime-employer-nps-14-percent-surcharge-old-regime.html", "Save tax on a high salary")],
    cta_h="Submitting investment proofs?", cta_b=C,
    keywords="form 12bb, form 124, form 12bb replaced, form 124 income tax rules 2026, investment declaration form employer, form 12bb hra landlord pan, investment proof submission, form 12bb new regime, form 124 landlord relationship, form 12bb kya hota hai",
    desc="Form 124 (earlier Form 12BB): employee's statement of HRA, LTA, home loan interest and deductions for TDS on salary under section 392(5)(b) and Rule 205 from Tax Year 2026-27; old regime focus; landlord details; missed proofs claimed in ITR; mismatch and bogus claim notices.",
    howto={"name": "How to fill Form 124 for your employer", "description": "Choose, gather, declare, keep.", "steps": [
        {"name": "Choose the regime", "text": "Compare old and new regimes for the year."},
        {"name": "Gather proofs", "text": "Rent agreement and landlord details, travel, home loan certificate, investment proofs."},
        {"name": "Declare in Form 124", "text": "Fill the employer's format accurately by the deadline."},
        {"name": "Keep and reconcile", "text": "Keep proofs; check Form 130 and AIS before filing the ITR."}]})]

for p in PAGES:
    html = page(slug=p["slug"], title=p["title"], description=p["desc"], keywords=p["keywords"], hero_kicker=p["kicker"],
                hero_title_html=f'{p["title"]}, <em>{p["em"]}</em>', hero_lead=p["lead"], sections=p["sections"], faqs=p["faqs"],
                related=[(h, "Related", t) for h, t in p["related"]], cta_headline=p["cta_h"], cta_body=p["cta_b"], howto=p["howto"])
    write_page(p["slug"], html)
print("Batch RE complete")
