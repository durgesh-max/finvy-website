# -*- coding: utf-8 -*-
"""Batch ZZZF (7 Dec 2026): Changing a UK company's accounting reference date (year end) with Companies House - shortening, extending, timing, the
2028 change, and the corporation tax effect - for Indian-owned UK companies - priority sweep ac394 (7 Dec) found 'companies house change accounting
reference date', 'uk company change accounting reference date' in all 7 markets (coverage 0.33-0.50); site UK CT page mentions the ARD only in
passing (user priority: UK incorporation).
Verified / sourced: an ARD can be changed by shortening an accounting reference period as often as you like and by as many months as you like; from
1 April 2028 a business reason will be needed to shorten more than once in 5 years, subject to forthcoming regulations; the year end cannot be
changed when the accounts are overdue (GOV.UK 'Change your company's year end'); changes apply to the current period or the one immediately before
(tax-adviser source); a draft AA01 includes 'extending more than once in five years' (Companies House draft form). Extension generally limited to
once in five years with exceptions and a maximum period of 18 months - Companies Act 2006 s392 - stated generally and attributed to the Act, not
the search results. Corporation tax accounting periods cannot exceed 12 months, so a longer company period gives two CT periods - stated
generally. Group alignment with an Indian parent year end (31 March) - practical point. No fees."""
import advisory_lib as A
from advisory_lib import ul, table, call_box, sources
from build_lib import page, write_page

A.UPDATED = "Last updated: 7 December 2026."
SLUG = "change-uk-company-accounting-reference-date-year-end-companies-house-2026-shorten-extend-18-months-5-year-rule-1-april-2028-indian-parent-31-march"

P = {
    "comp": "uk-ltd-annual-accounts-corporation-tax-companies-house-compliance-for-indian-founders-2026-ct600-deadlines-19-25-percent-late-filing-penalties.html",
    "ctpay": "uk-corporation-tax-payment-due-dates-2026-9-months-1-day-quarterly-instalment-payments-large-very-large-companies-associated-companies-indian-owned.html",
    "dormant": "how-to-file-dormant-company-accounts-with-companies-house-from-india-2026-aa02-eligibility-9-month-deadline-when-to-file-late-penalties-software-filing-2028.html",
    "auth": "companies-house-authentication-code-where-to-find-lost-not-working-request-new-code-from-india-2026-webfiling-gov-uk-one-login-registered-office.html",
    "form": "uk-incorporation-indian-founder.html",
    "usgaap": "us-gaap-vs-ind-as-key-differences-for-indian-subsidiaries-of-us-companies-2026-lifo-rnd-impairment-reversal-leases-reporting-packs-conversion.html",
}
def L(k, t):
    return f'<a href="{P[k]}">{t}</a>'

C = ("WhatsApp +91 78018 87130 or email info@bharatquantumprospera.com with the company number, current accounting reference date, the year end you "
     "want (for example 31 March to match an Indian parent), and whether any accounts are due or overdue. Or book a call directly.")
