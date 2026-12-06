# -*- coding: utf-8 -*-
"""Batch YQ (6 Dec 2026): rental income not declared in ITR - demand sweep ac352 (6 Dec) found 'rental income not declared' and 'is it illegal
to not declare rental income' in all 7 markets; site had house property, NRI rent TDS and ITR-U pages but no 'I did not declare rent' page.
Facts (site pages + statute as commonly applied): rent is taxable under house property with a 30% standard deduction on net annual value and
interest on loan rules (site house property page); tenant TDS on rent appears in the annual information statement / Form 26AS (site rent TDS
pages); updated return up to 48 months from end of the assessment year with additional tax 25% / 50% / 60% / 70% by delay, not available after a
notice for that year (site ITR-U page, Finance Act 2025); revised / belated return to 31 December for the current year (site pages); penalty for
under-reporting is 50% of tax and for misreporting 200% (Income-tax Act penalty scheme carried into the 2025 Act; site reassessment pages) - new
section numbers NOT stated; NRI landlords - tenant TDS 31.2% and lower deduction (site pages). No fees."""
import advisory_lib as A
from advisory_lib import ul, table, call_box, sources
from build_lib import page, write_page

A.UPDATED = "Last updated: 6 December 2026."
SLUG = "rental-income-not-declared-in-itr-what-to-do-2026-ais-tenant-tds-notice-itr-u-updated-return-revised-return-penalty-under-reporting"

P = {
    "hp": "income-from-house-property-calculation-deductions-30-percent-home-loan-interest-new-regime-2026.html",
    "itru": "itr-u-updated-return-48-months-section-139-8a-india.html",
    "revised": "revised-itr-section-139-5-deadline-31-december-2026-india.html",
    "nri": "nri-rental-income-india-tenant-tds-31-2-percent-tan-form-144-2026.html",
    "notice": "best-ca-section-148-reassessment-notice-response.html",
}
def L(k, t):
    return f'<a href="{P[k]}">{t}</a>'

C = ("WhatsApp +91 78018 87130 or email info@bharatquantumprospera.com with the years involved, the rent received each year, whether the tenant "
     "deducted TDS, and any notice or message from the tax department. Or book a call directly.")
