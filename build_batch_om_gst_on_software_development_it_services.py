# -*- coding: utf-8 -*-
"""Batch OM (29 Nov 2026): GST on software development and IT services in India (2026) - development, design, programming and
customisation of software are services (Schedule II) at 18% (SAC 998314 and related 9983 codes); packaged software on physical
media is goods (HSN 8523) at 18%, electronic downloads treated as services; software exports to foreign clients zero-rated as
export of services when all section 2(6) IGST conditions are met (supplier in India, recipient outside India, place of supply
outside India, payment in convertible foreign exchange or INR where RBI permits, not merely establishments of a distinct person);
LUT vs IGST payment and refund; place of supply generally the recipient's location; intermediary rule omitted from 30 March 2026
(site page linked); SaaS subscriptions; domestic B2B billing and credit.
Demand: sweep ac306 (29 Nov 2026), all 7 markets: 'gst on software development services', 'gst on software services outside
india' (coverage 0.50). The site has SaaS, OIDAR, intermediary and SOFTEX / EDF pages but no page on GST for software development
and IT services as such. Software companies, IT firms, developers and agencies need advice. User steer 26 Nov 2026.
Facts (verified by web search 29 Nov 2026 - GST Council sectoral FAQ for IT / ITeS, Tally on software and SaaS exports, Busy SAC
998314 and IT services rate pages, IndiaFilings on SAC for software development, ClearTax SAC 9983, Taxclue, Xflow): software
development 18% under SAC 998314; Schedule II treats development, design, programming, customisation as services; packaged
software on media as goods under HSN 8523 at 18%; export of services zero-rated under LUT, or IGST paid and refunded. Section 2(6)
and section 13(2) IGST Act stated generally. SAC codes for SaaS differ across sources - page tells readers to pick the code that
matches the service. No prices or fees, no portal menu paths. advisory_lib.contact() is not used."""
import advisory_lib as A
from advisory_lib import ul, table, call_box, sources
from build_lib import page, write_page

A.UPDATED = "Last updated: 29 November 2026."
SLUG = "gst-on-software-development-it-services-india-18-percent-sac-998314-export-outside-india-lut-section-2-6-packaged-software-saas-2026"

C = ("WhatsApp +91 78018 87130 or email info@bharatquantumprospera.com with whether you develop software, run an IT services "
     "firm or sell SaaS, who your clients are (Indian or foreign, business or consumer), how you are paid, whether you have "
     "related entities abroad, and your GST registration and LUT status. Or book a call directly.")
