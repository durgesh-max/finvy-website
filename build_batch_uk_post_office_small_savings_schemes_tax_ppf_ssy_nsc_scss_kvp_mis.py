# -*- coding: utf-8 -*-
"""Batch UK (1 Dec 2026): Tax on post office and small savings schemes for residents. Verified from 2+ sources: PPF and Sukanya Samriddhi
are EEE - deposit deduction (old regime), interest and maturity exempt (Free Press Journal, ClearTax, Motilal Oswal, Groww, taxguru /
Upstox for 2025 Act); NSC, SCSS and 5-year time deposit - deposit eligible for the 80C deduction in the old regime, interest taxable (FPJ,
Paisabazaar, Zee Business, Motilal Oswal); KVP and Monthly Income Scheme - no 80C, interest taxable (FPJ, Groww, Motilal Oswal); RD
interest taxable; post office savings account interest exempt up to INR 3,500 (single) / INR 7,000 (joint), old section 10(15) (FPJ,
Motilal Oswal, ClearTax); 80C overall limit INR 1.5 lakh, old regime only (FPJ, site 80C page); Income-tax Act, 2025: 80C deductions in
section 123 (Business Standard; site pages), exempt incomes in section 11 read with Schedules II-VII (taxguru, TaxClue, Upstox) - specific
schedule for SSY not stated (sources differ). Which TD tenures qualify for 80C - sources differ; page says 5-year TD as commonly listed.
TDS thresholds per site FD interest page. Interest rates not stated (change quarterly). No fees."""
import advisory_lib as A
from advisory_lib import ul, table, call_box, sources
from build_lib import page, write_page

A.UPDATED = "Last updated: 1 December 2026."
SLUG = "post-office-small-savings-schemes-tax-india-2026-ppf-sukanya-eee-nsc-scss-time-deposit-80c-interest-taxable-kvp-mis-rd-savings-interest-3500-exempt"

P = {
    "fd": "is-fd-interest-taxable-india-2026-tds-50000-senior-citizen-1-lakh-80tta-80ttb-now-section-153-savings-interest-form-15g-15h.html",
    "80c": "section-80c-complete-list-india-2026.html",
    "nri": "is-nri-eligible-87a-rebate-indexation-nps-ppf-scss-sukanya-post-office-schemes-2026.html",
    "nppf": "nri-ppf-account-rules-continue-maturity-premature-closure-extension-repatriation-2026.html",
    "15g": "form-15g-15h-no-tds-declaration-india-2026.html",
    "pen": "is-income-tax-applicable-on-pension-india-2026-standard-deduction-commuted-pension-exemption-family-pension-senior-citizen-75-no-itr.html",
}
def L(k, t):
    return f'<a href="{P[k]}">{t}</a>'

C = ("WhatsApp +91 78018 87130 or email info@bharatquantumprospera.com with your passbooks or scheme statements, interest certificates, "
     "AIS and the tax regime you use. Or book a call directly.")
