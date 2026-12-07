# -*- coding: utf-8 -*-
"""Batch ZZS (7 Dec 2026): How to file dormant company accounts with Companies House from India - eligibility, AA02, deadlines, when you can file,
penalties and the move to software filing - priority sweep ac389 (7 Dec) found 'how to file dormant company accounts (with companies house)' and
'when can you file dormant company accounts' in all 7 markets (coverage 0.50); the site dormant / strike-off page covers the choice but not the
filing steps (user priority: UK incorporation).
Verified / sourced: a company can file dormant accounts if it had no significant accounting transactions in the year; paying Companies House fees or
penalties does not count, while trading income or bank interest normally does (Companies House blog; 1st Formations; legaldocuments.co.uk); AA02 is
for companies limited by shares, not guarantee companies; dormant accounts can be filed through Companies House online services with the
authentication code (GOV.UK AA02 page; Companies House accounts chooser); dormant accounts do not replace the confirmation statement or HMRC
obligations (BetterAccount; legaldocuments.co.uk); private company accounts are due 9 months after the accounting reference date, first accounts
21 months after incorporation (GOV.UK late filing penalties guidance); private company late filing penalties GBP 150 (up to 1 month), 375 (1-3), 750
(3-6), 1,500 (over 6), doubled if late in two successive years (GOV.UK; ICAS; THP) - statutory penalties, allowed; software-only accounts filing,
closing web and paper routes, moved from April 2027 to April 2028 per ICAEW (9 June 2026), GOV.UK says under review (ICAEW; HSF Kramer; GOV.UK).
Filing fee NOT stated (rule). """
import advisory_lib as A
from advisory_lib import ul, table, call_box, sources
from build_lib import page, write_page

A.UPDATED = "Last updated: 7 December 2026."
SLUG = "how-to-file-dormant-company-accounts-with-companies-house-from-india-2026-aa02-eligibility-9-month-deadline-when-to-file-late-penalties-software-filing-2028"

P = {
    "dormant": "uk-ltd-not-trading-make-it-dormant-or-strike-off-from-india-2026-dormant-accounts-confirmation-statement-hmrc-ds01-gazette-odi-closure.html",
    "auth": "companies-house-authentication-code-where-to-find-lost-not-working-request-new-code-from-india-2026-webfiling-gov-uk-one-login-registered-office.html",
    "cs01": "uk-confirmation-statement-cs01-for-indian-owned-companies-2026-what-it-is-14-day-deadline-lawful-purpose-statement-registered-email-late-filing-risk.html",
    "comp": "uk-ltd-annual-accounts-corporation-tax-companies-house-compliance-for-indian-founders-2026-ct600-deadlines-19-25-percent-late-filing-penalties.html",
    "form": "uk-incorporation-indian-founder.html",
    "addr": "uk-director-service-address-meaning-vs-residential-address-registered-office-director-living-in-india-remove-home-address-sr01-2026.html",
}
def L(k, t):
    return f'<a href="{P[k]}">{t}</a>'

C = ("WhatsApp +91 78018 87130 or email info@bharatquantumprospera.com with the company number, incorporation date, accounting reference date, bank "
     "statements for the year (even if empty), and any letters from Companies House or HMRC. Or book a call directly.")
