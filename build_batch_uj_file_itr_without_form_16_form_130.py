# -*- coding: utf-8 -*-
"""Batch UJ (1 Dec 2026): How to file ITR without Form 16 (now Form 130). Verified from 2+ sources: a return can be filed without Form 16
using salary slips, Form 26AS, AIS and bank statements (Bajaj Finserv, ClearTax, Business Today 12 June 2026, Outlook Money, Business
Standard); if TDS deducted by the employer does not appear in Form 26AS, it has not been deposited - do not claim the credit until the employer
corrects its TDS return (ClearTax / Business Standard / Outlook Money as summarised); the duty to file and pay tax applies whether or not TDS
was deducted. Site pages: Form 130 is the successor to Form 16, first issued by 15 June 2027 for tax year 2026-27; salary TDS under section
392. Section 205 protection and penalty for non-issue NOT stated (not verified). Standard deduction amounts not stated. No fees."""
import advisory_lib as A
from advisory_lib import ul, table, call_box, sources
from build_lib import page, write_page

A.UPDATED = "Last updated: 1 December 2026."
SLUG = "how-to-file-itr-without-form-16-form-130-india-2026-salary-slips-26as-ais-tds-mismatch-employer-not-deposited-step-by-step"

P = {
    "f16a": "form-16a-now-form-131-tds-certificate-2026-download-traces-due-dates-form-130-vs-131.html",
    "tdss": "tds-on-salary-section-392-old-192-rates-limit-calculation-form-130-2026-27.html",
    "ais": "form-26as-vs-ais-vs-tis-india-2026.html",
    "sal": "salaried-employee-tax-hub-india-2026-form-130-tds-section-392-form-124-hra-home-loan-80c-80d-80e-80g-esop-employer-nps-new-vs-old-regime.html",
    "hra": "hra-exemption-2026-formula-calculation-8-metro-cities-50-percent-new-regime-section-10-13a.html",
    "ref": "itr-refund-delayed-2026-why-and-what-to-do.html",
}
def L(k, t):
    return f'<a href="{P[k]}">{t}</a>'

C = ("WhatsApp +91 78018 87130 or email info@bharatquantumprospera.com with your salary slips, Form 26AS / AIS, bank statements and "
     "proofs of deductions. Or book a call directly.")