PAGES = [dict(
    slug=SLUG,
    title="Tax on Post Office and Small Savings Schemes in India (2026): PPF and Sukanya Tax-Free, NSC / SCSS / Time Deposit Interest Taxable, KVP, MIS, RD and the INR 3,500 Savings Interest Exemption",
    em="only PPF and Sukanya are fully tax-free - most other schemes pay taxable interest.",
    kicker="/ Savers, parents, senior citizens and retirees &middot; Income tax &middot; Updated 2026-12-01",
    lead=("<strong>Post office and small savings schemes are taxed very differently. PPF and Sukanya Samriddhi are fully exempt - the deposit qualifies for deduction in the old regime and the interest and maturity are tax-free. "
          "NSC, the Senior Citizens Savings Scheme and the 5-year time deposit give a deduction on the deposit in the old regime, but their interest is taxable. "
          "KVP, the Monthly Income Scheme and RD give no deduction and their interest is taxable, while post office savings account interest is exempt up to INR 3,500 a year (INR 7,000 for a joint account).</strong>"),
    sections=[
        ("/ Scheme by scheme", "Deposit, interest, maturity.",
         table(["Scheme", "Deduction on deposit (old regime)", "Interest", "Maturity"], [
             ["PPF", "Yes", "Exempt", "Exempt"],
             ["Sukanya Samriddhi", "Yes", "Exempt", "Exempt"],
             ["NSC", "Yes", "Taxable", "Interest part taxable"],
             ["Senior Citizens Savings Scheme", "Yes", "Taxable; TDS may apply", "Deposit returned"],
             ["5-year time deposit", "Yes (as commonly listed)", "Taxable", "Deposit returned"],
             ["Kisan Vikas Patra", "No", "Taxable", "Interest part taxable"],
             ["Monthly Income Scheme", "No", "Taxable", "Deposit returned"],
             ["Recurring deposit", "No", "Taxable", "Interest part taxable"],
             ["Post office savings account", "No", "Exempt up to INR 3,500 (INR 7,000 joint)", "-"]])
         + ul("<strong>Overall cap:</strong> deposit deductions share the INR 1.5 lakh limit and apply only in the old regime - see the " + L("80c", "deductions list") + ".",
              "<strong>2025 Act:</strong> the deposit deduction is now in section 123, and exempt incomes are in section 11 read with Schedules II to VII.",
              "<strong>Time deposits:</strong> sources differ on which tenures qualify - the 5-year deposit is the one commonly listed.")),
        ("/ Getting it right", "Practical points.",
         ul("<strong>Report taxable interest yearly:</strong> post office interest shows in AIS - match it before filing.",
            "<strong>TDS on deposits:</strong> thresholds and senior citizen limits are explained in " + L("fd", "FD interest tax") + ".",
            "<strong>Avoid TDS if eligible:</strong> submit " + L("15g", "Form 15G or 15H") + ".",
            "<strong>Seniors:</strong> SCSS interest adds to pension income - see " + L("pen", "pension tax") + ".",
            "<strong>NRIs:</strong> most schemes cannot be newly opened by NRIs - see " + L("nri", "NRI scheme rules") + " and " + L("nppf", "NRI PPF rules") + ".",
            "<strong>Rates change quarterly:</strong> check current rates before investing.")
         + call_box("small savings scheme tax", ["Scheme-wise tax review",
                                                 "Interest reporting and AIS matching",
                                                 "Old vs new regime comparison",
                                                 "Senior citizen tax planning",
                                                 "Return filing"],
                    "Passbooks, interest certificates, AIS, regime.")
         + sources("Income-tax Act, 1961 sections 10(15) and 80C; Income-tax Act, 2025 sections 11 and 123 and Schedules II to VII; Free Press Journal, ClearTax, Motilal Oswal, Groww, Paisabazaar, Zee Business, Business Standard, taxguru, TaxClue, Upstox.")),
    ],
    faqs=[("Which post office schemes are fully tax-free?", "PPF and Sukanya Samriddhi - interest and maturity are exempt, and the deposit qualifies for deduction in the old regime."),
          ("Is NSC interest taxable?", "Yes. The deposit qualifies for deduction in the old regime, but the interest is taxable."),
          ("Is SCSS interest taxable?", "Yes. It is taxable at your slab rate, and TDS may apply above the threshold."),
          ("Is post office savings account interest taxable?", "It is exempt up to INR 3,500 a year, or INR 7,000 for a joint account; the rest is taxable."),
          ("Are KVP and MIS eligible for deduction?", "No. There is no deduction on the deposit and the interest is taxable."),
          ("What should I send to start?", "WhatsApp +91 78018 87130 or email info@bharatquantumprospera.com with scheme statements and AIS. Or book a call directly.")],
    related=[(P["fd"], "Is FD interest taxable?"),
             (P["80c"], "Section 80C and deductions list"),
             (P["nri"], "NRI eligibility for small savings schemes"),
             (P["15g"], "Form 15G / 15H")],
    cta_h="Invested in post office schemes?", cta_b=C,
    keywords="post office schemes tax, small savings schemes tax india 2026, is ppf interest taxable, sukanya samriddhi tax free, nsc interest taxable, scss interest taxable, kvp tax, post office mis tax, post office savings interest 3500 exempt, section 123 income tax act 2025",
    desc="Tax on post office and small savings schemes: PPF and Sukanya fully exempt; NSC, SCSS and 5-year time deposit get deposit deduction (old regime) but taxable interest; KVP, MIS and RD interest taxable; post office savings interest exempt up to INR 3,500 (INR 7,000 joint).",
    howto={"name": "How to report small savings scheme income", "description": "List, classify, claim, file.", "steps": [
        {"name": "List", "text": "All post office and small savings accounts."},
        {"name": "Classify", "text": "Exempt, taxable interest or deposit deduction."},
        {"name": "Claim", "text": "Deposit deduction under section 123 in the old regime."},
        {"name": "File", "text": "Report taxable interest and claim TDS credit."}]})]

for p in PAGES:
    html = page(slug=p["slug"], title=p["title"], description=p["desc"], keywords=p["keywords"], hero_kicker=p["kicker"],
                hero_title_html=f'{p["title"]}, <em>{p["em"]}</em>', hero_lead=p["lead"], sections=p["sections"], faqs=p["faqs"],
                related=[(h, "Related", t) for h, t in p["related"]], cta_headline=p["cta_h"], cta_body=p["cta_b"], howto=p["howto"])
    write_page(p["slug"], html)
print("Batch UK complete")
