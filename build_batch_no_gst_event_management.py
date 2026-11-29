# -*- coding: utf-8 -*-
"""Batch NO (29 Nov 2026): GST on event management services in India - 18% rate (unchanged by the 22 September 2025 rate
changes), SAC 998596, composite event packages, outdoor catering supplied separately at 5% without input tax credit, place of
supply for events (section 12(7) of the IGST Act for domestic supplies - location of a registered recipient, otherwise the event
location; section 13(5) for cross-border supplies - where the event is held), input tax credit for business events and pure agent
reimbursements, and TDS on event contracts.
Demand: sweep ac299 (29 Nov 2026), all 7 markets: 'new gst on event management services', 'gst input on event management
services', 'gst applicability on event management services', 'gst credit on event management services' (coverage 0.40), 'gst on
event management services', 'gst rate on event management' (0.50). No event management page on the site. Event companies,
wedding planners and businesses running conferences need rate, credit and invoicing advice. User steer 26 Nov 2026.
Facts (verified by web search 29 Nov 2026 - ClearTax, Busy, taxclue, GimBooks and Tally guides): event management is taxed at
18% and the rate was retained in the 22 September 2025 reform; the main SAC is 998596 (some guides use other codes - classification
should be checked); outdoor catering supplied separately is 5% without credit; a business can generally claim credit on event
management but not on catering; in a composite package the principal supply decides the rate. Place of supply rules under sections
12(7) and 13(5) of the IGST Act are standard law stated generally. Admission-to-event rates are not stated (not confirmed). TDS on
contracts under section 194C stated generally. No fees, no portal menu paths. advisory_lib.contact() is not used."""
import advisory_lib as A
from advisory_lib import ul, table, call_box, sources
from build_lib import page, write_page

A.UPDATED = "Last updated: 29 November 2026."
SLUG = "gst-on-event-management-services-india-18-percent-sac-998596-itc-catering-5-percent-place-of-supply-section-12-7-2026"

C = ("WhatsApp +91 78018 87130 or email info@bharatquantumprospera.com with whether you organise events or hire an event "
     "company, the type of events (corporate, weddings, conferences, exhibitions, concerts), where they are held, whether "
     "clients are registered businesses or individuals, how catering, venue and artist costs are billed, and your GST "
     "registration. Or book a call directly.")
