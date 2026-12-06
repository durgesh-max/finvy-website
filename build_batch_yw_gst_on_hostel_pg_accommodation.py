# -*- coding: utf-8 -*-
"""Batch YW (6 Dec 2026): GST on hostel and PG accommodation - demand sweep ac360 (6 Dec, GST-on-services seeds) found 'gst on hostel and pg
accommodation', 'gst on hostel accommodation', 'gst on pg accommodation' in all 7 markets; site had hotel-room GST and residential-rent pages but no
hostel / PG page.
Verified (2+ sources): exemption entry 12AA (Notification 4/2024-CT(R), effective 15 July 2024, following the 53rd GST Council) for accommodation
services of up to INR 20,000 per person per month supplied for a minimum continuous period of 90 days (Careers360; Construction World;
TaxGuru; Bajaj Finserv; BankBazaar; GST Council minutes); stays outside those conditions are taxed as accommodation - sources conflict on the rate
(older 12% references vs post-22-September-2025 hotel-accommodation rates of 5% without input tax credit up to INR 7,500 per unit per day, 18%
above, per site hotel GST page) - stated as 'taxed under the accommodation entries; check the current rate'; GST registration needed above the
services threshold (site GST registration page); eligibility depends on facts (Bajaj Finserv). Income tax on PG income (house property vs business)
per site Airbnb / house property pages - not restated. No fees."""
import advisory_lib as A
from advisory_lib import ul, table, call_box, sources
from build_lib import page, write_page

A.UPDATED = "Last updated: 6 December 2026."
SLUG = "gst-on-hostel-and-pg-accommodation-india-2026-exemption-20000-per-person-per-month-90-days-entry-12aa-paying-guest-owners-students"

P = {
    "hotel": "gst-on-hotel-rooms-and-restaurants-india-7500-tariff-5-percent-18-percent-specified-premises-itc-gst-2-0-22-september-2025.html",
    "rent": "gst-on-rent-residential-commercial-property-reverse-charge-18-percent-registered-tenant-landlord-2026.html",
    "reg": "is-gst-registration-mandatory-for-startup-new-small-business-threshold-2026.html",
    "airbnb": "airbnb-homestay-host-tax-india-2026-house-property-or-business-income-gst-section-9-5-airbnb-pays-5-percent-7500-tds-0-1-percent-ais.html",
    "hp": "income-from-house-property-calculation-deductions-30-percent-home-loan-interest-new-regime-2026.html",
}
def L(k, t):
    return f'<a href="{P[k]}">{t}</a>'

C = ("WhatsApp +91 78018 87130 or email info@bharatquantumprospera.com with the number of beds or rooms, the monthly charge per person, typical "
     "length of stay, whether meals are included and your annual receipts band. Or book a call directly.")
