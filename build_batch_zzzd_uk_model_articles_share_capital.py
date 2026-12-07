# -*- coding: utf-8 -*-
"""Batch ZZZD (7 Dec 2026): UK model articles of association and share capital - what model articles are, when they apply, when Indian founders
need bespoke articles, minimum share capital, finding a company's articles - priority sweep ac393 (7 Dec) found 'what are model articles of
association', 'uk company model articles of association', 'uk ltd minimum share capital', 'how do i find the articles of association of a company'
in all 7 markets (coverage 0.33-0.50); site UK formation page mentions share capital in one line only (user priority: UK incorporation).
Verified / sourced: the Companies (Model Articles) Regulations 2008 (SI 2008/3229), made 16 December 2008, in force 1 October 2009, prescribe
default articles that apply to limited companies that do not register their own; GOV.UK publishes the model articles for private companies limited
by shares, with the current version applying to companies incorporated on or after 28 April 2013 (legislation.gov.uk; GOV.UK; Wikipedia summary);
public companies need allotted share capital of at least the authorised minimum of GBP 50,000 before trading, a quarter paid up (Companies Act 2006
Part 20 Chapter 2, s763; secondary source) - statutory capital rule, not a fee. Private companies have no statutory minimum share capital - many
start with one share (site page says GBP 1) - stated generally; return of allotment (SH01) within one month of allotting new shares - stated
generally (Companies Act 2006 s555). Articles are on the public register in the company's filing history - stated generally. No fees."""
import advisory_lib as A
from advisory_lib import ul, table, call_box, sources
from build_lib import page, write_page

A.UPDATED = "Last updated: 7 December 2026."
SLUG = "uk-company-model-articles-of-association-and-share-capital-2026-what-model-articles-are-bespoke-articles-for-indian-founders-minimum-share-capital"

P = {
    "form": "uk-incorporation-indian-founder.html",
    "psc": "uk-ltd-indian-subsidiary-psc-filing-ca.html",
    "cs01": "uk-confirmation-statement-cs01-for-indian-owned-companies-2026-what-it-is-14-day-deadline-lawful-purpose-statement-registered-email-late-filing-risk.html",
    "addr": "uk-director-service-address-meaning-vs-residential-address-registered-office-director-living-in-india-remove-home-address-sr01-2026.html",
    "div": "uk-dividends-to-indian-resident-shareholders-2026-no-uk-withholding-tax-non-resident-tax-credit-change-taxed-in-india-schedule-fa-odi-repatriation.html",
    "auth": "companies-house-authentication-code-where-to-find-lost-not-working-request-new-code-from-india-2026-webfiling-gov-uk-one-login-registered-office.html",
}
def L(k, t):
    return f'<a href="{P[k]}">{t}</a>'

C = ("WhatsApp +91 78018 87130 or email info@bharatquantumprospera.com with the planned shareholders and their stakes, any investor or co-founder "
     "terms, whether the Indian side invests through ODI, and the company number if it already exists. Or book a call directly.")
