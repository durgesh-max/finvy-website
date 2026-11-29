# -*- coding: utf-8 -*-
"""Batch NT (29 Nov 2026): GST on real estate in India - under-construction residential flats at 1% (affordable housing) or 5%
(other residential) without input tax credit under the scheme in force since 1 April 2019, the affordable housing definition
(carpet area up to 60 sq m in metros / 90 sq m elsewhere and value up to INR 45 lakh), the one-third land deduction, no GST on
sale after the completion certificate, the September 2025 GST 2.0 changes leaving residential rates unchanged while lowering input
costs such as cement, developer-side points (80% registered-supplier condition, reverse charge on shortfall), real estate brokerage
and commission, and links to works contract and rent pages.
Demand: sweep ac302 (29 Nov 2026), all 7 markets: 'gst on real estate sector', 'gst on real estate projects', 'gst on real estate
brokerage', 'gst on real estate commission', 'gst on real estate developers', 'gst on real estate services' (coverage 0.50). No
real estate GST page on the site. Developers, brokers and home buyers need rate and credit advice. User steer 26 Nov 2026.
Facts (verified by web search 29 Nov 2026 - Razorpay, HomeFirst, Bajaj Finserv, Brigade, 5paisa, Motilal Oswal, taxclue and a
TaxTMI note citing the government real estate FAQ): under-construction residential flats are taxed at 1% (affordable) or 5%
(other residential) without input tax credit; affordable housing means carpet area up to 60 sq m in metropolitan cities / 90 sq m
elsewhere and value up to INR 45 lakh; one-third of the agreement value is deducted for land; sale after the completion /
occupancy certificate attracts no GST; the September 2025 revision left residential property rates unchanged while reducing rates
on inputs such as cement. Real estate brokerage at 18%, the 80% inputs-from-registered-suppliers condition with reverse charge on
the shortfall, and the specified commercial portion in residential projects are standard scheme features stated generally.
Commercial standalone project rates are not stated. No property prices or fees, no portal menu paths. advisory_lib.contact() is
not used."""
import advisory_lib as A
from advisory_lib import ul, table, call_box, sources
from build_lib import page, write_page

A.UPDATED = "Last updated: 29 November 2026."
SLUG = "gst-on-real-estate-india-under-construction-flat-1-percent-5-percent-affordable-housing-land-deduction-completion-certificate-brokerage-2026"

C = ("WhatsApp +91 78018 87130 or email info@bharatquantumprospera.com with whether you are a developer, broker, landowner or "
     "buyer, the project type (residential, affordable, commercial, mixed), construction status and completion certificate date, "
     "how inputs are sourced, joint development or brokerage terms, and your GST registration. Or book a call directly.")
