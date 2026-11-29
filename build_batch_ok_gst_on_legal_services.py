# -*- coding: utf-8 -*-
"""Batch OK (29 Nov 2026): GST on legal services in India (2026) - legal services by an individual advocate (including a senior
advocate) or a firm of advocates to a business entity in India: GST at 18% paid by the business entity under reverse charge
(entry 2 of Notification 13/2017-CT(R)); services to individuals and non-business entities, and to business entities with
turnover up to the registration threshold in the preceding year, exempt (entry 45 of Notification 12/2017-CT(R)); arbitral
tribunal services to business entities under reverse charge; advocates making only reverse charge / exempt supplies need not
register; legal consultancy by persons who are not advocates taxed under forward charge; legal services from abroad - import of
services under reverse charge; government recipients need case review.
Demand: sweep ac306 (29 Nov 2026), all 7 markets: 'gst on legal services', 'gst rate on legal services', 'gst on legal services
rcm', 'gst rate on legal services under rcm', 'gst on legal services by advocate', 'gst on legal services in india', 'gst on legal
consultancy services', 'gst on legal services provided to government'. The site mentions advocates only in passing (consultants and
reverse charge pages). Businesses paying lawyers, advocates and law firms need advice. User steer 26 Nov 2026.
Facts (verified by web search 29 Nov 2026 - CBIC press release on legal services (15 July 2017), Taxscan RCM guide, TaxTMI,
ClearTax, IndiaFilings, CAclubindia, TaxGuru, SCC Online): RCM on business entity recipients (including litigants, applicants,
petitioners); exemption for non-business recipients and business entities up to the threshold (20 lakh / 10 lakh special category)
with separate limbs for senior advocates; where the exemption applies, no reverse charge. Arbitral tribunal reverse charge (entry 3
of 13/2017) and import of services under section 5(3) IGST Act are standard rules stated generally. Notification 2/2018 amendments
noted. No prices or fees, no portal menu paths. advisory_lib.contact() is not used."""
import advisory_lib as A
from advisory_lib import ul, table, call_box, sources
from build_lib import page, write_page

A.UPDATED = "Last updated: 29 November 2026."
SLUG = "gst-on-legal-services-india-advocate-rcm-18-percent-business-entity-exemption-entry-45-senior-advocate-arbitral-tribunal-2026"

C = ("WhatsApp +91 78018 87130 or email info@bharatquantumprospera.com with whether you are an advocate, law firm or a business "
     "paying for legal services, the type of legal work, whether the recipient is a business, individual or government body, the "
     "recipient's turnover range, any foreign counsel involved, and your GST registration. Or book a call directly.")
