# -*- coding: utf-8 -*-
"""Batch NL (29 Nov 2026): GST on hotel rooms and restaurants in India after the GST 2.0 rate changes of 22 September 2025 -
hotel accommodation up to INR 7,500 per unit per day at 5% without input tax credit, above INR 7,500 at 18% with credit;
restaurant service at 5% without credit, and 18% with credit only in 'specified premises'; the end of the INR 1,000 exemption
(18 July 2022); and practical points for hotel owners, restaurants, travellers and businesses claiming credit.
Demand: sweep ac299 (29 Nov 2026), all 7 markets: 'gst on hotel rooms below 7500', 'below 1000', 'below 5000' (coverage 0.20),
'gst on hotel rooms booking' (0.25), 'gst on restaurant in hotel', 'gst on hotel rooms', 'gst on hotel rooms in india' (0.33),
'gst on hotel rooms above 7500', 'new rates' (0.40), 'gst on restaurant', 'gst on restaurant food bill', 'gst on hotel rooms and
food' (0.50). No hotel or restaurant GST page on the site. Hotel and restaurant owners, and businesses checking invoices, need
advice. User steer 26 Nov 2026.
Facts (verified by web search 29 Nov 2026 - ClearTax hospitality GST note, TaxGuru, CAclubindia report of the Finance Ministry
clarification, Upstox / Angel One / Free Press Journal reports of the 22 September 2025 change): Notification 15/2025-Central Tax
(Rate) dated 17 September 2025, effective 22 September 2025, taxes hotel accommodation with value of supply up to INR 7,500 per
unit per day at 5% without input tax credit and above INR 7,500 at 18% with credit; hotels charging up to INR 7,500 cannot opt for
18% with credit (Finance Ministry clarification as reported); standalone restaurant service is taxed at 5% without credit, while
restaurant service in 'specified premises' - broadly a hotel where any room was supplied above INR 7,500 per day in the previous
financial year - is taxed at 18% with credit; the exemption for accommodation with a declared tariff below INR 1,000 per day was
withdrawn from 18 July 2022 (one blog still shows a 0% slab - not relied on). No room tariffs or bills quoted beyond the statutory
thresholds, no fees, no portal menu paths. advisory_lib.contact() is not used."""
import advisory_lib as A
from advisory_lib import ul, table, call_box, sources
from build_lib import page, write_page

A.UPDATED = "Last updated: 29 November 2026."
SLUG = "gst-on-hotel-rooms-and-restaurants-india-7500-tariff-5-percent-18-percent-specified-premises-itc-gst-2-0-22-september-2025"

C = ("WhatsApp +91 78018 87130 or email info@bharatquantumprospera.com with whether you run a hotel, guest house, homestay or "
     "restaurant (standalone or inside a hotel), your room tariff range, last year's highest room tariff, whether you sell through "
     "online platforms, your current GST registration and how you invoice room, food and banquets. Or book a call directly.")
