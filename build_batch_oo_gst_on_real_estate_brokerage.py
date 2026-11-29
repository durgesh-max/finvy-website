# -*- coding: utf-8 -*-
"""Batch OO (29 Nov 2026): GST on real estate brokerage in India (2026) - brokerage and commission of real estate agents on sale,
purchase or leasing of property taxed at 18% on the commission, not on the property value (SAC 9972 group - commonly 997222 for
buildings); brokerage on residential rentals also 18%; individuals paying brokerage cannot claim credit; businesses leasing or
buying commercial premises can generally claim credit on brokerage linked to taxable business use, subject to blocked credit rules
for construction; registration threshold for brokers; RERA agent registration with the state authority (RERA Act, 2016, section
9) for registered projects; income tax TDS on commission; NRIs selling property through brokers.
Demand: sweep ac306 (29 Nov 2026), all 7 markets: 'gst on brokerage on sale of property', 'gst on brokerage on rental property'
(coverage 0.50). The site's real estate GST page mentions brokerage at 18% in one line only. Property brokers, buyers, sellers,
landlords and companies leasing offices need advice. User steer 26 Nov 2026.
Facts (verified by web search 29 Nov 2026 - IndiaFilings on GST for real estate agents (18% for fee / commission based real estate
services), Busy SAC 997221 / 997222 / 997223, Disytax post-GST 2.0 table, TaxBuddy and Taxclue on brokers): 18% on commission, not
property value; sources differ on exact SAC code and on whether brokers must register below the threshold - page uses the standard
services threshold and flags the agent rule. Credit treatment, RERA section 9 agent registration and income tax TDS on commission
stated generally (no section numbers from the Income-tax Act, 2025 invented). No prices or fees (no RERA registration fees), no
portal menu paths. advisory_lib.contact() is not used."""
import advisory_lib as A
from advisory_lib import ul, table, call_box, sources
from build_lib import page, write_page

A.UPDATED = "Last updated: 29 November 2026."
SLUG = "gst-on-real-estate-brokerage-india-18-percent-commission-sale-rental-property-broker-itc-rera-agent-registration-tds-2026"

C = ("WhatsApp +91 78018 87130 or email info@bharatquantumprospera.com with whether you are a broker, buyer, seller, landlord, "
     "tenant or a company leasing premises, whether the property is residential or commercial, who pays the brokerage, your "
     "turnover range if you are a broker, and your GST and RERA registration status. Or book a call directly.")
