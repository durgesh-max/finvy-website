# -*- coding: utf-8 -*-
"""Batch UY (1 Dec 2026): When PAN must be quoted under the Income-tax Rules, 2026 - rule 159 (old rule 114B) and Form 97 (old Form 60).
Verified from 2+ sources: Income-tax Rules 2026 in force 1 April 2026; list of transactions requiring PAN now in rule 159, corresponding to
rule 114B (Khaitan ERGO 13 April 2026; caclubindia; Income Tax Department rule 159 page; taxguru); PAN no longer needed for cash deposits
above INR 50,000 in a single day - PAN now tied to cash deposits / withdrawals aggregating INR 10 lakh in a financial year (Outlook Money;
goodreturns; caalley; Upstox on draft); hotel / restaurant / banquet / event cash payments - limit raised from INR 50,000 to INR 1 lakh
(Outlook Money; goodreturns; inkl / BT); Form 97 replaces Form 60 for persons without PAN (Khaitan; Outlook Money); Form 97 not available for
immovable property transactions above INR 45 lakh where PAN is compulsory (Outlook Money; Khaitan as summarised). Property PAN threshold
figures conflict (INR 20 lakh PAN vs INR 45 lakh reporting) and one table cites rule 237 for some thresholds - attributed. Insurance premium
threshold not stated (not found). No fees."""
import advisory_lib as A
from advisory_lib import ul, table, call_box, sources
from build_lib import page, write_page

A.UPDATED = "Last updated: 1 December 2026."
SLUG = "pan-quoting-rules-2026-when-pan-is-mandatory-rule-159-old-114b-cash-deposit-10-lakh-hotel-1-lakh-property-form-97-replaces-form-60"

P = {
    "pa": "pan-aadhaar-linking-status-fix-india-2026.html",
    "dep": "income-tax-notice-for-cash-deposit-reply-sft-10-lakh-limit-ais-compliance-portal-section-69a-2026.html",
    "cash": "cash-transaction-limit-income-tax-india-2026-2-lakh-receipt-section-269st-now-186-loan-20000-269ss-269t-now-185-188-cash-expense-10000-40a-3-penalty.html",
    "nripan": "nri-oci-pan-card-2026-apply-from-abroad-form-93-95-inoperative-pan-fix-refund.html",
    "forms": "old-vs-new-income-tax-form-numbers-2026-15ca-145-15cb-146-10f-41.html",
    "wd": "tds-on-cash-withdrawal-india-2026-section-194n-now-section-393-3-1-crore-limit-2-percent-co-operative-3-crore-entire-amount-or-excess.html",
}
def L(k, t):
    return f'<a href="{P[k]}">{t}</a>'

C = ("WhatsApp +91 78018 87130 or email info@bharatquantumprospera.com with details of the transaction, your PAN status and any notice "
     "received. Or book a call directly.")
