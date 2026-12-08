# -*- coding: utf-8 -*-
"""Batch ZZZZJ (8 Dec 2026): EIN for a foreign company (e.g. an Indian private limited company) - do foreign companies need an EIN,
when the IRS requires one, how to apply without US presence, and when a foreign TIN on Form W-8BEN-E is enough.
Priority sweep ac408 (8 Dec) found 'irs ein number for foreign company', 'do foreign companies have ein numbers' and 'irs ein for foreign
entity' in all 7 markets (coverage 0.40-0.50); site has EIN pages for foreign founders / US LLCs but none for a non-US company itself
(user priority: US taxation).
Sourced: IRS U.S. Taxpayer Identification Number Requirement page - a TIN must be on a withholding certificate where the beneficial owner
claims tax treaty benefits or the effectively connected income exemption, with exceptions (e.g. income from certain actively traded
securities); Thomson Reuters on foreign vendor TINs; a US TIN is not needed merely to certify foreign status (W-8BEN-E practice; Apple
developer forum quoting the form). IRS TIN page: a foreign entity that gets an EIN only to claim a treaty exemption and has no other US
filing requirement is recorded as having no filing requirement, and keeps the same EIN if it later must file. IRS How to Apply for an EIN /
SS-4 instructions (Dec 2025): no online application without a legal residence, principal place of business or principal office / agency in
the US or US territories; international applicants may apply by phone on 267-941-1099 (not toll-free, 6 a.m. to 11 p.m. Eastern, Mon-Fri),
or by fax or mail; SS-4 instructions updated Dec 2025 for foreign responsible parties without SSN or ITIN (IRM 21.7.13) - exact line 7b
entry not stated; foreign individuals do not need an ITIN to get an EIN. Fax about 4 business days / mail about 4 weeks per existing site
EIN status page (IRS). Line numbers on W-8BEN-E not stated (sources conflict). No fees."""
import advisory_lib as A
from advisory_lib import ul, table, call_box, sources
from build_lib import page, write_page

A.UPDATED = "Last updated: 8 December 2026."
SLUG = "ein-for-foreign-company-2026-does-an-indian-company-need-an-irs-ein-treaty-claim-w-8ben-e-us-tin-form-ss-4-by-phone-267-941-1099-fax-no-online-application"

P = {
    "founder": "how-to-get-ein-as-foreign-founder.html",
    "status": "ein-application-status-check-hours-and-timelines-for-indian-and-foreign-founders-2026-phone-267-941-1099-fax-4-days-mail-4-weeks-form-ss-4.html",
    "w8": "what-is-form-w-8ben.html",
    "w8w9": "w8-vs-w9-difference-which-form-indian-freelancer-nri-indian-company-us-llc-gives-us-client-2026-w-8ben-w-8ben-e-24-percent-backup-withholding.html",
    "8833": "irs-form-8833-treaty-based-return-position-disclosure-for-indian-companies-nris-dual-residents-2026-section-6114-when-required-1000-10000-penalty.html",
    "147c": "irs-letter-147c-lost-cp-575-how-to-get-ein-verification-letter-from-india-2026-phone-fax-business-tax-account-us-llc-corporation.html",
    "llc": "how-to-register-llc-company-in-usa-from-india-odi-ein-form-5472-tax-2026.html",
    "itin": "itin-for-non-residents-indian-founders-2026-form-w-7-who-needs-it-1040-nr-treaty-claims-spouse-certifying-acceptance-agent-ein-without-itin.html",
}
def L(k, t):
    return f'<a href="{P[k]}">{t}</a>'

C = ("WhatsApp +91 78018 87130 or email info@bharatquantumprospera.com with the company name and country, what the US payer or platform has asked for, "
     "the type of US income and whether you have any US office, staff or bank account. Or book a call directly.")
