# -*- coding: utf-8 -*-
"""Batch ZZ (7 Dec 2026): ITIN for non-residents and Indian founders - US / UK priority sweep ac378 (7 Dec) found 'itin for non resident',
'itin for non resident alien', 'itin application for non resident', 'itin for non resident spouse' in all 7 markets; site mentions ITIN on 27
pages but has no dedicated ITIN guide (user priority: US taxation).
Verified (2+ sources): ITIN is issued by the IRS on Form W-7 to people who need a US taxpayer number but cannot get an SSN; non-residents choose a
non-resident reason on the W-7 such as filing a US return, claiming a treaty benefit, or being the spouse or dependent of a US citizen or resident
(IRS ITIN pages; IRS Publication 1915; Taxpayer Advocate Service); the W-7 is normally filed with the US tax return or with documentation of an
exception; a Certifying Acceptance Agent can review the original passport, certify copies and forward the application so the original passport
need not be mailed (IRS Publication 4520 / CAA guidance; IRS 'Obtaining an ITIN from abroad'); an ITIN not used on a federal return for three
consecutive years expires (IRS ITIN expiration guidance, PATH Act) - stated generally; an EIN for a foreign-owned company can be obtained without
an SSN or ITIN (site EIN pages). No fees."""
import advisory_lib as A
from advisory_lib import ul, table, call_box, sources
from build_lib import page, write_page

A.UPDATED = "Last updated: 7 December 2026."
SLUG = "itin-for-non-residents-indian-founders-2026-form-w-7-who-needs-it-1040-nr-treaty-claims-spouse-certifying-acceptance-agent-ein-without-itin"

P = {
    "ein": "how-to-get-ein-without-ssn.html",
    "einf": "how-to-get-ein-as-foreign-founder.html",
    "books": "us-bookkeeping-accounting-tax-compliance-for-indian-founders-2026-us-llc-c-corp-form-1120-5472-delaware-franchise-tax-quickbooks-month-end.html",
    "dtaa": "india-us-tax-treaty-dtaa.html",
    "uscit": "us-citizen-living-in-india-taxes-2026-file-in-both-countries-feie-132900-foreign-tax-credit-fbar-fatca-pfic-schedule-fa-rnor.html",
    "pay": "how-to-pay-us-taxes-from-india.html",
}
def L(k, t):
    return f'<a href="{P[k]}">{t}</a>'

C = ("WhatsApp +91 78018 87130 or email info@bharatquantumprospera.com with why you need a US taxpayer number (return, treaty claim, spouse on a "
     "joint return, LLC income), your US income type, and whether you have a US company or EIN. Or book a call directly.")
