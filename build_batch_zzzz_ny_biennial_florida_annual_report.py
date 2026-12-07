# -*- coding: utf-8 -*-
"""Batch ZZZZ (8 Dec 2026): New York LLC Biennial Statement and Florida LLC annual report for Indian-owned LLCs - when they are due, how to file,
what happens if missed - priority sweep ac403 (8 Dec) found 'new york llc annual report requirements', 'new york llc annual report due date',
'florida llc annual report' in all 7 markets (coverage 0.50-0.57); site annual-reports page covers Delaware, Wyoming, Texas, California but not New
York or Florida (user priority: US incorporation, US accounting).
Verified / sourced: New York Department of State 'Biennial Statements - Business Corporations and Limited Liability Companies' - LLCs file a
Biennial Statement every two years; the filing period is the calendar month in which the original Articles of Organization (or Application for
Authority) were filed; an entity that fails to file is shown as past due in DOS records; late statements can still be filed online; filing early
means refiling in the correct month (LegalZoom, Nolo, LLC University). Good-standing consequences disputed - not stated. Florida Sunbiz annual
report page - reports are due every year between 1 January and 1 May; filing after 1 May attracts a late fee; reports must be filed by the third
Friday of September to avoid administrative dissolution; dissolved entities may be reinstated; first report due in the year after formation
(Sunbiz; Upcounsel; ZenBusiness). No filing fee or late fee amounts stated."""
import advisory_lib as A
from advisory_lib import ul, table, call_box, sources
from build_lib import page, write_page

A.UPDATED = "Last updated: 8 December 2026."
SLUG = "new-york-llc-biennial-statement-and-florida-llc-annual-report-2026-due-dates-formation-month-1-january-1-may-third-friday-september-indian-owned-llc"

P = {
    "annual": "us-state-annual-reports-and-franchise-tax-for-indian-owned-llcs-and-corporations-2026-delaware-wyoming-texas-2-65-million-california-deadlines.html",
    "nypub": "new-york-llc-publication-requirement-2026-120-days-two-newspapers-six-weeks-certificate-of-publication-suspension-foreign-llc-indian-founders.html",
    "ny": "us-incorporation-in-new-york.html",
    "reinstate": "reinstate-administratively-dissolved-us-llc-from-india-2026-wyoming-reinstatement-2-years-delaware-certificate-of-revival-cancelled-void-corporation-section-312.html",
    "gs": "delaware-certificate-of-good-standing-and-change-registered-agent-from-india-2026-short-long-form-order-online-processing-franchise-tax-llc-corporation.html",
    "books": "us-bookkeeping-accounting-tax-compliance-for-indian-founders-2026-us-llc-c-corp-form-1120-5472-delaware-franchise-tax-quickbooks-month-end.html",
}
def L(k, t):
    return f'<a href="{P[k]}">{t}</a>'

C = ("WhatsApp +91 78018 87130 or email info@bharatquantumprospera.com with the LLC name, state, formation date, registered agent and the last "
     "state filing made. Or book a call directly.")
