# -*- coding: utf-8 -*-
"""Batch UQ (1 Dec 2026): Working remotely from India for a foreign company - tax for residents, employee vs contractor. Verified from 2+
sources: a resident working from India for a foreign employer is taxed in India on that salary even if paid in foreign currency and no Indian
tax is deducted; under treaties salary is generally taxed where employment is exercised (India Briefing; gocredit; site freelancer and NRI work
pages); a foreign employer with no Indian presence usually deducts no Indian TDS, so advance tax is paid by the employee (site pages; India
Briefing); interest for missed advance tax under sections 424 / 425 (old 234B / 234C) (India Briefing; site interest page); foreign tax
withheld - credit through Form 67, now Form 44 (ClearTax, India Briefing, Income Tax Department Form 67 page; site Form 67 page). Contractor
route per site pages: professional income, presumptive 44ADA where eligible, GST export of services with LUT, foreign currency receipts and
EEFC. Employer PE risk per site page. No fees; no amounts."""
import advisory_lib as A
from advisory_lib import ul, table, call_box, sources
from build_lib import page, write_page

A.UPDATED = "Last updated: 1 December 2026."
SLUG = "working-remotely-from-india-for-foreign-company-tax-2026-employee-salary-no-tds-advance-tax-form-44-foreign-tax-credit-contractor-44ada-gst-lut"

P = {
    "fl": "freelancer-consultant-tax-india-2026-complete.html",
    "ftc": "form-67-foreign-tax-credit-india-2026.html",
    "pe": "foreign-company-remote-employee-india-pe-risk-eor-contractor-subsidiary-2026.html",
    "gst": "gst-on-export-of-services-lut-without-lut-invoice-format-refund-freelancer-startup-2026.html",
    "eefc": "types-of-foreign-currency-accounts-in-india-eefc-account-rules-exporters-freelancers-rfc-account-returning-nri-fema-10r-2026.html",
    "adv": "advance-tax-calculator-fy-2026-27-15-december-instalment.html",
}
def L(k, t):
    return f'<a href="{P[k]}">{t}</a>'

C = ("WhatsApp +91 78018 87130 or email info@bharatquantumprospera.com with your contract or offer letter, payslips or invoices, bank "
     "credits and any foreign tax withheld. Or book a call directly.")
