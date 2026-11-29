# -*- coding: utf-8 -*-
"""Batch OB (29 Nov 2026): GST on salon, spa, gym and yoga services in India after 22 September 2025 - beauty and physical
well-being services (salons, barbers, beauty parlours, health clubs, fitness centres, gyms, yoga) moved from 18% with input tax
credit to 5% without credit; the 5% rate is mandatory (no option to pay 18% with credit); effect of losing credit on rent, equipment
and products; registration threshold for service providers; composition scheme for services vs the new 5% rate; products sold over
the counter follow their own rates; franchise royalties.
Demand: sweep ac305 (29 Nov 2026), all 7 markets: 'gst on salon' (coverage 0.50), 'gst on salon services under composition scheme'
(0.50), 'gst on salon and spa' (0.33), 'gst on gym membership fees' (0.50). No salon or gym GST page on the site (the GST 2.0 hub
mentions gyms in passing). Salon owners, gym and fitness studio owners, yoga studios and franchisees need advice. User steer 26 Nov
2026 (service businesses that must hire a CA).
Facts (verified by web search 29 Nov 2026 - CBIC clarification reported by Business Today, Tribune, Deccan Herald and Upstox, Tally
and CAclubindia rate summaries, ClearTax, VATupdate): from 22 September 2025 beauty and physical well-being services (health clubs,
salons, barbers, fitness centres, yoga and similar) are taxed at 5% without input tax credit (2.5% CGST + 2.5% SGST, or 5% IGST),
down from 18% with credit; CBIC said the 5% rate is mandatory and providers cannot choose 18% with credit; commentators note that
losing credit can raise operating costs. The services registration threshold (20 lakh, 10 lakh in special category states) and the
services composition scheme under section 10(2A) are standard rules stated generally; tax thresholds are kept under the user's 27
Nov rule. Notification number not quoted. No prices or fees, no portal menu paths. advisory_lib.contact() is not used."""
import advisory_lib as A
from advisory_lib import ul, table, call_box, sources
from build_lib import page, write_page

A.UPDATED = "Last updated: 29 November 2026."
SLUG = "gst-on-salon-spa-gym-yoga-services-india-5-percent-without-itc-22-september-2025-beauty-parlour-fitness-composition-registration-2026"

C = ("WhatsApp +91 78018 87130 or email info@bharatquantumprospera.com with whether you run a salon, spa, beauty parlour, gym, "
     "fitness or yoga studio or a franchise, your turnover range, the services and products you sell, your main expenses (rent, "
     "equipment, products, franchise fees), and your GST registration. Or book a call directly.")
