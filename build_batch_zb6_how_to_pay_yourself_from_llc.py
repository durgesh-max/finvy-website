# -*- coding: utf-8 -*-
"""Batch ZB6 (8 Dec 2026): how to pay yourself from an LLC - depends on tax classification: single-member (disregarded) owner's draw,
taxed on net profit not on the draw (Schedule C) with self-employment tax 15.3% for US owners; multi-member (partnership) distributions
and guaranteed payments (deductible to the LLC, subject to SE tax for US members, K-1); LLC taxed as S corporation - reasonable
compensation through W-2 payroll before distributions; LLC taxed as C corporation - W-2 salary (deductible) and dividends (not
deductible; 30% withholding on dividends to foreign shareholders unless a treaty reduces it). Indian / non-US owners: nonresident aliens
generally not subject to US self-employment tax (IRS Publication 519); draws and contributions between a foreign owner and a
foreign-owned disregarded LLC are reportable transactions on Form 5472; India taxes a resident owner on global income. No S corporation
for non-resident aliens (an S corporation cannot have a nonresident alien shareholder). No fees.
Priority sweep ac422 (8 Dec) found 'how to pay yourself from an llc partnership', 'how to pay yourself through an llc', 'how to pay
yourself as an llc', 'how to pay yourself from your llc without taxes' (0.50) in all 7 markets; no dedicated page. User priority: US
accounting and bookkeeping, US incorporation, US tax.
Sourced: TaxAct, Gusto, OnPay, Bizee, UpCounsel (owner's draw not deductible and not the taxable amount; guaranteed payments deductible
and subject to SE tax; S corporation reasonable compensation); IRS self-employment tax 15.3% (12.4% social security + 2.9% Medicare);
IRS Publication 519 (nonresident aliens and SE tax); IRC 1361(b)(1)(C) (S corporation shareholders cannot be nonresident aliens);
Form 5472 instructions (foreign-owned disregarded entity reportable transactions)."""
import advisory_lib as A
from advisory_lib import ul, table, call_box, sources
from build_lib import page, write_page

A.UPDATED = "Last updated: 8 December 2026."
SLUG = "how-to-pay-yourself-from-an-llc-2026-owners-draw-vs-salary-guaranteed-payments-s-corp-reasonable-compensation-distributions-indian-owner-form-5472"

P = {
    "smllc": "single-member-llc-tax-filing-requirements-2026-us-owner-schedule-c-vs-foreign-owner-form-5472-pro-forma-1120-due-dates-form-7004-1099-nec-2000-boi-exempt.html",
    "f5472": "form-5472-part-by-part-guide-for-indian-owned-us-llc-2026-part-iv-v-vi-vii-reportable-transactions-foreign-owned-de-nonmonetary-less-than-full-consideration.html",
    "k1": "us-llc-indian-member-k1-pass-through-tax-ca.html",
    "ccs": "us-c-corp-vs-s-corp-indian-founder.html",
    "f8832": "irs-form-8832-entity-classification-election-for-indian-owned-us-llc-2026-llc-taxed-as-c-corp-75-days-60-months-late-relief-why-no-s-corp-form-2553.html",
    "coa": "chart-of-accounts-for-llc-2026-sample-numbering-major-components-single-member-vs-multi-member-capital-accounts-foreign-owned-llc-form-5472-related-party-quickbooks.html",
    "qbo": "outsourced-quickbooks-bookkeeping-services-usa-2026-what-a-qbo-bookkeeper-does-monthly-close-accountant-user-access-1099-nec-2000-how-to-choose-indian-owned-llc.html",
}
def L(k, t):
    return f'<a href="{P[k]}">{t}</a>'

C = ("WhatsApp +91 78018 87130 or email info@bharatquantumprospera.com with your LLC's state and tax classification, number of members, "
     "where each member lives and pays tax, expected profit for the year and how you take money out today. Or book a call directly.")
