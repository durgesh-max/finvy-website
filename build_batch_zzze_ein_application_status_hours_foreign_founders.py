# -*- coding: utf-8 -*-
"""Batch ZZZE (7 Dec 2026): EIN application status, hours and timelines for Indian and other foreign founders - online vs phone vs fax vs mail, how
long each takes, how to follow up - priority sweep ac393 (7 Dec) found 'ein application hours', 'ein application status check', 'check my ein
application status', 'ein online application hours', 'instructions for filling out irs form ss-4' in all 7 markets (coverage 0.33-0.57); site EIN
pages cover how to apply but not hours, timelines or status follow-up (user priority: US incorporation).
Verified / sourced: applicants with no legal residence, principal place of business or principal office in the US may apply by phone on
267-941-1099 (not toll-free), Monday to Friday, 6 a.m. to 11 p.m. Eastern (IRS Instructions for Form SS-4 (12/2025); Taxpayer Advocate Service);
by mail the EIN arrives in about 4 weeks (IRS 'How long will it take to get an EIN'); by fax, with a return fax number, in about 4 business days
(third-party guide citing IRS; IRS how-long page) - stated as 'about'; online application has set operating hours shown on IRS.gov - hours NOT
stated (unverified); status follow-up by phone - Business and Specialty Tax Line 800-829-4933 (verified in the Letter 147C build, same day). Fax
numbers NOT stated (third-party only). No fees."""
import advisory_lib as A
from advisory_lib import ul, table, call_box, sources
from build_lib import page, write_page

A.UPDATED = "Last updated: 7 December 2026."
SLUG = "ein-application-status-check-hours-and-timelines-for-indian-and-foreign-founders-2026-phone-267-941-1099-fax-4-days-mail-4-weeks-form-ss-4"

P = {
    "einf": "how-to-get-ein-as-foreign-founder.html",
    "einssn": "how-to-get-ein-without-ssn.html",
    "l147c": "irs-letter-147c-lost-cp-575-how-to-get-ein-verification-letter-from-india-2026-phone-fax-business-tax-account-us-llc-corporation.html",
    "itin": "itin-for-non-residents-indian-founders-2026-form-w-7-who-needs-it-1040-nr-treaty-claims-spouse-certifying-acceptance-agent-ein-without-itin.html",
    "what": "what-is-ein.html",
    "f5472": "file-form-5472-foreign-owned-us-llc.html",
    "usinc": "us-incorporation-for-indian-founders.html",
}
def L(k, t):
    return f'<a href="{P[k]}">{t}</a>'

C = ("WhatsApp +91 78018 87130 or email info@bharatquantumprospera.com with the company name, state, formation date, responsible party details, how "
     "and when the SS-4 was submitted, and any IRS letters received. Or book a call directly.")
