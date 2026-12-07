# -*- coding: utf-8 -*-
"""Batch ZZZH (7 Dec 2026): UK company director resignation - what happens if all directors resign, minimum director rules, notifying Companies House,
how shareholders appoint a replacement - for Indian-owned UK companies - priority sweep ac394 (7 Dec) found 'what happens if all directors resign
from a company uk', 'company director resignation letter template uk' in all 7 markets (coverage 0.50); site covers Indian director resignation
(DIR-11 / DIR-12) but not UK (user priority: UK incorporation).
Verified / sourced: a private company must have at least one director, and at least one director who is a natural person (Companies Act 2006 s154,
s155); if the Secretary of State thinks a company is in breach, a direction under s156 can require compliance, and failing to comply is an offence by
the company and every officer in default (legislation.gov.uk s156); a sole director can resign leaving the company without directors, which breaches
s154/155 and can lead to strike-off (Mondaq practitioner article); Companies House accepts resignations even when no director remains (forum
report - attributed as practitioner experience); shareholders usually appoint new directors under the articles; with no one able to appoint the
company can be in 'directorless limbo' (Sprintlaw). Changes in directors are notified to Companies House within 14 days (Companies Act 2006 s167) -
stated generally; model articles let shareholders appoint by ordinary resolution - stated generally. Identity verification for new directors per site
page. No fees."""
import advisory_lib as A
from advisory_lib import ul, table, call_box, sources
from build_lib import page, write_page

A.UPDATED = "Last updated: 7 December 2026."
SLUG = "what-happens-if-all-directors-resign-uk-company-2026-minimum-one-director-section-154-155-156-notify-companies-house-appoint-replacement-indian-owned"

P = {
    "idv": "companies-house-identity-verification-director-living-in-india-18-november-2026.html",
    "addr": "uk-director-service-address-meaning-vs-residential-address-registered-office-director-living-in-india-remove-home-address-sr01-2026.html",
    "articles": "uk-company-model-articles-of-association-and-share-capital-2026-what-model-articles-are-bespoke-articles-for-indian-founders-minimum-share-capital.html",
    "dormant": "uk-ltd-not-trading-make-it-dormant-or-strike-off-from-india-2026-dormant-accounts-confirmation-statement-hmrc-ds01-gazette-odi-closure.html",
    "cs01": "uk-confirmation-statement-cs01-for-indian-owned-companies-2026-what-it-is-14-day-deadline-lawful-purpose-statement-registered-email-late-filing-risk.html",
    "india": "director-resignation-removal-india-dir-11-dir-12-section-168-169-resident-director-2026.html",
    "form": "uk-incorporation-indian-founder.html",
}
def L(k, t):
    return f'<a href="{P[k]}">{t}</a>'

C = ("WhatsApp +91 78018 87130 or email info@bharatquantumprospera.com with the company number, the directors and shareholders today, who is "
     "resigning and when, and who could take over. Or book a call directly.")
