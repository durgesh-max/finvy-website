# -*- coding: utf-8 -*-
"""Batch ZZZR (7 Dec 2026): Companies House compulsory strike off - the first Gazette notice, how to stop it, final Gazette and dissolution, bona
vacantia, and restoring a dissolved company - for Indian-owned UK companies - priority sweep ac400 (7 Dec) found 'companies house first gazette
notice for compulsory strike off', 'what does this mean', 'how to stop compulsory strike off', 'companies house compulsory strike off process', 'can
you reopen a dissolved company uk', 'uk dissolved company restoration', 'gov uk company restoration guide' in all 7 markets (coverage 0.30-0.50); site
dormant / strike-off page covers voluntary DS01 only (user priority: UK incorporation).
Verified / sourced: companies that do not file accounts or confirmation statements normally get two letters, then the registrar publishes a first
Gazette notice of intended strike-off; objections should reach Companies House as early as possible and at least two weeks before the notice
expiry; an objection can delay strike-off (Companies House guidance; GOV.UK 'Strike off, dissolution and restoration'; Tide; Begbies Traynor); the
company is struck off not less than two months after the notice, and dissolved on publication of the final notice; assets of a dissolved company
pass to the Crown as bona vacantia (GOV.UK; Companies Act 2006 Part 31); restoration needs, among other conditions, Crown representative consent where
property vested as bona vacantia (Part 31); administrative restoration and court restoration generally within six years of dissolution - Companies
Act 2006 ss1024 and 1030, with exceptions - stated generally and attributed to the Act. Objection delay length and fees NOT stated. No fees."""
import advisory_lib as A
from advisory_lib import ul, table, call_box, sources
from build_lib import page, write_page

A.UPDATED = "Last updated: 7 December 2026."
SLUG = "companies-house-first-gazette-notice-compulsory-strike-off-how-to-stop-it-dissolution-bona-vacantia-restore-dissolved-uk-company-from-india-2026"

P = {
    "dormant": "uk-ltd-not-trading-make-it-dormant-or-strike-off-from-india-2026-dormant-accounts-confirmation-statement-hmrc-ds01-gazette-odi-closure.html",
    "accts": "how-to-file-dormant-company-accounts-with-companies-house-from-india-2026-aa02-eligibility-9-month-deadline-when-to-file-late-penalties-software-filing-2028.html",
    "cs01": "uk-confirmation-statement-cs01-for-indian-owned-companies-2026-what-it-is-14-day-deadline-lawful-purpose-statement-registered-email-late-filing-risk.html",
    "appeal": "appeal-uk-late-filing-penalty-companies-house-accounts-hmrc-corporation-tax-ct600-2026-exceptional-circumstances-reasonable-excuse-letter-april-2026-increase.html",
    "resign": "what-happens-if-all-directors-resign-uk-company-2026-minimum-one-director-section-154-155-156-notify-companies-house-appoint-replacement-indian-owned.html",
    "comp": "uk-ltd-annual-accounts-corporation-tax-companies-house-compliance-for-indian-founders-2026-ct600-deadlines-19-25-percent-late-filing-penalties.html",
}
def L(k, t):
    return f'<a href="{P[k]}">{t}</a>'

C = ("WhatsApp +91 78018 87130 or email info@bharatquantumprospera.com with the company number, the Gazette notice date, which filings are "
     "overdue, whether the company has a bank account or assets, and whether you want to keep or close it. Or book a call directly - speed matters.")