PAGES = [dict(
    slug=SLUG,
    title="GST on Real Estate in India (2026): Under-Construction Flats at 1% or 5%, Affordable Housing, One-Third Land Deduction, No GST After Completion Certificate, Developers and Brokerage",
    em="1% or 5% without credit - and nothing after completion.",
    kicker="/ Developers, landowners, brokers and home buyers &middot; GST on real estate &middot; Updated 2026-11-29",
    lead=("<strong>Under-construction residential flats in India are taxed at 1% GST for affordable housing and 5% for other residential units, without input tax credit, on the agreement value after a one-third deduction for land. "
          "Affordable housing means carpet area up to 60 sq m in metro cities or 90 sq m elsewhere, with value up to INR 45 lakh. "
          "There is no GST on a flat sold after the completion or occupancy certificate. The September 2025 rate changes left these residential rates unchanged, though cheaper inputs such as cement lower developers' costs.</strong>"),
    sections=[
        ("/ GST rates on real estate", "Residential projects, completed property and services.",
         table(["Supply", "GST position"], [
             ["Affordable housing flat (up to 60 sq m metro / 90 sq m elsewhere, up to INR 45 lakh), under construction", "1% without input tax credit"],
             ["Other residential flat, under construction", "5% without input tax credit"],
             ["Land value", "One-third of the agreement value deducted before applying the rate"],
             ["Flat sold after completion / occupancy certificate", "No GST"],
             ["Resale of a completed flat", "No GST"],
             ["Real estate brokerage and commission", "Generally 18%"],
             ["Change on 22 September 2025", "Residential rates unchanged; input rates such as cement reduced"]])
         + ul("<strong>Commercial units:</strong> commercial portions within residential projects follow the residential scheme within the prescribed limit; standalone commercial projects follow separate entries - check the project before invoicing.",
              "<strong>Works contracts are different:</strong> a contractor building for a landowner charges works contract rates, not the flat-sale rates - see the works contract page.")),
        ("/ Developer and buyer points", "Credit, inputs, timing and documentation.",
         ul("<strong>No credit at 1% / 5%:</strong> developers cannot claim input tax credit on these flats, so input GST is a cost; lower input rates after September 2025 help margins.",
            "<strong>80% registered-supplier condition:</strong> developers under the scheme must buy most inputs and input services from registered suppliers; a shortfall is taxed under reverse charge.",
            "<strong>Completion timing:</strong> instalments received before the completion certificate attract GST; flats unsold on completion are sold without GST.",
            "<strong>Joint development:</strong> landowner-developer arrangements have their own GST timing and valuation rules - structure them before signing.",
            "<strong>Buyers:</strong> check the builder's invoice shows the right rate, the land deduction and the project's GST registration; stamp duty is separate.",
            "<strong>Brokers:</strong> brokerage and commission are taxable at 18% once the broker's turnover crosses the registration threshold.")
         + call_box("GST for real estate", ["Project rate and scheme review",
                                           "80% input condition and reverse charge",
                                           "Joint development agreements",
                                           "Brokerage and commission GST",
                                           "Notices and audits for developers"],
                    "Role, project type, construction status, input sourcing, JDA or brokerage terms, registration.")
         + sources("Rate notifications for real estate effective 1 April 2019 as amended; GST Council FAQs on real estate; September 2025 rate changes effective 22 September 2025; Razorpay, Bajaj Finserv, Brigade, 5paisa and taxclue guides; site works contract, GST 2.0, rent and blocked credit pages.")),
    ],
    faqs=[("What is the GST on an under-construction flat?", "1% without input tax credit for affordable housing and 5% without credit for other residential flats, on the agreement value after deducting one-third for land."),
          ("What counts as affordable housing for GST?", "A flat with carpet area up to 60 sq m in metropolitan cities or 90 sq m elsewhere, and value up to INR 45 lakh."),
          ("Is GST payable on a ready-to-move flat?", "No. A flat sold after the completion or occupancy certificate is issued does not attract GST, and resale of a completed flat is also outside GST."),
          ("Did GST 2.0 change GST on flats?", "No. The September 2025 rate changes left residential real estate rates at 1% and 5%, though reduced rates on inputs such as cement lower construction costs."),
          ("What is the GST on real estate brokerage?", "Real estate brokerage and commission are generally taxed at 18%, once the broker is registered for GST."),
          ("What should I send to start?", "WhatsApp +91 78018 87130 or email info@bharatquantumprospera.com with your role, project type, construction status, input sourcing, joint development or brokerage terms and GST registration. Or book a call directly.")],
    related=[("gst-on-works-contract-services-india-18-percent-government-works-12-to-18-22-september-2025-itc-section-17-5-construction-2026.html", "GST on works contracts"),
             ("gst-2-0-new-gst-rates-22-september-2025-5-18-40-percent-cars-cement-medicines-insurance-gym-what-changed-for-businesses-2026.html", "GST 2.0 new rates"),
             ("gst-on-rent-residential-commercial-property-reverse-charge-18-percent-registered-tenant-landlord-2026.html", "GST on rent"),
             ("tax-on-property-sale-india-2026-residents-ltcg-12-5-or-20-indexation-calculation-tds-save-tax.html", "Tax on property sale in India")],
    cta_h="Developer, broker or buying a flat?", cta_b=C,
    keywords="gst on real estate, gst on real estate projects, gst on real estate developers, gst on real estate brokerage, gst on real estate commission, gst on real estate services, gst on under construction flat, gst 1 percent affordable housing, gst 5 percent residential flat, gst after completion certificate, gst land deduction one third",
    desc="GST on real estate in India: under-construction flats 1% (affordable, up to 60 / 90 sq m and INR 45 lakh) or 5% without ITC after one-third land deduction; no GST after completion certificate; GST 2.0 left rates unchanged; developer 80% input rule; brokerage at 18%.",
    howto={"name": "How to apply GST on a flat sale", "description": "Classify, value, time, document.", "steps": [
        {"name": "Classify the unit", "text": "Affordable (size and value limits) at 1%, other residential at 5%."},
        {"name": "Value it", "text": "Deduct one-third of the agreement value for land."},
        {"name": "Check timing", "text": "No GST on sales after the completion or occupancy certificate."},
        {"name": "Document inputs", "text": "Developers track the 80% registered-supplier condition and reverse charge on shortfalls."}]})]

for p in PAGES:
    html = page(slug=p["slug"], title=p["title"], description=p["desc"], keywords=p["keywords"], hero_kicker=p["kicker"],
                hero_title_html=f'{p["title"]}, <em>{p["em"]}</em>', hero_lead=p["lead"], sections=p["sections"], faqs=p["faqs"],
                related=[(h, "Related", t) for h, t in p["related"]], cta_headline=p["cta_h"], cta_body=p["cta_b"], howto=p["howto"])
    write_page(p["slug"], html)
print("Batch NT complete")
