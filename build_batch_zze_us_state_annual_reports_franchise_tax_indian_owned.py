# -*- coding: utf-8 -*-
"""Batch ZZE (7 Dec 2026): US state annual reports and franchise taxes for Indian-owned LLCs and corporations - priority sweep ac380 (7 Dec) found
'delaware annual franchise tax report due date', 'texas franchise tax single member llc', 'texas llc franchise tax due date', 'wyoming annual report
llc', 'annual report us llc' in all 7 markets; site covers formation by state and Delaware franchise tax calculation, not the yearly state
compliance calendar across states (user priority: US incorporation / taxation).
Verified (2+ sources): Delaware corporations file the annual report and franchise tax by 1 March; Delaware LLCs pay annual tax by 1 June (Delaware
Division of Corporations practice per Delaware Inc, LegalZoom, Nolo; site Delaware page); Texas franchise tax reports are due 15 May (next business
day if a weekend or holiday), the no tax due threshold is USD 2.65 million of annualised total revenue for the 2026 and 2027 report years
(USD 2.47 million for 2025), entities under the threshold still file a Public Information Report or Ownership Information Report, and the No Tax
Due Report was discontinued from 2024 (Texas Comptroller pages; Xero guide; BPM); Wyoming LLC annual report due by the first day of the anniversary
month - stated generally; California taxes LLCs registered or doing business there - stated generally without amounts. Filing fee amounts NOT
stated (no fees rule). No fees."""
import advisory_lib as A
from advisory_lib import ul, table, call_box, sources
from build_lib import page, write_page

A.UPDATED = "Last updated: 7 December 2026."
SLUG = "us-state-annual-reports-and-franchise-tax-for-indian-owned-llcs-and-corporations-2026-delaware-wyoming-texas-2-65-million-california-deadlines"

P = {
    "de": "delaware-franchise-tax-calculator.html",
    "tx": "us-incorporation-in-texas.html",
    "wy": "us-incorporation-in-wyoming.html",
    "dewy": "delaware-vs-wyoming.html",
    "books": "us-bookkeeping-accounting-tax-compliance-for-indian-founders-2026-us-llc-c-corp-form-1120-5472-delaware-franchise-tax-quickbooks-month-end.html",
    "close": "close-us-llc-or-c-corp-from-india-2026-delaware-certificate-of-cancellation-dissolution-final-return-form-5472-close-ein-irs-odi-closure.html",
    "ussales": "us-sales-tax-nexus-for-indian-saas-and-d2c-sellers-2026-wayfair-economic-nexus-100000-thresholds-saas-taxable-states-marketplace-registration.html",
}
def L(k, t):
    return f'<a href="{P[k]}">{t}</a>'

C = ("WhatsApp +91 78018 87130 or email info@bharatquantumprospera.com with your entity type, state of formation, formation date, other states where "
     "you operate or have employees, annual revenue band and which state filings you have made. Or book a call directly.")
