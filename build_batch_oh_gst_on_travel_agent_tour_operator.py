# -*- coding: utf-8 -*-
"""Batch OH (29 Nov 2026): GST on travel agents and tour operators in India (2026) - tour operator services at 5% without input
tax credit (except credit on tour operator services bought from another tour operator) or 18% with full credit, unchanged by GST
2.0 (22 September 2025); air travel agents - commission / service fee at 18%, with the option under rule 32(3) to value the supply
at 5% of the basic fare for domestic bookings and 10% for international bookings; hotel booking commission and service fees at 18%
on the commission, not the room value; pure agent reimbursements; place of supply and foreign tours; income tax TCS on overseas
tour packages.
Demand: sweep ac306 (29 Nov 2026), all 7 markets: 'gst on tour operator services', 'gst applicability on tour operators', 'gst on
travel agent commission', 'gst on air travel agent', 'gst applicability on travel agent' (coverage 0.50), 'gst on travel agents for
hotel booking', 'gst on travel agents on air tickets' (0.40). No travel page on the site. Travel agencies, tour operators, DMCs and
corporate travel desks need advice. User steer 26 Nov 2026.
Facts (verified by web search 29 Nov 2026 - ClearTax on tours and travels, Bajaj Finserv (June 2026) on tour operators, Busy rate
tables, IndiaFilings on air travel agents, TaxGuru, Taxclue, CAclubindia expert answers): tour operators 5% without credit (credit
on services from another tour operator allowed) or 18% with credit, not changed by GST 2.0; commission / service fee at 18% on the
fee, not on the ticket or room value; rule 32(3) of the CGST Rules - air travel agent's value deemed at 5% of basic fare
(domestic) / 10% (international), taxed at 18%. Income tax TCS on overseas tour packages stated generally without rates. A 12% rate
in one source is outdated and not used. No prices or fees, no portal menu paths. advisory_lib.contact() is not used."""
import advisory_lib as A
from advisory_lib import ul, table, call_box, sources
from build_lib import page, write_page

A.UPDATED = "Last updated: 29 November 2026."
SLUG = "gst-on-travel-agent-tour-operator-india-5-percent-without-itc-18-percent-air-ticket-rule-32-3-hotel-booking-commission-2026"

C = ("WhatsApp +91 78018 87130 or email info@bharatquantumprospera.com with whether you sell tour packages, air tickets, hotel "
     "bookings or corporate travel, how you bill customers (package price, commission or service fee), whether tours are in India "
     "or abroad, and your GST registration. Or book a call directly.")
