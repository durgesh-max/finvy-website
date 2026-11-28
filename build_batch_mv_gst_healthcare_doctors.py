# -*- coding: utf-8 -*-
"""Batch MV (29 Nov 2026): GST on healthcare services in India - doctors, clinics, hospitals, dentists and diagnostic labs.
The entry 74 exemption in Notification 12/2017-Central Tax (Rate) for health care services by a clinical establishment, an
authorised medical practitioner or paramedics; what 'health care services' and 'clinical establishment' mean; what is outside the
exemption (cosmetic and plastic surgery other than reconstructive, hair transplant, room charges above INR 5,000 per day other than
ICU / CCU / ICCU / NICU); registration where only exempt services are supplied; and the link to income tax for doctors (44ADA).
Demand: sweep ac288 (29 Nov 2026), all 7 markets: 'clinical establishment gst exemption', 'dentist gst', 'dental gst', 'clinic gst
exemption' (coverage 0.50). No page on the site. Doctors, clinic owners, dentists and hospital promoters need GST and tax advice.
User steer 26 Nov 2026: more call bookings.
Facts (verified by web search 29 Nov 2026 - TaxTMI, eztax, taxclue, Maharashtra AAR order in Laxmi Health Care Center; CGST Act):
entry 74 of Notification 12/2017-CT(R) dated 28 June 2017 exempts services by way of health care services by a clinical
establishment, an authorised medical practitioner or paramedics, and services by way of transportation of a patient in an
ambulance; 'health care services' means services by way of diagnosis, treatment or care for illness, injury, deformity,
abnormality or pregnancy in any recognised system of medicines in India, including transport of the patient to and from a
clinical establishment, but excluding hair transplant or cosmetic or plastic surgery except when undertaken to restore or
reconstruct anatomy or functions of the body affected due to congenital defects, developmental abnormalities, injury or trauma;
'clinical establishment' covers hospitals, nursing homes, clinics, sanatoriums and similar institutions, and diagnostic or
investigative service centres; a proviso introduced by Notification 4/2022-CT(R) excludes room charges (other than ICU / CCU /
ICCU / NICU) exceeding INR 5,000 per day from the exemption - the page does not state the rate on such room charges (sources
conflict); a person engaged exclusively in supplying exempt services is not liable to register (section 23(1)(a) of the CGST Act).
Section 44ADA presumptive taxation covers the medical profession (50% of gross receipts; existing site page linked). No fees, no
portal menu paths. advisory_lib.contact() is not used."""
import advisory_lib as A
from advisory_lib import ul, table, call_box, sources
from build_lib import page, write_page

A.UPDATED = "Last updated: 29 November 2026."
SLUG = "gst-on-healthcare-services-india-doctors-clinics-hospitals-dentists-entry-74-exemption-cosmetic-surgery-room-rent-2026"

C = ("WhatsApp +91 78018 87130 or email info@bharatquantumprospera.com with whether you practise alone or run a clinic, "
     "hospital, dental practice or diagnostic centre, the services you offer (including any cosmetic procedures), whether you "
     "sell medicines or products, room charges if you have in-patients, current GST registration status, and any notice "
     "received. Or book a call directly.")
