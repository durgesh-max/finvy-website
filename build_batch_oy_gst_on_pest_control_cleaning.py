# -*- coding: utf-8 -*-
"""Batch OY (30 Nov 2026): GST on pest control and cleaning services in India (2026) - disinfecting, fumigation and pest control
services (SAC 998531) at 18% with credit; no special lower entry for routine pest control of offices, factories or housing
societies; plant protection as part of agricultural operations directly related to production of agricultural produce exempt
(entry 54 of Notification 12/2017-CT(R)); housekeeping and cleaning contracts (SAC 998533) at 18%; pure services to government /
local authorities relating to municipal or panchayat functions exempt; dry cleaning and laundry (SAC 999712) at 18%; housekeeping
services booked through e-commerce operators - tax paid by the operator where the provider is unregistered (section 9(5));
registration threshold; GST 2.0 did not create a special rate for these services.
Demand: sweep ac310 (30 Nov 2026), all 7 markets: 'gst on pest control services', 'gst rate on pest control', 'is there gst on
pest control', 'is gst applicable on pest control services' (0.40-0.50), 'gst on dry cleaning services', 'gst on house cleaning
services' (0.50). No pest control or cleaning page on the site (manpower supply page covers security / housekeeping manpower).
Pest control firms, facility management and housekeeping contractors, laundries and housing societies need advice. User steer 26
Nov 2026.
Facts (verified by web search 30 Nov 2026 - Busy SAC 998531 / 998533 pages, Credlix, IndiaFilings on cleaning services, Taxgarden
on housekeeping contractors (Notification 11/2017 S. No. 23(ii), exemptions for municipal work and schools), Taxscan services rate
list 2026, ClearTax SAC 9997 (999712 dry cleaning 18%)): one source claiming 5% for small cleaning businesses conflicts with others
- not used. Agricultural plant protection exemption (entry 54(a)), government pure-services exemption (entry 3) and section 9(5)
for housekeeping via ECOs stated generally. No prices or fees, no portal menu paths. advisory_lib.contact() is not used."""
import advisory_lib as A
from advisory_lib import ul, table, call_box, sources
from build_lib import page, write_page

A.UPDATED = "Last updated: 30 November 2026."
SLUG = "gst-on-pest-control-cleaning-housekeeping-dry-cleaning-services-india-18-percent-sac-998531-998533-agriculture-government-exemption-2026"

C = ("WhatsApp +91 78018 87130 or email info@bharatquantumprospera.com with whether you provide pest control, housekeeping, "
     "cleaning or laundry services, who your clients are (homes, societies, businesses, government bodies, farms), whether you "
     "work through apps or marketplaces, your turnover range, and your GST registration. Or book a call directly.")