PAGES = [dict(
    slug=SLUG,
    title="Working Remotely from India for a Foreign Company (2026): How Residents Are Taxed - Employee Salary with No TDS, Advance Tax, Foreign Tax Credit (Form 44) or Contractor Route with 44ADA and GST LUT",
    em="paid in dollars, taxed in India - and no one deducts it for you.",
    kicker="/ Remote employees and contractors working for overseas companies from India &middot; Income tax and GST &middot; Updated 2026-12-01",
    lead=("<strong>If you live in India and work remotely for a foreign company, your earnings are taxed in India even when they are paid in foreign currency. "
          "A foreign employer with no Indian presence usually deducts no Indian TDS, so you must pay advance tax yourself and report the salary in your return; any tax withheld abroad is claimed through Form 67, now Form 44. "
          "If you are a contractor rather than an employee, the income is professional or business income, presumptive taxation may apply, and GST rules on export of services come into play.</strong>"),
    sections=[
        ("/ Employee or contractor?", "Two different tax routes.",
         table(["Point", "Remote employee", "Independent contractor"], [
             ["Income head", "Salary", "Profession or business"],
             ["Indian TDS by payer", "Usually none (no Indian presence)", "Usually none"],
             ["Advance tax", "Yes - pay quarterly yourself", "Yes - pay quarterly yourself"],
             ["Expenses", "Standard deduction only", "Actual expenses, or presumptive 44ADA where eligible"],
             ["GST", "Not applicable to salary", "Export of services rules; LUT if registered"],
             ["Foreign tax withheld", "Credit via Form 44 (old Form 67)", "Credit via Form 44 (old Form 67)"]])
         + ul("<strong>Missed advance tax:</strong> interest applies under sections 424 and 425 (old 234B and 234C) - see " + L("adv", "advance tax calculator") + ".",
              "<strong>Foreign tax credit:</strong> file the form before the return - see " + L("ftc", "Form 67 / Form 44") + ".",
              "<strong>Employer risk:</strong> foreign companies with Indian staff face permanent establishment questions - see " + L("pe", "PE risk") + ".")),
        ("/ Getting it right", "Practical points.",
         ul("<strong>Check your contract:</strong> employment or service agreement decides the route.",
            "<strong>Contractors:</strong> see the " + L("fl", "freelancer tax guide") + " for 44ADA and books.",
            "<strong>GST for contractors:</strong> export of services and LUT - see " + L("gst", "GST on export of services") + ".",
            "<strong>Receiving money:</strong> foreign currency receipts and EEFC accounts - see " + L("eefc", "foreign currency accounts") + ".",
            "<strong>Residential status:</strong> rules differ if you spend long periods abroad - confirm your status each year.",
            "<strong>Keep proof:</strong> contracts, payslips or invoices, bank credits and foreign tax certificates.")
         + call_box("remote work for a foreign company", ["Employee vs contractor review",
                                                          "Advance tax planning",
                                                          "Foreign tax credit (Form 44)",
                                                          "GST and LUT for contractors",
                                                          "Return filing"],
                    "Contract, payslips or invoices, bank credits, foreign tax withheld.")
         + sources("Income-tax Act, 2025 sections 424 and 425 and foreign tax credit rules (Form 44, earlier Form 67); Income Tax Department Form 67 and double taxation relief pages; India Briefing, ClearTax, gocredit, Business Standard; site freelancer, NRI work and PE pages.")),
    ],
    faqs=[("Is salary from a foreign company taxable in India for a resident?", "Yes. A resident working from India is taxed in India on that salary even if paid in foreign currency."),
          ("Will my foreign employer deduct Indian TDS?", "Usually not if it has no Indian presence, so you must pay advance tax yourself."),
          ("What if tax was also deducted abroad?", "Claim foreign tax credit by filing Form 44 (earlier Form 67) before your return."),
          ("Do remote employees need GST registration?", "No. Salary is not subject to GST; contractors follow export of services rules."),
          ("Can a remote contractor use presumptive tax?", "Professionals may use section 44ADA where eligible - check the conditions."),
          ("What should I send to start?", "WhatsApp +91 78018 87130 or email info@bharatquantumprospera.com with your contract and payment records. Or book a call directly.")],
    related=[(P["fl"], "Freelancer and consultant tax"),
             (P["ftc"], "Foreign tax credit - Form 67 / Form 44"),
             (P["pe"], "Foreign company remote employees - PE risk"),
             (P["gst"], "GST on export of services")],
    cta_h="Working remotely for a foreign company?", cta_b=C,
    keywords="working remotely for foreign company from india tax, remote job foreign company salary tax india, foreign employer no tds india, advance tax remote employee, form 44 foreign tax credit, form 67 now form 44, remote contractor 44ada, gst export of services remote worker, dollar salary tax india, employee vs contractor foreign company india",
    desc="Working remotely from India for a foreign company: residents are taxed in India on that income; foreign employers usually deduct no Indian TDS so advance tax applies; foreign tax withheld is credited via Form 44 (old Form 67); contractors use professional income rules, 44ADA where eligible and GST export rules.",
    howto={"name": "How to handle tax on remote work for a foreign company", "description": "Classify, estimate, pay, file.", "steps": [
        {"name": "Classify", "text": "Employee or contractor, from your contract."},
        {"name": "Estimate", "text": "Work out yearly tax on the income."},
        {"name": "Pay", "text": "Pay advance tax each quarter."},
        {"name": "File", "text": "File Form 44 for foreign tax, then the return."}]})]

for p in PAGES:
    html = page(slug=p["slug"], title=p["title"], description=p["desc"], keywords=p["keywords"], hero_kicker=p["kicker"],
                hero_title_html=f'{p["title"]}, <em>{p["em"]}</em>', hero_lead=p["lead"], sections=p["sections"], faqs=p["faqs"],
                related=[(h, "Related", t) for h, t in p["related"]], cta_headline=p["cta_h"], cta_body=p["cta_b"], howto=p["howto"])
    write_page(p["slug"], html)
print("Batch UQ complete")
