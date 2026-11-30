# -*- coding: utf-8 -*-
"""Batch QM (30 Nov 2026): Tax deduction for gratuity and leave encashment provisions in India - accounting standards (AS 15 / Ind AS 19)
require employers to provide for gratuity and leave encashment on an actuarial basis, but for income tax a provision for gratuity is not
deductible except a provision for contribution to an approved gratuity fund or for gratuity that has become payable during the year (old
section 40A(7)); contributions to an approved gratuity fund are allowed only when actually paid (old section 43B), with payment by the
return due date counting for the year; leave encashment is allowed only on actual payment (old section 43B(f), inserted by the Finance
Act 2001), upheld by the Supreme Court in Union of India v. Exide Industries (24 April 2020), which treated it as a timing condition on
the deduction; the unpaid provision is added back and allowed in the year of payment - creating a deferred tax asset in the books; tax
audit reports these items; funding gratuity through an approved fund (for example a group gratuity scheme with an insurer) allows
deduction on contribution; Income-tax Act, 2025 from 1 April 2026 - provisions continue under new section numbers.
Demand: sweep ac326 (30 Nov 2026), all 7 markets: 'gratuity provision disallowed under which section' (0.50), 'gratuity provision',
'gratuity provision applicability / calculation / entry' (0.33). Form 24Q skipped - TDS return filing (Forms 138 / 140 / 144) page
already exists. Site has gratuity calculator and employee benefits pages, but no page on tax deduction of employee benefit provisions.
Companies and auditors need this. User steer 26 Nov 2026.
Facts (verified by web search 30 Nov 2026 - itatonline on Union of India v. Exide Industries (Supreme Court 2020), Mondaq on the
judgment, TaxTMI, Taxguru, ITAT order, Indian Kanoon; section 40A(7) text summarised from the statute). No prices or fees; no portal
menu paths. advisory_lib.contact() is not used."""
import advisory_lib as A
from advisory_lib import ul, table, call_box, sources
from build_lib import page, write_page

A.UPDATED = "Last updated: 30 November 2026."
SLUG = "gratuity-provision-disallowed-under-which-section-40a-7-43b-leave-encashment-provision-43b-f-exide-supreme-court-approved-gratuity-fund-2026"

C = ("WhatsApp +91 78018 87130 or email info@bharatquantumprospera.com with the actuarial valuation report, the gratuity and leave "
     "encashment provisions in your books, actual payments made during the year, whether you have an approved gratuity fund or group "
     "gratuity scheme, and last year's tax computation. Or book a call directly.")