PAGES = [dict(
    slug=SLUG,
    title="GST on Healthcare Services in India (2026): Doctors, Clinics, Hospitals and Dentists - Entry 74 Exemption, Clinical Establishments, Cosmetic Surgery, Room Rent Above INR 5,000 and Registration",
    em="treatment is exempt, cosmetic work and some extras are not.",
    kicker="/ Doctors, dentists, clinic and hospital owners, diagnostic labs &middot; GST on health care &middot; Updated 2026-11-29",
    lead=("<strong>Health care services by a clinical establishment, an authorised medical practitioner or paramedics are exempt from GST under entry 74 of Notification 12/2017-Central Tax (Rate) - this covers diagnosis, treatment and care in any recognised system of medicine, by doctors, dentists, clinics, hospitals and diagnostic centres. "
          "Cosmetic and plastic surgery and hair transplants are outside the exemption unless they are reconstructive, and hospital room charges above INR 5,000 per day (other than ICU, CCU, ICCU and NICU) are taxable. "
          "A practice that supplies only exempt services does not need to register for GST.</strong>"),
    sections=[
        ("/ What is exempt and what is not", "Entry 74 of Notification 12/2017-Central Tax (Rate).",
         table(["Service", "GST position"], [
             ["Consultation, diagnosis and treatment by a doctor or dentist", "Exempt - health care service by an authorised medical practitioner"],
             ["Treatment and care at a hospital, nursing home or clinic", "Exempt - health care service by a clinical establishment"],
             ["Diagnostic and pathology tests", "Exempt - diagnostic centres are clinical establishments"],
             ["Ambulance transport of a patient", "Exempt"],
             ["Cosmetic or plastic surgery, hair transplant", "Taxable - unless done to restore or reconstruct after a congenital defect, developmental abnormality, injury or trauma"],
             ["Room charges above INR 5,000 per day (not ICU / CCU / ICCU / NICU)", "Taxable - excluded from the exemption since 2022"]])
         + ul("<strong>Recognised systems:</strong> the exemption applies to any recognised system of medicine in India, not only allopathy.",
              "<strong>Dentists:</strong> dental diagnosis and treatment are health care services; purely cosmetic dental procedures need separate review.",
              "<strong>Products sold:</strong> medicines, devices and products sold separately, such as through a pharmacy or to out-patients, are supplies of goods and need separate analysis.")),
        ("/ Registration, mixed supplies and income tax", "Practical points for practices and hospitals.",
         ul("<strong>Exempt-only practices:</strong> a person engaged exclusively in supplying exempt services is not liable to register under GST.",
            "<strong>Mixed practices:</strong> once taxable supplies such as cosmetic procedures or product sales cross the registration threshold, registration, invoicing and returns follow, and input tax credit must be split between exempt and taxable supplies.",
            "<strong>Hospitals with high room charges:</strong> the taxable portion of room charges is identified per day and per room category; keep ICU and similar rooms separate in billing.",
            "<strong>Services received:</strong> hospitals and clinics pay GST on many services they buy (rent, consultants, software), and that GST is generally a cost where outward supplies are exempt.",
            "<strong>Income tax for doctors:</strong> the medical profession can use presumptive taxation under section 44ADA, declaring 50% of gross receipts as income within the limits; otherwise books and, above thresholds, a tax audit apply.")
         + call_box("GST and tax for healthcare practices", ["Exempt vs taxable service mapping",
                                                              "GST registration and returns for mixed practices",
                                                              "Room charge and cosmetic procedure billing",
                                                              "Section 44ADA and tax audit for doctors",
                                                              "Replies to GST and income tax notices"],
                    "Practice type, services, products sold, room charges, registration status, any notice.")
         + sources("Notification 12/2017-Central Tax (Rate) dated 28 June 2017, entry 74 and the definitions of health care services, clinical establishment and authorised medical practitioner, as amended (including Notification 4/2022-CT(R)); CGST Act, 2017 (section 23); Income-tax Act (section 44ADA); site 44ADA, GST registration and professional tax pages.")),
    ],
    faqs=[("Is GST applicable on doctors' fees in India?", "No. Health care services by an authorised medical practitioner, including consultation, diagnosis and treatment, are exempt from GST under entry 74 of Notification 12/2017-Central Tax (Rate)."),
          ("Do hospitals and clinics charge GST?", "Treatment and care by a clinical establishment such as a hospital, nursing home, clinic or diagnostic centre is exempt. Room charges above INR 5,000 per day (other than ICU, CCU, ICCU and NICU), cosmetic or plastic surgery that is not reconstructive, and separately sold products are outside the exemption."),
          ("Is GST charged on dental treatment?", "Dental diagnosis and treatment are health care services and exempt. Purely cosmetic dental procedures and products sold separately need review, as cosmetic work is outside the exemption."),
          ("Is cosmetic surgery exempt from GST?", "No. Hair transplant and cosmetic or plastic surgery are excluded from health care services, except when undertaken to restore or reconstruct anatomy or functions affected by congenital defects, developmental abnormalities, injury or trauma."),
          ("Does a doctor need GST registration?", "Not if the doctor supplies only exempt health care services - a person engaged exclusively in exempt supplies is not liable to register. Registration becomes relevant if taxable supplies, such as cosmetic procedures or product sales, cross the threshold."),
          ("What should I send to start?", "WhatsApp +91 78018 87130 or email info@bharatquantumprospera.com with your practice type, services (including cosmetic procedures), products sold, room charges, GST registration status and any notice. Or book a call directly.")],
    related=[("best-ca-section-44ad-44ada-presumptive-scheme-india.html", "Section 44AD and 44ADA presumptive scheme"),
             ("freelancer-tax-calculator-india-2026-27-section-44ada-new-old-regime-87a-advance-tax.html", "Section 44ADA tax calculator"),
             ("professional-tax-and-shop-establishment-registration-gujarat-ahmedabad-2026.html", "Professional tax and shop registration"),
             ("payroll-outsourcing-services-india-tds-salary-form-138-pf-esi-professional-tax-payslips-foreign-subsidiary-2026.html", "Payroll, TDS, PF and ESI")],
    cta_h="Running a clinic, hospital or dental practice?", cta_b=C,
    keywords="gst on healthcare services, gst on doctors fees, clinical establishment gst exemption, clinic gst exemption, hospital gst, dentist gst, dental gst, gst on cosmetic surgery, hospital room rent gst 5000, entry 74 notification 12/2017, doctor gst registration",
    desc="GST on healthcare in India: entry 74 of Notification 12/2017 exempts health care services by doctors, dentists, clinics, hospitals and diagnostic centres; cosmetic and plastic surgery (non-reconstructive), hair transplant and non-ICU room charges above INR 5,000 a day are taxable; registration and 44ADA.",
    howto={"name": "How a healthcare practice should check its GST position", "description": "Map, separate, register, bill.", "steps": [
        {"name": "Map services", "text": "List treatment, diagnostic, cosmetic and product sales separately."},
        {"name": "Separate taxable items", "text": "Cosmetic procedures, products and high room charges outside the exemption."},
        {"name": "Check registration", "text": "Exempt-only practices need not register; mixed practices check the threshold."},
        {"name": "Bill correctly", "text": "Show exempt and taxable items separately and keep ICU rooms distinct."}]})]

for p in PAGES:
    html = page(slug=p["slug"], title=p["title"], description=p["desc"], keywords=p["keywords"], hero_kicker=p["kicker"],
                hero_title_html=f'{p["title"]}, <em>{p["em"]}</em>', hero_lead=p["lead"], sections=p["sections"], faqs=p["faqs"],
                related=[(h, "Related", t) for h, t in p["related"]], cta_headline=p["cta_h"], cta_body=p["cta_b"], howto=p["howto"])
    write_page(p["slug"], html)
print("Batch MV complete")