PAGES = [dict(
    slug=SLUG,
    title="GST on Legal Services in India (2026): Advocates Under Reverse Charge at 18%, Exemptions for Individuals and Small Businesses, Senior Advocates, Arbitral Tribunals and Foreign Counsel",
    em="the business client pays the GST, not the advocate.",
    kicker="/ Businesses paying for legal work, advocates, law firms and arbitrators &middot; GST on legal services &middot; Updated 2026-11-29",
    lead=("<strong>Legal services by an individual advocate, a senior advocate or a firm of advocates to a business entity in India carry 18% GST, paid by the business under reverse charge - the advocate does not charge it. "
          "Legal services to individuals and non-business entities, and to business entities with turnover up to the registration threshold in the preceding year, are exempt. "
          "Advocates who make only reverse charge or exempt supplies need not register for GST.</strong>"),
    sections=[
        ("/ How GST applies", "By recipient and provider.",
         table(["Situation", "GST position"], [
             ["Advocate / firm of advocates to a business entity (above threshold)", "18% paid by the business under reverse charge"],
             ["Senior advocate to a business entity (above threshold)", "18% paid by the business under reverse charge"],
             ["Legal services to an individual or non-business entity", "Exempt"],
             ["Legal services to a business entity with turnover up to the threshold", "Exempt (entry 45, Notification 12/2017-CT(R))"],
             ["Arbitral tribunal to a business entity", "Reverse charge on the business entity"],
             ["Legal consultancy by persons who are not advocates", "18% under forward charge"],
             ["Legal services from foreign counsel", "Import of services - Indian business pays under reverse charge"]])
         + ul("<strong>Who is the recipient:</strong> a business entity that is the litigant, applicant or petitioner is treated as the recipient, even if fees are paid through another person.",
              "<strong>Threshold:</strong> the exemption for small business recipients is linked to the registration threshold (20 lakh, or 10 lakh in special category states) in the preceding financial year.")),
        ("/ Practical points for businesses and advocates", "Compliance on both sides.",
         ul("<strong>Businesses:</strong> self-assess and pay reverse charge GST on advocates' bills, issue a self-invoice where the advocate is unregistered, and claim credit if the legal service is used for business.",
            "<strong>Advocates:</strong> mention on invoices that GST is payable by the recipient under reverse charge; registration is not required if all supplies are reverse charge or exempt.",
            "<strong>Law firms with other income:</strong> income from services outside the reverse charge entries (for example, consultancy by non-advocates) may require registration and forward charge GST.",
            "<strong>Government recipients:</strong> services to government departments and local authorities need case-specific review, as certain government recipients are covered by exemptions.",
            "<strong>Foreign law firms:</strong> fees paid to overseas counsel are an import of services; the Indian business pays IGST under reverse charge and may need income tax withholding as well.",
            "<strong>Litigation costs:</strong> court fees and statutory fees reimbursed as a pure agent are outside the advocate's taxable value when the conditions are met.")
         + call_box("GST on legal services", ["Reverse charge set-up for legal bills",
                                              "Exemption check for small recipients",
                                              "Advocate and law firm registration",
                                              "Foreign counsel payments",
                                              "Credit on legal expenses"],
                    "Role, type of legal work, recipient type and turnover, foreign counsel, registration.")
         + sources("Notification 13/2017-Central Tax (Rate) (entries 2 and 3); Notification 12/2017-Central Tax (Rate) (entry 45, as amended including by Notification 2/2018); Notification 5/2017-Central Tax (registration exemption); IGST Act, 2017 (section 5(3)); CBIC press release on legal services (15 July 2017); Taxscan, TaxTMI, ClearTax, IndiaFilings and TaxGuru notes; site reverse charge, consultants and registration pages.")),
    ],
    faqs=[("Is GST applicable on legal services by advocates?", "Yes, at 18%, but when the recipient is a business entity in India, the business pays the GST under reverse charge. Services to individuals and non-business entities are exempt."),
          ("Who pays GST on an advocate's fees?", "The business entity receiving the legal service pays it under reverse charge. The advocate does not charge GST on the invoice."),
          ("Do advocates need GST registration?", "Not if all their supplies are under reverse charge or exempt. Registration may be needed for other taxable income, such as consultancy outside the reverse charge entries."),
          ("Are legal services to small businesses exempt?", "Yes. Legal services to a business entity whose turnover in the preceding financial year was within the registration threshold are exempt under entry 45 of Notification 12/2017-Central Tax (Rate)."),
          ("Is GST payable on fees to a foreign law firm?", "Yes. It is an import of services, and the Indian business pays IGST under reverse charge. Income tax withholding may also apply."),
          ("What should I send to start?", "WhatsApp +91 78018 87130 or email info@bharatquantumprospera.com with your role, the type of legal work, the recipient type and turnover, any foreign counsel and your GST registration. Or book a call directly.")],
    related=[("gst-reverse-charge-import-of-services-india-rcm-self-invoice-itc-2026.html", "GST reverse charge and import of services"),
             ("gst-for-consultants-professionals-india-registration-threshold-18-percent-export-lut-reimbursement-pure-agent-2026.html", "GST for consultants and professionals"),
             ("is-gst-registration-mandatory-for-startup-new-small-business-threshold-2026.html", "Is GST registration mandatory"),
             ("gst-on-commission-agents-india-insurance-agent-lic-rcm-mutual-fund-distributor-18-percent-agriculture-commission-section-24-2026.html", "GST on commission agents")],
    cta_h="Paying or providing legal services?", cta_b=C,
    keywords="gst on legal services, gst rate on legal services, gst on legal services rcm, gst rate on legal services under rcm, gst on legal services by advocate, gst on legal services in india, gst on legal consultancy services, gst on legal services provided to government, advocate gst reverse charge, senior advocate gst",
    desc="GST on legal services in India: advocates, senior advocates and firms of advocates to business entities - 18% under reverse charge on the business; exempt for individuals, non-business entities and small businesses (entry 45); arbitral tribunals; advocates' registration; foreign counsel.",
    howto={"name": "How to handle GST on legal services", "description": "Recipient, exemption, reverse charge, credit.", "steps": [
        {"name": "Identify the recipient", "text": "Business entity, individual, non-business entity or government body."},
        {"name": "Check exemptions", "text": "Non-business recipients and small businesses within the threshold are exempt."},
        {"name": "Pay reverse charge", "text": "Business recipients pay 18% on advocates' and arbitral tribunals' fees."},
        {"name": "Claim credit", "text": "Claim credit on reverse charge GST for business-related legal services."}]})]

for p in PAGES:
    html = page(slug=p["slug"], title=p["title"], description=p["desc"], keywords=p["keywords"], hero_kicker=p["kicker"],
                hero_title_html=f'{p["title"]}, <em>{p["em"]}</em>', hero_lead=p["lead"], sections=p["sections"], faqs=p["faqs"],
                related=[(h, "Related", t) for h, t in p["related"]], cta_headline=p["cta_h"], cta_body=p["cta_b"], howto=p["howto"])
    write_page(p["slug"], html)
print("Batch OK complete")