PAGES = [dict(
    slug=SLUG,
    title="GST on Hostel and PG Accommodation in India (2026): Exemption up to INR 20,000 per Person per Month for 90-Day Stays, When GST Applies, and What PG Owners Must Do",
    em="students and working professionals in long stays are covered - short stays and higher tariffs are not.",
    kicker="/ PG and hostel owners, co-living operators, students and working professionals &middot; GST &middot; Updated 2026-12-06",
    lead=("<strong>Since 15 July 2024, accommodation services - hostels, paying guest (PG) rooms, co-living - are exempt from GST where the value is up to INR 20,000 per person per month and the stay is for at least 90 continuous days (exemption entry 12AA, following the 53rd GST Council). "
          "Both conditions must be met. Stays shorter than 90 days, or charges above INR 20,000 per person per month, fall back under the accommodation entries; sources quote different rates, and hotel-accommodation rates were revised from 22 September 2025, so check the current rate for your tariff. "
          "PG owners whose taxable receipts cross the registration threshold need GST registration, and income tax on PG income is a separate question.</strong>"),
    sections=[
        ("/ When GST applies", "As commonly applied - check the facts of each stay.",
         table(["Situation", "GST position"], [
             ["Up to INR 20,000 per person per month, stay 90 days or more", "Exempt (entry 12AA, from 15 July 2024)"],
             ["Above INR 20,000 per person per month", "Taxable under the accommodation entries"],
             ["Stay shorter than 90 days", "Taxable under the accommodation entries"],
             ["Rate when taxable", "Sources differ; hotel-accommodation rates revised from 22 September 2025 - check current rate"],
             ["Plain residential rent to an individual for own residence", "Separate rules - see the residential rent page"],
             ["Registration", "Needed once taxable receipts cross the threshold"]])
         + ul("<strong>Hotel-style tariffs:</strong> see " + L("hotel", "GST on hotel rooms from 22 September 2025") + ".",
              "<strong>Residential and commercial rent:</strong> see " + L("rent", "GST on rent of property") + ".",
              "<strong>Registration threshold:</strong> see " + L("reg", "is GST registration mandatory") + ".")),
        ("/ What PG and hostel owners should do", "Practical steps.",
         ul("<strong>Write the terms down:</strong> per-person monthly charge and minimum stay in the agreement.",
            "<strong>Track stays:</strong> keep records showing 90-day continuous occupancy for exempt residents.",
            "<strong>Split mixed tariffs carefully:</strong> meals, laundry and other services may be treated differently.",
            "<strong>Check total receipts:</strong> taxable stays count towards the registration threshold.",
            "<strong>Short-stay listings:</strong> online platform bookings follow their own rules - see " + L("airbnb", "homestay and Airbnb host tax") + ".",
            "<strong>Income tax:</strong> PG income may be house property or business income - see " + L("hp", "income from house property") + ".")
         + call_box("PG, hostel and co-living operators", ["Exemption review per resident",
                                                           "GST registration and returns",
                                                           "Agreements and records for 90-day stays",
                                                           "Income tax on PG income",
                                                           "Notice replies on accommodation GST"],
                    "Beds, charge per person, stay length, receipts band.")
         + sources("Notification 4/2024-Central Tax (Rate), exemption entry 12AA, effective 15 July 2024; 53rd GST Council recommendations; Careers360; Construction World; TaxGuru; Bajaj Finserv; BankBazaar; site guide on hotel accommodation GST from 22 September 2025.")),
    ],
    faqs=[("Is GST applicable on PG accommodation?", "Not where the charge is up to INR 20,000 per person per month and the stay is at least 90 continuous days; otherwise it is taxable as accommodation."),
          ("Is GST charged on hostel fees?", "Hostel accommodation is exempt within the same INR 20,000 per person per month and 90-day conditions; meals and other services need separate checking."),
          ("Since when is the hostel / PG exemption available?", "From 15 July 2024, under exemption entry 12AA following the 53rd GST Council."),
          ("What rate applies if the exemption does not?", "Sources differ, and hotel-accommodation rates were revised from 22 September 2025, so check the current rate for your tariff."),
          ("Does a PG owner need GST registration?", "Only once taxable receipts cross the registration threshold; exempt stays need records to support the exemption."),
          ("What should I send to start?", "WhatsApp +91 78018 87130 or email info@bharatquantumprospera.com with beds, charge per person and stay length. Or book a call directly.")],
    related=[(P["hotel"], "GST on hotel rooms"),
             (P["rent"], "GST on rent of property"),
             (P["airbnb"], "Homestay and Airbnb host tax"),
             (P["reg"], "Is GST registration mandatory")],
    cta_h="Running a PG or hostel?", cta_b=C,
    keywords="gst on hostel and pg accommodation, gst on pg accommodation, gst on hostel accommodation, gst on hostel fees, pg gst exemption 20000, hostel gst exemption 90 days, entry 12aa accommodation exemption, gst on co-living, gst registration for pg owner, paying guest gst india",
    desc="GST on hostel and PG accommodation (2026): exempt from 15 July 2024 where the charge is up to INR 20,000 per person per month and the stay is at least 90 continuous days (entry 12AA); otherwise taxable as accommodation - check the current rate; PG owners register above the threshold.",
    howto={"name": "How to check GST on PG or hostel accommodation", "description": "Charge, stay, records, registration.", "steps": [
        {"name": "Charge", "text": "Check the per-person monthly charge against INR 20,000."},
        {"name": "Stay", "text": "Check that the stay is at least 90 continuous days."},
        {"name": "Records", "text": "Keep agreements and occupancy records supporting the exemption."},
        {"name": "Registration", "text": "Register and charge GST on taxable stays once receipts cross the threshold."}]})]

for p in PAGES:
    html = page(slug=p["slug"], title=p["title"], description=p["desc"], keywords=p["keywords"], hero_kicker=p["kicker"],
                hero_title_html=f'{p["title"]}, <em>{p["em"]}</em>', hero_lead=p["lead"], sections=p["sections"], faqs=p["faqs"],
                related=[(h, "Related", t) for h, t in p["related"]], cta_headline=p["cta_h"], cta_body=p["cta_b"], howto=p["howto"])
    write_page(p["slug"], html)
print("Batch YW complete")
