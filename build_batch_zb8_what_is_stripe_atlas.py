# -*- coding: utf-8 -*-
"""Batch ZB8 (9 Dec 2026): rebuild of what-is-stripe-atlas.html (same URL) - the old hand-written page was thin and carried an
ICAI-unsafe comparison line ('BQP is better') and a firm-experience claim ('many founders do'). GSC (28 days to 6 Dec 2026): the page
earned 1,249 impressions at average position 8.1 but only 2 clicks (0.2% CTR) - queries 'stripe atlas' (955), 'what is stripe atlas' (83),
'what is stripe atlas and who is it for?' (79), 'atlas stripe' (53). New copy is answer-first and adds Stripe's own Indian-resident route.
Sourced: Stripe Atlas pages and docs (docs.stripe.com/atlas, /atlas/signup: Delaware C corporation or LLC, Atlas files the formation and
obtains the EIN by filing Form SS-4, first year of registered agent service, founder equity documents, 83(b) filing for standard
C corporations, payments and banking can start before the EIN arrives); Stripe 'Incorporate a US company with Indian resident founders'
(docs.stripe.com/atlas/indian-founder-guide) and Stripe support 'FAQ for Indian Founders using Stripe Atlas': guide applies to FEMA
residents; each founder forms an Indian LLP, LLPs bank with the same AD bank, obtain a UIN and buy stock in the US C corporation
('Subsidiary' application); Atlas does not file 83(b) elections for subsidiaries but gives a template; share certificate to the AD bank
within 6 months of remittance; two annual filings - APR with the AD bank by 31 December and FLA with the RBI by 15 July; an Indian
private limited subsidiary is suggested for operations in India; Atlas does not give legal, tax or accounting advice. Delaware
corporation annual report and franchise tax due 1 March (Delaware Division of Corporations; site delaware-franchise-tax-calculator).
No Stripe or government fees quoted."""
import advisory_lib as A
from advisory_lib import ul, table, call_box, sources
from build_lib import page, write_page

A.UPDATED = "Last updated: 9 December 2026."
SLUG = "what-is-stripe-atlas"

P = {
    "usinc": "us-incorporation-for-indian-founders.html",
    "alt": "stripe-atlas-alternative-india.html",
    "apr": "form-odi-apr-annual-performance-report-india-2026.html",
    "fla": "fla-return-foreign-liabilities-assets-rbi-india.html",
    "f5472": "file-form-5472-foreign-owned-us-llc.html",
    "frtax": "delaware-franchise-tax-calculator.html",
    "cvl": "delaware-c-corp-vs-llc.html",
    "flip": "how-to-flip-indian-company-to-us.html",
    "doola": "stripe-atlas-vs-doola.html",
}
def L(k, t):
    return f'<a href="{P[k]}">{t}</a>'

C = ("WhatsApp +91 78018 87130 or email info@bharatquantumprospera.com with where each founder lives, whether you want a C corporation "
     "or an LLC, whether you plan to raise US venture funding, and whether you will operate from India. Or book a call directly.")
