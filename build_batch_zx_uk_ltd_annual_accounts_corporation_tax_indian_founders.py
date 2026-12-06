# -*- coding: utf-8 -*-
"""Batch ZX (6 Dec 2026): UK Ltd annual accounts, corporation tax and Companies House compliance for Indian founders - user priority (UK incorporation;
6 Dec 2026); site's UK formation page covers set-up and mentions rates; no page on the yearly compliance cycle after incorporation.
Verified (2+ sources): UK corporation tax for the financial year from 1 April 2026 - main rate 25% above GBP 250,000 profits, small profits rate 19%
up to GBP 50,000, marginal relief in between (gov.uk rates and allowances; PwC tax summaries); Companies House late filing penalties for private
companies - GBP 150 up to one month late, GBP 375 one to three months, GBP 750 three to six months, GBP 1,500 over six months, doubled if accounts
are late two years in a row (gov.uk late filing penalties guidance updated January 2026; Crunch; DataTracks); private company accounts due 9 months
after the accounting reference date, first accounts 21 months after incorporation, corporation tax payable 9 months and 1 day after the period end,
CT600 due 12 months after the period end, confirmation statement at least every 12 months (gov.uk guidance; site UK formation page); HMRC late CT600
penalties reported as increased for returns due from 1 April 2026 - sources conflict, amounts NOT stated. India-side ODI, Schedule FA, POEM linked to
site pages; Companies House identity verification linked. No fees."""
import advisory_lib as A
from advisory_lib import ul, table, call_box, sources
from build_lib import page, write_page

A.UPDATED = "Last updated: 6 December 2026."
SLUG = "uk-ltd-annual-accounts-corporation-tax-companies-house-compliance-for-indian-founders-2026-ct600-deadlines-19-25-percent-late-filing-penalties"

P = {
    "form": "uk-incorporation-indian-founder.html",
    "idv": "companies-house-identity-verification-director-living-in-india-18-november-2026.html",
    "psc": "uk-ltd-indian-subsidiary-psc-filing-ca.html",
    "poem": "place-of-effective-management-poem-india-foreign-company-tax-residency-aboi-test-50-crore-indian-founder-2026.html",
    "dtaa": "india-uk-tax-treaty-dtaa.html",
    "fa": "do-i-need-to-report-foreign-assets-itr-schedule-fa-who-must-file-penalty-2026.html",
    "usbooks": "us-bookkeeping-accounting-tax-compliance-for-indian-founders-2026-us-llc-c-corp-form-1120-5472-delaware-franchise-tax-quickbooks-month-end.html",
}
def L(k, t):
    return f'<a href="{P[k]}">{t}</a>'

C = ("WhatsApp +91 78018 87130 or email info@bharatquantumprospera.com with your UK company number, incorporation date, accounting reference date, "
     "bank accounts, who the directors and shareholders are and where they live, and what has been filed so far. Or book a call directly.")
