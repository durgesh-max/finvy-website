# -*- coding: utf-8 -*-
"""Batch ZC4 (9 Dec 2026): do I need an accountant for a UK limited company - no legal requirement to use a professional accountant;
directors are legally responsible for accurate accounts filed on time and are liable for late-filing penalties (GOV.UK Life of a company
part 1 accounts; Companies House blog); HMRC's free Company Accounts and Tax Online joint filing service closed on 31 March 2026 - from
1 April 2026 accounts and Company Tax Returns go through commercial software, in iXBRL (GOV.UK closure guidance; HMRC news story; Sage;
ANNA). Yearly obligations: annual accounts within 9 months of the accounting reference date (first accounts 21 months after incorporation);
Corporation Tax paid 9 months and 1 day after the period end; CT600 12 months after; confirmation statement every 12 months within 14 days;
Corporation Tax registration within 3 months of starting business; PAYE before the first payday; VAT at GBP 90,000 (NETPs no threshold);
Companies House identity verification for directors since 18 November 2025. Companies House late accounts penalties GBP 150 / 375 / 750 /
1,500, doubled two years running (already on site, GOV.UK). Small companies can file simplified accounts.
Sweep ac424 (9 Dec): 'do i need an accountant for limited company' (0.50) in all 7 markets; UK incorporation is a named priority service.
No fees quoted. HMRC CT late-filing penalty amounts not restated here."""
import advisory_lib as A
from advisory_lib import ul, table, call_box, sources
from build_lib import page, write_page

A.UPDATED = "Last updated: 9 December 2026."
SLUG = "do-i-need-an-accountant-for-a-uk-limited-company-2026-legal-requirement-director-duties-hmrc-free-filing-closed-commercial-software-ixbrl-ct600-diy-vs-accountant"

P = {
    "acc": "uk-ltd-annual-accounts-corporation-tax-companies-house-compliance-for-indian-founders-2026-ct600-deadlines-19-25-percent-late-filing-penalties.html",
    "cs": "uk-confirmation-statement-cs01-for-indian-owned-companies-2026-what-it-is-14-day-deadline-lawful-purpose-statement-registered-email-late-filing-risk.html",
    "open": "can-a-foreigner-open-a-company-in-the-uk-2026-non-resident-director-shareholder-identity-verification-registered-office-corporation-tax-3-months-visa-bank-account.html",
    "dla": "uk-directors-loan-account-2026-can-a-director-lend-money-to-or-borrow-from-their-company-s455-tax-9-months-10000-benefit-in-kind-30-day-rule-ct61-interest.html",
    "dorm": "uk-ltd-not-trading-make-it-dormant-or-strike-off-from-india-2026-dormant-accounts-confirmation-statement-hmrc-ds01-gazette-odi-closure.html",
    "ukca": "indian-ca-for-clients-in-uk.html",
}
def L(k, t):
    return f'<a href="{P[k]}">{t}</a>'

C = ("WhatsApp +91 78018 87130 or email info@bharatquantumprospera.com with your company number, year end, whether the company trades, "
     "pays salaries or is VAT registered, and where the directors live. Or book a call directly.")
