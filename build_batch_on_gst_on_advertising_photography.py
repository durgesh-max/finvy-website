# -*- coding: utf-8 -*-
"""Batch ON (29 Nov 2026): GST on advertising and photography services in India (2026) - advertising agency services, creative,
digital marketing and non-print media advertising at 18%; space in print media under a concessional entry (commonly cited at 5%
for agencies reselling space; rulings differ on artwork bundles - check the entry); ads bought from foreign platforms (Google /
Meta billed from abroad) are an import of services with IGST paid by registered Indian businesses under reverse charge;
equalisation levy of 6% on online ads abolished from 1 April 2025; agency as pure agent vs principal; photography and videography
services at 18%, including wedding and event photography; photographers serving foreign clients - export of services conditions.
Demand: sweep ac306 (29 Nov 2026), all 7 markets: 'gst on advertising' (coverage 0.50), 'gst on photography', 'gst on photography
in india' (0.50). No advertising or photography page on the site. Agencies, publishers, businesses buying ads and photographers need
advice. User steer 26 Nov 2026.
Facts (verified by web search 29 Nov 2026 - GST Council schedule of rates for services, CBIC press release on selling space for
advertisement in print media, ClearTax on the advertising sector, Kanakkupillai, AAR / appellate rulings reported by TaxTMI
(SAC 998361 at 18% where artwork bundled; print space sale at 5% in other rulings), Business Standard / ThePrint / YourStory /
Digital Policy Alert on equalisation levy abolition from 1 April 2025): non-print ads 18%; print space concessional (conflicting
rulings - flagged); equalisation levy abolished 1 April 2025. Import of online ad services under reverse charge (section 5(3) IGST
Act) and photography at 18% stated generally. No prices or fees, no portal menu paths. advisory_lib.contact() is not used."""
import advisory_lib as A
from advisory_lib import ul, table, call_box, sources
from build_lib import page, write_page

A.UPDATED = "Last updated: 29 November 2026."
SLUG = "gst-on-advertising-photography-services-india-18-percent-print-media-space-google-meta-ads-reverse-charge-equalisation-levy-abolished-2026"

C = ("WhatsApp +91 78018 87130 or email info@bharatquantumprospera.com with whether you run an ad agency, publish media, buy "
     "ads for your business or work as a photographer, the media involved (print, TV, digital, outdoor), whether ads are bought "
     "from foreign platforms, who your clients are, and your GST registration. Or book a call directly.")
