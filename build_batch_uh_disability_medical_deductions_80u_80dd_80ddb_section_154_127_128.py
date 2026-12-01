# -*- coding: utf-8 -*-
"""Batch UH (1 Dec 2026): Disability and medical deductions - old sections 80U, 80DD and 80DDB, now sections 154, 127 and 128 of the
Income-tax Act, 2025. Verified from 2+ sources: mapping 80U -> 154, 80DD -> 127, 80DDB -> 128 (Income Tax Department section 154 and 127
pages; TaxClue; caclubindia; taxguru Chapter VIII reorganisation); 80U / section 154 fixed INR 75,000 (disability) and INR 1,25,000 (severe,
80% or more), resident individuals (TaxClue, ITD, Motilal Oswal); 80DD / section 127 INR 75,000 and INR 1,25,000 severe for maintenance /
medical treatment of a dependant with disability (Upstox, Policybazaar, Bajaj); a dependant claiming under section 154 is excluded from
section 127 (ITD page / commentary); 80DDB INR 40,000 for specified diseases (Policybazaar, Bajaj, ClearTax) - higher senior citizen limit
mentioned without figure; old regime only (Policybazaar, Upstox, comparison tables). Form 10-I requirement for 80DDB conflicts between sources
- attributed; no form claims asserted beyond 'certificate from prescribed authority' and Form 10-IA as reported. No fees."""
import advisory_lib as A
from advisory_lib import ul, table, call_box, sources
from build_lib import page, write_page

A.UPDATED = "Last updated: 1 December 2026."
SLUG = "disability-medical-tax-deductions-india-2026-80u-now-section-154-80dd-now-127-80ddb-now-128-75000-125000-severe-disability-specified-diseases-old-regime"

P = {
    "80d": "section-80d-health-insurance-tax-benefit-2026-25000-50000-parents-senior-citizens-section-126.html",
    "80c": "section-80c-complete-list-india-2026.html",
    "pen": "is-income-tax-applicable-on-pension-india-2026-standard-deduction-commuted-pension-exemption-family-pension-senior-citizen-75-no-itr.html",
    "ita": "income-tax-act-2025-guides-hub-what-changed-old-vs-new-sections-tds-393-itr-u-263-faceless-273-appeals-356-357-362-interest-423-2026.html",
    "sal": "salaried-employee-tax-hub-india-2026-form-130-tds-section-392-form-124-hra-home-loan-80c-80d-80e-80g-esop-employer-nps-new-vs-old-regime.html",
}
def L(k, t):
    return f'<a href="{P[k]}">{t}</a>'

C = ("WhatsApp +91 78018 87130 or email info@bharatquantumprospera.com with the disability or medical certificate, details of expenses, "
     "your Form 16 and the regime you use. Or book a call directly.")