PAGES = [dict(
    slug=SLUG,
    title="GST on Pest Control, Cleaning, Housekeeping and Dry Cleaning Services in India (2026): 18% Rate, Agricultural and Government Exemptions, App-Based Services and Registration",
    em="18% for most clients - with exemptions for farms and municipal work.",
    kicker="/ Pest control firms, housekeeping and facility contractors, laundries and housing societies &middot; GST on services &middot; Updated 2026-11-30",
    lead=("<strong>Pest control, fumigation and disinfection services, housekeeping and cleaning contracts, and dry cleaning and laundry are taxed at 18% GST with input tax credit - there is no special lower rate for routine pest control of homes, offices, factories or housing societies. "
          "Plant protection carried out as part of agricultural operations for producing farm produce is exempt, and pure services to government and local bodies relating to municipal or panchayat functions can be exempt. "
          "Housekeeping booked through apps can shift the tax to the platform.</strong>"),
    sections=[
        ("/ How GST applies", "Rates and exemptions.",
         table(["Service", "GST position"], [
             ["Pest control, fumigation, disinfection (SAC 998531)", "18% with credit"],
             ["Housekeeping and cleaning contracts (SAC 998533)", "18% with credit"],
             ["Dry cleaning and laundry (SAC 999712)", "18%"],
             ["Plant protection as part of agricultural operations", "Exempt (entry 54, Notification 12/2017-CT(R))"],
             ["Pure services to government / local bodies for municipal or panchayat functions", "Can be exempt - check conditions"],
             ["Housekeeping through an e-commerce app by an unregistered provider", "Platform pays the GST (section 9(5))"]])
         + ul("<strong>No GST 2.0 change:</strong> the September 2025 rate changes did not introduce a special rate for these services.",
              "<strong>Housing societies:</strong> societies paying pest control or housekeeping contractors pay 18% on the invoice; whether the society can claim credit depends on its own registration and supplies.")),
        ("/ Practical points for service providers", "Registration, contracts and credit.",
         ul("<strong>Registration:</strong> register once aggregate turnover crosses the services threshold (20 lakh, or 10 lakh in special category states); inter-state work may need registration earlier in some cases.",
            "<strong>Farm clients:</strong> treatments for crops as part of producing agricultural produce are exempt; treatments for warehouses of processed goods or homes are not.",
            "<strong>Government clients:</strong> check whether the work is a pure service (no goods) and relates to municipal or panchayat functions before treating it as exempt.",
            "<strong>Materials:</strong> chemicals and consumables used in the service carry their own GST, which is creditable against output tax for registered providers.",
            "<strong>Manpower vs service contracts:</strong> supplying staff for housekeeping is manpower supply; managing the cleaning outcome is a housekeeping service - both are generally 18%, but contract wording affects TDS and other compliance.",
            "<strong>Composition:</strong> the composition scheme for services may suit very small providers with only consumer clients; compare before opting.")
         + call_box("GST for pest control and cleaning businesses", ["Registration and threshold review",
                                                                     "Exemption checks for farm and government work",
                                                                     "App and marketplace arrangements",
                                                                     "Contract structuring: service or manpower",
                                                                     "Credit on chemicals and equipment"],
                    "Services, clients, platforms, turnover range, registration.")
         + sources("Notification 11/2017-Central Tax (Rate) (S. No. 23(ii) and other entries); Notification 12/2017-Central Tax (Rate) (entries 3 and 54); CGST Act, 2017 (section 9(5)); Busy, Credlix, IndiaFilings, Taxgarden, Taxscan and ClearTax notes; site manpower supply, agricultural produce and registration pages.")),
    ],
    faqs=[("Is GST applicable on pest control services?", "Yes. Pest control, fumigation and disinfection services are taxed at 18% GST with input tax credit. Plant protection carried out as part of agricultural operations is exempt."),
          ("What is the GST rate on pest control for homes and housing societies?", "18%. There is no special lower rate for routine pest control of homes, offices, factories or housing societies."),
          ("What is the GST on housekeeping and cleaning services?", "Housekeeping and cleaning contracts are taxed at 18%. Pure services to government or local bodies relating to municipal or panchayat functions can be exempt."),
          ("What is the GST on dry cleaning and laundry?", "Dry cleaning and laundry services are taxed at 18%."),
          ("Who pays GST on house cleaning booked through an app?", "Where an unregistered provider supplies housekeeping through an e-commerce operator, the operator pays the GST under section 9(5)."),
          ("What should I send to start?", "WhatsApp +91 78018 87130 or email info@bharatquantumprospera.com with your services, client types, any apps you use, turnover range and GST registration. Or book a call directly.")],
    related=[("gst-on-manpower-supply-labour-contractor-india-18-percent-rcm-security-services-hospital-school-government-194c-tds-2026.html", "GST on manpower and security services"),
             ("gst-on-agricultural-produce-india-farm-produce-exemption-warehousing-storage-transport-gta-definition-processing-agriculturist-2026.html", "GST on agricultural produce"),
             ("is-gst-registration-mandatory-for-startup-new-small-business-threshold-2026.html", "Is GST registration mandatory"),
             ("gst-on-salon-spa-gym-yoga-services-india-5-percent-without-itc-22-september-2025-beauty-parlour-fitness-composition-registration-2026.html", "GST on salon and gym services")],
    cta_h="Running a pest control or cleaning business?", cta_b=C,
    keywords="gst on pest control services, gst rate on pest control, is there gst on pest control, is gst applicable on pest control services, gst on dry cleaning services, gst on house cleaning services, housekeeping gst 18 percent, sac 998531, sac 998533, laundry gst rate",
    desc="GST on pest control, cleaning, housekeeping and dry cleaning services in India: 18% with credit (SAC 998531 / 998533 / 999712); agricultural plant protection exempt; pure services to government for municipal functions can be exempt; app-based housekeeping under section 9(5); registration.",
    howto={"name": "How to apply GST on pest control and cleaning", "description": "Client, exemption, rate, compliance.", "steps": [
        {"name": "Identify the client", "text": "Home, society, business, government body or farm."},
        {"name": "Check exemptions", "text": "Agricultural plant protection and municipal pure services may be exempt."},
        {"name": "Charge 18%", "text": "Apply 18% to other pest control, cleaning and laundry services."},
        {"name": "Register and claim credit", "text": "Register above the threshold and claim credit on chemicals and equipment."}]})]

for p in PAGES:
    html = page(slug=p["slug"], title=p["title"], description=p["desc"], keywords=p["keywords"], hero_kicker=p["kicker"],
                hero_title_html=f'{p["title"]}, <em>{p["em"]}</em>', hero_lead=p["lead"], sections=p["sections"], faqs=p["faqs"],
                related=[(h, "Related", t) for h, t in p["related"]], cta_headline=p["cta_h"], cta_body=p["cta_b"], howto=p["howto"])
    write_page(p["slug"], html)
print("Batch OY complete")