PAGES = [dict(
    slug=SLUG,
    title="GST on Software Development and IT Services in India (2026): 18% Rate, Packaged vs Custom Software, Exports to Foreign Clients Under LUT, and SaaS",
    em="18% at home; zero-rated abroad only if every export condition is met.",
    kicker="/ Software companies, IT services firms, developers, agencies and SaaS founders &middot; GST on IT services &middot; Updated 2026-11-29",
    lead=("<strong>Software development, design, programming and customisation are services taxed at 18% GST (SAC 998314 and related codes). "
          "Packaged software sold on physical media is treated as goods at 18%. "
          "Software services to foreign clients can be zero-rated as exports under an LUT, but only when every condition in section 2(6) of the IGST Act is met - including payment in convertible foreign exchange (or rupees where RBI permits) and the client not being merely another establishment of the same entity.</strong>"),
    sections=[
        ("/ How GST applies", "Domestic supplies and exports.",
         table(["Situation", "GST position"], [
             ["Custom software development, design, programming, customisation", "Service - 18%"],
             ["IT support, maintenance and implementation", "Service - 18%"],
             ["Packaged software on physical media", "Goods (HSN 8523) - 18%"],
             ["Software delivered as an electronic download or licence", "Generally treated as a service - 18%"],
             ["Software services to a foreign client meeting all export conditions", "Zero-rated - under LUT without IGST, or IGST paid and refunded"],
             ["Services to a foreign branch or head office of the same entity", "Not an export - distinct establishments are excluded"]])
         + ul("<strong>Export conditions (section 2(6)):</strong> supplier in India, recipient outside India, place of supply outside India, payment in convertible foreign exchange or in rupees where RBI permits, and the parties not merely establishments of a distinct person.",
              "<strong>Intermediary rule:</strong> the special place of supply rule for intermediaries was omitted from 30 March 2026, which helps agents and facilitators - see our intermediary page.")),
        ("/ Practical points for software and IT businesses", "Compliance and cash flow.",
         ul("<strong>File the LUT each year:</strong> exports without an LUT require IGST payment and a refund claim; with an LUT, exports go out without tax and unused credit can be refunded.",
            "<strong>Refund of credit:</strong> exporters under LUT can claim refunds of accumulated input tax credit on software, cloud, rent and other inputs, subject to conditions and time limits.",
            "<strong>Domestic B2B clients:</strong> charge 18% and ensure invoices carry the client's GSTIN so they can claim credit; place of supply generally follows the recipient's location.",
            "<strong>SaaS sold to Indian consumers by foreign companies:</strong> falls under the OIDAR rules - see our OIDAR page; Indian SaaS sold to foreign customers follows the export rules above.",
            "<strong>Export declarations:</strong> software exports are reported under the export declaration form regime that replaced SOFTEX - see our SOFTEX / EDF page.",
            "<strong>SAC codes:</strong> sources differ on codes for SaaS and maintenance; choose the code that matches the actual service and use it consistently.")
         + call_box("GST for software and IT firms", ["Export eligibility review under section 2(6)",
                                                      "LUT filing and refund claims",
                                                      "Domestic billing and place of supply",
                                                      "SaaS and OIDAR classification",
                                                      "Related-party and branch arrangements"],
                    "Business model, clients, payment route, related entities, registration and LUT status.")
         + sources("CGST Act, 2017 (Schedule II); IGST Act, 2017 (sections 2(6), 8 and 13); GST Council sectoral FAQ for IT / ITeS; Tally, Busy, IndiaFilings, ClearTax, Taxclue and Xflow notes; site export of services, intermediary, OIDAR and SOFTEX / EDF pages.")),
    ],
    faqs=[("What is the GST rate on software development services?", "Software development, design, programming and customisation are services taxed at 18% GST, generally under SAC 998314."),
          ("Is GST charged on software services provided outside India?", "Not if the supply qualifies as an export of services under section 2(6) of the IGST Act - it is zero-rated, either under an LUT without IGST or with IGST paid and refunded. All conditions must be met, including foreign exchange payment and the client not being a branch of the same entity."),
          ("Is packaged software goods or services under GST?", "Packaged software on physical media is treated as goods (HSN 8523) at 18%. Software supplied electronically or developed to order is generally treated as a service at 18%."),
          ("Can a software exporter get a refund of GST?", "Yes. Exporters under LUT can claim refunds of accumulated input tax credit, and exporters who pay IGST can claim a refund of that tax, subject to conditions and time limits."),
          ("Is work for my company's foreign branch an export?", "No. Services between establishments of the same entity in and outside India are excluded from export of services, so they do not qualify for zero-rating."),
          ("What should I send to start?", "WhatsApp +91 78018 87130 or email info@bharatquantumprospera.com with your business model, clients, payment route, related entities, GST registration and LUT status. Or book a call directly.")],
    related=[("gst-on-export-of-services-lut-without-lut-invoice-format-refund-freelancer-startup-2026.html", "GST on export of services"),
             ("gst-intermediary-services-export-section-13-8-b-omitted-30-march-2026.html", "Intermediary rule omitted from 30 March 2026"),
             ("oidar-gst-foreign-saas-ecommerce-india.html", "OIDAR GST for foreign SaaS"),
             ("softex-form-replaced-by-edf-software-it-services-export-declaration-stpi-fema-2026.html", "SOFTEX replaced by EDF")],
    cta_h="Building or exporting software?", cta_b=C,
    keywords="gst on software development services, gst on software services outside india, gst rate on software development, sac 998314 gst, gst on it services, packaged software gst hsn 8523, software export gst lut, section 2(6) export of services, saas gst india, gst refund software exporter",
    desc="GST on software development and IT services in India: 18% (SAC 998314); packaged software on media as goods at 18%; exports to foreign clients zero-rated under LUT if section 2(6) conditions are met; foreign branches excluded; refunds; SaaS and OIDAR.",
    howto={"name": "How to apply GST to software services", "description": "Classify, test export, file, refund.", "steps": [
        {"name": "Classify the supply", "text": "Development and IT services are services at 18%; packaged media is goods."},
        {"name": "Test export conditions", "text": "Check all five section 2(6) conditions for each foreign client."},
        {"name": "File the LUT", "text": "Export without IGST under an LUT, or pay IGST and claim a refund."},
        {"name": "Claim refunds", "text": "Refund accumulated input tax credit on zero-rated exports."}]})]

for p in PAGES:
    html = page(slug=p["slug"], title=p["title"], description=p["desc"], keywords=p["keywords"], hero_kicker=p["kicker"],
                hero_title_html=f'{p["title"]}, <em>{p["em"]}</em>', hero_lead=p["lead"], sections=p["sections"], faqs=p["faqs"],
                related=[(h, "Related", t) for h, t in p["related"]], cta_headline=p["cta_h"], cta_body=p["cta_b"], howto=p["howto"])
    write_page(p["slug"], html)
print("Batch OM complete")