PAGES = [dict(
    slug=SLUG,
    title="EIN for a Foreign Company (2026): Does an Indian Company Need an IRS EIN, and How to Get One",
    em="Many foreign companies selling to US clients never need an EIN - treaty claims and US filings are where it starts.",
    kicker="/ Indian and other non-US companies with US clients, income or operations &middot; US taxation &middot; Updated 2026-12-08",
    lead=("<strong>A foreign company - for example an Indian private limited company - does not need an IRS Employer Identification Number (EIN) just to sell to US customers or to certify its foreign status on Form W-8BEN-E. "
          "The IRS says a US taxpayer identification number must be on a withholding certificate when the beneficial owner claims tax treaty benefits or the effectively connected income exemption, subject to exceptions such as income from certain actively traded securities; an EIN is also needed when the company itself has US filing, payroll or other federal tax obligations. "
          "A foreign entity with no US address or principal office cannot use the IRS online application: it files Form SS-4 by phone on 267-941-1099 (international applicants, not toll-free), by fax or by mail. An entity that gets an EIN only for a treaty claim keeps the same EIN if it later has to file US returns. "
          "CA Durgesh Chavda's team works out whether an Indian company needs an EIN, prepares Form SS-4 and the W-8BEN-E treaty claim, and handles the US filings that follow.</strong>"),
    sections=[
        ("/ Does the foreign company need an EIN?", "Common situations - the payer's own forms and the facts decide.",
         table(["Situation", "EIN needed?", "Why"], [
             ["Selling services to US clients, certifying foreign status", "Usually no", "W-8BEN-E foreign status does not need a US TIN"],
             ["Claiming a lower treaty withholding rate", "Usually yes", "IRS requires a TIN for treaty claims, with exceptions"],
             ["Claiming income is effectively connected (ECI) exemption", "Yes", "IRS requires a TIN for that claim"],
             ["US trade or business, US return to file", "Yes", "Needed to file and pay US tax"],
             ["US employees or payroll", "Yes", "Employment tax filings use the EIN"],
             ["Forming a US subsidiary or LLC", "The US entity gets its own", "The new entity applies, not the parent"]])
         + ul("<strong>W-8 forms:</strong> see " + L("w8", "Form W-8BEN") + " and " + L("w8w9", "W-8 vs W-9: which form to give a US client") + ".",
              "<strong>Treaty positions on a US return:</strong> may need disclosure - see " + L("8833", "IRS Form 8833") + ".",
              "<strong>Founders as individuals:</strong> a foreign individual does not need an ITIN to get an EIN; see " + L("itin", "ITIN for non-residents") + ".",
              "<strong>US entity instead:</strong> see " + L("llc", "registering a US LLC from India") + " and " + L("founder", "EIN for foreign founders") + ".")),
        ("/ How a foreign company applies", "Form SS-4 - by phone, fax or mail; not online without US presence.",
         ul("<strong>No online route:</strong> the IRS online application is only for applicants with a legal residence, principal place of business or principal office or agency in the US or US territories.",
            "<strong>Phone:</strong> international applicants can call 267-941-1099 (not toll-free), 6 a.m. to 11 p.m. Eastern, Monday to Friday, with a completed Form SS-4; the caller must be authorised, and a third-party designee section must be completed and signed.",
            "<strong>Fax or mail:</strong> timelines and status checks are in " + L("status", "the EIN status and timelines guide") + ".",
            "<strong>Responsible party without SSN or ITIN:</strong> the Form SS-4 instructions were updated in December 2025 for foreign responsible parties - follow the current instructions.",
            "<strong>Treaty-only EIN:</strong> the IRS records no filing requirement; if the company later must file, it keeps the same EIN rather than applying again.",
            "<strong>Lost the EIN notice?</strong> see " + L("147c", "Letter 147C and CP 575") + ".")
         + call_box("EIN help for foreign companies", ["Check whether an EIN is needed",
                                                      "Form SS-4 preparation for foreign entities",
                                                      "W-8BEN-E with treaty claims",
                                                      "US return and Form 8833 review",
                                                      "US subsidiary or LLC set-up"],
                    "Company, country, US income type.")
         + sources("IRS - U.S. Taxpayer Identification Number Requirement; IRS - How to Apply for an EIN; IRS - Instructions for Form SS-4 (December 2025); IRS - Taxpayer Identification Numbers (TIN); IRM 21.7.13 Assigning EINs; Thomson Reuters on when a foreign vendor needs a US TIN; site guides on W-8 forms, EIN status and Form 8833.")),
    ],
    faqs=[("Do foreign companies have EIN numbers?", "Only if they need one. A foreign company that just sells to US customers and certifies foreign status on Form W-8BEN-E usually does not; one with treaty claims, US filings or US payroll does."),
          ("Does an Indian company need an EIN to claim the India-US treaty rate?", "Usually yes. The IRS says a US TIN must be on the withholding certificate for treaty claims, subject to exceptions such as income from certain actively traded securities."),
          ("Can a foreign company apply for an EIN online?", "No, not without a legal residence, principal place of business or principal office or agency in the US or US territories. It applies by phone, fax or mail with Form SS-4."),
          ("What is the IRS phone number for international EIN applicants?", "267-941-1099, not toll-free, 6 a.m. to 11 p.m. Eastern, Monday to Friday."),
          ("Does the responsible party need an SSN or ITIN?", "Not for a phone, fax or mail application. Foreign individuals do not need an ITIN to get an EIN; follow the December 2025 Form SS-4 instructions for foreign responsible parties."),
          ("What should I send to start?", "WhatsApp +91 78018 87130 or email info@bharatquantumprospera.com with the company, country and what the US payer has asked for. Or book a call directly.")],
    related=[(P["w8w9"], "W-8 vs W-9 for US clients"),
             (P["founder"], "EIN for foreign founders"),
             (P["status"], "EIN status and timelines"),
             (P["8833"], "IRS Form 8833 treaty disclosure")],
    cta_h="US payer asking for an EIN?", cta_b=C,
    keywords="ein for foreign company, irs ein number for foreign company, do foreign companies have ein numbers, irs ein for foreign entity, indian company ein, ein for indian private limited company, w-8ben-e us tin treaty, form ss-4 foreign entity, 267-941-1099 international ein, foreign company ein without ssn",
    desc="EIN for a foreign company (2026): when an Indian or other non-US company needs an IRS EIN (treaty claims, ECI, US filings, payroll), when a W-8BEN-E without a US TIN is enough, and how to apply by phone, fax or mail.",
    howto={"name": "How a foreign company gets an IRS EIN", "description": "Decide, prepare, apply, use.", "steps": [
        {"name": "Decide", "text": "Check whether a treaty claim, ECI claim, US filing or payroll actually requires an EIN."},
        {"name": "Prepare", "text": "Complete Form SS-4 for the foreign entity following the current instructions."},
        {"name": "Apply", "text": "Call 267-941-1099, or fax or mail the SS-4; the online route is not available without US presence."},
        {"name": "Use", "text": "Put the EIN on Form W-8BEN-E or US returns and keep the IRS notice safe."}]})]

for p in PAGES:
    html = page(slug=p["slug"], title=p["title"], description=p["desc"], keywords=p["keywords"], hero_kicker=p["kicker"],
                hero_title_html=f'{p["title"]}, <em>{p["em"]}</em>', hero_lead=p["lead"], sections=p["sections"], faqs=p["faqs"],
                related=[(h, "Related", t) for h, t in p["related"]], cta_headline=p["cta_h"], cta_body=p["cta_b"], howto=p["howto"])
    write_page(p["slug"], html)
print("Batch ZZZZJ complete")