PAGES = [dict(
    slug=SLUG,
    title="How to File ITR Without Form 16 (Now Form 130) in India (2026): Use Salary Slips, Form 26AS and AIS, Fix TDS Mismatches and Handle an Employer Who Has Not Deposited TDS",
    em="no Form 16 is no excuse to miss the return.",
    kicker="/ Salaried employees, job changers, employees of small firms &middot; Income tax &middot; Updated 2026-12-01",
    lead=("<strong>You can file your income tax return without Form 16 - now Form 130 under the Income-tax Act, 2025. "
          "Work out your salary from payslips and bank credits, check the TDS against Form 26AS and AIS, and claim only the TDS that actually appears there. "
          "If tax was cut from your salary but does not show in Form 26AS, your employer has not deposited or reported it - ask them to correct the TDS return before you claim the credit.</strong>"),
    sections=[
        ("/ What to use instead of Form 16", "Your sources.",
         table(["Need", "Where to get it"], [
             ["Gross salary and allowances", "Monthly salary slips; bank statement credits"],
             ["TDS deducted and deposited", "Form 26AS and AIS"],
             ["Other income", "AIS / TIS - interest, dividends, sale of securities"],
             ["Deductions (old regime)", "Your own proofs - rent receipts, insurance, investments"],
             ["Employer details", "Name and TAN, from payslips or Form 26AS"],
             ["Form 16 now", "Form 130 under the 2025 Act - see " + L("f16a", "Form 130 vs 131")]])
         + ul("<strong>Match all three:</strong> if payslips, Form 26AS and AIS agree, you can file with confidence.",
              "<strong>Mismatch?</strong> ask the employer to correct its TDS return - see " + L("ais", "Form 26AS vs AIS") + ".",
              "<strong>Tax still due:</strong> you must file and pay tax whether or not TDS was deducted.")),
        ("/ Step by step", "Filing without the certificate.",
         ul("<strong>Total your salary:</strong> add up gross pay and allowances from all payslips, including any previous employer.",
            "<strong>Exemptions:</strong> claim HRA and similar items only with proof, and only in the old regime - see " + L("hra", "HRA exemption") + ".",
            "<strong>TDS credit:</strong> claim only what Form 26AS shows - see " + L("tdss", "TDS on salary") + ".",
            "<strong>Two employers:</strong> combine both salaries; each employer may have given the basic exemption, so tax can be due.",
            "<strong>Refunds:</strong> extra TDS is refunded after processing - see " + L("ref", "refund delays") + ".",
            "<strong>Bigger picture:</strong> see the " + L("sal", "salaried employee tax hub") + ".")
         + call_box("filing without Form 16", ["Salary computation from payslips",
                                               "26AS and AIS reconciliation",
                                               "Employer TDS mismatch follow-up",
                                               "Old vs new regime choice",
                                               "Return filing and refund tracking"],
                    "Payslips, 26AS / AIS, bank statements, deduction proofs.")
         + sources("Income-tax Act, 2025 section 392 and Form 130 (as on site pages); Bajaj Finserv, ClearTax, Business Today, Outlook Money, Business Standard, Zee Business.")),
    ],
    faqs=[("Can I file ITR without Form 16?", "Yes. Use salary slips, bank statements, Form 26AS and AIS to compute salary and TDS."),
          ("What is Form 16 called now?", "Form 130 under the Income-tax Act, 2025, the annual salary TDS certificate."),
          ("My employer deducted TDS but it is not in Form 26AS. What now?", "It has not been deposited or reported; ask the employer to correct its TDS return before claiming the credit."),
          ("Do I still need to file if my employer did not deduct TDS?", "Yes. Filing and paying tax are your responsibility either way."),
          ("I changed jobs. How do I file without Form 16?", "Add salaries from both employers using payslips and check total TDS in Form 26AS; extra tax may be due."),
          ("What should I send to start?", "WhatsApp +91 78018 87130 or email info@bharatquantumprospera.com with payslips and Form 26AS / AIS. Or book a call directly.")],
    related=[(P["f16a"], "Form 130 vs Form 131"),
             (P["ais"], "Form 26AS vs AIS vs TIS"),
             (P["tdss"], "TDS on salary"),
             (P["sal"], "Salaried employee tax hub")],
    cta_h="No Form 16 this year?", cta_b=C,
    keywords="how to file itr without form 16, form 16 not received, file itr without form 130, itr using salary slips, form 26as tds mismatch salary, employer not deposited tds, itr two employers no form 16, form 16 now form 130, ais salary income, salaried itr without form 16",
    desc="How to file ITR without Form 16 (now Form 130): compute salary from payslips and bank credits, check TDS in Form 26AS and AIS, claim only TDS shown, and ask the employer to correct its TDS return if deducted tax is missing.",
    howto={"name": "How to file ITR without Form 16", "description": "Collect, match, compute, file.", "steps": [
        {"name": "Collect", "text": "Payslips, bank statements, Form 26AS and AIS."},
        {"name": "Match", "text": "Check salary and TDS across all three."},
        {"name": "Compute", "text": "Salary, exemptions and deductions for your regime."},
        {"name": "File", "text": "Claim only TDS shown in Form 26AS and file."}]})]

for p in PAGES:
    html = page(slug=p["slug"], title=p["title"], description=p["desc"], keywords=p["keywords"], hero_kicker=p["kicker"],
                hero_title_html=f'{p["title"]}, <em>{p["em"]}</em>', hero_lead=p["lead"], sections=p["sections"], faqs=p["faqs"],
                related=[(h, "Related", t) for h, t in p["related"]], cta_headline=p["cta_h"], cta_body=p["cta_b"], howto=p["howto"])
    write_page(p["slug"], html)
print("Batch UJ complete")
