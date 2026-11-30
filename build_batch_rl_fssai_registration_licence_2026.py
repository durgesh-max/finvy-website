# -*- coding: utf-8 -*-
"""Batch RL (30 Nov 2026): FSSAI registration vs state licence vs central licence from 1 April 2026 - FSSAI order dated 13 March 2026
revised turnover thresholds: basic registration for turnover up to 1.5 crore, state licence above 1.5 crore and up to 50 crore, central
licence above 50 crore (replacing the earlier 12 lakh and 20 crore limits); activity can override turnover - importers and health supplement
manufacturers need a central licence regardless of turnover (as reported); licences / registrations issued on or after 1 April 2026 have
perpetual validity (as reported from FSSAI orders of March 2026 - check the order for conditions); applications on the FoSCoS portal; basic
registration on Form A (issued by registering authority), licence applications on Form B; home kitchens, cloud kitchens and food sellers on
aggregator apps need FSSAI registration or licence by turnover / activity - platforms require it for listing (category-specific rules to be
checked on FoSCoS); annual returns / compliance obligations continue for licence holders - check current FSSAI rules; GST registration,
income tax (44AD for small food businesses) and shop licence alongside (site restaurant income tax and GST pages). No fees quoted (user
rule: no government fees).
Demand: sweep ac338 (30 Nov 2026), all 7 markets: 'how to get fssai license' (0.33), 'for home kitchen', 'for homemade food', 'for zomato',
'online', 'for cloud kitchen' (0.20-0.40); site has no FSSAI page; restaurant / cloud kitchen income tax page (#1108) links naturally. Small
food businesses need compliance help - a CA can bundle FSSAI, GST and income tax. User steer 26 Nov 2026.
Facts (verified by web search 30 Nov 2026 - FSSAI order dated 13 March 2026 on revised turnover threshold and FSSAI order dated 27 March
2026 (fssai.gov.in advisories), Tally business guides on FSSAI licence requirements and validity, IndiaFilings on registration vs licence,
Legalraasta, Taxguru, Bajaj Finserv, Tide and Mondaq notes). Perpetual validity and activity overrides attributed as reported. No prices or
fees; no portal menu paths. advisory_lib.contact() is not used."""
import advisory_lib as A
from advisory_lib import ul, table, call_box, sources
from build_lib import page, write_page

A.UPDATED = "Last updated: 30 November 2026."
SLUG = "fssai-registration-vs-state-licence-vs-central-licence-2026-new-turnover-limits-1-5-crore-50-crore-perpetual-validity-home-cloud-kitchen-zomato"

C = ("WhatsApp +91 78018 87130 or email info@bharatquantumprospera.com with your food business type (home kitchen, cloud kitchen, "
     "restaurant, manufacturer, trader, importer), expected annual turnover, locations, aggregator platforms you plan to use, and any "
     "existing FSSAI, GST or shop registration. Or book a call directly.")