PAGES = [dict(
    slug=SLUG,
    title="GST on Hotel Rooms and Restaurants in India (2026): 5% for Rooms up to INR 7,500, 18% Above, Restaurant GST 5% vs 18% in Specified Premises, ITC Rules and the 22 September 2025 Changes",
    em="the INR 7,500 line decides the rate.",
    kicker="/ Hotel, guest house and restaurant owners, and businesses checking hotel bills &middot; GST on hospitality &middot; Updated 2026-11-29",
    lead=("<strong>Since 22 September 2025, hotel rooms with a value of supply up to INR 7,500 per unit per day are taxed at 5% GST without input tax credit, and rooms above INR 7,500 at 18% with credit (Notification 15/2025-Central Tax (Rate)). "
          "Restaurant service is taxed at 5% without credit, except in 'specified premises' - broadly hotels that supplied any room above INR 7,500 per day in the previous financial year - where it is 18% with credit. "
          "There is no longer a GST exemption for cheap rooms: the INR 1,000 exemption ended on 18 July 2022.</strong>"),
    sections=[
        ("/ GST rates for hotels and restaurants", "From 22 September 2025.",
         table(["Supply", "GST rate", "Input tax credit"], [
             ["Hotel room up to INR 7,500 per unit per day", "5%", "Not available"],
             ["Hotel room above INR 7,500 per unit per day", "18%", "Available"],
             ["Standalone restaurant (including takeaway and delivery)", "5%", "Not available"],
             ["Restaurant in specified premises", "18%", "Available"],
             ["Room below INR 1,000 per day", "Taxable since 18 July 2022", "As per the room slab"]])
         + ul("<strong>Value of supply:</strong> the rate depends on the amount actually charged per unit per day, not a published or declared tariff.",
              "<strong>No opting up:</strong> hotels charging up to INR 7,500 cannot choose 18% with credit for those rooms, as clarified by the Finance Ministry.",
              "<strong>Specified premises:</strong> a hotel where any unit of accommodation was supplied above INR 7,500 per day in the previous financial year; its restaurant is taxed at 18% with credit even if many rooms fall in the 5% slab.")),
        ("/ Practical points for owners and guests", "Billing, credit and online platforms.",
         ul("<strong>Separate the invoice lines:</strong> room charges, food, banquets, laundry and other services can attract different rates; show them separately.",
            "<strong>Loss of credit at 5%:</strong> hotels and restaurants in the 5% bands cannot claim credit on inputs and capital goods for those supplies - factor this into pricing and capital spending.",
            "<strong>Mixed properties:</strong> a hotel with rooms on both sides of INR 7,500 must apply the rate per unit per day and apportion credit between taxable-with-credit and without-credit supplies.",
            "<strong>Online platforms:</strong> for accommodation and restaurant supplies made through notified e-commerce operators, the operator may be liable to pay the GST in some cases - check the platform's role on your bookings.",
            "<strong>Business travellers:</strong> credit on hotel stays is available to a business only where the hotel charged 18% and the stay is for business, with the company's GSTIN on the invoice.",
            "<strong>Registration and returns:</strong> once turnover crosses the services threshold, register and file returns; composition is generally available only for restaurants within its limits.")
         + call_box("GST for hotels and restaurants", ["Rate review for rooms, food and banquets",
                                                       "Specified premises and credit planning",
                                                       "Invoicing and returns",
                                                       "Online platform (e-commerce operator) liability",
                                                       "GST notices and audits"],
                    "Business type, tariff range, last year's highest tariff, platforms, registration, invoicing.")
         + sources("Notification 15/2025-Central Tax (Rate) dated 17 September 2025 (effective 22 September 2025) and earlier rate notifications; CGST Act, 2017; ClearTax and TaxGuru hospitality GST notes; Finance Ministry clarification as reported by CAclubindia; site GST registration, composition scheme, blocked credits and GST notice pages.")),
    ],
    faqs=[("What is the GST on hotel rooms below INR 7,500?", "5% without input tax credit, from 22 September 2025, for rooms with a value of supply up to INR 7,500 per unit per day. Hotels in this band cannot opt for 18% with credit."),
          ("What is the GST on hotel rooms above INR 7,500?", "18% with input tax credit, where the value of supply exceeds INR 7,500 per unit per day."),
          ("Is there GST on hotel rooms below INR 1,000?", "Yes. The exemption for rooms with a declared tariff below INR 1,000 per day was withdrawn from 18 July 2022, so such rooms are now taxed under the 5% band."),
          ("What is the GST on restaurant food bills?", "5% without input tax credit for standalone restaurants, including takeaway and delivery. Restaurants in specified premises - hotels that supplied any room above INR 7,500 per day in the previous financial year - charge 18% with credit."),
          ("Can a business claim GST credit on a hotel stay?", "Only if the hotel charged 18% GST (rooms above INR 7,500), the stay is for business, and the invoice carries the company's GSTIN. Rooms in the 5% band carry no credit."),
          ("What should I send to start?", "WhatsApp +91 78018 87130 or email info@bharatquantumprospera.com with your business type, tariff range, last year's highest room tariff, platforms used, registration and how you invoice. Or book a call directly.")],
    related=[("gst-composition-scheme-turnover-limit-1-5-crore-rates-service-providers-6-percent-rules-2026.html", "GST composition scheme"),
             ("gst-blocked-credits-section-17-5-itc-on-car-food-insurance-construction-csr-gifts-exceptions-2026.html", "Blocked credits under section 17(5)"),
             ("gst-on-healthcare-services-india-doctors-clinics-hospitals-dentists-entry-74-exemption-cosmetic-surgery-room-rent-2026.html", "GST on healthcare services"),
             ("gst-notice-response-india-asmt-drc-gstr.html", "GST notice response")],
    cta_h="Running a hotel or restaurant?", cta_b=C,
    keywords="gst on hotel rooms, gst on hotel rooms below 7500, gst on hotel rooms above 7500, gst on hotel rooms below 1000, gst on restaurant, gst on restaurant food bill, gst on restaurant in hotel, specified premises gst, gst on hotel rooms new rates 2025, hotel gst itc, gst 2.0 hotel",
    desc="GST on hotel rooms and restaurants from 22 September 2025: rooms up to INR 7,500 per day 5% without ITC, above INR 7,500 18% with ITC; restaurants 5% without ITC, 18% with ITC in specified premises; INR 1,000 exemption withdrawn from 18 July 2022; billing and credit points.",
    howto={"name": "How a hotel or restaurant should apply GST rates", "description": "Check, separate, invoice, review.", "steps": [
        {"name": "Check each room's value", "text": "Up to INR 7,500 per unit per day: 5% without credit; above: 18% with credit."},
        {"name": "Check specified premises", "text": "Any room above INR 7,500 last year makes the restaurant 18% with credit."},
        {"name": "Separate the lines", "text": "Room, food, banquets and other services on separate invoice lines."},
        {"name": "Review credit and platforms", "text": "Apportion credit and check e-commerce operator liability on bookings."}]})]

for p in PAGES:
    html = page(slug=p["slug"], title=p["title"], description=p["desc"], keywords=p["keywords"], hero_kicker=p["kicker"],
                hero_title_html=f'{p["title"]}, <em>{p["em"]}</em>', hero_lead=p["lead"], sections=p["sections"], faqs=p["faqs"],
                related=[(h, "Related", t) for h, t in p["related"]], cta_headline=p["cta_h"], cta_body=p["cta_b"], howto=p["howto"])
    write_page(p["slug"], html)
print("Batch NL complete")
