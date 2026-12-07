# -*- coding: utf-8 -*-
"""Batch ZZN (7 Dec 2026): IRS Form 7004 extension for Indian-owned US LLCs and corporations - priority sweep ac387 (7 Dec) found 'irs form 7004
extension mailing address', 'where to mail irs form 7004', 'irs form 7004 extension instructions', 'irs corporate extension form 7004', 'irs tax
extension form 7004 online' in all 7 markets (coverage 0.33-0.50); site mentions 7004 only inside 5472 / bookkeeping pages (user priority: US tax).
Verified / sourced: Form 7004 requests an automatic extension of time to file certain business income tax, information and other returns,
including Forms 1065, 1120 and 1120-S, one Form 7004 per return; it does not extend the time to pay - interest runs from the regular due date even
with an extension, and late payment penalties apply unless reasonable cause (IRS Instructions for Form 7004 (12/2025); Gusto; TaxAct); the
extension is automatic for six months if filed by the original due date - for a calendar-year foreign-owned single-member LLC from 15 April to 15
October (Taxes for Expats; SDO CPA; HCVT); a foreign-owned US DE files its pro forma Form 1120 with Form 5472 by fax 855-887-7737 or by mail to the
PIN Unit in Ogden, not to the Form 1120 addresses (IRS 'Where to file - forms beginning with the number 5'; Form 5472 instructions); practitioners
say the DE's extension and pro forma return cannot be e-filed - attributed; Form 5472 is filed by the due date including extensions (Form 5472
instructions); USD 25,000 penalty per site 5472 pages. 7004 mailing addresses NOT restated - they vary by form and location. No fees."""
import advisory_lib as A
from advisory_lib import ul, table, call_box, sources
from build_lib import page, write_page

A.UPDATED = "Last updated: 7 December 2026."
SLUG = "irs-form-7004-extension-for-indian-owned-us-llc-and-c-corporation-2026-6-months-form-1120-5472-foreign-owned-de-fax-mail-does-not-extend-payment"

P = {
    "f5472": "file-form-5472-foreign-owned-us-llc.html",
    "abate": "form-5472-penalty-abatement-reasonable-cause-form-843-foreign-owned-us-llc-2026.html",
    "f1120": "what-is-form-1120.html",
    "books": "us-bookkeeping-accounting-tax-compliance-for-indian-founders-2026-us-llc-c-corp-form-1120-5472-delaware-franchise-tax-quickbooks-month-end.html",
    "pay": "how-to-pay-us-taxes-from-india.html",
    "l147c": "irs-letter-147c-lost-cp-575-how-to-get-ein-verification-letter-from-india-2026-phone-fax-business-tax-account-us-llc-corporation.html",
    "annual": "us-state-annual-reports-and-franchise-tax-for-indian-owned-llcs-and-corporations-2026-delaware-wyoming-texas-2-65-million-california-deadlines.html",
    "f8833": "irs-form-8833-treaty-based-return-position-disclosure-for-indian-companies-nris-dual-residents-2026-section-6114-when-required-1000-10000-penalty.html",
}
def L(k, t):
    return f'<a href="{P[k]}">{t}</a>'

C = ("WhatsApp +91 78018 87130 or email info@bharatquantumprospera.com with the entity type (single-member LLC, multi-member LLC or C corporation), "
     "state, EIN, tax year end, an estimate of any tax due, and whether last year's return was filed. Or book a call directly.")