PAGES = [dict(
    slug=SLUG,
    title="Changing a UK Company's Accounting Reference Date (2026): Shortening or Extending the Year End with Companies House, the 18-Month and Five-Year Limits, the April 2028 Change, and Aligning with an Indian Parent",
    em="a UK subsidiary can move its year end to 31 March to match the Indian parent - if it acts before the accounts fall overdue.",
    kicker="/ Indian groups with UK subsidiaries, Indian founders of UK limited companies &middot; UK incorporation &middot; Updated 2026-12-07",
    lead=("<strong>A UK company's accounting reference date (ARD) is its year end. It can be changed by notifying Companies House (form AA01 or online) for the current period or the one immediately before - but not once the accounts for that period are overdue. "
          "A period can currently be shortened as often as needed and by any number of months; from 1 April 2028 a business reason is expected to be needed to shorten more than once in five years, subject to regulations. Extending is more limited: under the Companies Act 2006 a period generally cannot exceed 18 months and can be extended only once in five years, with some exceptions such as aligning with a parent or subsidiary. "
          "Corporation tax accounting periods cannot exceed 12 months, so a longer company period produces two tax periods. Indian groups often move a UK subsidiary to 31 March to match the Indian parent's year. "
          "CA Durgesh Chavda's team plans the change, files it and lines up the accounts, CT600 and group reporting.</strong>"),
    sections=[
        ("/ Changing the year end - the rules", "As stated by GOV.UK and the Companies Act 2006.",
         table(["Point", "Position"], [
             ["Which periods", "The current period or the one immediately before"],
             ["When you cannot", "If the accounts for that period are already overdue"],
             ["Shortening", "As often as you like, by any number of months (current rules)"],
             ["From 1 April 2028", "Business reason expected to shorten more than once in 5 years"],
             ["Extending", "Generally once in 5 years, period up to 18 months (exceptions apply)"],
             ["How", "Form AA01 or online with Companies House"],
             ["Corporation tax", "CT periods max 12 months - a longer period gives two CT periods"]])
         + ul("<strong>Accounts and CT600 deadlines:</strong> see " + L("comp", "UK Ltd accounts and corporation tax") + ".",
              "<strong>Tax payment timing:</strong> see " + L("ctpay", "UK corporation tax payment dates") + ".",
              "<strong>Filing online:</strong> see " + L("auth", "Companies House authentication code") + ".")),
        ("/ Practical points for Indian-owned UK companies", "Plan the change before deadlines bite.",
         ul("<strong>Match the Indian year:</strong> moving to 31 March simplifies consolidation with an Indian parent.",
            "<strong>Act early:</strong> once the accounts deadline passes, the year end for that period cannot be changed.",
            "<strong>Watch the 18-month limit:</strong> a first period after incorporation can be long already - check before extending.",
            "<strong>Tax periods:</strong> a period longer than 12 months means two CT600 returns and two payment dates.",
            "<strong>Dormant companies:</strong> see " + L("dormant", "filing dormant company accounts") + ".",
            "<strong>Group reporting:</strong> for US-parented groups see " + L("usgaap", "US GAAP vs Ind AS") + "; setting up - see " + L("form", "UK company formation from India") + ".")
         + call_box("UK year-end change", ["Year-end planning with the group",
                                            "AA01 or online filing",
                                            "Accounts for the changed period",
                                            "CT600 periods and payments",
                                            "Indian parent consolidation alignment"],
                    "Company, current and target year end, deadlines.")
         + sources("GOV.UK - Change your company's year end (including the 1 April 2028 change); Companies House - AA01 form and Registrar's rules; Companies House blog - guide to accounting reference dates and periods; Companies Act 2006 s392; ICAEW filing requirements guidance; site guides on UK company compliance.")),
    ],
    faqs=[("How do I change my UK company's accounting reference date?", "Notify Companies House on form AA01 or online, for the current period or the one immediately before, before the accounts for that period are overdue."),
          ("How many times can I shorten the year end?", "Currently as often as you like and by any number of months; from 1 April 2028 a business reason is expected to be needed to shorten more than once in five years."),
          ("Can I extend my company's year end?", "Generally only once in five years, and the period cannot exceed 18 months - with some exceptions, such as aligning with a parent or subsidiary."),
          ("Can I change the year end if my accounts are overdue?", "No. The year end cannot be changed once the accounts for that period are overdue."),
          ("What happens to corporation tax if the period is longer than 12 months?", "Corporation tax periods cannot exceed 12 months, so the company has two tax periods, each with its own CT600 and payment date."),
          ("What should I send to start?", "WhatsApp +91 78018 87130 or email info@bharatquantumprospera.com with the company number and the year end you want. Or book a call directly.")],
    related=[(P["comp"], "UK Ltd accounts and corporation tax"),
             (P["ctpay"], "UK corporation tax payment dates"),
             (P["dormant"], "Filing dormant company accounts"),
             (P["form"], "UK company formation from India")],
    cta_h="Changing your UK company's year end?", cta_b=C,
    keywords="companies house change accounting reference date, uk company change accounting reference date, change company year end uk, aa01 change accounting reference date, shorten accounting period companies house, extend accounting period 18 months, accounting reference date 5 year rule, 1 april 2028 shorten accounting period, uk subsidiary year end 31 march india, corporation tax period 12 months",
    desc="Changing a UK company's accounting reference date (2026): shorten as often as needed (business reason from 1 April 2028 for repeat shortening), extend generally once in five years up to 18 months, not once accounts are overdue, two CT periods if longer than 12 months, and aligning with an Indian parent.",
    howto={"name": "How to change a UK company's year end", "description": "Decide, check, file, follow through.", "steps": [
        {"name": "Decide", "text": "Choose the new year end, for example 31 March to match an Indian parent."},
        {"name": "Check", "text": "Confirm the accounts are not overdue and the new period stays within the limits."},
        {"name": "File", "text": "File AA01 or the online change with Companies House."},
        {"name": "Follow through", "text": "Prepare accounts for the new period and plan the CT600 periods and payments."}]})]

for p in PAGES:
    html = page(slug=p["slug"], title=p["title"], description=p["desc"], keywords=p["keywords"], hero_kicker=p["kicker"],
                hero_title_html=f'{p["title"]}, <em>{p["em"]}</em>', hero_lead=p["lead"], sections=p["sections"], faqs=p["faqs"],
                related=[(h, "Related", t) for h, t in p["related"]], cta_headline=p["cta_h"], cta_body=p["cta_b"], howto=p["howto"])
    write_page(p["slug"], html)
print("Batch ZZZF complete")
