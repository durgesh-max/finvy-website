# -*- coding: utf-8 -*-
"""Batch TZ (1 Dec 2026): Master hub - one page linking every topic hub on the site, grouped by who is asking. No new facts: each row only
names the hub and what it covers (from hub titles). Covers individuals (salaried, retirement, capital gains, NRI, income-tax disputes, 2025
Act), businesses (professionals and presumptive tax, GST basics, GST disputes, private company checklist, ROC calendar, corporate actions, LLP,
business closure, labour, professional tax, startups), foreign companies (doing business in India, foreign-owned subsidiary calendar) and
calendars (FY 2026-27, November and December 2026). No fees; no amounts."""
import advisory_lib as A
from advisory_lib import ul, table, call_box, sources
from build_lib import page, write_page

A.UPDATED = "Last updated: 1 December 2026."
SLUG = "india-tax-and-compliance-guides-master-hub-2026-income-tax-gst-company-llp-nri-salaried-retirement-capital-gains-business-closure-labour"

P = {
    "sal": "salaried-employee-tax-hub-india-2026-form-130-tds-section-392-form-124-hra-home-loan-80c-80d-80e-80g-esop-employer-nps-new-vs-old-regime.html",
    "ret": "retirement-tax-hub-india-2026-gratuity-leave-encashment-vrs-pension-pf-withdrawal-superannuation-senior-citizen-75-no-itr.html",
    "cg": "capital-gains-tax-hub-india-2026-ltcg-12-5-percent-stcg-property-section-54-now-82-54ec-now-85-mutual-funds-losses-nri.html",
    "nri": "nri-taxation-india-complete-guide.html",
    "itd": "income-tax-notices-and-disputes-hub-india-2026-scrutiny-reassessment-148a-search-survey-rectification-revision-penalty-appeal-itat.html",
    "ita": "income-tax-act-2025-guides-hub-what-changed-old-vs-new-sections-tds-393-itr-u-263-faceless-273-appeals-356-357-362-interest-423-2026.html",
    "biz": "business-owner-professional-tax-hub-india-2026-presumptive-44ad-44ada-44ae-books-44aa-tax-audit-form-26-doctors-lawyers-shop-owners.html",
    "gst": "gst-hub-small-business-india-2026-registration-composition-1-5-crore-rates-returns-gstr-1-3b-itc-17-5-e-invoice-cancellation-notices.html",
    "gstl": "gst-notices-and-litigation-hub-india-2026-drc-01c-asmt-10-audit-summons-74a-drc-07-128a-appeal-apl-01-gstat-stage-by-stage-guide.html",
    "pvt": "private-limited-company-annual-compliance-checklist-india-2026-aoc-4-mgt-7-dir-3-kyc-adt-1-dpt-3-msme-1-board-meetings-agm.html",
    "roc": "roc-compliance-private-limited-company-llp-2026-27-calendar-due-dates-forms-late-fees.html",
    "corp": "company-corporate-actions-hub-india-2026-share-capital-sh-7-allotment-pas-3-share-transfer-directors-name-change-registered-office-conversion.html",
    "llp": "llp-compliance-hub-india-2026-form-11-30-may-form-8-30-october-form-4-partner-change-form-3-agreement-conversion-closure-form-24.html",
    "close": "business-closure-hub-india-2026-close-company-stk-2-llp-form-24-partnership-dissolution-sole-proprietorship-dormant-gst-cancellation.html",
    "lab": "employer-labour-compliance-india-2026-hub-labour-codes-posh-contract-labour-factory-maternity-gig-layoff-full-and-final-payroll.html",
    "pt": "professional-tax-state-wise-india-2026-slab-rates-maharashtra-karnataka-west-bengal-telangana-tamil-nadu-odisha-abolished-employer-guide.html",
    "start": "startup-india-complete-guide.html",
    "fc": "doing-business-in-india-2026-guide-for-foreign-companies-entity-tax-fdi-compliance-repatriation.html",
    "fos": "foreign-owned-indian-subsidiary-annual-compliance-calendar-fy-2026-27.html",
    "cal": "india-tax-compliance-calendar-fy-2026-27-complete.html",
    "nov": "november-2026-compliance-calendar-india-tax-gst-mca.html",
    "dec": "december-2026-compliance-calendar-india-tax-gst-mca-advance-tax-15-december-belated-itr-gstr-9-31-december-aoc-4-epfo-vishwas.html",
}
def L(k, t):
    return f'<a href="{P[k]}">{t}</a>'

C = ("WhatsApp +91 78018 87130 or email info@bharatquantumprospera.com with a line on what you need - a return, a notice, a company or "
     "GST filing, or advice before a decision. Or book a call directly.")
