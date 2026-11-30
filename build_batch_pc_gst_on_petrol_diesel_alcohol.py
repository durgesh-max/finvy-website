# -*- coding: utf-8 -*-
"""Batch PC (30 Nov 2026): GST on petrol, diesel and alcohol in India (2026) - petroleum crude, high speed diesel, motor spirit
(petrol), natural gas and aviation turbine fuel remain outside GST until the GST Council recommends a date (section 9(2) CGST Act);
Finance Ministry told the Rajya Sabha on 21 July 2026 it is not the right time; states opposed ATF inclusion (reported 7 August
2026); these fuels carry central excise and state VAT; alcoholic liquor for human consumption is outside GST under Article
366(12A) of the Constitution and taxed by states (excise / VAT); business consequences - no GST credit on fuel purchases; credit on
inputs and services used for non-GST supplies such as liquor is apportioned; restaurants and bars split food / service (GST) and
liquor (state tax); transporters' fuel costs.
Demand: sweep ac311 (30 Nov 2026), all 7 markets: 'gst on petrol', 'gst on petrol in india', 'gst on alcohol', 'gst on alcohol in
india' (coverage 0.50). No page on the site. Transporters, fleet operators, bars, restaurants, distilleries and businesses with
fuel costs need advice. User steer 26 Nov 2026.
Facts (verified by web search 30 Nov 2026 - VATupdate (24 July 2026) on Finance Ministry reply to Rajya Sabha (21 July 2026),
Taxo.online (7 August 2026) on states opposing ATF under GST, ThePrint on tax panel rejecting airlines' request, Business Standard on
GST 2.0 leaving alcohol and petrol out, Axis Bank): fuels remain outside GST; ancillary services connected with petroleum are under
GST (not detailed). Article 366(12A) exclusion and section 17(2) apportionment stated generally. A blog claiming natural gas and ATF
moved to GST at 18% is treated as a mix-up and not used. No prices or fees, no portal menu paths. advisory_lib.contact() is not used."""
import advisory_lib as A
from advisory_lib import ul, table, call_box, sources
from build_lib import page, write_page

A.UPDATED = "Last updated: 30 November 2026."
SLUG = "gst-on-petrol-diesel-alcohol-india-outside-gst-section-9-2-article-366-12a-atf-natural-gas-no-itc-fuel-bars-restaurants-2026"

C = ("WhatsApp +91 78018 87130 or email info@bharatquantumprospera.com with your business type (transport, fleet, restaurant or "
     "bar, distillery, manufacturing), how fuel or liquor features in your costs or sales, your GST registration, and how you "
     "currently treat credit on related purchases. Or book a call directly.")
