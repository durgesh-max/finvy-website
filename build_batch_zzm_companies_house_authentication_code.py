# -*- coding: utf-8 -*-
"""Batch ZZM (7 Dec 2026): Companies House company authentication code - where to find it, lost, not working, request a new one from India -
priority sweep ac386 (7 Dec) found 'companies house authentication code where to find / not working / letter example / request / lost / reminder'
in all 7 markets (coverage 0.33-0.40); site has no page (user priority: UK incorporation).
Verified / sourced: the company authentication code is a 6-character code used to file online for the company (GOV.UK 'Company authentication
codes for online filing'; Companies House blog); a replacement is requested through WebFiling and sent by post only - not by email or phone
(GOV.UK; 1st Formations; Rapid Formations); it goes to the registered office, or on request to the home address of an active officer (anna.money;
1st Formations); delivery estimates differ (5 vs up to 10 working days) - stated as 'several working days'; WebFiling sign-in requires GOV.UK One
Login since 13 October 2025 and the company code is still entered to file (GOV.UK news; Capium); accounts to be filed through software, with web
and paper filing ending - ACCA had reported 1 April 2027, but ICAEW (9 June 2026) reports the start moved to April 2028 and GOV.UK says the reforms are under review - corrected 7 Dec 2026; director identity verification per site page. No fees."""
import advisory_lib as A
from advisory_lib import ul, table, call_box, sources
from build_lib import page, write_page

A.UPDATED = "Last updated: 7 December 2026."
SLUG = "companies-house-authentication-code-where-to-find-lost-not-working-request-new-code-from-india-2026-webfiling-gov-uk-one-login-registered-office"

P = {
    "form": "uk-incorporation-indian-founder.html",
    "cs01": "uk-confirmation-statement-cs01-for-indian-owned-companies-2026-what-it-is-14-day-deadline-lawful-purpose-statement-registered-email-late-filing-risk.html",
    "comp": "uk-ltd-annual-accounts-corporation-tax-companies-house-compliance-for-indian-founders-2026-ct600-deadlines-19-25-percent-late-filing-penalties.html",
    "idv": "companies-house-identity-verification-director-living-in-india-18-november-2026.html",
    "dormant": "uk-ltd-not-trading-make-it-dormant-or-strike-off-from-india-2026-dormant-accounts-confirmation-statement-hmrc-ds01-gazette-odi-closure.html",
    "psc": "uk-ltd-indian-subsidiary-psc-filing-ca.html",
}
def L(k, t):
    return f'<a href="{P[k]}">{t}</a>'

C = ("WhatsApp +91 78018 87130 or email info@bharatquantumprospera.com with the company name and number, the registered office address, who receives "
     "post there, and the filing you need to make (confirmation statement, accounts or a change of details). Or book a call directly.")
