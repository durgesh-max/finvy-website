# -*- coding: utf-8 -*-
"""Batch QF (30 Nov 2026): Income tax for cooperative housing societies in India - surplus from members' contributions (maintenance,
sinking fund, repair fund and similar charges collected from members) is not income under the principle of mutuality (tribunal
rulings, e.g. ITAT Mumbai on surplus from member contributions); income from outsiders is not covered by mutuality and is taxable -
rent from third parties such as mobile tower or hoarding licences, and interest on bank deposits; non-occupancy and transfer charges
are frequent disputes and depend on limits and facts; deduction for cooperative societies (old section 80P) - interest from
investments with other cooperative societies, including cooperative banks, has generally been allowed by tribunals (distinguishing the
Supreme Court in Totgar's), though a contrary view exists; a cooperative society may opt for the concessional 22% regime (old section
115BAD) but then loses deductions such as 80P; the society files ITR-5; since its accounts are audited under state cooperative law, the
return due date is generally 31 October (check extensions); TDS obligations on payments to contractors and professionals; GST on
maintenance charges above the per-member monthly limit and society turnover threshold (site GST pages); Income-tax Act, 2025 from 1
April 2026 - provisions continue under new section numbers.
Demand: sweep ac323 (30 Nov 2026), all 7 markets: 'housing society income tax return due date' (coverage 0.57), 'housing society
income tax'. HUF partition skipped - already covered on the HUF taxation page FAQ. No housing society income tax page on the site
(redevelopment page covers members' tax). Societies hire CAs for audit and returns. User steer 26 Nov 2026.
Facts (verified by web search 30 Nov 2026 - ITAT orders (Tahnee Heights CHS, Ashok Tower, Nagpur bench), Indian Kanoon decisions on
mutuality and 80P(2)(d), Supreme Court in The Citizens Cooperative Society (2017-18) on mutuality and 80P, Income Tax Department page on
section 80P, BCAS referencer on cooperative society taxation, TaxTMI, itatonline). 115BAD and 31 October due date stated from the
statute as widely published; GST limits not quoted; no prices or fees; no portal menu paths. advisory_lib.contact() is not used."""
import advisory_lib as A
from advisory_lib import ul, table, call_box, sources
from build_lib import page, write_page

A.UPDATED = "Last updated: 30 November 2026."
SLUG = "housing-society-income-tax-india-mutuality-maintenance-not-taxable-mobile-tower-rent-interest-80p-cooperative-bank-itr-5-due-date-31-october-2026"

C = ("WhatsApp +91 78018 87130 or email info@bharatquantumprospera.com with the society's audited accounts, the breakup of receipts "
     "(maintenance, sinking fund, non-occupancy and transfer charges, mobile tower or hoarding rent, interest and where deposited), "
     "past returns and any notice received. Or book a call directly.")
