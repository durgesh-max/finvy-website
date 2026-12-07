# -*- coding: utf-8 -*-
"""Batch ZZZQ (7 Dec 2026): Appealing UK late filing penalties - Companies House accounts penalties and HMRC corporation tax (CT600) penalties -
grounds, process, what to include in an appeal letter, and the April 2026 increase in HMRC penalties - for Indian-owned UK companies - priority sweep
ac399 (7 Dec) found 'companies house late filing penalty appeal letter example', 'hmrc corporation tax penalty appeal letter template / form /
address' in all 7 markets (coverage 0.43-0.50); site UK pages mention penalties but not appeals (user priority: UK incorporation).
Verified / sourced: Companies House - appeals online or by email; one appeal per penalty notice; succeeds only if circumstances were exceptional and
outside your control (e.g. a fire destroying records shortly before the deadline); financial hardship, first accounts or dormancy are not grounds,
and illness of itself is not enough; the penalty is not collected while an appeal is considered; refusals can be taken further, including to the
Independent Adjudicators (GOV.UK appeal pages; Companies House late filing penalties guidance; Independent Adjudicators reports); private company
penalties GBP 150 / 375 / 750 / 1,500 by lateness, doubled if late two years running (GOV.UK, verified earlier). HMRC - for Company Tax Returns with a
filing date on or after 1 April 2026 the fixed penalties increased: GBP 200 (up to 3 months late, previously 100), GBP 400 (more than 3 months,
previously 200), GBP 1,000 for a third successive late return (previously 500) (GOV.UK 'Increases to Corporation Tax late filing penalties';
GOV.UK Company Tax Returns penalties); further tax-geared penalties can apply for long delays (secondary sources - stated generally); appeal online
with a reasonable excuse, and the return must be filed before appealing (GOV.UK). Appeal deadline stated as 'the date on the penalty notice' (30
days not confirmed). Penalties are statutory - allowed. No fees."""
import advisory_lib as A
from advisory_lib import ul, table, call_box, sources
from build_lib import page, write_page

A.UPDATED = "Last updated: 7 December 2026."
SLUG = "appeal-uk-late-filing-penalty-companies-house-accounts-hmrc-corporation-tax-ct600-2026-exceptional-circumstances-reasonable-excuse-letter-april-2026-increase"

P = {
    "comp": "uk-ltd-annual-accounts-corporation-tax-companies-house-compliance-for-indian-founders-2026-ct600-deadlines-19-25-percent-late-filing-penalties.html",
    "dormant": "how-to-file-dormant-company-accounts-with-companies-house-from-india-2026-aa02-eligibility-9-month-deadline-when-to-file-late-penalties-software-filing-2028.html",
    "ard": "change-uk-company-accounting-reference-date-year-end-companies-house-2026-shorten-extend-18-months-5-year-rule-1-april-2028-indian-parent-31-march.html",
    "utr": "hmrc-lost-utr-number-company-and-self-assessment-how-to-find-or-recover-from-india-2026-registered-office-post-hmrc-app-personal-tax-account.html",
    "ctpay": "uk-corporation-tax-payment-due-dates-2026-9-months-1-day-quarterly-instalment-payments-large-very-large-companies-associated-companies-indian-owned.html",
    "vatr": "uk-vat-returns-for-indian-owned-uk-companies-2026-deadline-1-month-7-days-making-tax-digital-late-submission-points-200-penalty.html",
}
def L(k, t):
    return f'<a href="{P[k]}">{t}</a>'

C = ("WhatsApp +91 78018 87130 or email info@bharatquantumprospera.com with the penalty notice, the company number, the filing that was late and "
     "when it was filed, and what caused the delay (with any evidence). Or book a call directly - before the deadline on the notice.")