PAGES = [dict(
    slug=SLUG,
    title="GST on Real Estate Brokerage in India (2026): 18% on Commission for Sale and Rental of Property, Credit for Businesses, Broker Registration, RERA and TDS",
    em="18% on the commission - never on the property price.",
    kicker="/ Property brokers and agents, buyers, sellers, landlords, tenants and companies leasing offices &middot; GST on brokerage &middot; Updated 2026-11-29",
    lead=("<strong>Brokerage and commission charged by real estate agents for selling, buying or leasing property are taxed at 18% GST on the commission amount, not on the property value. "
          "This applies to residential rentals too. "
          "Individuals paying brokerage for a home cannot claim credit, while businesses leasing or buying premises for taxable operations can generally claim it. "
          "Brokers register for GST above the services threshold, and agents dealing in registered projects also need RERA registration with the state authority.</strong>"),
    sections=[
        ("/ How GST applies", "Sale, rental and who can claim credit.",
         table(["Situation", "GST position"], [
             ["Brokerage on sale or purchase of a flat, house or plot", "18% on the commission"],
             ["Brokerage on residential rental", "18% on the commission"],
             ["Brokerage on commercial lease or office rental", "18% on the commission"],
             ["Individual paying brokerage for a home", "No credit - GST is a cost"],
             ["Business paying brokerage for premises used for taxable supplies", "Credit generally available, subject to blocked credit rules"],
             ["Broker below the services registration threshold", "No GST charged unless registered"]])
         + ul("<strong>Value:</strong> GST applies only to the broker's fee or commission; the sale price or rent itself is not the broker's taxable value.",
              "<strong>Classification:</strong> real estate services on a fee or commission basis fall in the SAC 9972 group (commonly 997222 for buildings); use the code that matches the service.")),
        ("/ Practical points", "For brokers, buyers, sellers and businesses.",
         ul("<strong>Broker registration:</strong> register for GST once aggregate turnover crosses the services threshold (20 lakh, or 10 lakh in special category states); agents making taxable supplies on behalf of principals may need compulsory registration.",
            "<strong>RERA:</strong> agents facilitating sale of units in registered projects must register with the state RERA authority under section 9 of the RERA Act, 2016, and quote the registration number.",
            "<strong>Builders paying channel partners:</strong> commission to brokers on project sales carries 18%; how the developer treats that credit depends on its own GST scheme.",
            "<strong>Credit limits for businesses:</strong> brokerage linked to construction of the business's own building may be caught by section 17(5)(d); brokerage for leasing operational premises is generally creditable.",
            "<strong>Income tax:</strong> commission paid to brokers is subject to TDS under the income tax rules above the threshold; brokers should reconcile TDS credits with turnover.",
            "<strong>NRIs selling property:</strong> brokerage invoices carry GST like any other; keep invoices to support cost of transfer in capital gains computation and repatriation documents.")
         + call_box("GST on property brokerage", ["Broker registration and billing",
                                                  "Credit review for businesses",
                                                  "Channel partner commission with developers",
                                                  "RERA agent compliance",
                                                  "TDS on commission"],
                    "Role, property type, who pays, turnover range, GST and RERA status.")
         + sources("Rate notifications for real estate services on a fee or commission basis (SAC 9972); CGST Act, 2017 (sections 17(5)(d), 22 and 24); Real Estate (Regulation and Development) Act, 2016 (section 9); IndiaFilings, Busy, Disytax, TaxBuddy and Taxclue notes; site real estate GST, commission agent and NRI property sale pages.")),
    ],
    faqs=[("What is the GST on brokerage on sale of property?", "Brokerage or commission on the sale or purchase of property is taxed at 18% GST on the commission amount, not on the property price."),
          ("Is GST charged on brokerage for rental property?", "Yes. Brokerage on residential or commercial rentals is taxed at 18% on the commission."),
          ("Can I claim GST credit on brokerage?", "Individuals buying or renting a home cannot. Businesses can generally claim credit on brokerage for premises used for taxable supplies, subject to blocked credit rules for construction of their own building."),
          ("Does a property broker need GST registration?", "Once aggregate turnover crosses the services threshold - 20 lakh, or 10 lakh in special category states. Agents acting for principals in taxable supplies may need compulsory registration."),
          ("Do property agents need RERA registration?", "Agents facilitating sale of units in RERA-registered projects must register with the state RERA authority under section 9 of the RERA Act, 2016."),
          ("What should I send to start?", "WhatsApp +91 78018 87130 or email info@bharatquantumprospera.com with your role, property type, who pays the brokerage, your turnover range and your GST and RERA status. Or book a call directly.")],
    related=[("gst-on-real-estate-india-under-construction-flat-1-percent-5-percent-affordable-housing-land-deduction-completion-certificate-brokerage-2026.html", "GST on real estate"),
             ("gst-on-commission-agents-india-insurance-agent-lic-rcm-mutual-fund-distributor-18-percent-agriculture-commission-section-24-2026.html", "GST on commission agents"),
             ("nri-sell-property-in-india-from-abroad-power-of-attorney-tds-repatriation-2026.html", "NRI selling property in India"),
             ("gst-blocked-credits-section-17-5-itc-on-car-food-insurance-construction-csr-gifts-exceptions-2026.html", "Blocked credits under section 17(5)")],
    cta_h="Buying, selling, renting or brokering property?", cta_b=C,
    keywords="gst on brokerage on sale of property, gst on brokerage on rental property, gst on real estate brokerage, gst on property commission, real estate agent gst 18 percent, sac 997222, broker gst registration, rera agent registration, itc on brokerage, tds on brokerage commission",
    desc="GST on real estate brokerage in India: 18% on commission (not property value) for sale and rental; no credit for individuals; credit for businesses using premises for taxable supplies; broker registration threshold; RERA agent registration; TDS on commission.",
    howto={"name": "How to handle GST on property brokerage", "description": "Charge, register, credit, comply.", "steps": [
        {"name": "Charge 18% on commission", "text": "Brokers charge GST on the fee, not the property value."},
        {"name": "Check registration", "text": "Services threshold for GST; RERA registration for project sales."},
        {"name": "Review credit", "text": "Businesses claim credit for operational premises; individuals cannot."},
        {"name": "Deduct and reconcile TDS", "text": "Payers deduct TDS on commission; brokers match credits with turnover."}]})]

for p in PAGES:
    html = page(slug=p["slug"], title=p["title"], description=p["desc"], keywords=p["keywords"], hero_kicker=p["kicker"],
                hero_title_html=f'{p["title"]}, <em>{p["em"]}</em>', hero_lead=p["lead"], sections=p["sections"], faqs=p["faqs"],
                related=[(h, "Related", t) for h, t in p["related"]], cta_headline=p["cta_h"], cta_body=p["cta_b"], howto=p["howto"])
    write_page(p["slug"], html)
print("Batch OO complete")