PAGES = [dict(
    slug=SLUG,
    title="Income Tax for Cooperative Housing Societies in India (2026): Mutuality, Maintenance vs Mobile Tower Rent and Interest, the 80P Deduction, ITR-5 and the 31 October Due Date",
    em="members' money is mutual - outsiders' money is taxable.",
    kicker="/ Cooperative housing societies, committee members and treasurers &middot; Society tax &middot; Updated 2026-11-30",
    lead=("<strong>Surplus from members' maintenance, sinking fund and similar contributions is not income for a cooperative housing society under the principle of mutuality. "
          "Income from outsiders - mobile tower or hoarding rent and interest on deposits - is taxable, though interest from investments with cooperative banks has generally been allowed as a deduction for cooperative societies. "
          "The society files ITR-5, and since its accounts are audited under cooperative law, the return is generally due by 31 October.</strong>"),
    sections=[
        ("/ What is taxable and what is not", "Receipts of a housing society.",
         table(["Receipt", "Position"], [
             ["Maintenance, sinking fund, repair fund from members", "Not income - mutuality"],
             ["Non-occupancy and transfer charges", "Frequently disputed - depends on limits and facts"],
             ["Mobile tower, hoarding or other third-party rent", "Taxable - outside mutuality"],
             ["Interest on deposits with cooperative banks", "Generally allowed as a deduction for cooperative societies (contrary view exists)"],
             ["Interest on deposits with other banks", "Generally taxable"],
             ["Concessional 22% regime", "Available to cooperative societies, but deductions such as 80P are then lost"]])
         + ul("<strong>Return and due date:</strong> ITR-5; accounts are audited under state cooperative law, so the due date is generally 31 October - check any extension.",
              "<strong>Law in force:</strong> from 1 April 2026 the Income-tax Act, 2025 applies; these provisions continue under new section numbers.")),
        ("/ Practical points", "For committees and treasurers.",
         ul("<strong>Separate the receipts:</strong> book member contributions and third-party income separately so mutuality and taxable income are clear.",
            "<strong>Mobile tower agreements:</strong> rent is taxable; check TDS deducted by the telecom company in Form 26AS / AIS and claim credit.",
            "<strong>Where to deposit:</strong> interest from cooperative banks may qualify for deduction; other bank interest is generally taxable - weigh safety first.",
            "<strong>TDS as payer:</strong> deduct TDS on payments to contractors, repair agencies and professionals above the thresholds.",
            "<strong>GST:</strong> maintenance charges can attract GST above per-member and turnover limits - see the GST pages.",
            "<strong>Redevelopment:</strong> members' hardship compensation and rent from the builder are taxed in members' hands - see the redevelopment page.")
         + call_box("Housing society tax help", ["Receipts classification",
                                                 "ITR-5 filing by the due date",
                                                 "80P deduction review",
                                                 "TDS compliance as payer",
                                                 "Notice and assessment support"],
                    "Audited accounts, receipt breakup, past returns, notices.")
         + sources("Income-tax Act, 1961 and Income-tax Act, 2025; ITAT orders (Tahnee Heights CHS, Ashok Tower, Nagpur bench); Supreme Court in The Citizens Cooperative Society; Income Tax Department page on deductions for cooperative societies; BCAS referencer; TaxTMI and itatonline; site redevelopment, GST on rent and TDS pages.")),
    ],
    faqs=[("Is a housing society's maintenance income taxable?", "No. Surplus from members' maintenance, sinking fund and similar contributions is not income under the principle of mutuality."),
          ("Is mobile tower rent received by a housing society taxable?", "Yes. Rent from outsiders such as telecom companies or hoarding agencies is outside mutuality and taxable. Claim credit for any TDS deducted."),
          ("Is interest earned by a housing society taxable?", "Interest from investments with cooperative banks has generally been allowed as a deduction for cooperative societies, though a contrary view exists. Interest from other banks is generally taxable."),
          ("What is the income tax return due date for a housing society?", "A housing society files ITR-5. As its accounts are audited under cooperative law, the due date is generally 31 October - check any extension."),
          ("Should a housing society opt for the 22% regime?", "Usually not if it relies on the cooperative society deduction, because opting for the concessional regime gives up that deduction. Compare both."),
          ("What should I send to start?", "WhatsApp +91 78018 87130 or email info@bharatquantumprospera.com with audited accounts, receipt breakup, past returns and any notice. Or book a call directly.")],
    related=[("income-tax-on-housing-society-redevelopment-india-hardship-corpus-compensation-rent-from-builder-new-flat-capital-gains-section-54-2026.html", "Tax on society redevelopment"),
             ("gst-on-rent-residential-commercial-property-reverse-charge-18-percent-registered-tenant-landlord-2026.html", "GST on rent"),
             ("ngo-trust-audit-india-form-10b-10bb-applicability-5-crore-foreign-contribution-due-date-itr-7-85-percent-application-form-10-9a-2026.html", "NGO and trust audit"),
             ("tds-rate-chart-fy-2026-27-section-393-income-tax-act-2025-old-sections-194c-194j-194i-thresholds.html", "TDS rate chart")],
    cta_h="Treasurer or committee member of a society?", cta_b=C,
    keywords="housing society income tax, housing society income tax return due date, cooperative housing society mutuality, maintenance charges taxable society, mobile tower rent housing society tax, 80p deduction housing society, interest from cooperative bank 80p, itr-5 housing society, 115bad cooperative society, society non-occupancy charges tax",
    desc="Income tax for cooperative housing societies: members' maintenance and sinking fund not taxable under mutuality; mobile tower rent and bank interest taxable; cooperative bank interest generally deductible under the cooperative society deduction; 22% regime loses it; ITR-5 due 31 October.",
    howto={"name": "How a housing society handles income tax", "description": "Classify, deduct, file, comply.", "steps": [
        {"name": "Classify receipts", "text": "Member contributions (mutual) vs third-party income (taxable)."},
        {"name": "Apply deductions", "text": "Check the cooperative society deduction on eligible interest; avoid the 22% regime if relying on it."},
        {"name": "File ITR-5", "text": "File by the due date - generally 31 October after the cooperative audit."},
        {"name": "Comply as payer", "text": "Deduct TDS on contractor and professional payments; check GST on maintenance."}]})]

for p in PAGES:
    html = page(slug=p["slug"], title=p["title"], description=p["desc"], keywords=p["keywords"], hero_kicker=p["kicker"],
                hero_title_html=f'{p["title"]}, <em>{p["em"]}</em>', hero_lead=p["lead"], sections=p["sections"], faqs=p["faqs"],
                related=[(h, "Related", t) for h, t in p["related"]], cta_headline=p["cta_h"], cta_body=p["cta_b"], howto=p["howto"])
    write_page(p["slug"], html)
print("Batch QF complete")