PAGES = [dict(
    slug=SLUG,
    title="India Tax and Compliance Guides: The Master Hub (2026) - Income Tax, GST, Companies, LLPs, NRIs, Salaried, Retirement, Capital Gains, Business, Closure and Labour",
    em="start here - pick who you are, then the hub for your question.",
    kicker="/ Individuals, NRIs, businesses, startups and foreign companies &middot; All topics &middot; Updated 2026-12-01",
    lead=("<strong>Bharat Quantum Prospera publishes hundreds of guides on Indian tax and compliance. "
          "This master page groups every topic hub by who is asking - individuals, NRIs, businesses and professionals, companies and LLPs, employers, startups and foreign companies - plus the compliance calendars, so you can reach the right guide in two clicks.</strong>"),
    sections=[
        ("/ Hubs by who you are", "Pick your starting point.",
         table(["You are", "Hub", "Covers"], [
             ["A salaried employee", L("sal", "Salaried employee tax"), "Form 130, Form 124, HRA, deductions, ESOPs"],
             ["Retiring or leaving a job", L("ret", "Retirement tax"), "Gratuity, leave encashment, VRS, pension, PF"],
             ["Selling property, shares or funds", L("cg", "Capital gains"), "LTCG, property exemptions, bonds, losses"],
             ["An NRI", L("nri", "NRI taxation"), "Residential status, TDS, DTAA, ITR"],
             ["Facing an income tax notice", L("itd", "Income tax disputes"), "Scrutiny to Tribunal, stage by stage"],
             ["Checking new section numbers", L("ita", "Income-tax Act 2025"), "Old vs new sections by task"],
             ["A professional or small business owner", L("biz", "Business and professional tax"), "44AD, 44ADA, books, audit"],
             ["Registered under GST", L("gst", "GST for small businesses") + " &middot; " + L("gstl", "GST disputes"), "Rates, returns, ITC, notices, appeals"],
             ["Running a private company", L("pvt", "Annual checklist") + " &middot; " + L("roc", "ROC calendar") + " &middot; " + L("corp", "Corporate actions"), "Filings, meetings, changes"],
             ["Running an LLP", L("llp", "LLP compliance"), "Form 11, Form 8, partner changes"],
             ["Closing a business", L("close", "Business closure"), "Strike-off, dissolution, GST cancellation"],
             ["An employer", L("lab", "Labour compliance") + " &middot; " + L("pt", "Professional tax"), "Labour codes, payroll, state taxes"],
             ["A startup founder", L("start", "Startup India guide"), "Recognition, funding, compliance"],
             ["A foreign company", L("fc", "Doing business in India") + " &middot; " + L("fos", "Subsidiary calendar"), "Entry, tax, FDI, compliance"]])
         + ul("<strong>Calendars:</strong> " + L("cal", "FY 2026-27 calendar") + " &middot; " + L("nov", "November 2026") + " &middot; " + L("dec", "December 2026") + ".")),
        ("/ How to use these guides", "Quick tips.",
         ul("<strong>Check the date:</strong> every guide shows when it was last updated.",
            "<strong>Old or new Act:</strong> years before 1 April 2026 often stay under the 1961 Act.",
            "<strong>Sources:</strong> each guide lists the statutes, notifications and sources it relies on.",
            "<strong>Deadlines first:</strong> if a notice or due date is close, start with the calendar or disputes hub.",
            "<strong>Your facts matter:</strong> guides explain rules; applying them to your case needs a review.",
            "<strong>Ask early:</strong> problems are cheaper to fix before a deadline than after it.")
         + call_box("any tax or compliance question", ["Income tax returns and notices",
                                                       "GST filings and disputes",
                                                       "Company and LLP compliance",
                                                       "NRI and foreign company matters",
                                                       "Planning before decisions"],
                    "A line on what you need and any deadline.")
         + sources("Bharat Quantum Prospera topic hubs and guides (each built from statute text, official material or two or more sources).")),
    ],
    faqs=[("Where should a salaried employee start?", "With the salaried employee tax hub, which links Form 130, Form 124, HRA and deduction guides."),
          ("Where do NRIs start?", "With the NRI taxation guide, then the capital gains hub for property or share sales."),
          ("I received an income tax notice - where do I look?", "The income tax notices and disputes hub maps each stage from notice to Tribunal."),
          ("Where is the GST guidance?", "The GST hub for small businesses covers basics; the GST disputes hub covers notices and appeals."),
          ("Is there a compliance calendar?", "Yes - the FY 2026-27 calendar plus monthly calendars for November and December 2026."),
          ("What should I send to start?", "WhatsApp +91 78018 87130 or email info@bharatquantumprospera.com with what you need. Or book a call directly.")],
    related=[(P["sal"], "Salaried employee tax hub"),
             (P["biz"], "Business and professional tax hub"),
             (P["gst"], "GST hub for small businesses"),
             (P["nri"], "NRI taxation guide")],
    cta_h="Not sure where to start?", cta_b=C,
    keywords="india tax guides, tax and compliance hub india, income tax guide india 2026, gst guide india, company compliance india, llp compliance, nri tax guide, salaried tax guide, capital gains guide, ca guides india",
    desc="India tax and compliance guides master hub: every topic hub in one place - salaried, retirement, capital gains, NRI, income-tax disputes, Income-tax Act 2025, business and professional tax, GST, companies, LLPs, closure, labour, startups, foreign companies and calendars.",
    howto={"name": "How to find the right guide", "description": "Who, hub, guide, act.", "steps": [
        {"name": "Pick who you are", "text": "Individual, NRI, business, company, employer or foreign company."},
        {"name": "Open the hub", "text": "Each hub groups the guides for that audience."},
        {"name": "Read the guide", "text": "Check the update date and sources."},
        {"name": "Act", "text": "Use the calendar for deadlines; get your facts reviewed."}]})]

for p in PAGES:
    html = page(slug=p["slug"], title=p["title"], description=p["desc"], keywords=p["keywords"], hero_kicker=p["kicker"],
                hero_title_html=f'{p["title"]}, <em>{p["em"]}</em>', hero_lead=p["lead"], sections=p["sections"], faqs=p["faqs"],
                related=[(h, "Related", t) for h, t in p["related"]], cta_headline=p["cta_h"], cta_body=p["cta_b"], howto=p["howto"])
    write_page(p["slug"], html)
print("Batch TZ complete")