PAGES = [dict(
    slug=SLUG,
    title="US State Annual Reports and Franchise Tax for Indian-Owned LLCs and Corporations (2026): Delaware 1 March / 1 June, Texas 15 May and the USD 2.65 Million Threshold, Wyoming, California",
    em="the IRS is only half of US compliance - each state has its own report and tax calendar.",
    kicker="/ Indian founders with a Delaware, Wyoming, Texas or California company &middot; US state compliance &middot; Updated 2026-12-07",
    lead=("<strong>Besides federal returns to the IRS, every US company owes its state of formation - and any state where it is registered to do business - an annual report or franchise tax filing. "
          "Delaware corporations file the annual report and franchise tax by 1 March, and Delaware LLCs pay annual tax by 1 June. "
          "Texas franchise tax reports are due on 15 May; for the 2026 and 2027 report years an entity with annualised total revenue at or below USD 2.65 million owes no franchise tax but must still file a Public Information Report or Ownership Information Report. "
          "Wyoming LLCs file an annual report by the first day of their anniversary month, and California taxes LLCs registered or doing business there. "
          "Missed state filings lead to penalties and loss of good standing, so CA Durgesh Chavda's team tracks the state calendar alongside the US books and IRS filings.</strong>"),
    sections=[
        ("/ State calendar at a glance", "As commonly applied.",
         table(["State / entity", "What is filed", "When"], [
             ["Delaware corporation", "Annual report and franchise tax", "By 1 March"],
             ["Delaware LLC", "Annual tax", "By 1 June"],
             ["Texas (most entities)", "Franchise tax report; Public Information or Ownership Information Report", "By 15 May (next business day if weekend / holiday)"],
             ["Texas no tax due threshold", "USD 2.65 million annualised total revenue (2026 and 2027 report years)", "Under it: no tax, but the information report is still due"],
             ["Wyoming LLC", "Annual report", "By the first day of the anniversary month"],
             ["California", "Annual LLC tax and filings for LLCs registered or doing business there", "Per California rules"],
             ["Other states where you are registered", "Their own annual reports and taxes", "Per each state"]])
         + ul("<strong>Delaware franchise tax:</strong> see the " + L("de", "Delaware franchise tax calculator") + ".",
              "<strong>Choosing a state:</strong> see " + L("dewy", "Delaware vs Wyoming") + ", " + L("tx", "Texas") + " and " + L("wy", "Wyoming") + " guides.",
              "<strong>Sales tax is separate:</strong> see " + L("ussales", "US sales tax nexus") + ".")),
        ("/ Staying in good standing", "Practical points.",
         ul("<strong>Registered agent:</strong> keep a registered agent in each state - state notices go there.",
            "<strong>Foreign qualification:</strong> operating in another state (employees, office) can require registering there too.",
            "<strong>Good standing:</strong> missed reports lead to penalties and loss of good standing, which blocks bank and investor checks.",
            "<strong>Revenue figures:</strong> Texas uses total revenue of the whole business, not just Texas sales.",
            "<strong>Federal side:</strong> state filings sit alongside Form 5472 / 1120 - see " + L("books", "US bookkeeping and tax compliance") + ".",
            "<strong>Closing instead?</strong> see " + L("close", "close a US LLC or C-corp from India") + ".")
         + call_box("US state compliance", ["State filing calendar for your entity",
                                           "Delaware annual report and franchise tax",
                                           "Texas franchise and information reports",
                                           "Wyoming and California filings",
                                           "Good standing restoration"],
                    "Entity, states, revenue band, filings made.")
         + sources("Texas Comptroller franchise tax pages (2026 report year, filing requirements, No Tax Due Report discontinued from 2024); Delaware Division of Corporations deadlines as summarised by Delaware Inc, LegalZoom and Nolo; Xero and BPM Texas franchise tax guides; site guides on Delaware, Texas and Wyoming incorporation.")),
    ],
    faqs=[("When is the Delaware franchise tax due?", "Delaware corporations file the annual report and franchise tax by 1 March; Delaware LLCs pay annual tax by 1 June."),
          ("Does a small Texas LLC owned from India pay franchise tax?", "Not if annualised total revenue is at or below USD 2.65 million for the 2026 and 2027 report years, but it must still file a Public Information Report or Ownership Information Report by 15 May."),
          ("When is the Wyoming LLC annual report due?", "By the first day of the anniversary month of the LLC's formation."),
          ("What happens if I miss a state annual report?", "Penalties and loss of good standing follow, and prolonged non-filing can lead to the state revoking or dissolving the entity."),
          ("Is state compliance separate from IRS filings?", "Yes. State reports and taxes are filed with each state, separately from Form 5472 or Form 1120 with the IRS."),
          ("What should I send to start?", "WhatsApp +91 78018 87130 or email info@bharatquantumprospera.com with entity, states and revenue band. Or book a call directly.")],
    related=[(P["de"], "Delaware franchise tax calculator"),
             (P["books"], "US bookkeeping and tax compliance"),
             (P["tx"], "US incorporation in Texas"),
             (P["wy"], "US incorporation in Wyoming")],
    cta_h="Keeping your US company in good standing?", cta_b=C,
    keywords="delaware annual franchise tax report due date, delaware llc annual tax june 1, texas franchise tax single member llc, texas franchise tax no tax due threshold 2026, texas public information report llc, texas llc franchise tax due date, wyoming annual report llc, us llc annual report foreign owner, us state compliance indian founder, good standing us company",
    desc="US state annual reports and franchise tax for Indian-owned companies (2026): Delaware corporations 1 March, LLCs 1 June; Texas reports by 15 May with a USD 2.65 million no tax due threshold but information report still required; Wyoming by the anniversary month; California rules apply.",
    howto={"name": "How to keep US state filings current", "description": "Map, calendar, file, check.", "steps": [
        {"name": "Map", "text": "List the formation state and every state where the company is registered."},
        {"name": "Calendar", "text": "Set each state's annual report and tax due dates."},
        {"name": "File", "text": "File reports and pay taxes, including no-tax information reports where required."},
        {"name": "Check", "text": "Confirm good standing each year with the state records."}]})]

for p in PAGES:
    html = page(slug=p["slug"], title=p["title"], description=p["desc"], keywords=p["keywords"], hero_kicker=p["kicker"],
                hero_title_html=f'{p["title"]}, <em>{p["em"]}</em>', hero_lead=p["lead"], sections=p["sections"], faqs=p["faqs"],
                related=[(h, "Related", t) for h, t in p["related"]], cta_headline=p["cta_h"], cta_body=p["cta_b"], howto=p["howto"])
    write_page(p["slug"], html)
print("Batch ZZE complete")