PAGES = [dict(
    slug=SLUG,
    title="Do I Need an Accountant for a UK Limited Company? (2026) What the Law Requires and When DIY Works",
    em="not by law - but the directors carry every filing, and HMRC's free filing service has closed.",
    kicker="/ UK incorporation &middot; Indian and foreign founders &middot; Updated 2026-12-09",
    lead=("<strong>No - UK law does not require a limited company to use an accountant. The directors are legally responsible for keeping records, preparing accurate accounts and filing them on time, and they are liable for late-filing penalties whoever does the work. "
          "What has changed: HMRC's free Company Accounts and Tax Online service closed on 31 March 2026, so from 1 April 2026 the accounts and Company Tax Return (CT600) must be filed through commercial software in iXBRL. "
          "A dormant or very simple company can often self-file; a trading company with payroll, VAT, foreign directors or a director's loan usually benefits from help. "
          "CA Durgesh Chavda's team keeps UK books and prepares accounts and CT600 workings for Indian and foreign-owned UK companies, alongside the India-side ODI and Schedule FA reporting.</strong>"),
    sections=[
        ("/ What every UK company must file", "The yearly obligations, with or without an accountant.",
         table(["Obligation", "Deadline", "Filed with"], [
             ["Annual accounts", "9 months after the accounting reference date (first accounts 21 months after incorporation)", "Companies House"],
             ["Corporation Tax payment", "9 months and 1 day after the accounting period ends", "HMRC"],
             ["Company Tax Return (CT600) with iXBRL accounts", "12 months after the accounting period ends", "HMRC - commercial software only from 1 April 2026"],
             ["Confirmation statement", "At least every 12 months, within 14 days of the review period end - see " + L("cs", "the confirmation statement guide"), "Companies House"],
             ["Corporation Tax registration", "Within 3 months of starting to do business", "HMRC"],
             ["PAYE", "Register before the first payday if paying salaries, including a director's salary", "HMRC"],
             ["VAT", "Register when taxable turnover passes GBP 90,000 in a rolling 12 months; non-established companies have no threshold", "HMRC"]])
         + ul("<strong>Late accounts:</strong> Companies House penalties for a private company are GBP 150 up to one month late, GBP 375 for one to three months, GBP 750 for three to six months and GBP 1,500 beyond, doubled if late two years running - see " + L("acc", "UK accounts and Corporation Tax deadlines") + ".",
              "<strong>Identity verification:</strong> directors must verify their identity with Companies House (mandatory since 18 November 2025).",
              "<strong>Small companies</strong> can file simplified accounts at Companies House, but HMRC still needs full accounts with the CT600.")),
        ("/ DIY or hire help?", "When self-filing works and when it usually does not.",
         ul("<strong>DIY usually works:</strong> a dormant company, or a single-director company with a few sales, no staff, no VAT and clean bank records - using HMRC-recognised commercial software.",
            "<strong>Help usually pays for itself:</strong> payroll and director salary planning, VAT returns under Making Tax Digital, a " + L("dla", "director's loan account") + " (s455 tax), dividends to shareholders abroad, transfer pricing with an Indian parent, or R&amp;D claims.",
            "<strong>Foreign and Indian founders</strong> also have home-country reporting: ODI filings, the Annual Performance Report and Schedule FA in the Indian return - see " + L("open", "opening a UK company as a foreigner") + ".",
            "<strong>Not trading any more?</strong> Consider " + L("dorm", "making the company dormant or striking it off") + " rather than paying for full trading compliance.",
            "<strong>More help:</strong> " + L("ukca", "Indian CA for clients in the UK") + ".")
         + call_box("UK limited company compliance", ["Which filings your company actually needs", "DIY with commercial software vs outsourced books", "Director salary, dividends and director's loan", "India-side ODI, APR and Schedule FA", "Catching up on late accounts or CT600"],
                    "Company number, year end, bank statements, sales and expense records, payroll and VAT details, last filed accounts.")
         + sources("GOV.UK - Life of a company part 1: accounts (companies do not have to use a professional accountant; directors are legally responsible; penalties for late filing); Companies House blog - when and how to file annual accounts; GOV.UK - Closure of the service to file your company accounts and tax return (closed 31 March 2026; commercial software from 1 April 2026); HMRC news story - the online accounts and Company Tax Return service is closing; GOV.UK - XBRL guide for UK businesses; Sage and ANNA guides on the closure; GOV.UK - Company Tax Return obligations; GOV.UK - late filing penalties (Companies House); GOV.UK - VAT registration threshold; Companies House - identity verification.")),
    ],
    faqs=[
        ("Is it a legal requirement to have an accountant for a UK limited company?", "No. Companies do not have to use a professional accountant, but the directors are legally responsible for accurate accounts filed on time."),
        ("Can I file my UK company accounts and CT600 myself?", "Yes, but since HMRC's free filing service closed on 31 March 2026 you need commercial software that files the CT600 with iXBRL accounts."),
        ("What happens if I file UK company accounts late?", "Companies House charges GBP 150 to GBP 1,500 depending on how late, doubled if late two years running, and HMRC charges separate penalties for a late CT600."),
        ("Does a dormant UK company need an accountant?", "Usually not - dormant accounts and the confirmation statement are simple, though a dormant company still files every year."),
        ("Can an Indian CA handle my UK company accounts?", "Yes - CA Durgesh Chavda's team keeps UK books and prepares accounts and CT600 workings, coordinating with UK filing software or agents, alongside the India-side filings."),
        ("How do I start?", C),
    ],
    related=[(P["acc"], "UK accounts and Corporation Tax deadlines"), (P["cs"], "UK confirmation statement"), (P["open"], "Can a foreigner open a UK company"), (P["ukca"], "Indian CA for clients in the UK")],
    cta_h="Keep your UK company filings on time",
    cta_b="CA Durgesh Chavda's team keeps UK books and prepares accounts and CT600 workings for Indian and foreign-owned UK companies.",
    keywords="do i need an accountant for a limited company, do i need an accountant for a uk limited company, is it a legal requirement to have an accountant uk, file company accounts myself uk, hmrc free filing service closed 2026, ct600 commercial software ixbrl, uk ltd accountant for indian founders, ca durgesh chavda",
    desc="Do you need an accountant for a UK limited company? Not by law - directors are responsible for accounts, CT600 and the confirmation statement. HMRC's free filing service closed 31 March 2026; commercial software now required. When DIY works (2026).",
    howto={"name": "How to decide whether your UK company needs an accountant", "description": "Obligations, complexity, software, decision.", "steps": [
        {"name": "List your obligations", "text": "Accounts, Corporation Tax, CT600, confirmation statement, and PAYE or VAT if they apply."},
        {"name": "Check complexity", "text": "Payroll, VAT, director's loans, overseas shareholders or an Indian parent add work and risk."},
        {"name": "Pick software", "text": "Since 1 April 2026 the CT600 and iXBRL accounts must go through commercial software."},
        {"name": "Decide DIY or outsource", "text": "Self-file a dormant or simple company; outsource books and returns for a trading company with more moving parts."}]},
)]

for p in PAGES:
    html = page(slug=p["slug"], title=p["title"], description=p["desc"], keywords=p["keywords"], hero_kicker=p["kicker"],
                hero_title_html=f'{p["title"]}, <em>{p["em"]}</em>', hero_lead=p["lead"], sections=p["sections"], faqs=p["faqs"],
                related=[(h, "Related", t) for h, t in p["related"]], cta_headline=p["cta_h"], cta_body=p["cta_b"], howto=p["howto"])
    write_page(p["slug"], html)
print("Batch ZC4 complete")
