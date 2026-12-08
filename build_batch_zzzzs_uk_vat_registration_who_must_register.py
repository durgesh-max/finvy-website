# -*- coding: utf-8 -*-
"""Batch ZZZZS (8 Dec 2026): UK VAT registration - who has to register, the GBP 90,000 threshold (rolling 12-month and forward 30-day
tests), non-established taxable persons (no threshold), voluntary registration, deregistration at GBP 88,000, and Indian-owned UK Ltds.
Priority sweep ac412 (8 Dec) found 'who has to register for vat in uk' in all 7 markets (coverage 0.40); site has UK VAT pages on
digital services and on VAT returns, but no general registration page (user priority: UK incorporation).
Sourced: GOV.UK 'How VAT works: VAT thresholds' and VAT Notice 700/1 - register if taxable turnover over the last 12 months goes over
GBP 90,000 (notify within 30 days of the month-end), or if turnover in the next 30 days alone is expected to exceed it; threshold and
GBP 88,000 deregistration threshold unchanged for 2026-27 (Xero, Simply Business, THP, moneyguide). HMRC VAT Registration Manual
VATREG37050 / 37150 - NETPs (no UK establishment) must register on any taxable supply regardless of value; exemption only if all supplies
zero-rated (GOV.UK). VATREG37900 covers UK-incorporated companies - establishment depends on facts; not stated as a conclusion.
No late-registration penalty figures quoted (not verified here). No fees."""
import advisory_lib as A
from advisory_lib import ul, table, call_box, sources
from build_lib import page, write_page

A.UPDATED = "Last updated: 8 December 2026."
SLUG = "who-has-to-register-for-vat-in-uk-2026-90000-threshold-rolling-12-months-30-day-rule-non-established-taxable-person-no-threshold-indian-owned-uk-ltd-voluntary-registration"

P = {
    "digi": "uk-vat-for-indian-companies-selling-digital-services-saas-to-uk-customers-2026-no-threshold-for-non-established-sellers-20-percent-b2b-reverse-charge.html",
    "ret": "uk-vat-returns-for-indian-owned-uk-companies-2026-deadline-1-month-7-days-making-tax-digital-late-submission-points-200-penalty.html",
    "inc": "uk-incorporation-indian-founder.html",
    "ltd": "uk-ltd-annual-accounts-corporation-tax-companies-house-compliance-for-indian-founders-2026-ct600-deadlines-19-25-percent-late-filing-penalties.html",
    "eori": "uk-eori-number-for-indian-exporters-and-indian-owned-uk-companies-2026-what-it-is-gb-vs-xi-format-non-uk-business-how-to-get-check-eori.html",
    "bank": "uk-business-bank-account-for-non-residents-2026-indian-director-of-uk-ltd-high-street-bank-vs-e-money-account-documents-fscs-120000-vs-safeguarding-odi.html",
    "ctpay": "uk-corporation-tax-payment-due-dates-2026-9-months-1-day-quarterly-instalment-payments-large-very-large-companies-associated-companies-indian-owned.html",
}
def L(k, t):
    return f'<a href="{P[k]}">{t}</a>'

C = ("WhatsApp +91 78018 87130 or email info@bharatquantumprospera.com with where the business is incorporated and run from, what you sell to UK customers "
     "(goods, services or digital), monthly UK turnover, and whether you import goods into the UK. Or book a call directly.")