PAGES = [dict(
    slug=SLUG,
    title="GST on Travel Agents and Tour Operators in India (2026): Tour Packages at 5% or 18%, Air Ticket Commission Under Rule 32(3), Hotel Booking Fees and Foreign Tours",
    em="the rate depends on whether you sell a package or earn a fee.",
    kicker="/ Travel agencies, tour operators, DMCs and corporate travel desks &middot; GST on travel services &middot; Updated 2026-11-29",
    lead=("<strong>Tour operators selling packages pay GST at 5% without input tax credit (except credit on services bought from another tour operator) or at 18% with full credit - GST 2.0 did not change this. "
          "Travel agents earning commission or service fees on air tickets and hotel bookings pay 18% on the fee, not on the ticket or room value. "
          "Air travel agents can instead value their supply at 5% of the basic fare for domestic bookings and 10% for international bookings under rule 32(3).</strong>"),
    sections=[
        ("/ How GST applies", "Packages, tickets and bookings.",
         table(["Supply", "GST position"], [
             ["Tour package by a tour operator (concessional option)", "5% without input tax credit (credit on services from another tour operator allowed)"],
             ["Tour package by a tour operator (standard option)", "18% with full input tax credit"],
             ["Air ticket commission or service fee", "18% on the commission or fee"],
             ["Air travel agent opting for rule 32(3)", "Value = 5% of basic fare (domestic) or 10% (international), taxed at 18%"],
             ["Hotel booking commission or service fee", "18% on the commission, not the room value"],
             ["GST 2.0 (22 September 2025)", "No change to the tour operator scheme"]])
         + ul("<strong>Pure agent costs:</strong> amounts collected for customers and paid to airlines or hotels in the customer's name, recorded as pure agent reimbursements, stay outside the agent's taxable value if the conditions are met.",
              "<strong>Hotel and airline GST:</strong> the hotel or airline charges its own GST on the room or ticket; the agent's GST is only on its own service.")),
        ("/ Practical points for travel businesses", "Credit, foreign tours and compliance.",
         ul("<strong>Choosing 5% or 18%:</strong> agencies with heavy GST-bearing costs (offices, software, marketing) may benefit from 18% with credit; those selling mostly to consumers often prefer 5% - model both.",
            "<strong>Invoice disclosure:</strong> the 5% option requires the invoice to show that the amount includes accommodation and transport charges and that no credit is taken, as the conditions require.",
            "<strong>Foreign tours:</strong> place of supply rules for tours outside India and services to foreign tourists need case-by-case review; some supplies may be outside GST or zero-rated.",
            "<strong>Corporate travel desks:</strong> companies can claim credit on the agent's GST on fees where travel is for business, subject to blocked credit rules on travel benefits to employees.",
            "<strong>Income tax TCS:</strong> sellers of overseas tour packages must collect TCS under the income tax rules; check the current rates and thresholds.",
            "<strong>Registration:</strong> agents booking for customers across states should check whether they make inter-state supplies that require registration.")
         + call_box("GST for travel businesses", ["5% vs 18% option modelling",
                                                  "Rule 32(3) for air ticketing",
                                                  "Pure agent and invoice structuring",
                                                  "Foreign tours and place of supply",
                                                  "TCS on overseas packages"],
                    "Products sold, billing model, domestic or foreign tours, registration.")
         + sources("Notification 11/2017-Central Tax (Rate) entries for tour operators; CGST Rules, 2017 (rules 32(3) and 33); outcome of the 56th GST Council meeting (September 2025); ClearTax, Bajaj Finserv, Busy, IndiaFilings, TaxGuru and Taxclue notes; site GST on hotels, rent-a-cab, blocked credits and GST 2.0 pages.")),
    ],
    faqs=[("What is the GST rate for tour operators?", "Tour operators can pay 5% GST without input tax credit (except credit on services bought from another tour operator) or 18% with full credit. GST 2.0 did not change this scheme."),
          ("What is the GST on travel agent commission?", "Commission or service fees earned by travel agents on air tickets and hotel bookings are taxed at 18% on the fee itself, not on the ticket or room value."),
          ("How is GST calculated for air travel agents?", "Air travel agents can value their supply under rule 32(3) at 5% of the basic fare for domestic bookings and 10% for international bookings, and pay GST at 18% on that value."),
          ("Is GST charged on hotel bookings made through a travel agent?", "The hotel charges its own GST on the room. The agent charges 18% only on its commission or service fee."),
          ("Should a travel agency choose 5% or 18%?", "It depends on costs and customers. Agencies with high GST-bearing costs or business customers may prefer 18% with credit; those selling to consumers often prefer 5%. Model both before choosing."),
          ("What should I send to start?", "WhatsApp +91 78018 87130 or email info@bharatquantumprospera.com with the products you sell, your billing model, whether tours are domestic or foreign and your GST registration. Or book a call directly.")],
    related=[("gst-on-hotel-rooms-and-restaurants-india-7500-tariff-5-percent-18-percent-specified-premises-itc-gst-2-0-22-september-2025.html", "GST on hotel rooms and restaurants"),
             ("gst-on-rent-a-cab-renting-motor-vehicle-india-5-percent-18-percent-rcm-body-corporate-itc-section-17-5-22-september-2025.html", "GST on rent-a-cab services"),
             ("gst-blocked-credits-section-17-5-itc-on-car-food-insurance-construction-csr-gifts-exceptions-2026.html", "Blocked credits under section 17(5)"),
             ("gst-2-0-new-gst-rates-22-september-2025-5-18-40-percent-cars-cement-medicines-insurance-gym-what-changed-for-businesses-2026.html", "GST 2.0 new rates")],
    cta_h="Running a travel agency or tour business?", cta_b=C,
    keywords="gst on tour operator services, gst applicability on tour operators, gst on travel agent commission, gst on air travel agent, gst applicability on travel agent, gst on travel agents for hotel booking, gst on travel agents on air tickets, rule 32(3) air travel agent, tour package gst 5 percent, travel agency gst 18 percent",
    desc="GST on travel agents and tour operators in India: tour packages at 5% without credit or 18% with credit (unchanged by GST 2.0); air ticket and hotel booking commission at 18% on the fee; rule 32(3) valuation at 5% / 10% of basic fare; pure agent costs; foreign tours; TCS.",
    howto={"name": "How to apply GST in a travel business", "description": "Model, option, invoice, comply.", "steps": [
        {"name": "Identify the supply", "text": "Package as tour operator, or commission / fee as agent."},
        {"name": "Choose the option", "text": "Tour operators: 5% without credit or 18% with credit; air agents: rule 32(3) or actual fee."},
        {"name": "Invoice correctly", "text": "Show required declarations and keep pure agent costs separate."},
        {"name": "Check foreign tours and TCS", "text": "Review place of supply and collect income tax TCS on overseas packages."}]})]

for p in PAGES:
    html = page(slug=p["slug"], title=p["title"], description=p["desc"], keywords=p["keywords"], hero_kicker=p["kicker"],
                hero_title_html=f'{p["title"]}, <em>{p["em"]}</em>', hero_lead=p["lead"], sections=p["sections"], faqs=p["faqs"],
                related=[(h, "Related", t) for h, t in p["related"]], cta_headline=p["cta_h"], cta_body=p["cta_b"], howto=p["howto"])
    write_page(p["slug"], html)
print("Batch OH complete")