PAGES = [dict(
    slug=SLUG,
    title="New York LLC Biennial Statement and Florida LLC Annual Report (2026): Due Dates, How to File and What Happens If You Miss Them - for Indian-Owned LLCs",
    em="New York runs on your formation month every two years; Florida runs on 1 January to 1 May every year.",
    kicker="/ Indian founders and NRIs with New York or Florida LLCs &middot; US incorporation and compliance &middot; Updated 2026-12-08",
    lead=("<strong>A New York LLC files a Biennial Statement with the Department of State every two years, during the calendar month in which its Articles of Organization (or, for a foreign LLC, its Application for Authority) were originally filed. Filing early is not accepted for that cycle, and an LLC that misses it is shown as past due in state records - it can still file late online. "
          "A Florida LLC files an annual report every year between 1 January and 1 May on Sunbiz; filing after 1 May attracts a late fee, and an LLC that has not filed by the third Friday of September is administratively dissolved and must then apply for reinstatement. A new Florida LLC files its first report in the calendar year after formation. "
          "These state filings are separate from IRS filings such as Form 5472 and the federal return. "
          "CA Durgesh Chavda's team keeps a state and federal calendar for Indian-owned US LLCs and files the New York, Florida and other state reports on time.</strong>"),
    sections=[
        ("/ New York vs Florida at a glance", "Per the New York Department of State and Florida Sunbiz.",
         table(["Point", "New York LLC", "Florida LLC"], [
             ["Filing", "Biennial Statement", "Annual report"],
             ["How often", "Every two years", "Every year"],
             ["When", "Calendar month of original filing", "1 January to 1 May"],
             ["First filing", "Two years after formation, in the formation month", "Year after formation"],
             ["If missed", "Shown as past due; can file late online", "Late fee after 1 May; dissolution if not filed by third Friday of September"],
             ["Also note", "One-time publication requirement for new LLCs", "No extensions reported for annual reports"]])
         + ul("<strong>Delaware, Wyoming, Texas and California:</strong> see " + L("annual", "US state annual reports and franchise tax") + ".",
              "<strong>New York publication:</strong> see " + L("nypub", "the New York LLC publication requirement") + "; state overview in " + L("ny", "US incorporation in New York") + ".")),
        ("/ Practical points for Indian owners", "Calendar, agent and good standing.",
         ul("<strong>Find your month:</strong> the state entity search shows the original filing date that sets the New York cycle.",
            "<strong>Keep the agent current:</strong> state notices go to the registered agent and addresses on file.",
            "<strong>Fell behind in Florida?</strong> After dissolution, reinstatement is needed - see " + L("reinstate", "reinstating a lapsed US LLC") + ".",
            "<strong>Banks and payment processors</strong> may ask for proof of good standing - see " + L("gs", "certificates of good standing") + ".",
            "<strong>Federal side:</strong> Form 5472 and returns are separate - see " + L("books", "US bookkeeping and tax compliance") + ".",
            "<strong>One calendar:</strong> combine state report dates, registered agent renewals and IRS deadlines in one list.")
         + call_box("State filing help", ["New York Biennial Statement",
                                           "Florida annual report",
                                           "Registered agent and address updates",
                                           "Reinstatement if lapsed",
                                           "State and IRS compliance calendar"],
                    "LLC, state, formation date.")
         + sources("New York Department of State - Biennial Statements for Business Corporations and Limited Liability Companies; Florida Division of Corporations (Sunbiz) - Annual Report; Nolo and LegalZoom on New York Biennial Statements; Upcounsel and ZenBusiness on Florida annual reports; site guides on US state compliance.")),
    ],
    faqs=[("When is a New York LLC Biennial Statement due?", "Every two years, during the calendar month in which the LLC's Articles of Organization or Application for Authority were originally filed."),
          ("What happens if a New York LLC misses its Biennial Statement?", "It is shown as past due in Department of State records; the statement can still be filed late online."),
          ("When is the Florida LLC annual report due?", "Every year between 1 January and 1 May; filing after 1 May attracts a late fee."),
          ("What if a Florida LLC does not file its annual report?", "If it has not filed by the third Friday of September, it is administratively dissolved and must apply for reinstatement."),
          ("Do these state filings replace IRS Form 5472?", "No. State reports and federal filings such as Form 5472 and the federal return are separate obligations."),
          ("What should I send to start?", "WhatsApp +91 78018 87130 or email info@bharatquantumprospera.com with the LLC name, state and formation date. Or book a call directly.")],
    related=[(P["annual"], "US state annual reports and franchise tax"),
             (P["nypub"], "New York LLC publication requirement"),
             (P["reinstate"], "Reinstating a lapsed US LLC"),
             (P["books"], "US bookkeeping and tax compliance")],
    cta_h="New York or Florida LLC filing due?", cta_b=C,
    keywords="new york llc biennial statement, new york llc annual report requirements, new york llc annual report due date, florida llc annual report, florida llc annual report due date, florida annual report late, sunbiz annual report llc, florida llc administrative dissolution, ny biennial statement past due, indian owned llc state filings",
    desc="New York LLC Biennial Statement (every two years, in the formation month; past due if missed) and Florida LLC annual report (1 January to 1 May; late fee after 1 May; dissolution if not filed by the third Friday of September) for Indian-owned LLCs (2026).",
    howto={"name": "How to keep a New York or Florida LLC compliant", "description": "Check, calendar, file, confirm.", "steps": [
        {"name": "Check", "text": "Look up the LLC on the state database for its original filing date and status."},
        {"name": "Calendar", "text": "Note the New York formation month every two years, or 1 January to 1 May each year for Florida."},
        {"name": "File", "text": "File the Biennial Statement or annual report online with current addresses and agent."},
        {"name": "Confirm", "text": "Save the filing confirmation and check the entity status shows active."}]})]

for p in PAGES:
    html = page(slug=p["slug"], title=p["title"], description=p["desc"], keywords=p["keywords"], hero_kicker=p["kicker"],
                hero_title_html=f'{p["title"]}, <em>{p["em"]}</em>', hero_lead=p["lead"], sections=p["sections"], faqs=p["faqs"],
                related=[(h, "Related", t) for h, t in p["related"]], cta_headline=p["cta_h"], cta_body=p["cta_b"], howto=p["howto"])
    write_page(p["slug"], html)
print("Batch ZZZZ complete")
