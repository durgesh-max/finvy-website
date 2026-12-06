# -*- coding: utf-8 -*-
"""Batch ZZA (7 Dec 2026): UK Ltd not trading - make it dormant or strike it off, from India - US / UK priority sweep ac378 (7 Dec) found 'uk dormant
company accounts', 'how to make a limited company dormant uk', 'file dormant company accounts uk', 'strike off uk ltd' in all 7 markets; no UK
dormant or UK strike-off page on site (user priority: UK incorporation).
Verified (2+ sources): a dormant company stays on the register and must still file every year - accounts (dormant accounts) and the confirmation
statement - and missing filings can lead to compulsory strike off (GOV.UK strike off / dissolution guidance; Companies House blog; Tide); HMRC
must be told when a company is dormant or has never traded, and a company that traded is expected to file final accounts and a Company Tax Return
on closure (GOV.UK; Companies House blog 2021) - stated generally; voluntary strike off is applied for on form DS01, signed by a majority of the
directors, after which Companies House publishes a Gazette notice inviting objections; it is not an alternative to insolvency and companies
with creditor arrangements must liquidate instead (GOV.UK DS01 and directors responsibilities pages; The Gazette); conditions that the company
has not traded or changed name in the last three months and that a copy of DS01 goes to interested parties within 7 days are from InformDirect
- attributed as reported; a dormant company can be reactivated later (Tide). Late filing penalties linked to site UK compliance page. India-side
ODI closure reporting stated generally. No fees."""
import advisory_lib as A
from advisory_lib import ul, table, call_box, sources
from build_lib import page, write_page

A.UPDATED = "Last updated: 7 December 2026."
SLUG = "uk-ltd-not-trading-make-it-dormant-or-strike-off-from-india-2026-dormant-accounts-confirmation-statement-hmrc-ds01-gazette-odi-closure"

P = {
    "comp": "uk-ltd-annual-accounts-corporation-tax-companies-house-compliance-for-indian-founders-2026-ct600-deadlines-19-25-percent-late-filing-penalties.html",
    "form": "uk-incorporation-indian-founder.html",
    "idv": "companies-house-identity-verification-director-living-in-india-18-november-2026.html",
    "odi": "best-ca-fema-odi-us-subsidiary-india.html",
    "dormin": "dormant-company-india-section-455-msc-1-msc-3-foreign-subsidiary-vs-strike-off-2026.html",
    "closure": "business-closure-hub-india-2026-close-company-stk-2-llp-form-24-partnership-dissolution-sole-proprietorship-dormant-gst-cancellation.html",
}
def L(k, t):
    return f'<a href="{P[k]}">{t}</a>'

C = ("WhatsApp +91 78018 87130 or email info@bharatquantumprospera.com with your UK company number, whether it ever traded, bank balance and "
     "assets left, any debts or loans, filings made so far, and whether you may restart it later. Or book a call directly.")