PAGES = [dict(
    slug=SLUG,
    title="What Happens If All Directors Resign from a UK Company (2026): The One-Director Rule, Sections 154 to 156, Notifying Companies House, and Appointing a Replacement - for Indian-Owned Companies",
    em="a UK company cannot legally run without a director - line up the replacement before the last one leaves.",
    kicker="/ Indian founders and groups with UK limited companies, directors planning to step down &middot; UK incorporation &middot; Updated 2026-12-07",
    lead=("<strong>A UK private company must have at least one director, and at least one director must be a natural person (Companies Act 2006, sections 154 and 155). A director can resign, but if every director goes, the company is left in breach. The Secretary of State can direct the company to appoint a director under section 156, and ignoring that direction is an offence by the company and its officers in default; a directorless company also risks being struck off. "
          "Companies House is reported to accept resignations even when they leave no director, so the filing system will not stop it. "
          "The fix is for the shareholders - often the Indian parent or founder - to appoint a new director under the company's articles and notify Companies House, which generally must be told of changes in directors within 14 days. New directors also need to complete identity verification. "
          "CA Durgesh Chavda's team plans director changes for Indian-owned UK companies so the company is never left without a director.</strong>"),
    sections=[
        ("/ The rules", "As set out in the Companies Act 2006 and practitioner guidance.",
         table(["Point", "Position"], [
             ["Minimum directors (private company)", "At least one"],
             ["Natural person", "At least one director must be an individual"],
             ["If no director remains", "Company is in breach of sections 154 and 155"],
             ["Enforcement", "Section 156 direction; non-compliance is an offence"],
             ["Other risk", "Company can be struck off"],
             ["Who appoints", "Usually the shareholders, under the articles"],
             ["Notify Companies House", "Changes in directors, generally within 14 days"]])
         + ul("<strong>Articles and shareholder powers:</strong> see " + L("articles", "UK model articles of association") + ".",
              "<strong>Identity verification for the new director:</strong> see " + L("idv", "Companies House identity verification") + ".",
              "<strong>Director addresses:</strong> see " + L("addr", "UK director service address") + ".")),
        ("/ Practical points for Indian-owned UK companies", "Change directors without a gap.",
         ul("<strong>Appoint first, resign second:</strong> appoint the new director before the outgoing one leaves.",
            "<strong>Shareholder decision:</strong> where an Indian company is the shareholder, its board approves the appointment and signs the shareholder resolution.",
            "<strong>Resignation letter:</strong> a short, dated letter to the company stating the effective date is enough; the company then notifies Companies House.",
            "<strong>Already directorless:</strong> shareholders should appoint a director promptly; if no one can appoint, take advice on the articles and the options.",
            "<strong>Annual records:</strong> confirm directors each year - see " + L("cs01", "UK confirmation statement") + ".",
            "<strong>Winding down instead:</strong> see " + L("dormant", "dormant or strike-off") + "; for Indian companies see " + L("india", "director resignation in India") + ".")
         + call_box("UK director changes", ["Planning director changes",
                                             "Shareholder resolutions and appointment letters",
                                             "Companies House appointment and termination filings",
                                             "Identity verification support",
                                             "Strike-off where the company is no longer needed"],
                    "Company, directors, shareholders, timing.")
         + sources("Companies Act 2006 sections 154, 155, 156 and 167 (legislation.gov.uk); GOV.UK - Appoint directors and a company secretary; Mondaq - When a sole director is left holding the baby; Sprintlaw - Can a company have no directors; AccountingWEB discussion on companies with no officers; site guides on UK company compliance.")),
    ],
    faqs=[("What happens if all directors resign from a UK company?", "The company is left in breach of the rule that a private company must have at least one director who is a natural person; it can be directed to appoint one, failure is an offence, and the company risks strike-off."),
          ("How many directors does a UK private company need?", "At least one, and at least one director must be an individual (a natural person)."),
          ("Will Companies House stop the last director from resigning?", "Practitioners report that Companies House accepts the resignation filing even if no director remains - so plan the replacement first."),
          ("Who can appoint a new director?", "Usually the shareholders under the company's articles - for an Indian-owned company, often the Indian parent or founder."),
          ("How quickly must Companies House be told about director changes?", "Generally within 14 days of the change."),
          ("What should I send to start?", "WhatsApp +91 78018 87130 or email info@bharatquantumprospera.com with the company number and the planned change. Or book a call directly.")],
    related=[(P["articles"], "UK model articles of association"),
             (P["idv"], "Companies House identity verification"),
             (P["cs01"], "UK confirmation statement"),
             (P["form"], "UK company formation from India")],
    cta_h="Changing directors of a UK company?", cta_b=C,
    keywords="what happens if all directors resign from a company uk, company director resignation letter template uk, uk company minimum one director, sole director resign uk company, section 154 companies act, section 156 direction appoint director, notify companies house director change 14 days, appoint new director uk company shareholders, indian owned uk company director change, directorless company uk",
    desc="What happens if all directors resign from a UK company (2026): at least one director (a natural person) is required under sections 154-155; section 156 directions and offences; strike-off risk; shareholders appoint a replacement; tell Companies House within 14 days - for Indian-owned companies.",
    howto={"name": "How to change directors without leaving a UK company directorless", "description": "Plan, appoint, resign, notify.", "steps": [
        {"name": "Plan", "text": "Agree who will replace the outgoing director and check the articles."},
        {"name": "Appoint", "text": "Shareholders or the board appoint the new director, who completes identity verification."},
        {"name": "Resign", "text": "The outgoing director resigns by letter with an effective date after the appointment."},
        {"name": "Notify", "text": "File the appointment and termination with Companies House, generally within 14 days."}]})]

for p in PAGES:
    html = page(slug=p["slug"], title=p["title"], description=p["desc"], keywords=p["keywords"], hero_kicker=p["kicker"],
                hero_title_html=f'{p["title"]}, <em>{p["em"]}</em>', hero_lead=p["lead"], sections=p["sections"], faqs=p["faqs"],
                related=[(h, "Related", t) for h, t in p["related"]], cta_headline=p["cta_h"], cta_body=p["cta_b"], howto=p["howto"])
    write_page(p["slug"], html)
print("Batch ZZZH complete")