PAGES = [dict(
    slug=SLUG,
    title="Companies House Authentication Code (2026): Where to Find It, Lost or Not Working, and How to Request a New Code from India - WebFiling, GOV.UK One Login and the Registered Office",
    em="the code is posted to the registered office - if nobody reads that post, filings stall.",
    kicker="/ Indian founders and directors of UK limited companies, UK subsidiaries of Indian groups &middot; UK incorporation &middot; Updated 2026-12-07",
    lead=("<strong>The company authentication code is a six-character code Companies House issues to each company; it is entered to file online for that company - confirmation statements, changes of officers or address, and other filings. "
          "It is usually in the incorporation email or letter, or held by the formation agent or accountant. If it is lost or not working, a new code is requested through WebFiling and sent by post only - never by email or phone - to the registered office, or on request to the home address of an active officer; allow several working days. "
          "Since 13 October 2025, signing in to WebFiling needs a GOV.UK One Login, and the company code is still needed to file. "
          "For an Indian-owned company the usual problem is a registered office whose post nobody checks. "
          "CA Durgesh Chavda's team keeps the code, the registered office post and the filing calendar under one roof.</strong>"),
    sections=[
        ("/ Authentication code essentials", "As stated by Companies House and common guides.",
         table(["Point", "Position"], [
             ["What it is", "A six-character code that authorises online filings for the company"],
             ["Where to find it", "Incorporation email or letter, formation agent, or accountant"],
             ["Lost or not working", "Request a new code through WebFiling"],
             ["How it is sent", "By post only - not by email or phone"],
             ["Where it is sent", "Registered office, or the home address of an active officer on request"],
             ["Timing", "Several working days; longer in busy periods"],
             ["Sign-in", "WebFiling needs a GOV.UK One Login (since 13 October 2025)"]])
         + ul("<strong>Company formation:</strong> see " + L("form", "UK company formation from India") + ".",
              "<strong>Confirmation statement:</strong> see " + L("cs01", "UK confirmation statement") + ".",
              "<strong>Director identity verification:</strong> see " + L("idv", "Companies House identity verification") + ".")),
        ("/ Practical points from India", "Keep filings moving.",
         ul("<strong>Registered office post:</strong> use an address where someone opens and scans Companies House letters promptly.",
            "<strong>Protect the code:</strong> anyone with it can file for the company - share it only with the people who file.",
            "<strong>Officer home address:</strong> if the registered office is unreliable, ask for the code to be sent to an active officer's home address.",
            "<strong>Software filing:</strong> accountants filing through software also use the company code; Companies House plans to close web and paper filing of accounts and require software filing - ICAEW reported in June 2026 that the start moved from April 2027 to April 2028, so check GOV.UK for the final date - see" + L("comp", "UK Ltd accounts and corporation tax") + ".",
            "<strong>People with significant control:</strong> see " + L("psc", "PSC filing") + ".",
            "<strong>Not trading:</strong> see " + L("dormant", "dormant company or strike-off") + ".")
         + call_box("UK company records", ["Authentication code request and safekeeping",
                                            "Registered office and post scanning",
                                            "Confirmation statement and officer changes",
                                            "Accounts and CT600 filing",
                                            "Identity verification support for directors"],
                    "Company number, registered office, filing needed.")
         + sources("GOV.UK - Company authentication codes for online filing; Companies House blog on using and protecting the code; GOV.UK news on WebFiling access through GOV.UK One Login; ICAEW (June 2026) on accounts filing changes moving to April 2028; 1st Formations, Rapid Formations and ANNA guides on lost codes; site guides on UK company compliance.")),
    ],
    faqs=[("Where do I find my Companies House authentication code?", "In the incorporation email or letter, or from the formation agent or accountant who set up the company. If none of these has it, request a new code."),
          ("I lost my authentication code - what now?", "Request a new code through WebFiling; it is posted to the registered office, or on request to an active officer's home address."),
          ("Can Companies House email the code or give it by phone?", "No - the code is sent by post only."),
          ("Why is my authentication code not working?", "It may have been replaced by a newer code, mistyped, or entered for the wrong company; request a new code if needed."),
          ("Do I still need the code with GOV.UK One Login?", "Yes. One Login is the sign-in for WebFiling since 13 October 2025, and the company code is still needed to file for the company."),
          ("What should I send to start?", "WhatsApp +91 78018 87130 or email info@bharatquantumprospera.com with the company number and the filing you need. Or book a call directly.")],
    related=[(P["form"], "UK company formation from India"),
             (P["cs01"], "UK confirmation statement"),
             (P["comp"], "UK Ltd accounts and corporation tax"),
             (P["idv"], "Companies House identity verification")],
    cta_h="Locked out of Companies House filing?", cta_b=C,
    keywords="companies house authentication code, companies house authentication code lost, companies house authentication code where to find, companies house authentication code not working, request new companies house authentication code, company authentication code letter, webfiling authentication code, gov.uk one login companies house, authentication code indian director, uk company code from india",
    desc="Companies House authentication code (2026): six-character code to file online; where to find it; lost or not working - request through WebFiling, posted only to the registered office or an active officer's home address; GOV.UK One Login since 13 October 2025; tips for Indian directors.",
    howto={"name": "How to get a new Companies House authentication code from India", "description": "Check, request, receive, file.", "steps": [
        {"name": "Check", "text": "Look in the incorporation email, and ask the formation agent or accountant."},
        {"name": "Request", "text": "Sign in to WebFiling with GOV.UK One Login and request a new code."},
        {"name": "Receive", "text": "Have the registered office scan the letter, or ask for delivery to an active officer's home address."},
        {"name": "File", "text": "Use the new code for the confirmation statement or other filing, and store it securely."}]})]

for p in PAGES:
    html = page(slug=p["slug"], title=p["title"], description=p["desc"], keywords=p["keywords"], hero_kicker=p["kicker"],
                hero_title_html=f'{p["title"]}, <em>{p["em"]}</em>', hero_lead=p["lead"], sections=p["sections"], faqs=p["faqs"],
                related=[(h, "Related", t) for h, t in p["related"]], cta_headline=p["cta_h"], cta_body=p["cta_b"], howto=p["howto"])
    write_page(p["slug"], html)
print("Batch ZZM complete")
