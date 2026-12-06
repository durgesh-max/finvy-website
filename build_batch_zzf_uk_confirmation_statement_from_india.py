# -*- coding: utf-8 -*-
"""Batch ZZF (7 Dec 2026): UK confirmation statement for Indian-owned companies - priority sweep ac380 (7 Dec) found 'what is a confirmation statement
companies house', 'how to do a confirmation statement for companies house', 'companies house confirmation statement late filing penalty',
'companies house confirmation statement delay' in all 7 markets; site mentions it on UK formation / compliance pages only (user priority: UK
incorporation).
Verified (2+ sources): a confirmation statement (CS01) must be filed at least once every year, no later than 14 days after the end of the review
period - the first review period starts at incorporation, later ones from the last statement - and it is required even if the company is dormant,
not trading or nothing changed (GOV.UK 'Filing your company's confirmation statement'; Rocket Lawyer; Your Company Formations); since 5 March 2025
the statement must confirm that the company's intended future activities are lawful, and CS01s without it are not accepted (GOV.UK changes to UK
company law campaign; Blake Morgan; nibusinessinfo); companies must keep a registered email address, not published on the register (Companies
House blog; ECCTA briefings); late filing is a criminal offence and can lead to the strike-off process (Your Company Formations; GOV.UK
responsibilities guidance) - fixed late penalty schedule NOT stated (not verified). Director identity verification linked to site page. No fees."""
import advisory_lib as A
from advisory_lib import ul, table, call_box, sources
from build_lib import page, write_page

A.UPDATED = "Last updated: 7 December 2026."
SLUG = "uk-confirmation-statement-cs01-for-indian-owned-companies-2026-what-it-is-14-day-deadline-lawful-purpose-statement-registered-email-late-filing-risk"

P = {
    "comp": "uk-ltd-annual-accounts-corporation-tax-companies-house-compliance-for-indian-founders-2026-ct600-deadlines-19-25-percent-late-filing-penalties.html",
    "idv": "companies-house-identity-verification-director-living-in-india-18-november-2026.html",
    "dormant": "uk-ltd-not-trading-make-it-dormant-or-strike-off-from-india-2026-dormant-accounts-confirmation-statement-hmrc-ds01-gazette-odi-closure.html",
    "psc": "uk-ltd-indian-subsidiary-psc-filing-ca.html",
    "form": "uk-incorporation-indian-founder.html",
    "div": "uk-dividends-to-indian-resident-shareholders-2026-no-uk-withholding-tax-non-resident-tax-credit-change-taxed-in-india-schedule-fa-odi-repatriation.html",
}
def L(k, t):
    return f'<a href="{P[k]}">{t}</a>'

C = ("WhatsApp +91 78018 87130 or email info@bharatquantumprospera.com with your UK company number, the date of the last confirmation statement, any "
     "changes in directors, shareholders, PSCs or SIC codes, and whether directors have completed identity verification. Or book a call directly.")