PAGES = [dict(
    slug=SLUG,
    title="How to Pay Yourself From an LLC (2026): Owner's Draw vs Salary, Guaranteed Payments, S Corp and Indian Owners",
    em="the method follows the LLC's tax classification - and the tax follows the profit, not the withdrawal.",
    kicker="/ LLC owners in the US, India and elsewhere &middot; US accounting, US tax and US incorporation &middot; Updated 2026-12-08",
    lead=("<strong>How you pay yourself from an LLC depends on how the LLC is taxed. A single-member LLC (a disregarded entity) pays its owner through an owner's draw, which is not a business expense: the owner is taxed on the LLC's net profit whether or not it is withdrawn. A multi-member LLC taxed as a partnership pays members through distributions and, for work done, guaranteed payments, which the LLC deducts and the member reports. "
          "An LLC that elects S corporation treatment must pay working owners reasonable compensation through payroll before taking distributions; an LLC taxed as a C corporation pays salary through payroll and dividends from after-tax profit. "
          "For US owners, draws from a single-member LLC and guaranteed payments carry self-employment tax at 15.3%. For Indian and other non-US owners, nonresident aliens are generally not subject to US self-employment tax (IRS Publication 519), an S corporation election is not available because S corporations cannot have nonresident alien shareholders, and money moving between a foreign owner and a foreign-owned single-member LLC is reported on Form 5472. "
          "CA Durgesh Chavda's team sets up owner pay, payroll and distributions for US LLCs, including Indian-owned LLCs, and keeps the US and Indian tax treatment consistent.</strong>"),
    sections=[
        ("/ Owner pay by LLC tax classification", "What you take out, and what is taxed.",
         table(["LLC taxed as", "How owners are paid", "Deductible to the LLC?", "Taxed how"], [
             ["Single-member (disregarded)", "Owner's draw", "No", "Owner taxed on full net profit (Schedule C for US owners); draw itself is not income"],
             ["Partnership (multi-member)", "Distributions; guaranteed payments for services", "Guaranteed payments yes; distributions no", "Each member taxed on K-1 share - see " + L("k1", "US LLC K-1 for Indian members")],
             ["S corporation (election)", "W-2 salary (reasonable compensation) plus distributions", "Salary yes", "Payroll taxes on salary; distributions generally not subject to SE tax"],
             ["C corporation (election)", "W-2 salary and dividends", "Salary yes; dividends no", "Corporate tax, then tax on dividends; 30% withholding on dividends to foreign shareholders unless a treaty reduces it"]])
         + ul("<strong>Profit, not withdrawals:</strong> for pass-through LLCs, taking less out does not reduce the owner's taxable income; taking more out does not increase it.",
              "<strong>Without taxes?</strong> There is no tax-free owner pay; the choice changes which tax applies (self-employment, payroll, corporate, dividend), not whether profit is taxed.",
              "<strong>Book it correctly:</strong> draws and distributions go to equity accounts, not expenses - see " + L("coa", "chart of accounts for an LLC") + ".")),
        ("/ Indian and other non-US owners", "Points that change the answer.",
         ul("<strong>No US self-employment tax for nonresident aliens</strong> in general (IRS Publication 519); whether the LLC's profit is taxed in the US at all depends on whether it has income effectively connected with a US trade or business - see " + L("smllc", "single-member LLC filing requirements") + ".",
            "<strong>No S corporation:</strong> an S corporation cannot have a nonresident alien shareholder, so Indian-resident owners choose between disregarded / partnership treatment and a C corporation election - see " + L("f8832", "Form 8832 election") + " and " + L("ccs", "C corp vs S corp for Indian founders") + ".",
            "<strong>Form 5472:</strong> contributions to and distributions from a foreign-owned single-member LLC are reportable transactions with the foreign owner - see " + L("f5472", "Form 5472 part by part") + ".",
            "<strong>India:</strong> a resident Indian owner reports the LLC income or distributions in the Indian return and claims credit for US tax where allowed; LLC interests are also foreign assets for Schedule FA.",
            "<strong>Salary from your own C corporation</strong> for work done from India raises payroll, withholding and permanent establishment questions - plan before paying.")
         + call_box("How to pay yourself from your LLC", ["Current tax classification and whether to change it", "Draws, distributions, guaranteed payments or payroll", "Self-employment and payroll tax for US owners", "Form 5472 and K-1 reporting for non-US owners", "Indian tax on LLC income and Schedule FA"],
                    "LLC formation documents, any IRS election letters, last tax return, bank statements showing owner transfers.")
         + sources("TaxAct, Gusto, OnPay, Bizee and UpCounsel guidance on LLC owner pay (owner draw not deductible and not the taxable amount; guaranteed payments deductible and subject to self-employment tax; S corporation reasonable compensation through payroll); IRS self-employment tax rate 15.3% (12.4% social security plus 2.9% Medicare); IRS Publication 519 (nonresident aliens and self-employment tax); IRC section 1361(b)(1)(C) (S corporation cannot have a nonresident alien shareholder); Instructions for Form 5472 (reportable transactions of foreign-owned disregarded entities).")),
    ],
    faqs=[
        ("How do I pay myself from a single-member LLC?", "Through an owner's draw - a transfer from the LLC account to yours. It is not deductible, and you are taxed on the LLC's net profit whether or not you draw it."),
        ("How do LLC partners pay themselves?", "Through distributions of their share of profit and, for services, guaranteed payments. Guaranteed payments are deductible to the LLC and taxable to the member."),
        ("Should my LLC pay me a salary?", "Only if it is taxed as an S or C corporation. An S corporation must pay working owners reasonable compensation through payroll before distributions."),
        ("Can I pay myself from my LLC without paying taxes?", "No. The choice of draw, salary or distribution changes which tax applies, not whether the profit is taxed."),
        ("I live in India and own a US LLC - how do I take money out?", "Usually as a draw or distribution, reported on Form 5472 for a single-member LLC. Nonresident aliens are generally not subject to US self-employment tax, S corporation status is not available, and the income is reported in India if you are resident there."),
        ("How do I start?", C),
    ],
    related=[(P["smllc"], "Single-member LLC filing requirements"), (P["f5472"], "Form 5472 part by part"), (P["ccs"], "C corp vs S corp for Indian founders"), (P["k1"], "US LLC K-1 for Indian members")],
    cta_h="Pay yourself the right way from your LLC",
    cta_b="CA Durgesh Chavda's team sets up draws, distributions or payroll and keeps the US and Indian reporting aligned.",
    keywords="how to pay yourself from an llc, how to pay yourself through an llc, how to pay yourself from an llc partnership, owners draw vs salary llc, llc guaranteed payments, s corp reasonable compensation, pay yourself from llc without taxes, indian owner us llc distribution, ca durgesh chavda",
    desc="How to pay yourself from an LLC 2026: owner's draw vs salary by tax classification, guaranteed payments, S corp reasonable compensation, C corp salary and dividends, and rules for Indian and non-US owners (no SE tax, no S corp, Form 5472).",
    howto={"name": "How to pay yourself from an LLC", "description": "Classify, choose, record, report.", "steps": [
        {"name": "Confirm tax classification", "text": "Check whether the LLC is disregarded, a partnership, or has elected S or C corporation treatment."},
        {"name": "Choose the method", "text": "Owner's draw for single-member, distributions and guaranteed payments for partnerships, payroll plus distributions for S or C corporations."},
        {"name": "Record it correctly", "text": "Book draws and distributions to equity and salary or guaranteed payments as expenses."},
        {"name": "Report it", "text": "Report profit on the right return, run payroll where needed, file Form 5472 for foreign-owned single-member LLCs and report in India if resident."}]},
)]

for p in PAGES:
    html = page(slug=p["slug"], title=p["title"], description=p["desc"], keywords=p["keywords"], hero_kicker=p["kicker"],
                hero_title_html=f'{p["title"]}, <em>{p["em"]}</em>', hero_lead=p["lead"], sections=p["sections"], faqs=p["faqs"],
                related=[(h, "Related", t) for h, t in p["related"]], cta_headline=p["cta_h"], cta_body=p["cta_b"], howto=p["howto"])
    write_page(p["slug"], html)
print("Batch ZB6 complete")
