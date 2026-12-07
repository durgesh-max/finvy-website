# -*- coding: utf-8 -*-
"""Batch ZZZJ (7 Dec 2026): Lost HMRC UTR number - company corporation tax UTR and personal Self Assessment UTR - how to find or recover it from
India - priority sweep ac395 (7 Dec) found 'hmrc self assessment lost utr number', 'hmrc lost utr number online', 'hmrc utr number lost',
'hmrc recover utr number', 'hmrc lost company utr number' in all 7 markets (coverage 0.17-0.40); site has no UTR mention (user priority: UK
incorporation).
Verified / sourced: a UTR (Unique Taxpayer Reference) is a 10-digit number; HMRC posts the company UTR to the registered office after incorporation;
it appears in the company's HMRC online account if set up, and on HMRC letters, and the accountant may hold it; a lost company UTR can be requested
online with the company name and registration number and HMRC posts it to the registered office address; it usually takes around 15 days, longer
for addresses overseas; a personal Self Assessment UTR is separate from the company UTR and can be found in the Personal Tax Account or the HMRC app
(GOV.UK 'Find your UTR number'; Crunch; Xero; FreeAgent; ANNA; Sleek). HMRC phone numbers NOT stated (sources disagree). No fees."""
import advisory_lib as A
from advisory_lib import ul, table, call_box, sources
from build_lib import page, write_page

A.UPDATED = "Last updated: 7 December 2026."
SLUG = "hmrc-lost-utr-number-company-and-self-assessment-how-to-find-or-recover-from-india-2026-registered-office-post-hmrc-app-personal-tax-account"

P = {
    "comp": "uk-ltd-annual-accounts-corporation-tax-companies-house-compliance-for-indian-founders-2026-ct600-deadlines-19-25-percent-late-filing-penalties.html",
    "auth": "companies-house-authentication-code-where-to-find-lost-not-working-request-new-code-from-india-2026-webfiling-gov-uk-one-login-registered-office.html",
    "addr": "uk-director-service-address-meaning-vs-residential-address-registered-office-director-living-in-india-remove-home-address-sr01-2026.html",
    "ctpay": "uk-corporation-tax-payment-due-dates-2026-9-months-1-day-quarterly-instalment-payments-large-very-large-companies-associated-companies-indian-owned.html",
    "vatr": "uk-vat-returns-for-indian-owned-uk-companies-2026-deadline-1-month-7-days-making-tax-digital-late-submission-points-200-penalty.html",
    "form": "uk-incorporation-indian-founder.html",
}
def L(k, t):
    return f'<a href="{P[k]}">{t}</a>'

C = ("WhatsApp +91 78018 87130 or email info@bharatquantumprospera.com with the company name and number, the registered office address and who "
     "receives its post, and any HMRC letters you have. Or book a call directly.")