PAGES = [dict(
    slug=SLUG,
    title="GST on Event Management Services in India (2026): 18% Rate, SAC 998596, Catering at 5%, Input Tax Credit for Businesses, Place of Supply for Events and Pure Agent Costs",
    em="18% for the organiser, with catering and credit traps.",
    kicker="/ Event companies, wedding planners, conference organisers and businesses hosting events &middot; GST on events &middot; Updated 2026-11-29",
    lead=("<strong>Event management services are taxed at 18% GST, usually under SAC 998596, and the rate was not changed by the 22 September 2025 reform. "
          "Outdoor catering billed separately is taxed at 5% without input tax credit, while a full event package is taxed by its principal supply - usually the event management service at 18%. "
          "For place of supply, events organised for a registered business are taxed by that business's location, events for individuals by where the event is held, and cross-border events by the event location.</strong>"),
    sections=[
        ("/ Rates, classification and place of supply", "Event management under GST.",
         table(["Point", "Position"], [
             ["Event management / organisation", "18%, usually SAC 998596"],
             ["Rate change on 22 September 2025", "None - 18% retained"],
             ["Outdoor catering billed separately", "5% without input tax credit"],
             ["Composite event package", "Rate of the principal supply - usually event management at 18%"],
             ["Place of supply - domestic, registered client", "Location of the registered recipient (section 12(7))"],
             ["Place of supply - domestic, unregistered client", "Where the event is held, if in India (section 12(7))"],
             ["Place of supply - cross-border", "Where the event is held (section 13(5))"]])
         + ul("<strong>Classification matters:</strong> some guides use other service codes; check the classification against the official rate schedule for each type of event service before invoicing.",
              "<strong>Inter-state events:</strong> an event in another state for an unregistered client is charged with that state's tax treatment; registered clients are charged by their own location.")),
        ("/ Credit, reimbursements and practical points", "What organisers and clients should watch.",
         ul("<strong>Credit for business clients:</strong> a registered business can generally claim credit on event management used for business, such as conferences, dealer meets and product launches, but not on outdoor catering at 5%.",
            "<strong>Personal events:</strong> credit is not available for events that are personal in nature, such as private celebrations, even if billed to a company.",
            "<strong>Organiser's credit:</strong> an event company charging 18% can claim credit on inputs such as venue hire, sound and light, travel and sub-contracted services used for the event, subject to the usual conditions.",
            "<strong>Pure agent costs:</strong> amounts paid on the client's behalf can be kept out of the taxable value only if all pure agent conditions are met - otherwise GST applies to the full billing.",
            "<strong>Venue and artists:</strong> venue rentals and artist fees have their own GST treatment; separate them clearly in contracts and invoices.",
            "<strong>TDS:</strong> business clients deduct TDS under section 194C on payments to event contractors, alongside GST on the invoice.")
         + call_box("GST for event companies and hosts", ["Rate and classification review",
                                                         "Place of supply for multi-state and overseas events",
                                                         "Catering, venue and pure agent structuring",
                                                         "Credit eligibility for business events",
                                                         "Invoicing, returns and notices"],
                    "Organiser or client, event types, locations, client registration, cost billing, GST registration.")
         + sources("CGST Act, 2017 and IGST Act, 2017 (sections 12(7) and 13(5)); rate notifications as amended for the 22 September 2025 changes; ClearTax, Busy, taxclue, GimBooks and Tally guides on GST for event management; site GST on hotels and restaurants, blocked credits and consultants pages.")),
    ],
    faqs=[("What is the GST rate on event management services?", "18%, usually under SAC 998596. The rate was not changed by the GST rate revisions that took effect on 22 September 2025."),
          ("Is GST on catering at events also 18%?", "No. Outdoor catering billed separately is taxed at 5% without input tax credit. If catering is part of a single event package, the package is generally taxed at the rate of the principal supply, usually event management at 18%."),
          ("Can a business claim GST credit on event management?", "Generally yes, for business events such as conferences, dealer meets and product launches, on the event management service charged at 18%. Credit is not available on outdoor catering at 5% or on events that are personal in nature."),
          ("What is the place of supply for event management services?", "For a registered client in India, the client's location; for an unregistered client, where the event is held in India (section 12(7) of the IGST Act). For cross-border supplies, the place where the event is held (section 13(5))."),
          ("Is GST charged on expenses an event company pays on the client's behalf?", "Only amounts that meet all the pure agent conditions can be kept out of the taxable value. Otherwise GST applies to the full amount billed, including venue, travel and other costs."),
          ("What should I send to start?", "WhatsApp +91 78018 87130 or email info@bharatquantumprospera.com with your role, event types, locations, client registration status, how costs are billed and your GST registration. Or book a call directly.")],
    related=[("gst-on-hotel-rooms-and-restaurants-india-7500-tariff-5-percent-18-percent-specified-premises-itc-gst-2-0-22-september-2025.html", "GST on hotel rooms and restaurants"),
             ("gst-blocked-credits-section-17-5-itc-on-car-food-insurance-construction-csr-gifts-exceptions-2026.html", "Blocked credits under section 17(5)"),
             ("gst-for-consultants-professionals-india-registration-threshold-18-percent-export-lut-reimbursement-pure-agent-2026.html", "GST for consultants and pure agent reimbursements"),
             ("gst-on-manpower-supply-labour-contractor-india-18-percent-rcm-security-services-hospital-school-government-194c-tds-2026.html", "GST on manpower supply")],
    cta_h="Organising events or hosting one for your business?", cta_b=C,
    keywords="gst on event management services, gst rate on event management, gst input on event management services, gst applicability on event management services, gst credit on event management services, new gst on event management, sac 998596, gst on outdoor catering 5 percent, place of supply event section 12(7), event management pure agent gst",
    desc="GST on event management in India: 18% (SAC 998596), unchanged by the 22 September 2025 reform; outdoor catering separately at 5% without ITC; composite packages by principal supply; credit for business events; place of supply under sections 12(7) and 13(5); pure agent costs; TDS.",
    howto={"name": "How to bill GST on an event", "description": "Classify, locate, separate, credit.", "steps": [
        {"name": "Classify the supply", "text": "Event management at 18%; catering billed separately at 5% without credit."},
        {"name": "Fix the place of supply", "text": "Registered client's location, or event location for unregistered and cross-border clients."},
        {"name": "Separate costs", "text": "Venue, artists and pure agent reimbursements shown clearly."},
        {"name": "Check credit", "text": "Business events: credit on 18% event management; none on 5% catering or personal events."}]})]

for p in PAGES:
    html = page(slug=p["slug"], title=p["title"], description=p["desc"], keywords=p["keywords"], hero_kicker=p["kicker"],
                hero_title_html=f'{p["title"]}, <em>{p["em"]}</em>', hero_lead=p["lead"], sections=p["sections"], faqs=p["faqs"],
                related=[(h, "Related", t) for h, t in p["related"]], cta_headline=p["cta_h"], cta_body=p["cta_b"], howto=p["howto"])
    write_page(p["slug"], html)
print("Batch NO complete")
