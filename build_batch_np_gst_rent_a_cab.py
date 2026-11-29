# -*- coding: utf-8 -*-
"""Batch NP (29 Nov 2026): GST on rent-a-cab and renting of motor vehicles with operator in India - from 22 September 2025 the
supplier can charge 5% with restricted input tax credit or 18% with full credit (the full-credit option was earlier 12%);
reverse charge where a non-body-corporate supplier (individual, proprietor or firm) rents cabs to a body corporate at the 5% rate;
blocked credit for the recipient under section 17(5)(b) for motor vehicles carrying up to 13 persons, with its exceptions; and
practical points for cab operators, travel desks and companies hiring cabs for employees.
Demand: sweep ac300 (29 Nov 2026), all 7 markets: 'gst on rent a cab latest notification pdf' (coverage 0.33), 'gst on rent a cab
latest notification', 'gst on rent a cab under rcm' (0.40). No rent-a-cab page on the site. Cab operators and companies with
employee transport need rate, RCM and credit advice. User steer 26 Nov 2026.
Facts (verified by web search 29 Nov 2026 - Busy guides on cab and taxi GST, LKS note on GST rate changes for the logistics
sector, PIB FAQ document of September 2025, IndiaFilings on renting of motor vehicles, TaxTMI discussions): from 22 September 2025
renting of motor vehicles with operator / cab services can be taxed at 5% with input tax credit restricted to input services in the
same line of business, or at 18% with full credit, the earlier 12% full-credit option having moved to 18%; reverse charge applies
where an individual or proprietorship supplies cab services to a body corporate at 5% (notification cited in discussions; text not
re-read - stated generally); practitioners differ on whether one operator can charge 5% to some clients and 18% to others - the
page flags this rather than taking a side. Section 17(5)(b) blocked credit on renting of motor vehicles carrying up to 13 persons
(including the driver), with exceptions for onward supply of the same service and where the employer must provide it under law,
stated generally. No fares or fees, no portal menu paths. advisory_lib.contact() is not used."""
import advisory_lib as A
from advisory_lib import ul, table, call_box, sources
from build_lib import page, write_page

A.UPDATED = "Last updated: 29 November 2026."
SLUG = "gst-on-rent-a-cab-renting-motor-vehicle-india-5-percent-18-percent-rcm-body-corporate-itc-section-17-5-22-september-2025"

C = ("WhatsApp +91 78018 87130 or email info@bharatquantumprospera.com with whether you run cabs or hire them, the supplier's "
     "constitution (individual, proprietor, firm, company or LLP), whether fuel is included in the charge, who the customers "
     "are (companies, individuals, government), the rate charged so far and your GST registration. Or book a call directly.")