PAGES = [dict(
    slug=SLUG,
    title="ITIN for Non-Residents and Indian Founders (2026): Who Needs One, Form W-7 with a US Return or Exception, Certifying Acceptance Agents, Spouses, and When an EIN Is Enough",
    em="many founders apply for an ITIN they do not need - and some who need one leave it too late.",
    kicker="/ Indian founders, NRIs, spouses of US citizens and non-residents with US income &middot; US tax &middot; Updated 2026-12-07",
    lead=("<strong>An ITIN (Individual Taxpayer Identification Number) is the IRS number for people who need a US taxpayer number but cannot get a Social Security number. A non-resident usually needs one to file a US return (for example on US rental income or income from a multi-member LLC), to claim a tax treaty benefit, or to be included as the spouse or dependent of a US citizen or resident. "
          "You apply on Form W-7, normally attached to the US tax return or with documents showing an exception, and a Certifying Acceptance Agent can certify your passport copy so the original does not have to be mailed to the IRS. "
          "You do not need an ITIN just to form a US company or get its EIN - a foreign-owned company can get an EIN without one. An ITIN that is not used on a federal return for three consecutive years expires. "
          "CA Durgesh Chavda's team works out whether you need one and coordinates the W-7 with the return.</strong>"),
    sections=[
        ("/ Do you need an ITIN?", "As commonly applied.",
         table(["Situation", "ITIN needed?"], [
             ["Forming a US LLC or C-corp and getting its EIN", "No - an EIN can be obtained without an SSN or ITIN"],
             ["Single-member LLC filing only Form 5472 with pro forma 1120", "Usually not for the company filing itself"],
             ["Non-resident with US income who must file Form 1040-NR", "Yes, if no SSN"],
             ["Claiming a US-India treaty benefit that needs a taxpayer number", "Often yes"],
             ["Spouse of a US citizen or resident on a joint return", "Yes, if no SSN"],
             ["Dependants claimed on a US return", "Yes, if no SSN and the claim is allowed"],
             ["ITIN not used on a federal return for three years", "It expires - renew with a new W-7 when next needed"]])
         + ul("<strong>EIN without an SSN:</strong> see " + L("ein", "how to get an EIN without an SSN") + " and " + L("einf", "EIN as a foreign founder") + ".",
              "<strong>Treaty rates:</strong> see the " + L("dtaa", "India-US tax treaty") + ".",
              "<strong>Company filings:</strong> see " + L("books", "US bookkeeping and tax compliance") + ".")),
        ("/ How to apply from India", "Steps and documents.",
         ul("<strong>Pick the reason:</strong> choose the correct non-resident reason on Form W-7.",
            "<strong>Attach the return or exception:</strong> file the W-7 with the US tax return, or with documents proving an exception.",
            "<strong>Identity documents:</strong> a passport is the main document; use originals, certified copies from the issuer, or a Certifying Acceptance Agent.",
            "<strong>Certifying Acceptance Agent:</strong> reviews your original passport, certifies the copies and forwards the application, so the passport stays with you.",
            "<strong>Spouses of US citizens:</strong> see " + L("uscit", "US citizen living in India") + " for joint filing choices.",
            "<strong>Paying US tax from India:</strong> see " + L("pay", "how to pay US taxes from India") + ".")
         + call_box("ITIN and US returns", ["Whether you need an ITIN at all",
                                           "Form W-7 with the right reason",
                                           "Form 1040-NR and treaty claims",
                                           "Coordination with a Certifying Acceptance Agent",
                                           "Renewal of expired ITINs"],
                    "Reason, US income, entity, EIN status.")
         + sources("IRS - ITIN application FAQs, How do I apply for an ITIN, Obtaining an ITIN from abroad, Topic 857, Publication 1915 and Publication 4520 (Certifying Acceptance Agents), ITIN expiration guidance; Taxpayer Advocate Service - Getting an ITIN; site guides on EIN, Form 5472 and the India-US treaty.")),
    ],
    faqs=[("Do I need an ITIN to form a US company?", "No. A foreign-owned US company can get an EIN without an SSN or ITIN; an ITIN is for individuals who must file or be shown on a US return."),
          ("When does a non-resident need an ITIN?", "Typically to file Form 1040-NR on US income, to claim a treaty benefit that needs a taxpayer number, or to be included as a spouse or dependent on a US return."),
          ("How do I apply for an ITIN from India?", "File Form W-7 with your US tax return or exception documents, with a passport or certified copy; a Certifying Acceptance Agent can certify the copy so the original need not be mailed."),
          ("Can a non-resident spouse of a US citizen get an ITIN?", "Yes, where the spouse is included on a US return and has no SSN."),
          ("Does an ITIN expire?", "Yes - an ITIN not used on a federal return for three consecutive years expires and must be renewed with a new W-7 when needed."),
          ("What should I send to start?", "WhatsApp +91 78018 87130 or email info@bharatquantumprospera.com with why you need the number and your US income. Or book a call directly.")],
    related=[(P["ein"], "How to get an EIN without an SSN"),
             (P["books"], "US bookkeeping and tax compliance"),
             (P["dtaa"], "India-US tax treaty"),
             (P["uscit"], "US citizen living in India - taxes")],
    cta_h="Not sure if you need an ITIN?", cta_b=C,
    keywords="itin for non resident, itin for non resident alien, itin application for non resident, itin for non resident spouse, form w-7 from india, itin for indian founder, certifying acceptance agent india, itin vs ein foreign owner, itin expiry three years, 1040-nr itin",
    desc="ITIN for non-residents (2026): needed to file Form 1040-NR, claim treaty benefits or be a spouse / dependent on a US return - not to form a company or get an EIN; apply on Form W-7 with the return or exception; Certifying Acceptance Agents certify passports; unused ITINs expire after three years.",
    howto={"name": "How to get an ITIN from India", "description": "Check, prepare, certify, file.", "steps": [
        {"name": "Check", "text": "Confirm you need an ITIN and not just an EIN for your company."},
        {"name": "Prepare", "text": "Complete Form W-7 with the correct non-resident reason and the US return or exception documents."},
        {"name": "Certify", "text": "Use a Certifying Acceptance Agent or certified passport copies."},
        {"name": "File", "text": "Send the W-7 package to the IRS and track the number for future returns."}]})]

for p in PAGES:
    html = page(slug=p["slug"], title=p["title"], description=p["desc"], keywords=p["keywords"], hero_kicker=p["kicker"],
                hero_title_html=f'{p["title"]}, <em>{p["em"]}</em>', hero_lead=p["lead"], sections=p["sections"], faqs=p["faqs"],
                related=[(h, "Related", t) for h, t in p["related"]], cta_headline=p["cta_h"], cta_body=p["cta_b"], howto=p["howto"])
    write_page(p["slug"], html)
print("Batch ZZ complete")
