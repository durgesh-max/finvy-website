# -*- coding: utf-8 -*-
"""Batch YO (6 Dec 2026): salary from a foreign employer while living in India - demand sweep ac352 (6 Dec) found 'salary received from foreign
employer in india', 'money received from overseas taxable', 'do i have to pay tax if i receive money from abroad' in all 7 markets; site had the
employer-side PE / EOR page and the contractor (W-8BEN) page but no employee-side page.
Verified (2+ sources): a resident is taxed on global income and salary for work done in India is taxable in India whatever the employer's location,
currency or bank account (KPMG remote working note; India Briefing; TaxGuru; EY); where the foreign employer deducts no Indian TDS the employee pays
advance tax and interest applies for shortfalls (India Briefing; TaxGuru; site advance tax pages); foreign tax withheld abroad can be credited
subject to the treaty using the foreign tax credit form (old Form 67) (KPMG; India Briefing; site FTC page) - new form number NOT stated; RSUs /
ESOPs taxed at vesting / exercise and again on sale, with Schedule FA reporting for residents (India Briefing; site pages); non-residents working
overseas are not taxed in India on that salary even if paid into India (advance ruling via KPMG / Business Standard / RSM). Contractor vs
employee distinction - contractor page linked (GST export, presumptive). No fees."""
import advisory_lib as A
from advisory_lib import ul, table, call_box, sources
from build_lib import page, write_page

A.UPDATED = "Last updated: 6 December 2026."
SLUG = "salary-from-foreign-employer-while-living-in-india-tax-2026-remote-employee-advance-tax-no-tds-foreign-tax-credit-rsu-schedule-fa"

P = {
    "contractor": "us-company-paying-indian-contractor-w-8ben-no-1099-gst-lut-pe-risk-2026.html",
    "employer": "foreign-company-remote-employee-india-pe-risk-eor-contractor-subsidiary-2026.html",
    "foreign": "foreign-income-tax-india-2026-taxable-for-residents-rnor-nri-schedule-fsi-fa-foreign-tax-credit.html",
    "adv": "advance-tax-calculator-fy-2026-27-15-december-instalment.html",
    "inward": "how-to-receive-payment-from-foreign-clients-in-india-purpose-code-fira-firc-gst-2026.html",
}
def L(k, t):
    return f'<a href="{P[k]}">{t}</a>'

C = ("WhatsApp +91 78018 87130 or email info@bharatquantumprospera.com with the employer's country, whether you are on payroll or a contract, "
     "any tax withheld abroad, RSUs or ESOPs, and your residential status. Or book a call directly.")