PAGES = [dict(
    slug=SLUG,
    title="Gratuity Provision Disallowed Under Which Section? (2026): Section 40A(7), 43B on Actual Payment, Leave Encashment and the Exide Supreme Court Ruling",
    em="booked in the accounts, deducted only when paid or funded.",
    kicker="/ Companies, LLPs, firms, CFOs and auditors &middot; Employee benefit provisions &middot; Updated 2026-11-30",
    lead=("<strong>Accounting standards require employers to provide for gratuity and leave encashment on an actuarial basis, but income tax allows them later. "
          "A provision for gratuity is not deductible except a provision for contribution to an approved gratuity fund or for gratuity that has become payable (old section 40A(7)), and fund contributions are allowed only when actually paid. "
          "Leave encashment is deductible only on actual payment (old section 43B(f)) - a rule the Supreme Court upheld in Exide Industries in 2020.</strong>"),
    sections=[
        ("/ How each item is treated", "Books vs tax.",
         table(["Item", "Tax treatment"], [
             ["Provision for gratuity (unfunded)", "Not deductible - added back (old section 40A(7))"],
             ["Gratuity actually paid to employees", "Deductible when paid"],
             ["Contribution to an approved gratuity fund", "Deductible when actually paid (old section 43B), payment by the return due date counts"],
             ["Provision for leave encashment", "Not deductible until paid (old section 43B(f))"],
             ["Leave encashment actually paid", "Deductible in the year of payment"],
             ["Deferred tax", "Timing difference - deferred tax asset in the books"]])
         + ul("<strong>Supreme Court (2020):</strong> in Union of India v. Exide Industries the court upheld the payment-basis rule for leave encashment as a condition on the timing of the deduction, not a denial of it.",
              "<strong>Law in force:</strong> from 1 April 2026 the Income-tax Act, 2025 applies; these provisions continue under new section numbers.")),
        ("/ Practical points", "For finance teams and auditors.",
         ul("<strong>Fund the gratuity:</strong> an approved gratuity fund or group gratuity scheme lets contributions be deducted when paid, instead of waiting for employee exits.",
            "<strong>Track payments:</strong> keep a schedule of provisions, payments and add-backs year by year so deductions are claimed when paid.",
            "<strong>Due date payments:</strong> fund contributions paid after the year end but by the return due date can be allowed for the year.",
            "<strong>Tax audit:</strong> the tax audit report discloses these items - reconcile with the actuarial report and books.",
            "<strong>Deferred tax:</strong> recognise the deferred tax asset on the timing difference under the applicable accounting standard.",
            "<strong>Labour codes:</strong> the wage definition under the labour codes can change gratuity and leave liabilities - see the gratuity calculator page.")
         + call_box("Employee benefit tax help", ["Add-back and payment schedules",
                                                 "Approved fund and group scheme review",
                                                 "Deferred tax computation",
                                                 "Tax audit reporting",
                                                 "Labour code impact review"],
                    "Actuarial report, provisions, payments, fund details, last computation.")
         + sources("Income-tax Act, 1961 and Income-tax Act, 2025; Supreme Court in Union of India v. Exide Industries Ltd (24 April 2020); itatonline, Mondaq, TaxTMI and Taxguru analyses; AS 15 / Ind AS 19; site gratuity calculator, employee benefits payroll and tax audit pages.")),
    ],
    faqs=[("Gratuity provision is disallowed under which section?", "Old section 40A(7): a provision for gratuity is not deductible except a provision for contribution to an approved gratuity fund or for gratuity that has become payable during the year."),
          ("When is contribution to a gratuity fund deductible?", "When actually paid to an approved gratuity fund - payment by the return due date counts for that year (old section 43B)."),
          ("Is provision for leave encashment deductible?", "No. Leave encashment is deductible only when actually paid (old section 43B(f)), upheld by the Supreme Court in Exide Industries (2020)."),
          ("Does disallowance of these provisions create deferred tax?", "Yes. The provision booked now and deducted later creates a timing difference and usually a deferred tax asset."),
          ("How can a company get earlier deduction for gratuity?", "By funding gratuity through an approved gratuity fund or group gratuity scheme, so contributions are deducted when paid."),
          ("What should I send to start?", "WhatsApp +91 78018 87130 or email info@bharatquantumprospera.com with the actuarial report, provisions, payments, fund details and last year's computation. Or book a call directly.")],
    related=[("gratuity-calculator-new-labour-codes-2026.html", "Gratuity calculator under the labour codes"),
             ("foreign-company-india-subsidiary-employee-benefits-payroll-epf-esic-gratuity-2026.html", "Employee benefits and payroll"),
             ("form-3ca-3cb-3cd-tax-audit-india-2026-checklist.html", "Tax audit checklist"),
             ("is-epf-interest-taxable-india-contribution-above-2-5-lakh-rule-9d-taxable-account-interest-after-leaving-job-withdrawal-before-5-years-2026.html", "Is EPF interest taxable")],
    cta_h="Gratuity or leave provisions in your books?", cta_b=C,
    keywords="gratuity provision disallowed under which section, section 40a(7), gratuity provision tax deduction, approved gratuity fund deduction, 43b gratuity, leave encashment provision 43b(f), exide supreme court leave encashment, gratuity provision deferred tax, group gratuity scheme tax, gratuity provision tax audit",
    desc="Gratuity provision disallowed under section 40A(7) except approved-fund contributions or gratuity payable; fund contributions and leave encashment deductible only on actual payment (43B, 43B(f) upheld in Exide, 2020); deferred tax; funding through an approved gratuity fund.",
    howto={"name": "How to treat gratuity and leave provisions for tax", "description": "Add back, track, fund, report.", "steps": [
        {"name": "Add back provisions", "text": "Disallow unfunded gratuity and unpaid leave encashment provisions."},
        {"name": "Claim on payment", "text": "Deduct gratuity and leave encashment when actually paid."},
        {"name": "Consider funding", "text": "Contribute to an approved gratuity fund for deduction on payment."},
        {"name": "Report and record", "text": "Disclose in the tax audit and recognise deferred tax."}]})]

for p in PAGES:
    html = page(slug=p["slug"], title=p["title"], description=p["desc"], keywords=p["keywords"], hero_kicker=p["kicker"],
                hero_title_html=f'{p["title"]}, <em>{p["em"]}</em>', hero_lead=p["lead"], sections=p["sections"], faqs=p["faqs"],
                related=[(h, "Related", t) for h, t in p["related"]], cta_headline=p["cta_h"], cta_body=p["cta_b"], howto=p["howto"])
    write_page(p["slug"], html)
print("Batch QM complete")