PAGES = [dict(
    slug=SLUG,
    title="UK Ltd Not Trading? Make It Dormant or Strike It Off from India (2026): Dormant Accounts and Confirmation Statement, Telling HMRC, DS01 Strike-Off and the Gazette, and ODI Closure",
    em="a quiet UK company is not a closed one - it keeps filing until it is struck off.",
    kicker="/ Indian founders and NRIs with a UK Ltd that stopped or never started trading &middot; UK company law and tax &middot; Updated 2026-12-07",
    lead=("<strong>If your UK Ltd has stopped trading, or never started, you have two options. Keep it dormant: it stays on the Companies House register and can be restarted later, but it must still file accounts (dormant accounts) and a confirmation statement every year, and HMRC should be told it is dormant. Or close it: apply for voluntary strike-off on form DS01, signed by a majority of directors, after which Companies House publishes a Gazette notice inviting objections before the company is dissolved. "
          "Strike-off is not a way around creditors - a company with debts or creditor arrangements needs a formal liquidation instead - and filing agents report conditions such as no trading or name change in the previous three months and sending DS01 copies to interested parties within 7 days. "
          "Ignoring a dormant company leads to late filing penalties and, eventually, compulsory strike-off. If you live in India, the closure also has to be reported under the overseas investment rules. "
          "CA Durgesh Chavda's team handles the UK filings and the Indian ODI reporting together.</strong>"),
    sections=[
        ("/ Dormant or strike off?", "As commonly applied.",
         table(["Point", "Keep dormant", "Strike off (DS01)"], [
             ["Company stays on the register", "Yes - can be restarted later", "No - dissolved after the Gazette notice period"],
             ["Annual accounts", "Dormant accounts every year", "Final accounts and tax return where the company traded"],
             ["Confirmation statement", "Still required every year", "Not after dissolution"],
             ["HMRC", "Tell HMRC the company is dormant", "Tell HMRC; settle tax and file final returns"],
             ["Debts and creditor arrangements", "Company remains liable", "Not allowed - liquidation needed instead"],
             ["Conditions (as reported)", "-", "No trading or name change in last 3 months; copies to interested parties within 7 days"],
             ["India side (resident owners)", "Ongoing ODI annual reporting", "Report closure / disinvestment to the AD bank"]])
         + ul("<strong>Yearly filings and penalties:</strong> see " + L("comp", "UK Ltd accounts and corporation tax") + ".",
              "<strong>Director identity checks:</strong> see " + L("idv", "Companies House identity verification") + ".",
              "<strong>Setting up again later:</strong> see " + L("form", "UK company formation from India") + ".")),
        ("/ Steps from India", "In order.",
         ul("<strong>Clear the company:</strong> collect money owed, pay creditors and close or empty the UK bank account before applying.",
            "<strong>Bring up filings:</strong> overdue accounts and confirmation statements should be filed first.",
            "<strong>HMRC:</strong> file final accounts and the Company Tax Return where the company traded, or tell HMRC it never traded.",
            "<strong>Apply on DS01:</strong> signed by a majority of directors; send copies to interested parties as the rules require.",
            "<strong>Watch the Gazette:</strong> the company is dissolved only after the objection period passes without objections.",
            "<strong>India side:</strong> report the closure under the " + L("odi", "ODI rules") + "; for Indian companies see " + L("dormin", "dormant company in India") + " and the " + L("closure", "business closure hub") + ".")
         + call_box("UK company closure", ["Dormant vs strike-off decision",
                                          "Dormant accounts and confirmation statement",
                                          "Final accounts and HMRC returns",
                                          "DS01 strike-off application",
                                          "ODI closure reporting in India"],
                    "Company number, trading history, assets, debts.")
         + sources("GOV.UK - Strike off your limited company (DS01), directors responsibilities, Strike off, dissolution and restoration guidance; The Gazette on rejected strike-off applications; Companies House blog on voluntary strike off (2021); InformDirect DS01 guide; Tide guide on dormant and compulsory strike off; site guides on UK compliance, ODI and closures.")),
    ],
    faqs=[("Does a dormant UK company still need to file?", "Yes - dormant accounts and a confirmation statement every year, and HMRC should be told it is dormant; missed filings lead to penalties and compulsory strike off."),
          ("How do I close a UK Ltd from India?", "Clear assets and debts, bring filings up to date, settle HMRC, then apply for voluntary strike off on form DS01 signed by a majority of directors."),
          ("What happens after filing DS01?", "Companies House publishes a notice in The Gazette inviting objections; if none are raised, the company is dissolved after the notice period."),
          ("Can a company with debts be struck off?", "Strike off is not an alternative to insolvency - a company with creditor arrangements or unpaid debts may need a formal liquidation."),
          ("Should I keep the company dormant instead?", "If you may restart the business, dormant status keeps the company alive, but it still costs annual filings and India-side ODI reporting."),
          ("What should I send to start?", "WhatsApp +91 78018 87130 or email info@bharatquantumprospera.com with your company number and trading history. Or book a call directly.")],
    related=[(P["comp"], "UK Ltd accounts and corporation tax"),
             (P["form"], "UK company formation from India"),
             (P["idv"], "Companies House identity verification"),
             (P["closure"], "Business closure hub (India)")],
    cta_h="UK company sitting idle?", cta_b=C,
    keywords="uk dormant company accounts, how to make a limited company dormant uk, file dormant company accounts uk, strike off uk ltd, close uk company from india, ds01 strike off, dormant company confirmation statement, tell hmrc company dormant, uk company not trading, uk ltd closure odi india",
    desc="UK Ltd not trading (2026): keep it dormant (still file dormant accounts and confirmation statement, tell HMRC) or strike it off on form DS01 with a Gazette notice; no strike-off with creditor arrangements; Indian owners report the closure under ODI rules.",
    howto={"name": "How to close or park a UK Ltd from India", "description": "Decide, clear, file, report.", "steps": [
        {"name": "Decide", "text": "Choose between keeping the company dormant and striking it off."},
        {"name": "Clear", "text": "Settle debts, collect receivables and empty the UK bank account."},
        {"name": "File", "text": "Bring Companies House and HMRC filings up to date, then file DS01 if closing."},
        {"name": "Report", "text": "Report the closure or ongoing holding under the Indian ODI rules."}]})]

for p in PAGES:
    html = page(slug=p["slug"], title=p["title"], description=p["desc"], keywords=p["keywords"], hero_kicker=p["kicker"],
                hero_title_html=f'{p["title"]}, <em>{p["em"]}</em>', hero_lead=p["lead"], sections=p["sections"], faqs=p["faqs"],
                related=[(h, "Related", t) for h, t in p["related"]], cta_headline=p["cta_h"], cta_body=p["cta_b"], howto=p["howto"])
    write_page(p["slug"], html)
print("Batch ZZA complete")