PAGES = [dict(
    slug=SLUG,
    title="How to File Dormant Company Accounts with Companies House from India (2026): Who Qualifies, AA02, the 9-Month Deadline, When You Can File, Late Penalties, and the Move to Software Filing",
    em="a dormant company still files accounts every year - late dormant accounts carry the same penalties as trading ones.",
    kicker="/ Indian founders and groups with a non-trading UK limited company &middot; UK incorporation &middot; Updated 2026-12-07",
    lead=("<strong>A UK company that had no significant accounting transactions during its financial year can file dormant accounts with Companies House - a short balance sheet with the dormant statements - instead of full accounts. Paying Companies House fees or penalties does not break dormancy, but trading income or even bank interest normally does. "
          "Dormant accounts can be filed online through Companies House services using the company authentication code (form AA02 covers companies limited by shares), any time after the financial year end and no later than 9 months after it - or 21 months after incorporation for the first accounts. "
          "Late filing penalties for a private company run from GBP 150 (up to one month late) to GBP 1,500 (over six months), doubled if late in two successive years. Dormant accounts do not replace the confirmation statement or any HMRC obligations. Companies House plans to require software filing of all accounts; ICAEW reported in June 2026 that the start moved from April 2027 to April 2028. "
          "CA Durgesh Chavda's team checks dormancy, prepares and files the accounts and keeps the confirmation statement and HMRC position aligned.</strong>"),
    sections=[
        ("/ Dormant accounts essentials", "As stated by Companies House and common guides.",
         table(["Point", "Position"], [
             ["Who qualifies", "No significant accounting transactions in the financial year"],
             ["Does not break dormancy", "Paying Companies House fees or penalties"],
             ["Usually breaks dormancy", "Trading income, bank interest, paying suppliers"],
             ["Form", "AA02 for companies limited by shares (not guarantee companies)"],
             ["How to file", "Companies House online services with the authentication code"],
             ["When you can file", "Any time after the financial year end"],
             ["Deadline", "9 months after year end; first accounts 21 months after incorporation"],
             ["Late penalties (private company)", "GBP 150 / 375 / 750 / 1,500 by lateness; doubled if late two years running"]])
         + ul("<strong>Dormant or strike off?</strong> see " + L("dormant", "making a UK Ltd dormant or striking it off") + ".",
              "<strong>Authentication code:</strong> see " + L("auth", "Companies House authentication code") + ".",
              "<strong>Confirmation statement still due:</strong> see " + L("cs01", "UK confirmation statement") + ".")),
        ("/ Practical points from India", "Avoid losing dormant status by accident.",
         ul("<strong>Watch the bank account:</strong> interest, card fees reimbursed by others, or any customer receipt can mean the company is not dormant for that year.",
            "<strong>Know your dates:</strong> the accounting reference date sets both the earliest filing date and the deadline.",
            "<strong>HMRC is separate:</strong> tell HMRC the company is dormant for corporation tax and respond to any notice to file a return - see " + L("comp", "UK Ltd accounts and corporation tax") + ".",
            "<strong>Software filing ahead:</strong> plan for software filing; the start date is under review, with ICAEW reporting April 2028.",
            "<strong>Post and addresses:</strong> reminders go to the registered office - see " + L("addr", "UK director service address") + ".",
            "<strong>Restarting trade:</strong> once trading starts, full accounts and corporation tax returns follow - see " + L("form", "UK company formation from India") + ".")
         + call_box("UK dormant company compliance", ["Dormancy check for the year",
                                                       "Dormant accounts preparation and filing",
                                                       "Confirmation statement",
                                                       "HMRC dormant status and notices",
                                                       "Strike-off when the company is no longer needed"],
                    "Company number, dates, bank statements.")
         + sources("GOV.UK - File your dormant accounts (AA02) and Companies House accounts guidance; GOV.UK - Late filing penalties; Companies House blog on filing dormant accounts; ICAS and THP on doubled penalties; ICAEW (9 June 2026) and HSF Kramer on software-only accounts filing; 1st Formations, BetterAccount and legaldocuments.co.uk guides on dormant accounts.")),
    ],
    faqs=[("How do I file dormant company accounts with Companies House?", "Check the company had no significant transactions, then file dormant accounts online through Companies House services with the authentication code (AA02 covers companies limited by shares)."),
          ("When can I file dormant company accounts?", "Any time after the financial year end, and no later than 9 months after it - or 21 months after incorporation for the first accounts."),
          ("Does bank interest stop a company being dormant?", "Normally yes. Paying Companies House fees or penalties does not break dormancy, but receiving income such as bank interest usually does."),
          ("What is the penalty for filing dormant accounts late?", "For a private company: GBP 150 up to one month late, GBP 375 up to three months, GBP 750 up to six months and GBP 1,500 beyond, doubled if late in two successive years."),
          ("Can I still file dormant accounts online in future?", "Companies House plans to require software filing of all accounts; ICAEW reported in June 2026 that this moved to April 2028, and GOV.UK says the timing is under review."),
          ("What should I send to start?", "WhatsApp +91 78018 87130 or email info@bharatquantumprospera.com with the company number and dates. Or book a call directly.")],
    related=[(P["dormant"], "Make a UK Ltd dormant or strike it off"),
             (P["auth"], "Companies House authentication code"),
             (P["cs01"], "UK confirmation statement"),
             (P["comp"], "UK Ltd accounts and corporation tax")],
    cta_h="Dormant UK company accounts due?", cta_b=C,
    keywords="how to file dormant company accounts, how to file dormant company accounts with companies house, when can you file dormant company accounts, dormant company accounts aa02, dormant accounts deadline, dormant company late filing penalty, dormant company bank interest, dormant accounts software filing 2028, uk dormant company from india, file dormant accounts online",
    desc="How to file dormant company accounts with Companies House (2026): who qualifies, AA02, filing online with the authentication code, any time after year end and within 9 months (21 months for first accounts), GBP 150 to 1,500 late penalties, and software-only filing reported for April 2028.",
    howto={"name": "How to file UK dormant company accounts from India", "description": "Check, prepare, file, follow up.", "steps": [
        {"name": "Check", "text": "Confirm there were no significant accounting transactions in the financial year."},
        {"name": "Prepare", "text": "Prepare the dormant balance sheet and the required statements."},
        {"name": "File", "text": "File online with the authentication code after year end and before the 9-month deadline."},
        {"name": "Follow up", "text": "File the confirmation statement and keep the HMRC dormant position current."}]})]

for p in PAGES:
    html = page(slug=p["slug"], title=p["title"], description=p["desc"], keywords=p["keywords"], hero_kicker=p["kicker"],
                hero_title_html=f'{p["title"]}, <em>{p["em"]}</em>', hero_lead=p["lead"], sections=p["sections"], faqs=p["faqs"],
                related=[(h, "Related", t) for h, t in p["related"]], cta_headline=p["cta_h"], cta_body=p["cta_b"], howto=p["howto"])
    write_page(p["slug"], html)
print("Batch ZZS complete")