PAGES = [dict(
    slug=SLUG,
    title="Disability and Medical Tax Deductions in India (2026): 80U (Now Section 154), 80DD (Now 127) and 80DDB (Now 128) - INR 75,000 / INR 1,25,000 for Disability and Specified Diseases",
    em="fixed deductions that need a certificate, not bills - but only in the old regime.",
    kicker="/ Persons with disability, families caring for a dependant, patients and their families &middot; Income tax &middot; Updated 2026-12-01",
    lead=("<strong>India gives three special deductions for disability and serious illness. A resident individual with a disability can deduct a fixed INR 75,000 (INR 1,25,000 for severe disability of 80% or more) under old section 80U, now section 154 of the Income-tax Act, 2025. "
          "A family member supporting a dependant with a disability gets the same fixed amounts under old section 80DD, now section 127, and treatment of specified diseases is covered under old section 80DDB, now section 128. "
          "All three are available only in the old tax regime.</strong>"),
    sections=[
        ("/ The deductions at a glance", "Who claims what.",
         table(["Deduction", "Who claims", "Amount (as reported)", "2025 Act section"], [
             ["Old 80U", "Resident individual with a disability", "INR 75,000; INR 1,25,000 if severe (80%+)", "154"],
             ["Old 80DD", "Individual or HUF supporting a dependant with a disability", "INR 75,000; INR 1,25,000 if severe", "127"],
             ["Old 80DDB", "Taxpayer treating self or dependant for specified diseases", "Up to INR 40,000; higher for senior citizens", "128"]])
         + ul("<strong>Fixed, not actual:</strong> 80U and 80DD give a fixed amount regardless of spending; 80DDB depends on actual treatment cost.",
              "<strong>No double claim:</strong> a dependant who claims section 154 for themselves is excluded under section 127.",
              "<strong>Old regime only:</strong> none of these deductions is available in the new regime - compare with the " + L("80c", "deductions list") + ".",
              "<strong>Forms:</strong> a certificate from a prescribed medical authority is needed; sources differ on the current form requirement for 80DDB - check before filing.")),
        ("/ Claiming correctly", "Practical points.",
         ul("<strong>Certificate first:</strong> keep a valid disability certificate and note its validity period.",
            "<strong>Dependants:</strong> spouse, children, parents and siblings who depend on you can qualify - check the Act definition.",
            "<strong>Health insurance:</strong> premiums are a separate deduction - see " + L("80d", "section 80D") + ".",
            "<strong>Salaried:</strong> give the certificate to your employer so TDS reflects it - see the " + L("sal", "salaried employee tax hub") + ".",
            "<strong>Pensioners:</strong> see " + L("pen", "pension tax") + " for how deductions fit in.",
            "<strong>New section numbers:</strong> see the " + L("ita", "Income-tax Act 2025 guides hub") + ".")
         + call_box("disability and medical deductions", ["Eligibility check",
                                                          "Certificate and documentation review",
                                                          "Old vs new regime comparison",
                                                          "Employer TDS declaration",
                                                          "Return filing"],
                    "Certificate, expense details, Form 16, regime.")
         + sources("Income-tax Act, 1961 sections 80U, 80DD and 80DDB; Income-tax Act, 2025 sections 127, 128 and 154 (Income Tax Department section pages; TaxClue; caclubindia; taxguru); Policybazaar, Upstox, Bajaj Finserv, ClearTax, Motilal Oswal, Tata AIG, IndiaFilings.")),
    ],
    faqs=[("What is the deduction under section 80U?", "A fixed INR 75,000 for a resident individual with a disability, or INR 1,25,000 for severe disability; now section 154."),
          ("What is the 80DD deduction for a disabled dependant?", "A fixed INR 75,000, or INR 1,25,000 for severe disability, for maintenance and treatment; now section 127."),
          ("How much can I claim under 80DDB?", "Up to INR 40,000 for treatment of specified diseases, with a higher limit for senior citizens; now section 128."),
          ("Are these deductions allowed in the new tax regime?", "No. They are available only in the old regime."),
          ("Can both the dependant and the family member claim?", "No. A dependant who claims section 154 is excluded from section 127."),
          ("What should I send to start?", "WhatsApp +91 78018 87130 or email info@bharatquantumprospera.com with the certificate and expense details. Or book a call directly.")],
    related=[(P["80d"], "Section 80D health insurance"),
             (P["80c"], "Section 80C and deductions list"),
             (P["sal"], "Salaried employee tax hub"),
             (P["ita"], "Income-tax Act 2025 guides hub")],
    cta_h="Claiming a disability or medical deduction?", cta_b=C,
    keywords="section 80u deduction, 80u now section 154, section 80dd disabled dependant, 80dd now section 127, section 80ddb specified diseases, 80ddb now section 128, disability tax deduction india 2026, 75000 125000 severe disability, medical treatment deduction income tax, disability deduction new regime",
    desc="Disability and medical tax deductions in India: 80U (now section 154) and 80DD (now 127) give fixed INR 75,000 or INR 1,25,000 for severe disability; 80DDB (now 128) up to INR 40,000 for specified diseases, higher for seniors; old regime only.",
    howto={"name": "How to claim disability and medical deductions", "description": "Certify, choose, declare, file.", "steps": [
        {"name": "Certify", "text": "Get a certificate from a prescribed medical authority."},
        {"name": "Choose regime", "text": "These deductions need the old regime."},
        {"name": "Declare", "text": "Give the certificate to your employer for TDS."},
        {"name": "File", "text": "Claim under section 154, 127 or 128 in the return."}]})]

for p in PAGES:
    html = page(slug=p["slug"], title=p["title"], description=p["desc"], keywords=p["keywords"], hero_kicker=p["kicker"],
                hero_title_html=f'{p["title"]}, <em>{p["em"]}</em>', hero_lead=p["lead"], sections=p["sections"], faqs=p["faqs"],
                related=[(h, "Related", t) for h, t in p["related"]], cta_headline=p["cta_h"], cta_body=p["cta_b"], howto=p["howto"])
    write_page(p["slug"], html)
print("Batch UH complete")