PAGES = [dict(
    slug=SLUG,
    title="Companies House First Gazette Notice for Compulsory Strike Off (2026): What It Means, How to Stop It, Dissolution and Bona Vacantia, and Restoring a Dissolved UK Company - for Indian-Owned Companies",
    em="a first Gazette notice means the registrar intends to strike the company off - act within weeks, not months.",
    kicker="/ Indian founders and groups with UK limited companies that missed filings &middot; UK incorporation &middot; Updated 2026-12-07",
    lead=("<strong>When a UK company does not file its accounts or confirmation statement, Companies House normally sends two letters and then publishes a first Gazette notice saying the registrar intends to strike the company off. Unless the problem is fixed or an objection succeeds, the company is struck off not less than two months later and dissolved when a final notice is published. "
          "To stop it, file the overdue documents straight away and, if more time is needed, object to Companies House as early as possible - at least two weeks before the notice expires. "
          "Once dissolved, the company's assets - including any bank balance - pass to the Crown as bona vacantia. A dissolved company can be restored, administratively or by court order, generally within six years of dissolution under the Companies Act 2006, with conditions such as bringing filings up to date and Crown consent where property has passed to the Crown. "
          "CA Durgesh Chavda's team files overdue documents, lodges objections, and handles restoration or an orderly closure for Indian-owned UK companies.</strong>"),
    sections=[
        ("/ Compulsory strike off - stage by stage", "As described by Companies House and GOV.UK.",
         table(["Stage", "What happens", "What to do"], [
             ["Missed filings", "Companies House sends reminder letters", "File the overdue accounts or confirmation statement"],
             ["First Gazette notice", "Registrar announces intended strike-off", "File now; object at least two weeks before expiry if needed"],
             ["About two months later", "Company can be struck off", "Too late for simple fixes - restoration needed"],
             ["Final Gazette notice", "Company is dissolved", "Assets pass to the Crown (bona vacantia)"],
             ["After dissolution", "Restoration possible, generally within six years", "Administrative or court restoration"]])
         + ul("<strong>Overdue accounts:</strong> see " + L("accts", "filing dormant accounts") + " and " + L("comp", "UK Ltd accounts and corporation tax") + ".",
              "<strong>Overdue confirmation statement:</strong> see " + L("cs01", "UK confirmation statement") + ".")),
        ("/ Practical points for Indian-owned companies", "Decide quickly: keep or close.",
         ul("<strong>Want to keep it:</strong> file everything overdue at once and confirm the registered office receives post.",
            "<strong>Want to close it:</strong> a voluntary strike-off (DS01) or dormant route is cleaner than letting it be struck off - see " + L("dormant", "dormant or strike-off") + ".",
            "<strong>Move money first:</strong> bank balances in a dissolved company pass to the Crown - deal with them before dissolution.",
            "<strong>Indian parent:</strong> ODI records and Indian reporting need updating whether the company is restored or closed.",
            "<strong>No directors:</strong> appoint one before filing - see " + L("resign", "if all directors resign") + ".",
            "<strong>Penalties:</strong> late filing penalties still apply - see " + L("appeal", "appealing UK late filing penalties") + ".")
         + call_box("Strike-off and restoration", ["Overdue filings brought up to date",
                                                    "Objection to compulsory strike-off",
                                                    "Administrative or court restoration",
                                                    "Voluntary strike-off when closing",
                                                    "Indian ODI and FEMA updates"],
                    "Company number, notice date, overdue items.")
         + sources("GOV.UK - Strike off, dissolution and restoration; GOV.UK - Restoring a company to the Companies House register and company restoration guide; Companies Act 2006 Part 31 (legislation.gov.uk); Tide and Begbies Traynor guides on the first Gazette notice; site guides on UK company compliance.")),
    ],
    faqs=[("What is a first Gazette notice for compulsory strike off?", "A public notice that the registrar intends to strike the company off the register, usually because accounts or confirmation statements are overdue."),
          ("How do I stop a compulsory strike off?", "File the overdue documents immediately and, if you need time, object to Companies House as early as possible - at least two weeks before the notice expires."),
          ("How long after the first Gazette notice is a company struck off?", "Not less than two months after the notice, unless the strike-off is stopped or delayed; it is dissolved when the final notice is published."),
          ("What happens to the money in a dissolved company?", "Its assets, including bank balances, pass to the Crown as bona vacantia."),
          ("Can a dissolved UK company be restored?", "Yes, administratively or by court order, generally within six years of dissolution, subject to conditions such as updated filings and Crown consent where property passed to the Crown."),
          ("What should I send to start?", "WhatsApp +91 78018 87130 or email info@bharatquantumprospera.com with the company number and the notice date. Or book a call directly.")],
    related=[(P["dormant"], "Make a UK Ltd dormant or strike it off"),
             (P["accts"], "Filing dormant company accounts"),
             (P["cs01"], "UK confirmation statement"),
             (P["appeal"], "Appealing UK late filing penalties")],
    cta_h="Received a first Gazette notice?", cta_b=C,
    keywords="companies house first gazette notice for compulsory strike off, what does first gazette notice mean, how to stop compulsory strike off, companies house compulsory strike off process, companies house final gazette notice, can you reopen a dissolved company uk, uk dissolved company restoration, gov uk company restoration guide, bona vacantia company assets, why would a company be struck off companies house",
    desc="Companies House first Gazette notice for compulsory strike off (2026): what it means, how to stop it (file overdue documents, object at least two weeks before expiry), dissolution about two months later, bona vacantia, and restoring a dissolved company generally within six years - for Indian-owned UK companies.",
    howto={"name": "How to respond to a first Gazette notice", "description": "File, object, decide, protect.", "steps": [
        {"name": "File", "text": "File the overdue accounts and confirmation statement immediately."},
        {"name": "Object", "text": "If more time is needed, object to Companies House at least two weeks before the notice expires."},
        {"name": "Decide", "text": "Decide whether to keep the company or close it properly by voluntary strike-off."},
        {"name": "Protect", "text": "Move bank balances and update Indian ODI records before any dissolution."}]})]

for p in PAGES:
    html = page(slug=p["slug"], title=p["title"], description=p["desc"], keywords=p["keywords"], hero_kicker=p["kicker"],
                hero_title_html=f'{p["title"]}, <em>{p["em"]}</em>', hero_lead=p["lead"], sections=p["sections"], faqs=p["faqs"],
                related=[(h, "Related", t) for h, t in p["related"]], cta_headline=p["cta_h"], cta_body=p["cta_b"], howto=p["howto"])
    write_page(p["slug"], html)
print("Batch ZZZR complete")