PAGES = [dict(
    slug=SLUG,
    title="GST on Rent a Cab in India (2026): 5% or 18% After 22 September 2025, Reverse Charge for Body Corporates, Blocked ITC Under Section 17(5) and What the Latest Notification Changed",
    em="5% or 18% - and sometimes the company pays.",
    kicker="/ Cab operators, travel desks and companies hiring cabs for employees &middot; GST on passenger transport &middot; Updated 2026-11-29",
    lead=("<strong>From 22 September 2025, renting a cab with a driver can be taxed at 5% GST with restricted input tax credit, or at 18% with full credit - the full-credit option was earlier 12%. "
          "Where an individual, proprietor or firm (not a body corporate) supplies cabs to a body corporate at the 5% rate, the company pays the GST under reverse charge. "
          "For the company hiring cabs, credit on renting of passenger vehicles carrying up to 13 persons is generally blocked under section 17(5)(b), with limited exceptions.</strong>"),
    sections=[
        ("/ Rates and reverse charge", "Renting of motor vehicles with operator.",
         table(["Situation", "GST position"], [
             ["Cab with driver, supplier opts for 5%", "5% with credit restricted to input services in the same line of business"],
             ["Cab with driver, supplier opts for full credit", "18% with full credit (earlier 12%, changed on 22 September 2025)"],
             ["Individual / proprietor / firm supplying to a body corporate at 5%", "Reverse charge - the body corporate pays the GST"],
             ["Company or LLP cab operator", "Forward charge - the operator charges GST"],
             ["Work invoiced before 22 September 2025", "Old rates under the change-in-rate rules"]])
         + ul("<strong>One rate or two?</strong> practitioners differ on whether an operator can charge 5% to some customers and 18% to others; decide a consistent approach with advice and document it.",
              "<strong>Fuel included:</strong> the reverse charge entry and the rate options apply to renting where the cost of fuel is included in the consideration; self-drive car rental is treated differently.")),
        ("/ Credit and practical points", "For companies hiring cabs and for operators.",
         ul("<strong>Blocked credit for recipients:</strong> section 17(5)(b) blocks credit on renting or hiring of motor vehicles for carrying up to 13 persons (including the driver), unless the recipient uses them to supply the same service onward or the employer is obliged to provide the service under a law in force.",
            "<strong>Reverse charge still payable:</strong> a body corporate liable under reverse charge must pay the GST in cash even where its credit is blocked.",
            "<strong>Operators at 5%:</strong> credit on cars and other goods is not available at the 5% rate; at 18% full credit is available - compare total cost before choosing.",
            "<strong>Invoices:</strong> operators should state the rate option, whether fuel is included, and where reverse charge applies, mention that tax is payable by the recipient.",
            "<strong>Aggregators:</strong> rides booked through notified e-commerce operators can shift the GST liability to the platform - check the booking channel.",
            "<strong>TDS:</strong> companies hiring cabs on contract deduct TDS under section 194C on the contract value.")
         + call_box("GST on cab hire and transport", ["Rate option review for operators",
                                                     "Reverse charge for companies hiring cabs",
                                                     "Credit eligibility and section 17(5)",
                                                     "Invoicing and returns",
                                                     "Notices on cab hire GST"],
                    "Operator or hirer, supplier constitution, fuel included, customers, rate charged, registration.")
         + sources("CGST Act, 2017 (section 17(5)(b)); rate and reverse charge notifications as amended, including the changes effective 22 September 2025; PIB FAQs on the September 2025 rate changes; LKS note on the logistics sector; Busy and IndiaFilings guides; site reverse charge, blocked credits and manpower supply pages.")),
    ],
    faqs=[("What is the GST rate on rent a cab from 22 September 2025?", "5% with input tax credit restricted to input services in the same line of business, or 18% with full credit. The full-credit option was 12% before 22 September 2025."),
          ("Is rent a cab under reverse charge?", "Yes, where an individual, proprietor or firm that is not a body corporate supplies cabs with fuel included to a body corporate at the 5% rate - the body corporate pays the GST under reverse charge. A company or LLP operator charges GST itself."),
          ("Can a company claim GST credit on cab hire for employees?", "Generally no. Section 17(5)(b) blocks credit on renting of motor vehicles carrying up to 13 persons, unless the company supplies the same service onward or is obliged by law to provide transport to employees."),
          ("Can a cab operator charge 5% to some clients and 18% to others?", "Practitioners differ on this. Many advise choosing one rate option consistently; take advice and document the approach before mixing rates."),
          ("What did the latest notification change for rent a cab?", "The September 2025 rate notifications, effective 22 September 2025, moved the full-credit option for renting of motor vehicles with operator from 12% to 18%, while keeping the 5% option with restricted credit."),
          ("What should I send to start?", "WhatsApp +91 78018 87130 or email info@bharatquantumprospera.com with whether you run or hire cabs, the supplier's constitution, whether fuel is included, customers, rate charged and registration. Or book a call directly.")],
    related=[("gst-blocked-credits-section-17-5-itc-on-car-food-insurance-construction-csr-gifts-exceptions-2026.html", "Blocked credits under section 17(5)"),
             ("gst-reverse-charge-import-of-services-india-rcm-self-invoice-itc-2026.html", "GST reverse charge"),
             ("gst-on-manpower-supply-labour-contractor-india-18-percent-rcm-security-services-hospital-school-government-194c-tds-2026.html", "GST on manpower supply"),
             ("gst-on-event-management-services-india-18-percent-sac-998596-itc-catering-5-percent-place-of-supply-section-12-7-2026.html", "GST on event management")],
    cta_h="Running or hiring cabs?", cta_b=C,
    keywords="gst on rent a cab, gst on rent a cab latest notification, gst on rent a cab under rcm, rent a cab gst rate 2025, renting of motor vehicle gst 5 18, cab service gst rcm body corporate, itc on rent a cab section 17(5), gst on cab hire for employees, gst 2.0 cab rate",
    desc="GST on rent a cab in India from 22 September 2025: 5% with restricted ITC or 18% with full ITC (earlier 12%); reverse charge when a non-body-corporate supplier rents cabs to a body corporate at 5%; blocked credit under section 17(5)(b) for vehicles up to 13 seats; invoicing and TDS.",
    howto={"name": "How to apply GST on cab hire", "description": "Supplier, rate, charge, credit.", "steps": [
        {"name": "Check the supplier", "text": "Individual / proprietor / firm or company / LLP, and whether fuel is included."},
        {"name": "Fix the rate option", "text": "5% with restricted credit or 18% with full credit, applied consistently."},
        {"name": "Apply reverse charge", "text": "Body corporate pays where a non-body-corporate supplier charges 5%."},
        {"name": "Check credit", "text": "Recipient credit generally blocked under section 17(5)(b) unless an exception applies."}]})]

for p in PAGES:
    html = page(slug=p["slug"], title=p["title"], description=p["desc"], keywords=p["keywords"], hero_kicker=p["kicker"],
                hero_title_html=f'{p["title"]}, <em>{p["em"]}</em>', hero_lead=p["lead"], sections=p["sections"], faqs=p["faqs"],
                related=[(h, "Related", t) for h, t in p["related"]], cta_headline=p["cta_h"], cta_body=p["cta_b"], howto=p["howto"])
    write_page(p["slug"], html)
print("Batch NP complete")