PAGES = [dict(
    slug=SLUG,
    title="PAN Quoting Rules 2026: When PAN Is Mandatory under Rule 159 (Old 114B) - Cash Deposits INR 10 Lakh a Year, Hotel Cash INR 1 Lakh, Property and Form 97 Replacing Form 60",
    em="the daily INR 50,000 cash-deposit trigger is gone - an annual limit applies.",
    kicker="/ Individuals, families, businesses and banks &middot; Income tax &middot; Updated 2026-12-01",
    lead=("<strong>From 1 April 2026, the list of transactions that need PAN sits in rule 159 of the Income-tax Rules, 2026, replacing rule 114B. "
          "PAN is no longer needed just because a single day's cash deposit crosses INR 50,000 - instead, cash deposits or withdrawals aggregating INR 10 lakh in a financial year need PAN, and the limit for cash payments to hotels, restaurants, banquet halls and event managers rose to INR 1 lakh. "
          "Form 97 replaces Form 60 for people without PAN, but it cannot be used for property deals above INR 45 lakh, as reported.</strong>"),
    sections=[
        ("/ The key changes (as reported)", "Old vs new.",
         table(["Transaction", "Earlier (rule 114B)", "Income-tax Rules 2026 (rule 159)"], [
             ["Cash deposit in a bank", "PAN if above INR 50,000 in a day", "PAN if deposits aggregate INR 10 lakh in a year"],
             ["Cash withdrawal", "-", "PAN if withdrawals aggregate INR 10 lakh in a year"],
             ["Cash to hotel / restaurant / banquet / event", "Above INR 50,000", "Above INR 1 lakh"],
             ["Declaration without PAN", "Form 60", "Form 97"],
             ["Property above INR 45 lakh", "Form 60 could be used", "PAN compulsory; Form 97 not accepted"],
             ["In force from", "-", "1 April 2026"]])
         + ul("<strong>Property thresholds:</strong> sources give different figures for when PAN is needed versus when the deal is reported - check the rule text for your deal.",
              "<strong>Rule numbers:</strong> most sources cite rule 159; one comparison cites rule 237 for some reporting thresholds.",
              "<strong>Form numbers:</strong> see the " + L("forms", "old vs new form numbers") + ".")),
        ("/ What it means for you", "Practical points.",
         ul("<strong>Keep PAN operative:</strong> an inoperative PAN causes problems wherever PAN is needed - see " + L("pa", "PAN-Aadhaar linking") + ".",
            "<strong>Cash deposits still get reported:</strong> large deposits can trigger notices - see " + L("dep", "cash deposit notices") + ".",
            "<strong>Cash limits differ from PAN limits:</strong> receiving INR 2 lakh or more in cash is barred - see " + L("cash", "cash transaction limits") + ".",
            "<strong>Large withdrawals:</strong> TDS can apply too - see " + L("wd", "TDS on cash withdrawal") + ".",
            "<strong>NRIs without PAN:</strong> see " + L("nripan", "PAN for NRIs and OCIs") + ".",
            "<strong>Banks and businesses:</strong> update KYC and billing systems for the new limits and Form 97.")
         + call_box("PAN quoting and reporting", ["Transaction PAN requirement check",
                                                  "Form 97 guidance",
                                                  "Cash deposit notice replies",
                                                  "Business KYC process update",
                                                  "PAN status fixes"],
                    "Transaction details, PAN status, notices.")
         + sources("Income-tax Rules, 2026 rule 159 (old rule 114B) and Form 97 (old Form 60); Income Tax Department rule 159 page; Khaitan and Co ERGO (13 April 2026); Outlook Money; goodreturns; caalley; caclubindia; Upstox; Business Today.")),
    ],
    faqs=[("Is PAN needed for cash deposits above INR 50,000 now?", "Not just for a single day above INR 50,000; under the 2026 Rules PAN is needed when deposits aggregate INR 10 lakh in a year."),
          ("What replaced Form 60?", "Form 97, for people who do not have PAN."),
          ("Which rule lists transactions needing PAN from 2026?", "Rule 159 of the Income-tax Rules 2026, replacing rule 114B."),
          ("What is the PAN limit for hotel cash payments?", "Cash payments above INR 1 lakh to hotels, restaurants, banquet halls and event managers."),
          ("Can I use Form 97 for a property purchase?", "Not for property transactions above INR 45 lakh, where PAN is compulsory, as reported."),
          ("What should I send to start?", "WhatsApp +91 78018 87130 or email info@bharatquantumprospera.com with the transaction details. Or book a call directly.")],
    related=[(P["pa"], "PAN-Aadhaar linking status"),
             (P["dep"], "Cash deposit notices"),
             (P["cash"], "Cash transaction limits"),
             (P["forms"], "Old vs new form numbers")],
    cta_h="Not sure if you need PAN for a transaction?", cta_b=C,
    keywords="pan quoting rules 2026, when is pan mandatory 2026, rule 159 income tax rules 2026, rule 114b replaced, cash deposit pan limit 10 lakh, pan for cash deposit 50000 removed, hotel bill pan 1 lakh, form 97 replaces form 60, form 97 pan declaration, pan property transaction 45 lakh",
    desc="PAN quoting rules 2026: rule 159 (old 114B) - PAN for cash deposits or withdrawals aggregating INR 10 lakh a year instead of INR 50,000 a day; hotel and event cash above INR 1 lakh; Form 97 replaces Form 60, not usable for property above INR 45 lakh, as reported.",
    howto={"name": "How to check if PAN is needed", "description": "Identify, compare, quote, declare.", "steps": [
        {"name": "Identify", "text": "Find the transaction type in rule 159."},
        {"name": "Compare", "text": "Check the amount against the new threshold."},
        {"name": "Quote", "text": "Give an operative PAN where required."},
        {"name": "Declare", "text": "Use Form 97 only where permitted."}]})]

for p in PAGES:
    html = page(slug=p["slug"], title=p["title"], description=p["desc"], keywords=p["keywords"], hero_kicker=p["kicker"],
                hero_title_html=f'{p["title"]}, <em>{p["em"]}</em>', hero_lead=p["lead"], sections=p["sections"], faqs=p["faqs"],
                related=[(h, "Related", t) for h, t in p["related"]], cta_headline=p["cta_h"], cta_body=p["cta_b"], howto=p["howto"])
    write_page(p["slug"], html)
print("Batch UY complete")