PAGES = [dict(
    slug=SLUG,
    title="UK Ltd Annual Accounts and Corporation Tax for Indian Founders (2026): Companies House and HMRC Deadlines, 19% to 25% Rates, CT600, Late Filing Penalties, and the India-Side Filings",
    em="forming the UK company is day one - the yearly filings are what keep it alive.",
    kicker="/ Indian founders and NRIs with a UK private limited company &middot; UK accounts and tax &middot; Updated 2026-12-06",
    lead=("<strong>A UK private limited company owned by an Indian founder has a fixed yearly cycle. Annual accounts go to Companies House within 9 months of the accounting reference date (the first accounts within 21 months of incorporation), a confirmation statement is filed at least every 12 months, corporation tax is paid 9 months and 1 day after the period ends, and the Company Tax Return (CT600) is due 12 months after the period end. "
          "Corporation tax is 19% on profits up to GBP 50,000, 25% above GBP 250,000, with marginal relief in between. Late accounts cost from GBP 150 to GBP 1,500 at Companies House depending on the delay, doubled if accounts are late two years running. "
          "Back home, an Indian-resident owner also deals with ODI reporting, Schedule FA and the risk that a UK company run from India is treated as Indian-resident. "
          "CA Durgesh Chavda's team keeps the UK books and coordinates the UK filings with the Indian ones.</strong>"),
    sections=[
        ("/ The yearly UK compliance calendar", "As commonly applied.",
         table(["Filing", "Who it goes to", "When"], [
             ["Annual accounts", "Companies House", "Within 9 months of the accounting reference date (first accounts within 21 months of incorporation)"],
             ["Confirmation statement", "Companies House", "At least once every 12 months"],
             ["Corporation tax payment", "HMRC", "9 months and 1 day after the accounting period ends"],
             ["Company Tax Return (CT600)", "HMRC", "12 months after the accounting period ends"],
             ["Corporation tax rates (from 1 April 2026)", "HMRC", "19% up to GBP 50,000; 25% over GBP 250,000; marginal relief between"],
             ["Late accounts penalty (private company)", "Companies House", "GBP 150 / 375 / 750 / 1,500 by length of delay; doubled if late two years in a row"],
             ["Director identity verification", "Companies House", "Required under the new rules - see the guide"]])
         + ul("<strong>Setting up the company:</strong> see " + L("form", "UK company formation from India") + ".",
              "<strong>Identity verification for directors in India:</strong> see " + L("idv", "Companies House identity verification") + ".",
              "<strong>PSC and group structures:</strong> see " + L("psc", "UK Ltd with an Indian subsidiary") + ".")),
        ("/ Books, tax and the India side", "What we keep in order.",
         ul("<strong>Monthly books:</strong> UK bank, card and payment platforms reconciled in Xero or QuickBooks.",
            "<strong>Year-end accounts:</strong> statutory accounts prepared to UK filing standards and filed on time.",
            "<strong>CT600:</strong> computation, reliefs and marginal relief worked out, tax paid on the right date.",
            "<strong>Where the company is managed:</strong> board decisions taken from India can make it Indian-resident - see " + L("poem", "place of effective management") + ".",
            "<strong>India-UK treaty:</strong> dividends, salary and fees between the two companies - see " + L("dtaa", "India-UK tax treaty") + ".",
            "<strong>Indian-resident owners:</strong> ODI reporting and " + L("fa", "Schedule FA") + "; for a US entity see " + L("usbooks", "US bookkeeping for founders") + ".")
         + call_box("UK company compliance", ["Monthly UK bookkeeping (Xero / QuickBooks)",
                                             "Annual accounts for Companies House",
                                             "CT600 and corporation tax",
                                             "Confirmation statement and director records",
                                             "ODI, Schedule FA and POEM review in India"],
                    "Company number, dates, accounts, owners.")
         + sources("GOV.UK - Corporation Tax rates and allowances (financial year 2026), late filing penalties from Companies House (updated January 2026), annual accounts and Company Tax Return guidance; PwC worldwide tax summaries (United Kingdom); Crunch and DataTracks guides; site guides on UK formation, POEM, India-UK treaty and Schedule FA.")),
    ],
    faqs=[("When are UK company accounts due?", "Within 9 months of the accounting reference date for a private company; the first accounts are due within 21 months of incorporation."),
          ("When is UK corporation tax paid and the CT600 filed?", "Tax is paid 9 months and 1 day after the accounting period ends, and the CT600 is due 12 months after the period end."),
          ("What is the UK corporation tax rate in 2026?", "19% on profits up to GBP 50,000, 25% on profits over GBP 250,000, and marginal relief for profits in between."),
          ("What is the penalty for late UK company accounts?", "For a private company GBP 150 up to one month late, GBP 375 for one to three months, GBP 750 for three to six months and GBP 1,500 beyond, doubled if late two years running."),
          ("Can an Indian CA firm handle my UK company filings?", "Yes - CA Durgesh Chavda's team keeps UK books and prepares accounts and CT600 workings, coordinating with UK filing agents where required, alongside ODI and Schedule FA in India."),
          ("What should I send to start?", "WhatsApp +91 78018 87130 or email info@bharatquantumprospera.com with your company number and dates. Or book a call directly.")],
    related=[(P["form"], "UK company formation from India"),
             (P["idv"], "Companies House identity verification"),
             (P["dtaa"], "India-UK tax treaty"),
             (P["poem"], "Place of effective management")],
    cta_h="Need your UK company filings handled?", cta_b=C,
    keywords="uk ltd annual accounts indian founder, uk corporation tax indian owned company, ct600 deadline, companies house accounts deadline 9 months, uk corporation tax rate 2026 19 25 marginal relief, companies house late filing penalty, uk company compliance from india, uk bookkeeping xero india ca, confirmation statement deadline, uk ltd odi schedule fa india",
    desc="UK Ltd compliance for Indian founders (2026): accounts within 9 months (first 21 months), confirmation statement yearly, corporation tax paid 9 months and 1 day after year-end, CT600 at 12 months; 19% to 25% rates; late accounts penalties GBP 150 to 1,500; ODI and Schedule FA in India.",
    howto={"name": "How to keep a UK Ltd compliant from India", "description": "Books, accounts, tax, India side.", "steps": [
        {"name": "Books", "text": "Reconcile UK bank and payment accounts every month in Xero or QuickBooks."},
        {"name": "Accounts", "text": "Prepare and file annual accounts within 9 months of the accounting reference date."},
        {"name": "Tax", "text": "Pay corporation tax at 9 months and 1 day and file the CT600 within 12 months."},
        {"name": "India side", "text": "Complete ODI reporting and Schedule FA, and keep board decisions documented for POEM."}]})]

for p in PAGES:
    html = page(slug=p["slug"], title=p["title"], description=p["desc"], keywords=p["keywords"], hero_kicker=p["kicker"],
                hero_title_html=f'{p["title"]}, <em>{p["em"]}</em>', hero_lead=p["lead"], sections=p["sections"], faqs=p["faqs"],
                related=[(h, "Related", t) for h, t in p["related"]], cta_headline=p["cta_h"], cta_body=p["cta_b"], howto=p["howto"])
    write_page(p["slug"], html)
print("Batch ZX complete")