PAGES = [dict(
    slug=SLUG,
    title="GST on Salon, Spa, Gym and Yoga Services in India (2026): 5% Without Input Tax Credit From 22 September 2025, Beauty Parlours, Fitness Centres, Registration and Composition",
    em="a lower rate for customers, but no credit for the business.",
    kicker="/ Salon, spa and beauty parlour owners, gyms, fitness and yoga studios, franchisees &middot; GST on wellness services &middot; Updated 2026-11-29",
    lead=("<strong>From 22 September 2025, beauty and physical well-being services - salons, barbers, beauty parlours, health clubs, gyms, fitness centres and yoga - are taxed at 5% GST without input tax credit, down from 18% with credit. "
          "CBIC has said the 5% rate is mandatory: businesses cannot choose to pay 18% and claim credit. "
          "Customers pay less, but GST on rent, equipment, products and franchise fees now becomes a cost, so owners should review pricing and purchases.</strong>"),
    sections=[
        ("/ How GST applies after 22 September 2025", "Services, credit and products.",
         table(["Item", "GST position"], [
             ["Salon, barber and beauty parlour services", "5% without input tax credit (earlier 18% with credit)"],
             ["Gym, fitness centre and health club services", "5% without input tax credit (earlier 18% with credit)"],
             ["Yoga and similar physical well-being services", "5% without input tax credit"],
             ["Option to pay 18% and claim credit", "Not available - 5% is mandatory (CBIC)"],
             ["Products sold over the counter (shampoo, supplements, cosmetics)", "Taxed at their own product rates"],
             ["Rent, equipment, products used, franchise fees", "GST paid becomes a cost - no credit against the 5% service"]])
         + ul("<strong>Split:</strong> the 5% is charged as 2.5% CGST + 2.5% SGST within a state, or 5% IGST for inter-state supplies.",
              "<strong>Packages and memberships:</strong> memberships billed from 22 September 2025 carry the new rate; advance payments received earlier follow the change-in-rate rules.")),
        ("/ Practical points for owners", "Registration, composition, credit and franchises.",
         ul("<strong>Registration:</strong> service providers must register once aggregate turnover crosses the services threshold (20 lakh, or 10 lakh in special category states), or earlier if they make inter-state supplies of taxable services where required.",
            "<strong>Composition vs 5%:</strong> the composition scheme for service providers (section 10(2A)) may no longer be attractive now that the regular rate for these services is 5%; compare the effect on customers and compliance before choosing.",
            "<strong>Credit loss:</strong> credit already availed on inputs and capital goods may need review on the rate change; from 22 September 2025 do not claim credit on purchases used for these services.",
            "<strong>Mixed businesses:</strong> where product sales (with credit) and services (without credit) run together, apportion credit between them and keep records separately.",
            "<strong>Franchisees:</strong> royalty and franchise fees paid to the brand carry GST at their own rate, which is now a cost for the franchisee.",
            "<strong>Pricing:</strong> CBIC expects the rate cut to be passed on; update price lists, billing software and invoices from 22 September 2025.")
         + call_box("GST for salons, gyms and studios", ["Registration and threshold review",
                                                         "Composition vs regular 5% comparison",
                                                         "Credit reversal and apportionment",
                                                         "Franchise fee and product sale treatment",
                                                         "Billing and price list update"],
                    "Business type, turnover range, services and products, main expenses, registration.")
         + sources("Rate notifications for services effective 22 September 2025; CBIC clarification on beauty and physical well-being services (September 2025, reported by Business Today, Tribune, Deccan Herald and Upstox); Tally, CAclubindia and ClearTax notes; CGST Act, 2017 (sections 10(2A), 22 and 24); site GST 2.0 rates, GST registration and blocked credit pages.")),
    ],
    faqs=[("What is the GST rate on salon services now?", "From 22 September 2025, salon, barber and beauty parlour services are taxed at 5% without input tax credit, down from 18% with credit."),
          ("What is the GST on gym membership fees?", "Gym, fitness centre and health club services are taxed at 5% without input tax credit from 22 September 2025 (earlier 18%)."),
          ("Can a salon or gym pay 18% GST and claim input tax credit?", "No. CBIC has said the 5% rate for beauty and physical well-being services is mandatory, without credit; businesses cannot opt for 18% with credit."),
          ("Should a salon opt for the composition scheme?", "The composition scheme for service providers under section 10(2A) may be less attractive now that the regular rate for these services is 5%. Compare the effect on customers, credit and compliance before choosing."),
          ("When does a salon or gym need GST registration?", "Once aggregate turnover crosses the services threshold - 20 lakh, or 10 lakh in special category states - subject to other conditions that may require registration earlier."),
          ("What should I send to start?", "WhatsApp +91 78018 87130 or email info@bharatquantumprospera.com with your business type, turnover range, services and products, main expenses and GST registration. Or book a call directly.")],
    related=[("gst-2-0-new-gst-rates-22-september-2025-5-18-40-percent-cars-cement-medicines-insurance-gym-what-changed-for-businesses-2026.html", "GST 2.0 new rates"),
             ("gst-blocked-credits-section-17-5-itc-on-car-food-insurance-construction-csr-gifts-exceptions-2026.html", "Blocked credits under section 17(5)"),
             ("gst-on-healthcare-services-india-doctors-clinics-hospitals-dentists-entry-74-exemption-cosmetic-surgery-room-rent-2026.html", "GST on healthcare and cosmetic services"),
             ("gst-consultant-online-india-registration-returns-lut-refund-notice-reply-gstr-9-near-me-2026.html", "GST consultant online")],
    cta_h="Running a salon, gym or studio?", cta_b=C,
    keywords="gst on salon, gst on salon services, gst on salon and spa, gst on gym membership fees, gst on gym, gst on yoga classes, beauty parlour gst 5 percent, gst on salon services under composition scheme, fitness centre gst without itc, salon gym gst 22 september 2025",
    desc="GST on salon, spa, gym and yoga services in India: 5% without input tax credit from 22 September 2025 (earlier 18% with credit); CBIC says 5% is mandatory; credit on rent, equipment and franchise fees lost; registration threshold; composition vs 5%; product sales at own rates.",
    howto={"name": "How to apply GST in a salon or gym", "description": "Rate, credit, registration, billing.", "steps": [
        {"name": "Apply the 5% rate", "text": "Services billed from 22 September 2025 at 5% without credit."},
        {"name": "Stop claiming credit", "text": "No credit on purchases used for these services; apportion for product sales."},
        {"name": "Check registration and scheme", "text": "Services threshold; compare composition with the regular 5% rate."},
        {"name": "Update billing", "text": "New price lists, invoices and memberships from 22 September 2025."}]})]

for p in PAGES:
    html = page(slug=p["slug"], title=p["title"], description=p["desc"], keywords=p["keywords"], hero_kicker=p["kicker"],
                hero_title_html=f'{p["title"]}, <em>{p["em"]}</em>', hero_lead=p["lead"], sections=p["sections"], faqs=p["faqs"],
                related=[(h, "Related", t) for h, t in p["related"]], cta_headline=p["cta_h"], cta_body=p["cta_b"], howto=p["howto"])
    write_page(p["slug"], html)
print("Batch OB complete")