PAGES = [dict(
    slug=SLUG,
    title="Who Has to Register for VAT in the UK? (2026): The GBP 90,000 Threshold, the 30-Day Rule and Non-Established Businesses",
    em="the threshold is not the only trigger - and for overseas businesses there may be no threshold at all.",
    kicker="/ UK businesses, Indian-owned UK Ltds, Indian companies selling into the UK &middot; UK incorporation and tax &middot; Updated 2026-12-08",
    lead=("<strong>A UK-established business has to register for VAT when its VAT-taxable turnover for the last 12 months goes over GBP 90,000 - checked at the end of every month on a rolling basis, with HMRC to be told within 30 days of the end of that month - or when it expects turnover in the next 30 days alone to exceed GBP 90,000. GOV.UK reports the threshold unchanged for 2026-27, with the deregistration threshold at GBP 88,000. "
          "Businesses with no UK establishment are different: HMRC treats them as non-established taxable persons (NETPs), and an NETP must register as soon as it makes any taxable supply in the UK, whatever the value - the only exemption is where all its supplies are zero-rated. Whether an Indian-owned UK Ltd run from India counts as UK-established depends on the facts, which HMRC's manual addresses separately for UK-incorporated companies. "
          "Below the threshold, voluntary registration can let a business reclaim input VAT. CA Durgesh Chavda's team advises Indian founders and UK companies on whether and when to register, handles the registration and keeps the VAT returns running.</strong>"),
    sections=[
        ("/ Who must register for UK VAT", "The tests, in plain terms.",
         table(["Situation", "Must register?", "Timing"], [
             ["UK business, taxable turnover over GBP 90,000 in the last 12 months", "Yes", "Tell HMRC within 30 days of the end of the month it went over"],
             ["UK business expecting over GBP 90,000 in the next 30 days alone", "Yes", "Register by the end of that 30-day period"],
             ["Non-established business making any UK taxable supply", "Yes - no threshold", "From the first taxable supply"],
             ["Business making only zero-rated supplies", "Can apply for exemption", "Apply to HMRC"],
             ["UK business below GBP 90,000", "No - voluntary registration possible", "Any time"],
             ["Registered business falling below GBP 88,000", "May deregister", "HMRC may ask for evidence"]])
         + ul("<strong>Taxable turnover</strong> means sales that are not VAT-exempt, including zero-rated sales - exempt sales do not count towards the threshold.",
              "<strong>Selling digital services from India?</strong> see " + L("digi", "UK VAT for Indian companies selling digital services") + ".",
              "<strong>Importing goods?</strong> you will also need an EORI number - see " + L("eori", "UK EORI for Indian exporters") + ".")),
        ("/ Indian-owned UK companies: registering and staying compliant", "What to decide before you trade.",
         ul("<strong>Established or not:</strong> a UK Ltd with UK staff or premises is usually UK-established; one managed entirely from India needs a facts-based review - HMRC's manual has separate guidance on UK-incorporated companies.",
            "<strong>Voluntary registration:</strong> helps when customers are VAT-registered businesses or costs carry UK VAT; it also brings quarterly returns and Making Tax Digital records.",
            "<strong>After registering:</strong> charge VAT at the right rate, keep digital records and file returns on time - see " + L("ret", "UK VAT returns for Indian-owned UK companies") + ".",
            "<strong>Setting up the company:</strong> see " + L("inc", "UK incorporation for Indian founders") + " and " + L("bank", "UK business bank account for non-residents") + ".",
            "<strong>Other annual filings:</strong> accounts, CT600 and corporation tax payments - see " + L("ltd", "UK Ltd annual compliance") + " and " + L("ctpay", "UK corporation tax payment dates") + ".")
         + call_box("UK VAT registration help", ["Threshold and 30-day test review",
                                                "NETP and establishment analysis",
                                                "VAT registration with HMRC",
                                                "Voluntary registration decision",
                                                "VAT returns and Making Tax Digital"],
                    "Where incorporated and run, UK sales.")
         + sources("GOV.UK - How VAT works: VAT thresholds; GOV.UK - Register for VAT; HMRC VAT Notice 700/1, Should I be registered for VAT?; HMRC VAT Registration Manual VATREG37050, VATREG37150 and VATREG37900 on non-established taxable persons; 2026-27 threshold reporting (Xero, Simply Business, THP).")),
    ],
    faqs=[("Who has to register for VAT in the UK?", "A UK-established business whose taxable turnover over the last 12 months exceeds GBP 90,000, or that expects to exceed GBP 90,000 in the next 30 days alone. A non-established business must register from its first UK taxable supply, with no threshold."),
          ("What is the UK VAT registration threshold for 2026-27?", "GBP 90,000 of VAT-taxable turnover, with a deregistration threshold of GBP 88,000; both were reported unchanged for 2026-27."),
          ("When must I tell HMRC after going over the threshold?", "Within 30 days of the end of the month in which rolling 12-month taxable turnover went over GBP 90,000."),
          ("Does an overseas business need to register for UK VAT?", "If it has no UK establishment and makes taxable supplies in the UK, HMRC treats it as a non-established taxable person and it must register regardless of value, unless all its supplies are zero-rated."),
          ("Can I register for VAT voluntarily?", "Yes. A business below the threshold can register voluntarily, which can let it reclaim input VAT, but it then has to charge VAT and file returns."),
          ("What should I send to start?", "WhatsApp +91 78018 87130 or email info@bharatquantumprospera.com with where the business is incorporated and run from, and UK sales. Or book a call directly.")],
    related=[(P["ret"], "UK VAT returns for Indian-owned UK companies"),
             (P["digi"], "UK VAT on digital services from India"),
             (P["inc"], "UK incorporation for Indian founders"),
             (P["ltd"], "UK Ltd annual compliance")],
    cta_h="Not sure if you must register for UK VAT?", cta_b=C,
    keywords="who has to register for vat in uk, uk vat registration threshold 2026, vat threshold 90000, when to register for vat uk, uk vat 30 day rule, non established taxable person vat, netp vat registration, overseas business uk vat registration, voluntary vat registration uk, indian owned uk company vat",
    desc="Who has to register for VAT in the UK (2026): the GBP 90,000 rolling 12-month and 30-day tests, notify HMRC within 30 days, no threshold for non-established businesses, voluntary registration, GBP 88,000 deregistration and Indian-owned UK Ltds.",
    howto={"name": "How to decide whether to register for UK VAT", "description": "Establishment, turnover, timing, register.", "steps": [
        {"name": "Establishment", "text": "Work out whether the business is established in the UK or is a non-established taxable person."},
        {"name": "Turnover", "text": "Total VAT-taxable sales for the last 12 months each month-end, and forecast the next 30 days."},
        {"name": "Timing", "text": "If over GBP 90,000, or non-established with any UK taxable supply, note the registration deadline."},
        {"name": "Register", "text": "Register with HMRC online, then set up VAT invoicing, digital records and returns."}]})]

for p in PAGES:
    html = page(slug=p["slug"], title=p["title"], description=p["desc"], keywords=p["keywords"], hero_kicker=p["kicker"],
                hero_title_html=f'{p["title"]}, <em>{p["em"]}</em>', hero_lead=p["lead"], sections=p["sections"], faqs=p["faqs"],
                related=[(h, "Related", t) for h, t in p["related"]], cta_headline=p["cta_h"], cta_body=p["cta_b"], howto=p["howto"])
    write_page(p["slug"], html)
print("Batch ZZZZS complete")