PAGES = [dict(
    slug=SLUG,
    title="UK Confirmation Statement (CS01) for Indian-Owned Companies (2026): What It Is, the 14-Day Deadline, Lawful Purpose Statement, Registered Email, and the Risk of Filing Late",
    em="a once-a-year check of what Companies House holds - even when nothing has changed.",
    kicker="/ Indian founders, NRIs and Indian groups with a UK Ltd &middot; UK company compliance &middot; Updated 2026-12-07",
    lead=("<strong>The confirmation statement (form CS01) is the yearly filing in which a UK company confirms that the information Companies House holds about it - directors, shareholders, people with significant control, registered office, SIC codes - is correct, or updates it. "
          "It must be filed at least once every year, no later than 14 days after the end of the review period, and it is required even if the company is dormant or nothing has changed. "
          "Since 5 March 2025 every statement must also confirm that the company's intended future activities are lawful, and the company must keep a registered email address with Companies House. "
          "Filing late is a criminal offence for the company and its officers and can start the strike-off process. "
          "CA Durgesh Chavda's team keeps the UK filing calendar - confirmation statement, accounts and corporation tax - for Indian-owned companies.</strong>"),
    sections=[
        ("/ Confirmation statement essentials", "As commonly applied.",
         table(["Point", "Position"], [
             ["What it is", "Annual confirmation (or update) of the company information on the public register"],
             ["How often", "At least once every year"],
             ["Deadline", "Up to 14 days after the end of the review period"],
             ["First review period", "Starts at incorporation; later periods run from the last statement"],
             ["Dormant or no changes", "Still required"],
             ["Lawful purpose statement", "Required on every statement since 5 March 2025"],
             ["Registered email address", "Must be kept with Companies House (not published)"],
             ["Late filing", "Criminal offence for company and officers; can lead to strike off"]])
         + ul("<strong>Annual accounts and tax:</strong> see " + L("comp", "UK Ltd accounts and corporation tax") + ".",
              "<strong>Directors living in India:</strong> see " + L("idv", "Companies House identity verification") + ".",
              "<strong>PSC records:</strong> see " + L("psc", "UK Ltd with an Indian subsidiary - PSC") + ".")),
        ("/ What to check before filing", "From India.",
         ul("<strong>Officers:</strong> directors and secretary details, including service addresses.",
            "<strong>Shareholders and capital:</strong> shareholdings and any share issues or transfers in the period.",
            "<strong>People with significant control:</strong> Indian parent companies and individual controllers recorded correctly.",
            "<strong>Business activity:</strong> SIC codes still describe what the company does.",
            "<strong>Company not trading?</strong> it still files - see " + L("dormant", "UK Ltd dormant or strike off") + ".",
            "<strong>Taking profits to India:</strong> see " + L("div", "UK dividends to Indian shareholders") + ".")
         + call_box("UK filing calendar", ["Confirmation statement preparation and filing",
                                          "PSC and shareholder records",
                                          "Annual accounts and CT600",
                                          "Director identity verification support",
                                          "ODI and Schedule FA in India"],
                    "Company number, last CS01 date, changes, ID status.")
         + sources("GOV.UK - Filing your company's confirmation statement; Running a limited company: your responsibilities; Changes to UK company law (confirmation statement changes, lawful purpose statement from 5 March 2025); Companies House blog on registered email addresses; Blake Morgan, nibusinessinfo, Rocket Lawyer and Your Company Formations guides; site guides on UK compliance and identity verification.")),
    ],
    faqs=[("What is a confirmation statement at Companies House?", "A yearly filing (CS01) confirming or updating the company's register information - officers, shareholders, people with significant control, registered office and SIC codes."),
          ("When is the confirmation statement due?", "At least once every year, no later than 14 days after the end of the review period."),
          ("Does a dormant company need to file a confirmation statement?", "Yes - it is required even if the company is dormant, not trading or nothing has changed."),
          ("What is the lawful purpose statement?", "Since 5 March 2025, every confirmation statement must confirm that the company's intended future activities are lawful; statements without it are not accepted."),
          ("What happens if the confirmation statement is filed late?", "Late filing is a criminal offence for the company and its officers and can lead to the company being struck off the register."),
          ("What should I send to start?", "WhatsApp +91 78018 87130 or email info@bharatquantumprospera.com with your company number and recent changes. Or book a call directly.")],
    related=[(P["comp"], "UK Ltd accounts and corporation tax"),
             (P["idv"], "Companies House identity verification"),
             (P["dormant"], "UK Ltd dormant or strike off"),
             (P["form"], "UK company formation from India")],
    cta_h="Confirmation statement due?", cta_b=C,
    keywords="what is a confirmation statement companies house, how to do a confirmation statement for companies house, companies house confirmation statement deadline, companies house confirmation statement late, confirmation statement dormant company, lawful purpose statement confirmation statement, registered email address companies house, cs01 confirmation statement india, uk company annual filing from india, confirmation statement penalty",
    desc="UK confirmation statement (2026): yearly CS01 confirming register details, due within 14 days after the review period, required even if dormant; lawful purpose statement since 5 March 2025; registered email address required; late filing is an offence and can lead to strike off.",
    howto={"name": "How to file a UK confirmation statement from India", "description": "Check, update, confirm, file.", "steps": [
        {"name": "Check", "text": "Review officers, shareholders, PSCs, registered office and SIC codes on the register."},
        {"name": "Update", "text": "Record any changes in the period on the statement or by separate filings."},
        {"name": "Confirm", "text": "Tick the lawful purpose statement and keep the registered email address current."},
        {"name": "File", "text": "File CS01 within 14 days after the review period ends."}]})]

for p in PAGES:
    html = page(slug=p["slug"], title=p["title"], description=p["desc"], keywords=p["keywords"], hero_kicker=p["kicker"],
                hero_title_html=f'{p["title"]}, <em>{p["em"]}</em>', hero_lead=p["lead"], sections=p["sections"], faqs=p["faqs"],
                related=[(h, "Related", t) for h, t in p["related"]], cta_headline=p["cta_h"], cta_body=p["cta_b"], howto=p["howto"])
    write_page(p["slug"], html)
print("Batch ZZF complete")