PAGES = [dict(
    slug=SLUG,
    title="Lost HMRC UTR Number (2026): How to Find or Recover a Company UTR or a Self Assessment UTR from India - Registered Office Post, HMRC Online Account and the HMRC App",
    em="the company UTR goes to the registered office by post - so the fastest fix is usually a letter you already have.",
    kicker="/ Indian founders and directors of UK limited companies, Indian groups with UK subsidiaries &middot; UK incorporation and tax &middot; Updated 2026-12-07",
    lead=("<strong>A UTR (Unique Taxpayer Reference) is the 10-digit number HMRC uses for tax returns. A UK company has its own corporation tax UTR, and an individual who files Self Assessment has a separate personal UTR - the two are not interchangeable. "
          "HMRC posts the company UTR to the registered office after incorporation, so first check old HMRC letters, the company's HMRC online account (if set up) and your accountant's records. If it cannot be found, request it again online with the company name and registration number; HMRC posts it to the registered office, usually in around 15 days and longer for addresses overseas. "
          "A personal Self Assessment UTR can be found in the HMRC personal tax account or the HMRC app. For an Indian-owned company the usual problem is a registered office whose post nobody opens. "
          "CA Durgesh Chavda's team recovers UTRs, sets up HMRC online access and keeps the corporation tax, VAT and Companies House records together.</strong>"),
    sections=[
        ("/ Finding a lost UTR", "As described by GOV.UK and common guides.",
         table(["UTR", "Where to look first", "If lost"], [
             ["Company (corporation tax)", "HMRC letters to the registered office, HMRC online account, accountant", "Request online with company name and number - posted to registered office"],
             ["Personal (Self Assessment)", "HMRC personal tax account, HMRC app, past returns", "Use the HMRC online services for individuals"]])
         + table(["Point", "Position"], [
             ["Format", "10 digits"],
             ["Company UTR sent to", "The registered office, by post"],
             ["Typical wait after re-request", "Around 15 days; longer for overseas addresses"],
             ["Company vs personal", "Separate numbers - do not mix them up"]])
         + ul("<strong>Corporation tax returns:</strong> see " + L("comp", "UK Ltd accounts and corporation tax") + ".",
              "<strong>Paying corporation tax:</strong> see " + L("ctpay", "UK corporation tax payment dates") + ".")),
        ("/ Practical points from India", "Make sure HMRC post reaches someone.",
         ul("<strong>Registered office post:</strong> use an address where HMRC and Companies House letters are opened and scanned promptly.",
            "<strong>Set up HMRC online access:</strong> once the UTR arrives, register the company for HMRC online services so the number stays visible.",
            "<strong>Keep a records sheet:</strong> company number, UTR, VAT number, PAYE references and authentication code in one secure place.",
            "<strong>Companies House code:</strong> see " + L("auth", "authentication code") + "; addresses - see " + L("addr", "director service address") + ".",
            "<strong>VAT:</strong> see " + L("vatr", "UK VAT returns") + ".",
            "<strong>New company:</strong> see " + L("form", "UK company formation from India") + ".")
         + call_box("UK tax references and HMRC access", ["Company and personal UTR recovery",
                                                           "HMRC online account set-up",
                                                           "Registered office post handling",
                                                           "CT600 and VAT filings",
                                                           "Records sheet for all UK references"],
                    "Company number, registered office, letters.")
         + sources("GOV.UK - Find your UTR number; Crunch - how to find and use your company UTR; Xero - missing UTR numbers; FreeAgent, ANNA and Sleek guides to UTR numbers; site guides on UK company compliance.")),
    ],
    faqs=[("How do I find my company UTR number?", "Check HMRC letters sent to the registered office, the company's HMRC online account and your accountant's records; if it is lost, request it again online with the company name and registration number."),
          ("How long does it take to get a lost company UTR?", "HMRC posts it to the registered office, usually in around 15 days, and longer for addresses overseas."),
          ("Where is my personal Self Assessment UTR?", "In your HMRC personal tax account or the HMRC app, and on previous returns and HMRC letters."),
          ("Is the company UTR the same as my personal UTR?", "No. The company has its own corporation tax UTR; an individual filing Self Assessment has a separate one."),
          ("Can HMRC send the company UTR to India?", "It is posted to the company's registered office, so make sure someone there opens and forwards HMRC post."),
          ("What should I send to start?", "WhatsApp +91 78018 87130 or email info@bharatquantumprospera.com with the company number and registered office details. Or book a call directly.")],
    related=[(P["comp"], "UK Ltd accounts and corporation tax"),
             (P["auth"], "Companies House authentication code"),
             (P["addr"], "UK director service address"),
             (P["form"], "UK company formation from India")],
    cta_h="Lost your HMRC UTR?", cta_b=C,
    keywords="hmrc lost utr number, hmrc self assessment lost utr number, hmrc lost utr number online, hmrc recover utr number, hmrc lost company utr number, utr number lost, find company utr number, corporation tax utr, personal utr hmrc app, uk company utr from india",
    desc="Lost HMRC UTR number (2026): company corporation tax UTR posted to the registered office - check letters, HMRC online account or accountant, or request again online (about 15 days, longer overseas); personal Self Assessment UTR in the personal tax account or HMRC app - for Indian-owned UK companies.",
    howto={"name": "How to recover a lost UTR from India", "description": "Search, request, receive, secure.", "steps": [
        {"name": "Search", "text": "Check HMRC letters, the HMRC online account and your accountant's records."},
        {"name": "Request", "text": "Request the company UTR again online with the company name and registration number."},
        {"name": "Receive", "text": "Have the registered office open and scan the HMRC letter when it arrives."},
        {"name": "Secure", "text": "Set up HMRC online access and record the UTR with the other UK references."}]})]

for p in PAGES:
    html = page(slug=p["slug"], title=p["title"], description=p["desc"], keywords=p["keywords"], hero_kicker=p["kicker"],
                hero_title_html=f'{p["title"]}, <em>{p["em"]}</em>', hero_lead=p["lead"], sections=p["sections"], faqs=p["faqs"],
                related=[(h, "Related", t) for h, t in p["related"]], cta_headline=p["cta_h"], cta_body=p["cta_b"], howto=p["howto"])
    write_page(p["slug"], html)
print("Batch ZZZJ complete")