PAGES = [dict(
    slug=SLUG,
    title="GST on Petrol, Diesel and Alcohol in India (2026): Why Fuel and Liquor Are Outside GST, No Credit on Fuel, and What It Means for Transporters, Bars and Restaurants",
    em="outside GST - and that changes your credit, not just the price.",
    kicker="/ Transporters, fleet operators, bars, restaurants, distilleries and businesses with fuel costs &middot; Non-GST goods &middot; Updated 2026-11-30",
    lead=("<strong>Petrol, diesel, crude oil, natural gas and aviation turbine fuel are still outside GST - they can be brought in only on the GST Council's recommendation, and in July 2026 the Finance Ministry told Parliament it is not the right time. "
          "Alcoholic liquor for human consumption is outside GST by the Constitution and is taxed by states. "
          "For businesses, this means no GST credit on fuel purchases, and credit on inputs used for liquor sales has to be apportioned.</strong>"),
    sections=[
        ("/ What is outside GST", "Fuel and liquor.",
         table(["Item", "Position"], [
             ["Petrol (motor spirit), high speed diesel", "Outside GST - central excise and state VAT apply"],
             ["Crude oil, natural gas, aviation turbine fuel", "Outside GST until the GST Council recommends inclusion"],
             ["Alcoholic liquor for human consumption", "Outside GST under Article 366(12A) - state excise and VAT"],
             ["Latest position", "Finance Ministry reply to the Rajya Sabha, 21 July 2026: not the right time; states opposed ATF inclusion"],
             ["Services connected with petroleum and liquor businesses", "Generally under GST at their own rates"]])
         + ul("<strong>Legal basis:</strong> section 9(2) of the CGST Act keeps the five petroleum products outside GST until the Council recommends a date; liquor for human consumption is excluded from the constitutional definition of GST.",
              "<strong>Not alcohol in general:</strong> alcohol not meant for human consumption (industrial uses) is a different matter - check its classification.")),
        ("/ What it means for businesses", "Credit and compliance.",
         ul("<strong>No credit on fuel:</strong> VAT and excise on petrol and diesel are not GST, so they cannot be claimed as input tax credit; they become a cost.",
            "<strong>Transporters and fleets:</strong> fuel is often the largest cost and carries no credit - this affects the choice between the 5% and 18% GTA options; see our transport pages.",
            "<strong>Restaurants and bars:</strong> charge GST on food and services and state VAT on liquor as required; keep separate billing and apportion common credits between taxable and non-GST supplies.",
            "<strong>Distilleries and liquor businesses:</strong> inputs and services used for liquor are linked to non-GST supplies, so credit on them is restricted or apportioned.",
            "<strong>Aggregate turnover:</strong> non-GST supplies can count in aggregate turnover for some purposes - check the effect on registration and thresholds.",
            "<strong>Watch for change:</strong> any inclusion of fuel in GST would need a Council recommendation; follow our monthly news page for updates.")
         + call_box("Non-GST goods and credit", ["Fuel cost and credit review for fleets",
                                                 "Restaurant and bar billing split",
                                                 "Credit apportionment for liquor businesses",
                                                 "GTA option choice",
                                                 "Turnover and registration effects"],
                    "Business type, role of fuel or liquor, registration, current credit treatment.")
         + sources("CGST Act, 2017 (sections 9(2) and 17(2)); Constitution of India, Article 366(12A); Finance Ministry reply to the Rajya Sabha (21 July 2026) reported by VATupdate; Taxo.online report (7 August 2026) on ATF; ThePrint and Business Standard reports; site restaurant GST, blocked credits and transport pages.")),
    ],
    faqs=[("Is there GST on petrol and diesel?", "No. Petrol, diesel, crude oil, natural gas and aviation turbine fuel are outside GST; they carry central excise and state VAT. They can come under GST only on the GST Council's recommendation."),
          ("Will petrol come under GST in 2026?", "Not so far. In July 2026 the Finance Ministry told the Rajya Sabha it is not the right time, and states have opposed including ATF."),
          ("Is there GST on alcohol?", "Alcoholic liquor for human consumption is outside GST under Article 366(12A) of the Constitution and is taxed by states through excise and VAT."),
          ("Can a business claim GST credit on fuel?", "No. Taxes on petrol and diesel are not GST, so they cannot be claimed as input tax credit; they are a cost to the business."),
          ("How do restaurants with bars handle GST?", "They charge GST on food and services and state VAT on liquor as required, keep separate billing, and apportion common credits between taxable and non-GST supplies."),
          ("What should I send to start?", "WhatsApp +91 78018 87130 or email info@bharatquantumprospera.com with your business type, how fuel or liquor features in your business, GST registration and current credit treatment. Or book a call directly.")],
    related=[("gst-on-hotel-rooms-and-restaurants-india-7500-tariff-5-percent-18-percent-specified-premises-itc-gst-2-0-22-september-2025.html", "GST on hotels and restaurants"),
             ("gst-blocked-credits-section-17-5-itc-on-car-food-insurance-construction-csr-gifts-exceptions-2026.html", "Blocked credits under section 17(5)"),
             ("section-44ae-presumptive-taxation-transporters-goods-carriage-10-vehicles-1000-per-ton-7500-per-month-44ad-and-44ae-together-2026.html", "Presumptive tax for transporters"),
             ("gst-2-0-new-gst-rates-22-september-2025-5-18-40-percent-cars-cement-medicines-insurance-gym-what-changed-for-businesses-2026.html", "GST 2.0 new rates")],
    cta_h="Fuel or liquor in your business?", cta_b=C,
    keywords="gst on petrol, gst on petrol in india, gst on diesel, gst on alcohol, gst on alcohol in india, petrol under gst 2026, atf under gst, natural gas gst, itc on fuel, bar restaurant gst liquor vat",
    desc="GST on petrol, diesel and alcohol in India: fuels outside GST until the GST Council recommends (section 9(2)) - Finance Ministry said in July 2026 it is not the right time; liquor for human consumption outside GST (Article 366(12A)); no credit on fuel; bars and restaurants split billing.",
    howto={"name": "How to handle non-GST fuel and liquor", "description": "Identify, cost, split, apportion.", "steps": [
        {"name": "Identify non-GST items", "text": "Petrol, diesel, crude, natural gas, ATF and liquor for human consumption."},
        {"name": "Treat fuel taxes as cost", "text": "No GST credit on VAT and excise paid on fuel."},
        {"name": "Split billing", "text": "Restaurants and bars bill GST and state tax separately."},
        {"name": "Apportion credit", "text": "Restrict common credits linked to non-GST supplies."}]})]

for p in PAGES:
    html = page(slug=p["slug"], title=p["title"], description=p["desc"], keywords=p["keywords"], hero_kicker=p["kicker"],
                hero_title_html=f'{p["title"]}, <em>{p["em"]}</em>', hero_lead=p["lead"], sections=p["sections"], faqs=p["faqs"],
                related=[(h, "Related", t) for h, t in p["related"]], cta_headline=p["cta_h"], cta_body=p["cta_b"], howto=p["howto"])
    write_page(p["slug"], html)
print("Batch PC complete")