PAGES = [dict(
    slug=SLUG,
    title="Salary From a Foreign Employer While Living in India (2026): Is It Taxable, Advance Tax When No TDS Is Deducted, Foreign Tax Credit, RSUs and Schedule FA",
    em="paid in dollars or pounds, taxed in India - and nobody is deducting it for you.",
    kicker="/ Remote employees of US, UK, European and Gulf companies living in India &middot; Cross-border salary &middot; Updated 2026-12-06",
    lead=("<strong>If you live in India and are a tax resident, salary for work you do from India is taxable in India - even when the employer is abroad, the pay is in foreign currency and it lands in a foreign bank account. "
          "Most foreign employers without an Indian entity do not deduct Indian TDS, so you pay advance tax yourself through the year; shortfalls attract interest. "
          "If tax was also withheld abroad, you can claim foreign tax credit under the tax treaty by filing the foreign tax credit form on time. "
          "RSUs and ESOPs from the foreign employer are taxed at vesting or exercise and again on sale, and foreign accounts and shares go in Schedule FA. "
          "Non-residents working overseas are a different case - their overseas salary is not taxed in India even if paid into an Indian account.</strong>"),
    sections=[
        ("/ How the salary is treated", "Common positions - residential status decides.",
         table(["Situation", "India tax position"], [
             ["Resident working from India for a foreign employer", "Salary taxable in India"],
             ["Employer deducts no Indian TDS", "Pay advance tax yourself; interest on shortfalls"],
             ["Tax also withheld abroad", "Foreign tax credit under the treaty, if the form is filed on time"],
             ["RSUs / ESOPs from the employer", "Taxed at vesting or exercise, again on sale"],
             ["Foreign bank account or shares", "Report in Schedule FA every year as a resident"],
             ["Non-resident working overseas", "Overseas salary not taxed in India, even if paid into India"],
             ["Paid as a contractor, not employee", "Business or professional income; GST export rules may apply"]])
         + ul("<strong>On a contract instead of payroll?</strong> see " + L("contractor", "a foreign company paying an Indian contractor") + ".",
              "<strong>Your employer's side - PE and EOR:</strong> see " + L("employer", "foreign company with a remote employee in India") + ".",
              "<strong>Foreign income and credits:</strong> see " + L("foreign", "foreign income, Schedule FA and foreign tax credit") + ".")),
        ("/ Staying compliant", "Practical steps.",
         ul("<strong>Work out your status:</strong> resident, RNOR or non-resident decides what India taxes.",
            "<strong>Pay advance tax:</strong> by the quarterly instalments - see " + L("adv", "the advance tax calculator") + ".",
            "<strong>Keep payslips and statements:</strong> salary slips, foreign tax certificates and bank advices.",
            "<strong>File the foreign tax credit form:</strong> before filing the return, where foreign tax was withheld.",
            "<strong>Bring money in cleanly:</strong> see " + L("inward", "receiving foreign payments and FIRA") + ".",
            "<strong>Ask your employer about Indian payroll:</strong> an employer of record or Indian entity can deduct TDS for you.")
         + call_box("remote employees of foreign companies", ["Residential status and taxability",
                                                              "Advance tax planning",
                                                              "Foreign tax credit and treaty review",
                                                              "RSU / ESOP tax and Schedule FA",
                                                              "Income tax return filing"],
                    "Employer country, payroll or contract, tax withheld abroad.")
         + sources("Income-tax Act 2025 (residence, salary, advance tax, foreign tax credit); KPMG India remote working note; India Briefing; TaxGuru; EY; advance ruling on non-resident overseas salary (KPMG, Business Standard, RSM India).")),
    ],
    faqs=[("Is salary from a foreign company taxable in India?", "Yes, if you are a tax resident and do the work from India - the employer's location and the currency do not change that."),
          ("My foreign employer does not deduct TDS. What do I do?", "Pay advance tax yourself through the year by the instalment dates; shortfalls attract interest."),
          ("Can I claim credit for tax deducted abroad?", "Yes, under the tax treaty, by filing the foreign tax credit form on time and reporting the income in India."),
          ("Are RSUs from a foreign employer taxable in India?", "Yes - at vesting or exercise as salary and again on sale as capital gains, with Schedule FA reporting."),
          ("Is the salary taxable if I am a non-resident working abroad?", "Generally not - overseas salary of a non-resident is not taxed in India even if paid into an Indian account."),
          ("What should I send to start?", "WhatsApp +91 78018 87130 or email info@bharatquantumprospera.com with the employer country and payroll set-up. Or book a call directly.")],
    related=[(P["contractor"], "Foreign company paying an Indian contractor"),
             (P["employer"], "Foreign company with a remote employee in India"),
             (P["foreign"], "Foreign income and foreign tax credit"),
             (P["adv"], "Advance tax calculator")],
    cta_h="Working in India for a company abroad?", cta_b=C,
    keywords="salary from foreign employer in india, salary received from foreign company taxable in india, remote work for foreign company tax india, foreign employer no tds india advance tax, money received from abroad taxable, foreign tax credit salary india, rsu foreign employer tax india, work from india for us company tax, uk company salary india tax, schedule fa foreign salary",
    desc="Salary from a foreign employer while living in India (2026): taxable for residents working from India regardless of currency or bank; pay advance tax where no Indian TDS is deducted; claim treaty foreign tax credit; RSUs taxed at vesting and sale; Schedule FA; non-residents working abroad not taxed.",
    howto={"name": "How to handle salary from a foreign employer in India", "description": "Status, advance tax, credit, report.", "steps": [
        {"name": "Status", "text": "Confirm whether you are resident, RNOR or non-resident for the year."},
        {"name": "Advance tax", "text": "Estimate tax and pay advance tax by the instalment dates."},
        {"name": "Credit", "text": "Collect foreign tax certificates and file the foreign tax credit form before the return."},
        {"name": "Report", "text": "Report salary, RSUs and foreign assets, including Schedule FA, in the return."}]})]

for p in PAGES:
    html = page(slug=p["slug"], title=p["title"], description=p["desc"], keywords=p["keywords"], hero_kicker=p["kicker"],
                hero_title_html=f'{p["title"]}, <em>{p["em"]}</em>', hero_lead=p["lead"], sections=p["sections"], faqs=p["faqs"],
                related=[(h, "Related", t) for h, t in p["related"]], cta_headline=p["cta_h"], cta_body=p["cta_b"], howto=p["howto"])
    write_page(p["slug"], html)
print("Batch YO complete")