PAGES = [dict(
    slug=SLUG,
    title="Rental Income Not Declared in Your ITR (2026): Will It Be Caught, Fixing It With a Revised or Updated Return, and What Happens After a Notice",
    em="fix it before the department asks - the cost of correcting voluntarily is far lower than after a notice.",
    kicker="/ Landlords, NRIs with property in India, families with a second home on rent &middot; Income tax &middot; Updated 2026-12-06",
    lead=("<strong>Rent from a house, flat, shop or office is taxable in India under income from house property, after a 30% standard deduction and allowed loan interest - leaving it out of your return is under-reporting. "
          "It is often visible to the department already: tenants who deduct TDS on rent report it, and it shows in your annual information statement. "
          "For the current year you can still revise the return by 31 December; for earlier years an updated return (ITR-U) is allowed up to 48 months from the end of the assessment year, with additional tax of 25% to 70% depending on the delay - but not once a notice has been issued for that year. "
          "After a notice, penalties for under-reporting (50% of the tax) or misreporting (200%) can apply, so acting first matters.</strong>"),
    sections=[
        ("/ Your options, in order of cost", "As commonly applied.",
         table(["Situation", "What to do"], [
             ["Current year, return already filed", "Revise the return by 31 December"],
             ["Earlier years, no notice yet", "File an updated return (ITR-U) within 48 months"],
             ["Additional tax on ITR-U", "25%, 50%, 60% or 70% of tax and interest, rising with delay"],
             ["Tenant deducted TDS you did not claim", "Declaring the rent also lets you claim that TDS"],
             ["Notice already received", "Reply with the correct figures; ITR-U is no longer available for that year"],
             ["Penalty after assessment", "Under-reporting 50% of tax; misreporting 200%"]])
         + ul("<strong>How rent is taxed:</strong> see " + L("hp", "income from house property") + ".",
              "<strong>Updated return details:</strong> see " + L("itru", "ITR-U updated return") + ".",
              "<strong>Revising this year's return:</strong> see " + L("revised", "revised return by 31 December") + ".")),
        ("/ Fixing it properly", "Practical steps.",
         ul("<strong>List the years and the rent:</strong> agreements, bank credits and any TDS certificates.",
            "<strong>Check your annual information statement:</strong> see what the department already sees.",
            "<strong>Compute tax correctly:</strong> 30% standard deduction, municipal taxes paid and loan interest within limits.",
            "<strong>Pay tax, interest and any additional tax:</strong> before filing the revised or updated return.",
            "<strong>NRI landlords:</strong> tenant TDS and lower deduction - see " + L("nri", "NRI rental income and tenant TDS") + ".",
            "<strong>Received a notice?</strong> respond in time - see " + L("notice", "reassessment notice help") + ".")
         + call_box("undeclared rent", ["Year-by-year rent and tax computation",
                                        "Revised and updated returns",
                                        "AIS mismatch and notice replies",
                                        "Penalty and interest exposure review",
                                        "NRI landlord TDS and refunds"],
                    "Years, rent, TDS, any notice.")
         + sources("Income-tax Act 2025 (house property, updated return, penalty for under-reporting and misreporting); Finance Act 2025 (48-month updated return); site guides on house property, ITR-U, revised returns and rent TDS.")),
    ],
    faqs=[("Is it illegal not to declare rental income in India?", "Rent is taxable, so leaving it out is under-reporting of income, which can bring tax, interest and penalties."),
          ("Will the tax department know about my rent?", "Often yes - tenants who deduct TDS on rent report it, and it appears in your annual information statement."),
          ("How do I declare rent I missed last year?", "File an updated return (ITR-U) within 48 months from the end of the assessment year, paying tax, interest and additional tax of 25% to 70%."),
          ("Can I still fix this year's return?", "Yes - revise the return by 31 December of the assessment year."),
          ("What if I have already received a notice?", "Reply with correct figures; an updated return is not allowed for that year once a notice is issued, and penalties may follow."),
          ("What should I send to start?", "WhatsApp +91 78018 87130 or email info@bharatquantumprospera.com with the years and rent received. Or book a call directly.")],
    related=[(P["hp"], "Income from house property"),
             (P["itru"], "ITR-U updated return"),
             (P["revised"], "Revised return by 31 December"),
             (P["nri"], "NRI rental income and tenant TDS")],
    cta_h="Forgot to declare rent?", cta_b=C,
    keywords="rental income not declared, rental income not declared in itr, is it illegal to not declare rental income, undisclosed rental income india, rent not shown in itr, itr-u for rental income, rental income ais mismatch, rent tds not claimed, penalty for not declaring rental income, house property income missed",
    desc="Rental income not declared in your ITR (2026): rent is taxable under house property and often visible via tenant TDS in AIS; revise this year's return by 31 December or file ITR-U within 48 months (additional tax 25% to 70%); after a notice, penalties of 50% or 200% of tax can apply.",
    howto={"name": "How to correct undeclared rental income", "description": "List, check, compute, pay, file.", "steps": [
        {"name": "List", "text": "List each year's rent with agreements and bank credits."},
        {"name": "Check", "text": "Check the annual information statement for reported rent and TDS."},
        {"name": "Compute", "text": "Compute tax with the 30% standard deduction and allowed interest."},
        {"name": "Pay", "text": "Pay tax, interest and any additional tax."},
        {"name": "File", "text": "File a revised return for this year or an updated return for earlier years."}]})]

for p in PAGES:
    html = page(slug=p["slug"], title=p["title"], description=p["desc"], keywords=p["keywords"], hero_kicker=p["kicker"],
                hero_title_html=f'{p["title"]}, <em>{p["em"]}</em>', hero_lead=p["lead"], sections=p["sections"], faqs=p["faqs"],
                related=[(h, "Related", t) for h, t in p["related"]], cta_headline=p["cta_h"], cta_body=p["cta_b"], howto=p["howto"])
    write_page(p["slug"], html)
print("Batch YQ complete")