PAGES = [dict(
    slug=SLUG,
    title="IRS Form 7004 Extension for Indian-Owned US LLCs and C Corporations (2026): Six More Months for Form 1120 and 5472, Foreign-Owned DE Filing by Fax or Mail, and Why It Does Not Extend Payment",
    em="an extension buys time to file - not time to pay, and not a reason to miss Form 5472.",
    kicker="/ Indian founders of US LLCs and C corporations, NRIs with US entities, finance teams &middot; US tax &middot; Updated 2026-12-07",
    lead=("<strong>Form 7004 is the IRS form a business uses to request an automatic extension of time to file returns such as Form 1120, 1120-S and 1065. Filed by the original due date, it gives six more months - for a calendar-year foreign-owned single-member LLC, from 15 April to 15 October. "
          "It does not extend the time to pay: any tax due is still payable by the original due date, interest runs from that date even with an extension, and late payment penalties can apply. One Form 7004 is filed for each return. "
          "A foreign-owned single-member LLC (a disregarded entity) files a pro forma Form 1120 with Form 5472 by fax or by mail to the IRS PIN Unit in Ogden, not to the normal Form 1120 addresses, and practitioners note that its extension and return are not e-filed. Form 5472 is due with the return, including extensions. "
          "CA Durgesh Chavda's team files extensions, pays any estimated tax and completes the return within the extended deadline.</strong>"),
    sections=[
        ("/ Form 7004 essentials", "As stated in the IRS instructions and common guides.",
         table(["Point", "Position"], [
             ["What it extends", "Time to file business returns such as Form 1120, 1120-S and 1065"],
             ["Length", "Automatic six months if filed by the original due date"],
             ["Calendar-year example", "15 April to 15 October for a foreign-owned single-member LLC"],
             ["Payment", "Not extended - interest from the original due date; late payment penalties possible"],
             ["How many", "A separate Form 7004 for each return"],
             ["Foreign-owned DE return", "Pro forma Form 1120 with Form 5472, by fax or mail to the PIN Unit (Ogden)"],
             ["Form 5472", "Due with the return, including extensions"]])
         + ul("<strong>Form 5472 for foreign-owned LLCs:</strong> see " + L("f5472", "filing Form 5472") + ".",
              "<strong>Corporations:</strong> see " + L("f1120", "what is Form 1120") + ".",
              "<strong>Paying from India:</strong> see " + L("pay", "how to pay US taxes from India") + ".")),
        ("/ Practical points from India", "Avoid the common misses.",
         ul("<strong>File before the deadline:</strong> an extension filed after the original due date does not work.",
            "<strong>Estimate and pay:</strong> a C corporation that expects tax due should pay by the original date to limit interest and penalties.",
            "<strong>Use the right address:</strong> foreign-owned DE filings go to the PIN Unit; other forms use the addresses in the Form 7004 instructions for the form and location.",
            "<strong>Keep proof:</strong> keep the fax confirmation or mailing proof with the company records.",
            "<strong>Penalty notices:</strong> if a Form 5472 penalty arrives, see " + L("abate", "Form 5472 penalty abatement") + ".",
            "<strong>Treaty positions:</strong> see " + L("f8833", "Form 8833 treaty disclosure") + "; state deadlines are separate - see " + L("annual", "state annual reports") + ".")
         + call_box("US extensions and returns", ["Form 7004 for each return",
                                                   "Estimated tax payment from India",
                                                   "Pro forma Form 1120 and Form 5472",
                                                   "Form 1120 and 1065 within the extended date",
                                                   "EIN proof and IRS correspondence"],
                    "Entity, state, EIN, year end, tax estimate.")
         + sources("IRS - Instructions for Form 7004 (12/2025); IRS - Where to file forms beginning with the number 5 (foreign-owned US DE: PIN Unit, fax 855-887-7737); IRS Instructions for Form 5472; Gusto and TaxAct guides on Form 7004; Taxes for Expats, SDO CPA and HCVT on foreign-owned single-member LLC deadlines; site guides on Form 5472 and US bookkeeping.")),
    ],
    faqs=[("What is IRS Form 7004?", "The form a business uses to request an automatic extension of time to file returns such as Form 1120, 1120-S and 1065."),
          ("How long is the Form 7004 extension?", "Six months if filed by the original due date - for a calendar-year foreign-owned single-member LLC, from 15 April to 15 October."),
          ("Does Form 7004 extend the time to pay?", "No. Tax is due by the original date; interest runs from that date and late payment penalties can apply."),
          ("Where does a foreign-owned single-member LLC send its extension and return?", "The pro forma Form 1120 with Form 5472 goes by fax or mail to the IRS PIN Unit in Ogden, not to the normal Form 1120 addresses; practitioners note these are not e-filed."),
          ("Can I file Form 7004 online?", "Many businesses can e-file Form 7004, but foreign-owned disregarded entities are generally described as filing on paper or by fax."),
          ("What should I send to start?", "WhatsApp +91 78018 87130 or email info@bharatquantumprospera.com with the entity type, EIN and tax year end. Or book a call directly.")],
    related=[(P["f5472"], "Filing Form 5472"),
             (P["f1120"], "What is Form 1120"),
             (P["books"], "US bookkeeping and tax compliance"),
             (P["l147c"], "IRS Letter 147C")],
    cta_h="US return due soon?", cta_b=C,
    keywords="irs form 7004 extension, form 7004 instructions, where to mail irs form 7004, irs corporate extension form 7004, form 7004 foreign owned llc, form 7004 5472 extension, form 7004 online, form 1120 extension october 15, form 7004 does not extend payment, us llc extension from india",
    desc="IRS Form 7004 (2026) for Indian-owned US LLCs and C corporations: automatic six-month extension to file Form 1120, 1120-S or 1065 if filed on time (15 April to 15 October for a calendar year); payment not extended; foreign-owned DE pro forma 1120 and 5472 by fax or mail to the PIN Unit.",
    howto={"name": "How to extend a US company return from India", "description": "Identify, estimate, file, complete.", "steps": [
        {"name": "Identify", "text": "Identify the return (pro forma 1120 with 5472, 1120, 1065 or 1120-S) and its original due date."},
        {"name": "Estimate", "text": "Estimate any tax due and pay it by the original due date."},
        {"name": "File", "text": "File one Form 7004 per return by the original due date, using the correct route for the entity."},
        {"name": "Complete", "text": "File the full return, with Form 5472 if required, by the extended deadline."}]})]

for p in PAGES:
    html = page(slug=p["slug"], title=p["title"], description=p["desc"], keywords=p["keywords"], hero_kicker=p["kicker"],
                hero_title_html=f'{p["title"]}, <em>{p["em"]}</em>', hero_lead=p["lead"], sections=p["sections"], faqs=p["faqs"],
                related=[(h, "Related", t) for h, t in p["related"]], cta_headline=p["cta_h"], cta_body=p["cta_b"], howto=p["howto"])
    write_page(p["slug"], html)
print("Batch ZZN complete")