PAGES = [dict(
    slug=SLUG,
    title="FSSAI Registration vs State Licence vs Central Licence (2026): New Turnover Limits of 1.5 Crore and 50 Crore, Perpetual Validity, Home and Cloud Kitchens",
    em="the limits changed on 1 April 2026 - most guides online are out of date.",
    kicker="/ Home kitchens, cloud kitchens, restaurants, food manufacturers and traders &middot; FSSAI and tax &middot; Updated 2026-11-30",
    lead=("<strong>From 1 April 2026, FSSAI's revised thresholds apply: basic registration for food businesses with turnover up to 1.5 crore, a state licence above 1.5 crore up to 50 crore, and a central licence above 50 crore - replacing the old 12 lakh and 20 crore limits. "
          "Some activities, such as importing, need a central licence whatever the turnover, and registrations and licences issued from 1 April 2026 are reported to have perpetual validity. "
          "Home and cloud kitchens selling on Zomato or Swiggy need FSSAI cover before listing.</strong>"),
    sections=[
        ("/ Which FSSAI approval you need", "From 1 April 2026.",
         table(["Turnover / activity", "Approval"], [
             ["Up to 1.5 crore", "Basic FSSAI registration (Form A)"],
             ["Above 1.5 crore up to 50 crore", "State licence (Form B)"],
             ["Above 50 crore", "Central licence"],
             ["Importers, health supplement manufacturers", "Central licence regardless of turnover (as reported)"],
             ["Validity", "Perpetual for registrations / licences issued from 1 April 2026 (as reported - check conditions)"],
             ["Old limits", "12 lakh and 20 crore - replaced by the FSSAI order of 13 March 2026"]])
         + ul("<strong>Activity can override turnover:</strong> check the FoSCoS eligibility rules for your exact category before applying.",
              "<strong>Existing licences:</strong> businesses licensed under the old limits should check whether they now fall in a different category.")),
        ("/ Practical points", "Food, tax and compliance together.",
         ul("<strong>Home and cloud kitchens:</strong> get FSSAI registration before listing on aggregators - platforms ask for it.",
            "<strong>Multiple outlets:</strong> each premises generally needs its own registration or licence; central licence holders may have additional rules.",
            "<strong>GST:</strong> register when turnover crosses the threshold or when selling through e-commerce operators where required - see the restaurant GST page.",
            "<strong>Income tax:</strong> small food businesses can often use section 44AD - see the restaurant income tax page.",
            "<strong>Labelling and returns:</strong> manufacturers and licence holders have labelling and periodic compliance - keep records.",
            "<strong>Growth:</strong> crossing 1.5 crore or 50 crore means moving to a state or central licence - plan ahead.")
         + call_box("Food business compliance help", ["FSSAI category check and application",
                                                      "GST registration and returns",
                                                      "Income tax under 44AD or books",
                                                      "Aggregator onboarding documents",
                                                      "Licence upgrade as you grow"],
                    "Business type, turnover, locations, platforms, existing registrations.")
         + sources("Food Safety and Standards (Licensing and Registration of Food Businesses) Regulations; FSSAI orders dated 13 March 2026 (revised turnover thresholds) and 27 March 2026 (fssai.gov.in advisories); Tally, IndiaFilings, Legalraasta, Taxguru, Bajaj Finserv, Tide and Mondaq notes; site restaurant income tax, GST on restaurants and shop owner tax pages.")),
    ],
    faqs=[("What are the new FSSAI turnover limits in 2026?", "From 1 April 2026: registration up to 1.5 crore turnover, state licence above 1.5 crore up to 50 crore, and central licence above 50 crore, per FSSAI's order of 13 March 2026."),
          ("Does a home kitchen need FSSAI registration?", "Yes. Home kitchens selling food need FSSAI registration (or a licence if turnover is higher), and aggregator apps ask for it before listing."),
          ("Is FSSAI licence validity now lifetime?", "Registrations and licences issued from 1 April 2026 are reported to have perpetual validity under FSSAI's March 2026 orders - check conditions in the order."),
          ("Who needs a central FSSAI licence regardless of turnover?", "Importers and health supplement manufacturers, among others, as reported. Check the FoSCoS category rules for your activity."),
          ("Do I need GST registration along with FSSAI?", "Often yes, depending on turnover and whether you sell through e-commerce operators. FSSAI and GST are separate registrations."),
          ("What should I send to start?", "WhatsApp +91 78018 87130 or email info@bharatquantumprospera.com with business type, turnover, locations, platforms and existing registrations. Or book a call directly.")],
    related=[("income-tax-for-restaurant-cafe-cloud-kitchen-owners-india-44ad-swiggy-zomato-194-o-tds-0-1-percent-gross-order-value-gst-9-5-2026.html", "Income tax for restaurant and cloud kitchen owners"),
             ("gst-on-hotel-rooms-and-restaurants-india-7500-tariff-5-percent-18-percent-specified-premises-itc-gst-2-0-22-september-2025.html", "GST on hotels and restaurants"),
             ("gst-on-packaged-food-namkeen-snacks-india-22-september-2025-5-percent-biscuits-chocolates-sauces-pasta-packaged-water-fmcg-2026.html", "GST on packaged food"),
             ("sole-proprietorship-registration-india-documents-gst-udyam-shop-licence-online-2026.html", "Sole proprietorship registration")],
    cta_h="Starting or growing a food business?", cta_b=C,
    keywords="how to get fssai license, fssai registration 2026, fssai new turnover limit 1.5 crore, fssai state licence 50 crore, fssai central licence, fssai perpetual validity, fssai for home kitchen, fssai for cloud kitchen, fssai for zomato swiggy, fssai registration vs licence",
    desc="FSSAI registration vs state vs central licence from 1 April 2026: registration up to 1.5 crore turnover, state licence up to 50 crore, central above 50 crore (FSSAI order 13 March 2026); importers central regardless; perpetual validity reported; home and cloud kitchens; GST and income tax alongside.",
    howto={"name": "How to get the right FSSAI approval", "description": "Classify, apply, list, comply.", "steps": [
        {"name": "Classify", "text": "Check turnover and activity against the 1.5 crore / 50 crore limits and special categories."},
        {"name": "Apply on FoSCoS", "text": "Form A for registration, Form B for licences, with premises and owner documents."},
        {"name": "List and sell", "text": "Share FSSAI details with aggregators; display them as required."},
        {"name": "Stay compliant", "text": "GST, income tax, labelling and periodic filings; upgrade as turnover grows."}]})]

for p in PAGES:
    html = page(slug=p["slug"], title=p["title"], description=p["desc"], keywords=p["keywords"], hero_kicker=p["kicker"],
                hero_title_html=f'{p["title"]}, <em>{p["em"]}</em>', hero_lead=p["lead"], sections=p["sections"], faqs=p["faqs"],
                related=[(h, "Related", t) for h, t in p["related"]], cta_headline=p["cta_h"], cta_body=p["cta_b"], howto=p["howto"])
    write_page(p["slug"], html)
print("Batch RL complete")