PAGES = [dict(
    slug=SLUG,
    title="What Is Stripe Atlas and Who Is It For? (2026 Guide for Indian Founders)",
    em="a fast way to form a Delaware company - the India-side and yearly compliance are still yours.",
    kicker="/ Founders in India and abroad &middot; US incorporation &middot; Updated 2026-12-09",
    lead=("<strong>Stripe Atlas is Stripe's online service for forming a US company. It forms a Delaware C corporation or LLC, obtains the EIN from the IRS, provides the first year of registered agent service and founder equity documents, and for standard C corporations files the 83(b) election. You can start taking payments with Stripe and open a bank account before the EIN arrives. "
          "It suits founders who want a Delaware entity quickly, especially a C corporation for US investors. "
          "What it does not do is run the company year after year: US tax returns (Form 1120, Form 5472 where foreign-owned), the Delaware annual report and franchise tax, bookkeeping, and - for founders resident in India - the RBI overseas investment filings. Stripe says Atlas does not give legal, tax or accounting advice. "
          "CA Durgesh Chavda's team works with Indian founders on the India-side ODI route, the APR and FLA filings, and the US returns, whether the company was formed through Atlas or otherwise.</strong>"),
    sections=[
        ("/ What Stripe Atlas covers - and what it leaves to you", "Formation is one step; compliance runs every year.",
         table(["Item", "Stripe Atlas", "Who handles it after formation"], [
             ["Entity formation", "Delaware C corporation or LLC filed with Delaware", "-"],
             ["EIN", "Obtained by Atlas (Form SS-4)", "-"],
             ["Registered agent", "First year included", "Renewal each year after that"],
             ["Founder equity and 83(b)", "Equity documents; 83(b) filed for standard C corporations (template only for the Indian subsidiary route)", "Founder signs and keeps records"],
             ["Payments and banking", "Stripe payments and bank partners, usable before the EIN arrives", "Bank KYC and reconciliation"],
             ["US tax returns", "Not covered", "Form 1120 (C corporation) or pro forma 1120 with " + L("f5472", "Form 5472") + " for a foreign-owned LLC"],
             ["Delaware annual report and franchise tax", "Not covered", "Corporations: due 1 March - see " + L("frtax", "franchise tax calculator")],
             ["India-side (residents)", "Not covered", "ODI reporting, " + L("apr", "APR") + " by 31 December, " + L("fla", "FLA") + " by 15 July"]])
         + ul("<strong>Who it suits:</strong> founders who want a Delaware C corporation for US investors, US customers paying by card, and a quick online process.",
              "<strong>Think twice if:</strong> you need advice on the structure itself - C corporation or LLC (" + L("cvl", "compare them") + "), whether to flip an existing Indian company (" + L("flip", "India-to-US flip") + "), or how profits will move back to India.",
              "<strong>Comparing services:</strong> see " + L("alt", "Stripe Atlas alternatives for Indian founders") + " and " + L("doola", "Stripe Atlas vs doola") + ".")),
        ("/ Stripe Atlas for founders resident in India", "Stripe publishes a separate route for FEMA residents.",
         ul("<strong>Who it applies to:</strong> Stripe's Indian-founder guide applies to people who are resident in India for FEMA purposes; founders living abroad need no extra India-side steps under that guide.",
            "<strong>The route Stripe describes:</strong> each founder forms an Indian LLP, the LLPs open accounts with the same authorised dealer (AD) bank, obtain a unique identification number (UIN) and buy shares in the US C corporation - applied for as a 'Subsidiary' on Atlas.",
            "<strong>After the remittance:</strong> the share certificate goes to the AD bank within six months of the payment, according to Stripe's guide.",
            "<strong>Every year:</strong> an Annual Performance Report (" + L("apr", "APR") + ") through the AD bank by 31 December and the " + L("fla", "FLA return") + " to the RBI by 15 July.",
            "<strong>Operating from India:</strong> Stripe suggests an Indian private limited subsidiary of the US company for local operations - which brings transfer pricing and Indian company compliance.",
            "<strong>83(b):</strong> Atlas does not file 83(b) elections for subsidiaries but provides a template.",
            "<strong>Other routes:</strong> whether Stripe's LLP route or another overseas investment route fits depends on the founders' facts - check before you remit.")
         + call_box("Forming a US company with Stripe Atlas from India", ["C corporation or LLC, and who should hold the shares", "Stripe's LLP route or another ODI route", "AD bank, UIN and share certificate timing", "APR, FLA and US tax return calendar", "Indian subsidiary and transfer pricing if you operate from India"],
                    "Founder residency details, planned shareholding, whether you will raise US funding, where customers and the team are.")
         + sources("Stripe - Stripe Atlas product page and Atlas documentation (docs.stripe.com/atlas and /atlas/signup: Delaware C corporation or LLC, EIN via Form SS-4, first-year registered agent, founder equity documents, 83(b) for standard C corporations, payments and banking before the EIN); Stripe - Incorporate a US company with Indian resident founders (docs.stripe.com/atlas/indian-founder-guide) and Stripe support - FAQ for Indian Founders using Stripe Atlas (LLP route, UIN, Form FC, share certificate within 6 months, APR by 31 December, FLA by 15 July, Indian subsidiary for local operations, no 83(b) filing for subsidiaries, no legal or tax advice); Delaware Division of Corporations - annual report and franchise tax due 1 March for corporations.")),
    ],
    faqs=[
        ("What is Stripe Atlas?", "Stripe's online service for forming a US company: it files a Delaware C corporation or LLC, obtains the EIN, gives a first year of registered agent service and founder equity documents, and connects the company to Stripe payments and banking."),
        ("Who is Stripe Atlas for?", "Founders anywhere who want a Delaware entity quickly, especially a C corporation for US investors and card payments. Founders resident in India must follow Stripe's separate overseas-investment route."),
        ("Can Indian residents use Stripe Atlas?", "Yes. Stripe publishes a route for FEMA residents in which each founder forms an Indian LLP that buys shares in the US C corporation through an AD bank with a UIN, followed by annual APR and FLA filings."),
        ("Does Stripe Atlas file my US taxes?", "No. Atlas forms the company; Form 1120 or Form 5472, the Delaware annual report and franchise tax, and bookkeeping are separate. Stripe says Atlas does not give legal, tax or accounting advice."),
        ("Can I take payments before the EIN arrives?", "Yes, according to Stripe - Atlas companies can start accepting payments and open bank accounts with partner banks before the IRS issues the EIN."),
        ("How do I start?", C),
    ],
    related=[(P["usinc"], "US incorporation for Indian founders"), (P["alt"], "Stripe Atlas alternatives for Indian founders"), (P["apr"], "ODI APR filing"), (P["f5472"], "Form 5472 for foreign-owned LLCs")],
    cta_h="Formed through Atlas? Keep the compliance on track",
    cta_b="CA Durgesh Chavda's team handles the India-side ODI filings, APR and FLA, and the US returns for founders' Delaware companies.",
    keywords="stripe atlas, what is stripe atlas, what is stripe atlas and who is it for, stripe atlas india, stripe atlas indian founders, stripe atlas odi, stripe atlas llp route, stripe atlas apr fla, atlas stripe, ca durgesh chavda",
    desc="What is Stripe Atlas? It forms a Delaware C corp or LLC, gets the EIN and sets up payments - but not your US tax returns, Delaware franchise tax or India ODI filings. Who it suits, and Stripe's route for Indian residents (2026).",
    howto={"name": "How an Indian-resident founder uses Stripe Atlas", "description": "Stripe's published route, step by step.", "steps": [
        {"name": "Form the Indian LLP", "text": "Each founder forms an Indian LLP and opens an account with the same AD bank."},
        {"name": "Apply on Atlas", "text": "Apply for a US C corporation as a 'Subsidiary' owned by the LLPs."},
        {"name": "Invest through the AD bank", "text": "Obtain the UIN, remit for the shares and give the share certificate to the AD bank within six months."},
        {"name": "File every year", "text": "File the APR by 31 December, the FLA by 15 July, and the US tax return and Delaware annual report."}]},
)]

for p in PAGES:
    html = page(slug=p["slug"], title=p["title"], description=p["desc"], keywords=p["keywords"], hero_kicker=p["kicker"],
                hero_title_html=f'{p["title"]}, <em>{p["em"]}</em>', hero_lead=p["lead"], sections=p["sections"], faqs=p["faqs"],
                related=[(h, "Related", t) for h, t in p["related"]], cta_headline=p["cta_h"], cta_body=p["cta_b"], howto=p["howto"])
    write_page(p["slug"], html)
print("Batch ZB8 complete")