PAGES = [dict(
    slug=SLUG,
    title="EIN Application Status, Hours and Timelines for Indian and Foreign Founders (2026): Phone 267-941-1099, Fax About 4 Business Days, Mail About 4 Weeks, and How to Follow Up",
    em="for founders outside the US, the route you choose decides whether the EIN comes the same day or a month later.",
    kicker="/ Indian founders of US LLCs and C corporations, NRIs forming US entities &middot; US incorporation &middot; Updated 2026-12-07",
    lead=("<strong>An EIN (employer identification number) is applied for on IRS Form SS-4, and how long it takes depends on the route. A founder with no legal residence, principal place of business or principal office in the US can apply by phone on 267-941-1099 (not toll-free), Monday to Friday, 6 a.m. to 11 p.m. Eastern time, and usually gets the number during the call. "
          "A faxed SS-4 with a return fax number typically comes back in about four business days; a mailed SS-4 takes about four weeks. The online application runs only during the hours shown on IRS.gov and is designed for applicants who meet its identification requirements. "
          "To follow up on a fax or mail application that has not come back, call the IRS Business and Specialty Tax Line on 800-829-4933. If the confirmation letter (CP 575) is later lost, Letter 147C replaces it. "
          "CA Durgesh Chavda's team prepares the SS-4, chooses the fastest route for founders in India, and follows up with the IRS.</strong>"),
    sections=[
        ("/ Routes, hours and timelines", "As stated by the IRS and common guides.",
         table(["Route", "Who it suits", "Typical timing"], [
             ["Phone 267-941-1099", "No US residence, principal place of business or office", "Usually during the call; Mon-Fri, 6 a.m.-11 p.m. Eastern"],
             ["Fax (SS-4)", "Any applicant who can receive a fax reply", "About 4 business days"],
             ["Mail (SS-4)", "Any applicant", "About 4 weeks"],
             ["Online", "Applicants meeting the online identification requirements", "Immediate, during the hours on IRS.gov"]])
         + ul("<strong>Applying from India step by step:</strong> see " + L("einf", "EIN for foreign founders") + " and " + L("einssn", "EIN without an SSN") + ".",
              "<strong>What an EIN is for:</strong> see " + L("what", "what is an EIN") + ".")),
        ("/ Following up and common delays", "Practical points from India.",
         ul("<strong>Time zones:</strong> 6 a.m. to 11 p.m. Eastern covers Indian afternoon to the next morning - the phone route can work the same day.",
            "<strong>Check SS-4 details:</strong> the legal name must match the formation documents exactly, and the responsible party must be a real person.",
            "<strong>No reply to fax or mail:</strong> call 800-829-4933 after the expected time with the company details ready.",
            "<strong>Lost confirmation:</strong> see " + L("l147c", "IRS Letter 147C") + ".",
            "<strong>Taxpayer numbers for owners:</strong> see " + L("itin", "ITIN for non-residents") + ".",
            "<strong>First filings after the EIN:</strong> foreign-owned LLCs file Form 5472 - see " + L("f5472", "filing Form 5472") + ".")
         + call_box("EIN and US company set-up", ["Form SS-4 preparation",
                                                   "Phone application for founders outside the US",
                                                   "Fax or mail follow-up with the IRS",
                                                   "Letter 147C if confirmation is lost",
                                                   "First-year US filings"],
                    "Company, state, responsible party, SS-4 status.")
         + sources("IRS - Instructions for Form SS-4 (12/2025) and How to apply for an EIN; IRS - How long will it take to get an EIN; Taxpayer Advocate Service - Getting an EIN; third-party SS-4 guides on fax timing; site guides on EIN for foreign founders and Letter 147C.")),
    ],
    faqs=[("How can a founder in India get an EIN fastest?", "By phone on 267-941-1099 (Monday to Friday, 6 a.m. to 11 p.m. Eastern), available to applicants with no legal residence, principal place of business or office in the US; the number is usually given during the call."),
          ("How long does an EIN take by fax or mail?", "About four business days by fax with a return fax number, and about four weeks by mail."),
          ("What are the EIN online application hours?", "The online application runs only during set hours shown on IRS.gov and is designed for applicants who meet its identification requirements."),
          ("How do I check my EIN application status?", "If a faxed or mailed application has not come back in the expected time, call the IRS Business and Specialty Tax Line on 800-829-4933."),
          ("I lost my EIN confirmation - what now?", "Request Letter 147C, the EIN verification letter - see our Letter 147C guide."),
          ("What should I send to start?", "WhatsApp +91 78018 87130 or email info@bharatquantumprospera.com with the company details and SS-4 status. Or book a call directly.")],
    related=[(P["einf"], "EIN for foreign founders"),
             (P["einssn"], "EIN without an SSN"),
             (P["l147c"], "IRS Letter 147C"),
             (P["itin"], "ITIN for non-residents")],
    cta_h="Waiting for an EIN?", cta_b=C,
    keywords="ein application status check, check my ein application status, ein application hours, ein online application hours, ein international phone number 267-941-1099, how long does ein take by fax, ein by mail 4 weeks, instructions for filling out irs form ss-4, ein for indian founder, ein foreign applicant",
    desc="EIN application status, hours and timelines (2026) for Indian and foreign founders: phone 267-941-1099 (Mon-Fri, 6 a.m.-11 p.m. Eastern) for applicants without US residence or office, fax about 4 business days, mail about 4 weeks, online during IRS hours, and follow-up on 800-829-4933.",
    howto={"name": "How a founder in India gets an EIN", "description": "Prepare, choose, apply, follow up.", "steps": [
        {"name": "Prepare", "text": "Complete Form SS-4 with the exact legal name and responsible party details."},
        {"name": "Choose", "text": "Choose phone (267-941-1099) if eligible, or fax for a faster written reply than mail."},
        {"name": "Apply", "text": "Call during 6 a.m. to 11 p.m. Eastern, or send the SS-4 by fax or mail."},
        {"name": "Follow up", "text": "If nothing arrives in the expected time, call 800-829-4933; keep the confirmation safe."}]})]

for p in PAGES:
    html = page(slug=p["slug"], title=p["title"], description=p["desc"], keywords=p["keywords"], hero_kicker=p["kicker"],
                hero_title_html=f'{p["title"]}, <em>{p["em"]}</em>', hero_lead=p["lead"], sections=p["sections"], faqs=p["faqs"],
                related=[(h, "Related", t) for h, t in p["related"]], cta_headline=p["cta_h"], cta_body=p["cta_b"], howto=p["howto"])
    write_page(p["slug"], html)
print("Batch ZZZE complete")