PAGES = [dict(
    slug=SLUG,
    title="GST on Advertising and Photography Services in India (2026): 18% on Agency and Digital Ads, Print Media Space, Google and Meta Ads Under Reverse Charge, and Photographers",
    em="18% on most ads - and foreign platform ads come with reverse charge.",
    kicker="/ Ad agencies, publishers, businesses buying ads, photographers and videographers &middot; GST on advertising &middot; Updated 2026-11-29",
    lead=("<strong>Advertising agency, creative and digital marketing services, and advertising on TV, radio, digital and outdoor media, are taxed at 18% GST. "
          "Selling space for advertisements in print media falls under a concessional entry, but rulings differ when artwork and other services are bundled. "
          "A registered Indian business buying ads billed by a foreign platform pays IGST under reverse charge; the separate 6% equalisation levy on online ads was abolished from 1 April 2025. Photography and videography services are taxed at 18%.</strong>"),
    sections=[
        ("/ How GST applies", "Advertising and photography.",
         table(["Supply", "GST position"], [
             ["Advertising agency, creative and digital marketing services", "18%"],
             ["Ads on TV, radio, digital and outdoor media", "18%"],
             ["Sale of space in print media", "Concessional entry - commonly cited at 5%; check the entry and bundling"],
             ["Print space bundled with artwork or design", "Rulings have applied 18% - review the contract"],
             ["Ads billed by a foreign platform to a registered Indian business", "Import of services - IGST under reverse charge"],
             ["Equalisation levy on online ads", "Abolished from 1 April 2025"],
             ["Photography and videography services", "18%"]])
         + ul("<strong>Agency as agent or principal:</strong> an agency that buys media in its own name and resells it is a principal on the full value; an agency recovering media costs as a pure agent charges GST only on its fee, if the conditions are met.",
              "<strong>Indian billing entities:</strong> where a platform bills through an Indian entity, GST is charged on the invoice under forward charge instead of reverse charge.")),
        ("/ Practical points", "For agencies, advertisers and photographers.",
         ul("<strong>Advertisers:</strong> self-assess reverse charge on foreign platform invoices, pay it in cash, and claim credit in the same period if the ads are for business; keep platform invoices and payment proof.",
            "<strong>Equalisation levy:</strong> with the levy abolished from 1 April 2025, payments for online ads to non-residents no longer carry it, but GST reverse charge still applies.",
            "<strong>Publishers:</strong> classify print space, digital inventory and sponsored content separately; each may fall under a different entry.",
            "<strong>Photographers:</strong> wedding, event, product and commercial shoots are services at 18%; registration is required above the services threshold (20 lakh, or 10 lakh in special category states).",
            "<strong>Photographers with foreign clients:</strong> shoots or edits for clients abroad can be exports of services if all conditions are met, including foreign exchange payment; where the shoot is tied to an event or property in India, check the place of supply first.",
            "<strong>Influencers and creators:</strong> paid promotions and brand deals are taxable services; see our influencer and YouTuber tax pages for income tax and GST together.")
         + call_box("GST for advertising and creative businesses", ["Agency billing: agent or principal",
                                                                    "Reverse charge on foreign ad platforms",
                                                                    "Print and digital classification",
                                                                    "Photographer registration and exports",
                                                                    "Credit on marketing spend"],
                    "Role, media, foreign platforms, clients, registration.")
         + sources("GST Council schedule of GST rates for services; CBIC press release on selling of space for advertisement in print media; advance and appellate rulings on print media space and artwork (SAC 998361); IGST Act, 2017 (section 5(3)); Finance Act, 2025 (abolition of the equalisation levy on online advertisements from 1 April 2025); ClearTax, Kanakkupillai, TaxTMI, Business Standard and ThePrint reports; site OIDAR, reverse charge and event management pages.")),
    ],
    faqs=[("What is the GST rate on advertising services?", "Advertising agency, creative and digital marketing services, and ads on TV, radio, digital and outdoor media, are taxed at 18%. Sale of space in print media falls under a concessional entry."),
          ("Is GST payable on Google or Meta ads?", "Where the ads are billed by a foreign entity to a registered Indian business, it is an import of services and the business pays IGST under reverse charge, then claims credit if the ads are for business. Where billed by an Indian entity, GST is charged on the invoice."),
          ("Is the equalisation levy still payable on online ads?", "No. The 6% equalisation levy on online advertisement services was abolished from 1 April 2025. GST reverse charge on foreign ad services still applies."),
          ("What is the GST rate on photography services?", "Photography and videography services, including wedding and event photography, are taxed at 18%."),
          ("Is GST charged on print media advertisement space?", "Sale of space in print media falls under a concessional entry, commonly cited at 5%, but rulings have applied 18% where artwork and other services are bundled. Check the entry and the contract."),
          ("What should I send to start?", "WhatsApp +91 78018 87130 or email info@bharatquantumprospera.com with your role, the media involved, any foreign platforms, your clients and your GST registration. Or book a call directly.")],
    related=[("oidar-gst-foreign-saas-ecommerce-india.html", "OIDAR GST for foreign digital services"),
             ("gst-reverse-charge-import-of-services-india-rcm-self-invoice-itc-2026.html", "GST reverse charge and import of services"),
             ("gst-on-event-management-services-india-18-percent-sac-998596-itc-catering-5-percent-place-of-supply-section-12-7-2026.html", "GST on event management"),
             ("gst-on-export-of-services-lut-without-lut-invoice-format-refund-freelancer-startup-2026.html", "GST on export of services")],
    cta_h="Running ads, an agency or a photo studio?", cta_b=C,
    keywords="gst on advertising, gst on advertising services, gst on photography, gst on photography in india, gst on google ads, gst on facebook ads reverse charge, equalisation levy abolished 2025, gst on print media advertisement, wedding photography gst, ad agency gst pure agent",
    desc="GST on advertising and photography in India: agency, digital, TV, radio and outdoor ads at 18%; print media space under a concessional entry (bundling issues); Google / Meta ads billed from abroad under reverse charge; equalisation levy abolished from 1 April 2025; photography and videography 18%.",
    howto={"name": "How to handle GST on advertising", "description": "Classify, bill, reverse charge, credit.", "steps": [
        {"name": "Classify the media", "text": "Print space, digital, TV, radio, outdoor or creative services."},
        {"name": "Decide agency role", "text": "Principal on full value, or pure agent charging GST on the fee."},
        {"name": "Pay reverse charge", "text": "IGST on ads billed by foreign platforms to registered businesses."},
        {"name": "Claim credit", "text": "Claim credit on business advertising and reverse charge paid."}]})]

for p in PAGES:
    html = page(slug=p["slug"], title=p["title"], description=p["desc"], keywords=p["keywords"], hero_kicker=p["kicker"],
                hero_title_html=f'{p["title"]}, <em>{p["em"]}</em>', hero_lead=p["lead"], sections=p["sections"], faqs=p["faqs"],
                related=[(h, "Related", t) for h, t in p["related"]], cta_headline=p["cta_h"], cta_body=p["cta_b"], howto=p["howto"])
    write_page(p["slug"], html)
print("Batch ON complete")