PAGES = [dict(
    slug=SLUG,
    title="UK Company Model Articles of Association and Share Capital (2026): What Model Articles Are, When Indian Founders Need Bespoke Articles, Minimum Share Capital, and Finding a Company's Articles",
    em="model articles are a sensible default - but co-founders, investors and Indian ODI rules often need more.",
    kicker="/ Indian founders forming UK limited companies, Indian groups with UK subsidiaries &middot; UK incorporation &middot; Updated 2026-12-07",
    lead=("<strong>Articles of association are a UK company's internal rulebook - directors' powers, decisions, shares and transfers. If a limited company does not register its own, the model articles under the Companies (Model Articles) Regulations 2008 apply automatically; GOV.UK publishes the model articles for private companies limited by shares, with the current version applying to companies incorporated on or after 28 April 2013. "
          "Model articles suit a simple company with one owner. Where there are co-founders, investors, different share classes, vesting or transfer restrictions, bespoke or amended articles (often with a shareholders' agreement) are usually needed. "
          "A private limited company has no statutory minimum share capital - many start with a single share - while a public company needs at least GBP 50,000 of allotted share capital before it can trade. New shares issued later are reported to Companies House on a return of allotment. "
          "Any company's articles can be read in its filing history on the Companies House register. CA Durgesh Chavda's team sets up the share structure and articles alongside the Indian ODI filings.</strong>"),
    sections=[
        ("/ Articles and share capital essentials", "As set out in legislation and GOV.UK guidance.",
         table(["Point", "Position"], [
             ["What articles are", "The company's internal rules on directors, decisions and shares"],
             ["Model articles", "Default articles under the Companies (Model Articles) Regulations 2008"],
             ["When they apply", "If the company does not register its own articles"],
             ["Current private-company version", "Companies incorporated on or after 28 April 2013"],
             ["Private company share capital", "No statutory minimum - often a single share"],
             ["Public company share capital", "At least GBP 50,000 allotted before trading"],
             ["Issuing new shares", "Return of allotment to Companies House"],
             ["Finding articles", "Company filing history on the Companies House register"]])
         + ul("<strong>Forming the company:</strong> see " + L("form", "UK company formation from India") + ".",
              "<strong>People with significant control:</strong> see " + L("psc", "PSC filing") + ".",
              "<strong>Annual confirmation of shareholders:</strong> see " + L("cs01", "UK confirmation statement") + ".")),
        ("/ When Indian founders need more than model articles", "Typical cases.",
         ul("<strong>Co-founders:</strong> leaver provisions, vesting and transfer restrictions are not in the model articles.",
            "<strong>Investors:</strong> preference shares, pre-emption rights, drag and tag rights and investor consents need bespoke drafting.",
            "<strong>Indian parent:</strong> an Indian company investing under ODI should match the UK share terms to its Indian filings.",
            "<strong>Dividends to India:</strong> share classes affect who receives dividends - see " + L("div", "UK dividends to Indian shareholders") + ".",
            "<strong>Company records:</strong> keep the authentication code and director addresses in order - see " + L("auth", "authentication code") + " and " + L("addr", "director service address") + ".")
         + call_box("UK company constitution", ["Model or bespoke articles",
                                                 "Share capital and share classes",
                                                 "Allotments and returns to Companies House",
                                                 "Shareholders' agreement coordination",
                                                 "Indian ODI and FEMA alignment"],
                    "Shareholders, stakes, investor terms, ODI.")
         + sources("Companies (Model Articles) Regulations 2008 (SI 2008/3229) on legislation.gov.uk; GOV.UK - Model articles for private companies limited by shares; Companies Act 2006 Part 20 Chapter 2 (authorised minimum for public companies); site guides on UK company formation and compliance.")),
    ],
    faqs=[("What are model articles of association?", "Default articles set by the Companies (Model Articles) Regulations 2008 that apply to a UK limited company if it does not register its own."),
          ("Should my UK company use model articles?", "They suit a simple company with one owner. With co-founders, investors, share classes or transfer restrictions, bespoke or amended articles are usually better."),
          ("What is the minimum share capital for a UK private limited company?", "There is no statutory minimum - many companies start with a single share. Public companies need at least GBP 50,000 allotted before trading."),
          ("How do I find a company's articles of association?", "Look in the company's filing history on the Companies House register."),
          ("Do I need to tell Companies House when issuing new shares?", "Yes - new allotments are reported on a return of allotment."),
          ("What should I send to start?", "WhatsApp +91 78018 87130 or email info@bharatquantumprospera.com with the shareholders and planned share structure. Or book a call directly.")],
    related=[(P["form"], "UK company formation from India"),
             (P["psc"], "PSC filing"),
             (P["cs01"], "UK confirmation statement"),
             (P["div"], "UK dividends to Indian shareholders")],
    cta_h="Setting up a UK company's share structure?", cta_b=C,
    keywords="what are model articles of association, uk company model articles of association, uk ltd minimum share capital, how do i find the articles of association of a company, model articles private company limited by shares, bespoke articles of association uk, uk company share capital indian founder, return of allotment sh01, public company minimum share capital 50000, articles of association companies house",
    desc="UK model articles of association and share capital (2026): default articles under the 2008 Regulations, current version for companies from 28 April 2013, when Indian founders need bespoke articles, no minimum share capital for private companies (GBP 50,000 for plcs), and finding articles on Companies House.",
    howto={"name": "How to set up articles and share capital for a UK company", "description": "Decide, draft, allot, record.", "steps": [
        {"name": "Decide", "text": "Decide whether model articles fit or bespoke articles are needed."},
        {"name": "Draft", "text": "Draft share classes, transfer rules and investor terms where needed."},
        {"name": "Allot", "text": "Allot shares at incorporation and report later allotments to Companies House."},
        {"name": "Record", "text": "Keep the register of members, PSC details and Indian ODI filings aligned."}]})]

for p in PAGES:
    html = page(slug=p["slug"], title=p["title"], description=p["desc"], keywords=p["keywords"], hero_kicker=p["kicker"],
                hero_title_html=f'{p["title"]}, <em>{p["em"]}</em>', hero_lead=p["lead"], sections=p["sections"], faqs=p["faqs"],
                related=[(h, "Related", t) for h, t in p["related"]], cta_headline=p["cta_h"], cta_body=p["cta_b"], howto=p["howto"])
    write_page(p["slug"], html)
print("Batch ZZZD complete")