PAGES = [dict(
    slug=SLUG,
    title="Appealing UK Late Filing Penalties (2026): Companies House Accounts Penalties and HMRC Corporation Tax Penalties - Exceptional Circumstances, Reasonable Excuse, What to Put in the Letter, and the April 2026 Increase",
    em="Companies House and HMRC use different tests - a reason that works for one may fail for the other.",
    kicker="/ Indian founders and groups with UK limited companies that filed late &middot; UK incorporation and tax &middot; Updated 2026-12-07",
    lead=("<strong>A late UK company can face two separate penalties: one from Companies House for late accounts and one from HMRC for a late Company Tax Return (CT600). They are appealed separately and judged differently. "
          "Companies House accepts an appeal only if the circumstances were exceptional and outside your control - for example a fire destroying records shortly before the deadline; financial hardship, first accounts, dormancy or illness on its own are not enough. Appeals are made online or by email, once per penalty notice, the penalty is not collected while the appeal is considered, and a refusal can be taken further, including to the Independent Adjudicators. "
          "HMRC accepts a 'reasonable excuse', and the return must be filed before appealing. For returns due on or after 1 April 2026 the HMRC fixed penalties doubled - GBP 200 up to three months late, GBP 400 beyond that, and GBP 1,000 for a third successive late return - and longer delays can add tax-geared penalties. "
          "CA Durgesh Chavda's team files the overdue returns, drafts evidence-based appeals and sets up a filing calendar so it does not happen again.</strong>"),
    sections=[
        ("/ Two penalties, two tests", "As set out in GOV.UK guidance.",
         table(["Point", "Companies House (accounts)", "HMRC (CT600)"], [
             ["Test", "Exceptional circumstances outside your control", "Reasonable excuse"],
             ["How to appeal", "Online or by email; once per notice", "Online, after filing the return"],
             ["Penalty amounts", "GBP 150 / 375 / 750 / 1,500 by lateness; doubled if late two years running", "From 1 April 2026: GBP 200, GBP 400, GBP 1,000 for a third successive late return"],
             ["While appealing", "Penalty not collected during the appeal", "Follow the notice instructions"],
             ["If refused", "Further review, including Independent Adjudicators", "Review or tribunal routes stated on the decision"]])
         + ul("<strong>Deadlines to avoid the next penalty:</strong> see " + L("comp", "UK Ltd accounts and corporation tax") + " and " + L("ctpay", "corporation tax payment dates") + ".",
              "<strong>VAT penalties work differently:</strong> see " + L("vatr", "UK VAT returns") + ".")),
        ("/ What to put in an appeal letter", "Facts and evidence, not general hardship.",
         ul("<strong>Identify the penalty:</strong> company name and number, penalty reference, the filing and its due date.",
            "<strong>Explain the cause:</strong> what happened, when, and why it was outside your control (Companies House) or a reasonable excuse (HMRC).",
            "<strong>Show the timeline:</strong> when the problem started and ended, and how quickly the filing was made afterwards.",
            "<strong>Attach evidence:</strong> medical records, incident reports, system outage confirmations or correspondence.",
            "<strong>Common weak reasons:</strong> not knowing the deadline, relying on an agent, lack of funds, or the company being dormant.",
            "<strong>Prevent repeats:</strong> keep HMRC and Companies House post flowing - see " + L("utr", "lost UTR") + "; consider " + L("ard", "changing the year end") + " or " + L("dormant", "dormant accounts") + " where they fit.")
         + call_box("UK penalty help", ["Overdue accounts and CT600 filing",
                                         "Companies House appeal drafting",
                                         "HMRC reasonable-excuse appeals",
                                         "Evidence pack and timeline",
                                         "Filing calendar and reminders"],
                    "Penalty notice, company, filing, cause.")
         + sources("GOV.UK - Appeal a penalty for filing your company accounts late; Companies House late filing penalties guidance and Independent Adjudicators annual reports; GOV.UK - Company Tax Returns: penalties for late filing; GOV.UK - Increases to Corporation Tax late filing penalties (from 1 April 2026); site guides on UK company compliance.")),
    ],
    faqs=[("How do I appeal a Companies House late filing penalty?", "Online or by email, once per penalty notice, showing exceptional circumstances outside your control; the penalty is not collected while the appeal is considered."),
          ("What reasons does Companies House not accept?", "Financial hardship, first accounts, dormancy, not knowing the deadline or relying on an agent; illness on its own is usually not enough."),
          ("How do I appeal an HMRC corporation tax late filing penalty?", "File the Company Tax Return first, then appeal online showing a reasonable excuse, by the deadline on the penalty notice."),
          ("Did HMRC late filing penalties increase in 2026?", "Yes. For returns with a filing date on or after 1 April 2026 the fixed penalties are GBP 200 up to three months late, GBP 400 beyond that, and GBP 1,000 for a third successive late return."),
          ("Can one event justify both appeals?", "Possibly, but the tests differ - Companies House requires exceptional circumstances; HMRC requires a reasonable excuse - so each appeal needs its own explanation and evidence."),
          ("What should I send to start?", "WhatsApp +91 78018 87130 or email info@bharatquantumprospera.com with the penalty notice and what caused the delay. Or book a call directly.")],
    related=[(P["comp"], "UK Ltd accounts and corporation tax"),
             (P["dormant"], "Filing dormant company accounts"),
             (P["ctpay"], "UK corporation tax payment dates"),
             (P["utr"], "Lost HMRC UTR number")],
    cta_h="Got a UK late filing penalty?", cta_b=C,
    keywords="companies house late filing penalty appeal letter example, companies house late filing penalty appeal, hmrc corporation tax penalty appeal letter template, hmrc corporation tax penalty appeal form, hmrc corporation tax penalty appeal address, ct600 late filing penalty 2026, corporation tax late filing penalty increase april 2026, reasonable excuse hmrc penalty, exceptional circumstances companies house, uk company penalty appeal indian director",
    desc="Appealing UK late filing penalties (2026): Companies House accounts penalties (exceptional circumstances, online or email, GBP 150 to 1,500) and HMRC CT600 penalties (reasonable excuse, file first; GBP 200 / 400 / 1,000 from 1 April 2026), and what to put in the appeal letter.",
    howto={"name": "How to appeal a UK late filing penalty", "description": "File, identify, explain, evidence.", "steps": [
        {"name": "File", "text": "File the overdue accounts or Company Tax Return straight away."},
        {"name": "Identify", "text": "Note the penalty reference, company number, filing and due date."},
        {"name": "Explain", "text": "Set out what happened and why it meets the Companies House or HMRC test."},
        {"name": "Evidence", "text": "Attach evidence and submit by the deadline on the notice; keep proof of submission."}]})]

for p in PAGES:
    html = page(slug=p["slug"], title=p["title"], description=p["desc"], keywords=p["keywords"], hero_kicker=p["kicker"],
                hero_title_html=f'{p["title"]}, <em>{p["em"]}</em>', hero_lead=p["lead"], sections=p["sections"], faqs=p["faqs"],
                related=[(h, "Related", t) for h, t in p["related"]], cta_headline=p["cta_h"], cta_body=p["cta_b"], howto=p["howto"])
    write_page(p["slug"], html)
print("Batch ZZZQ complete")
