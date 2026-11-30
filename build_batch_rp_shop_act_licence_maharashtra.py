# -*- coding: utf-8 -*-
"""Batch RP (30 Nov 2026): Shop act licence (gumasta) in Maharashtra - Maharashtra Shops and Establishments (Regulation of Employment and
Conditions of Service) Act, 2017 and Rules, 2018: originally establishments with ten or more workers needed registration and those with
fewer than ten gave an online intimation of commencement in Form F (receipt in Form G); the Amendment Ordinance effective 1 October 2025
raised the registration threshold to 20 workers - establishments with fewer than 20 workers file an intimation instead (Khaitan ERGO 9 Oct
2025, Lexplosion, PRS ordinance text); a replacement bill was introduced in the Legislative Assembly on 8 December 2025, deemed effective from
1 October 2025 (PRS / MLS bill text, Lokmat) - final enactment status to be checked; FactoHR describes the 20-worker threshold as in force;
other amendment changes reported - longer daily working hours and spread-over, quarterly overtime limit raised from 125 to 144 hours;
registration application within 60 days of commencement (older guides); renewal applied online not less than 30 days before expiry; closure
for intimation establishments reported in Form K; 'gumasta' is informal usage for the shop act certificate / intimation receipt; online on
the state labour department portal (no menu paths); banks, GST and payment gateways often ask for the shop act certificate or intimation
receipt as address proof; professional tax (site page) and GST registration alongside. No government fees quoted.
Demand: sweep ac340 (30 Nov 2026), all 7 markets: 'shop act license maharashtra online / fees / login / download' (0.40), 'gumasta license
online / maharashtra' (0.33); site has Gujarat PT + shop page and the new Maharashtra PT page but no Maharashtra shop act page. Small
businesses and foreign-owned offices in Mumbai / Pune need it. User steer 26 Nov 2026.
Facts (verified by web search 30 Nov 2026 - India Code text of the 2017 Act, Keka on Maharashtra shop registration forms, IndiaFilings on
intimation gumasta, AIFTP journal and Mondaq on the 2017 Act, India Briefing compliance guide, Khaitan ERGO on the October 2025 ordinance,
PRS ordinance and bill texts, Lokmat on bill tabling, Lexplosion, FactoHR, Mondaq on amendments). No fees; no portal menu paths.
advisory_lib.contact() is not used."""
import advisory_lib as A
from advisory_lib import ul, table, call_box, sources
from build_lib import page, write_page

A.UPDATED = "Last updated: 30 November 2026."
SLUG = "shop-act-licence-gumasta-maharashtra-2026-registration-20-workers-intimation-form-f-amendment-1-october-2025-renewal-documents"

C = ("WhatsApp +91 78018 87130 or email info@bharatquantumprospera.com with your establishment type and address in Maharashtra, number of "
     "workers, date business started, whether you already hold a shop act certificate or intimation receipt, and other registrations "
     "(GST, PT). Or book a call directly.")
PAGES = [dict(
    slug=SLUG,
    title="Shop Act Licence (Gumasta) in Maharashtra (2026): Registration for 20+ Workers, Form F Intimation Below 20, the 1 October 2025 Amendment, Renewal and Documents",
    em="the threshold moved from 10 to 20 workers - check which side you are on.",
    kicker="/ Shops, offices, startups and foreign-owned branches in Mumbai, Pune and Maharashtra &middot; Business registration &middot; Updated 2026-11-30",
    lead=("<strong>Under the Maharashtra Shops and Establishments Act, 2017, establishments used to need registration once they had ten or more workers, and smaller ones filed an online intimation in Form F. "
          "An amendment ordinance effective 1 October 2025 raised the registration threshold to 20 workers - establishments with fewer than 20 now file the intimation instead - and a replacement bill was introduced in December 2025. "
          "Banks, GST officers and payment gateways still ask for the shop act certificate or intimation receipt, so it is usually one of the first registrations a new business needs.</strong>"),
    sections=[
        ("/ Registration or intimation", "After the October 2025 amendment.",
         table(["Situation", "What applies"], [
             ["20 or more workers", "Registration under the Act (renew online at least 30 days before expiry)"],
             ["Fewer than 20 workers", "Online intimation of commencement in Form F; receipt in Form G"],
             ["Before 1 October 2025", "The threshold was ten workers"],
             ["Legal basis of the change", "Amendment Ordinance effective 1 October 2025; replacement bill introduced 8 December 2025"],
             ["Closure (intimation establishments)", "Reported in Form K"],
             ["Other changes reported", "Longer working hours and spread-over; quarterly overtime limit raised from 125 to 144 hours"]])
         + ul("<strong>Confirm the final text:</strong> check whether the replacement bill has been enacted and any changes in the final Act before relying on the threshold.",
              "<strong>'Gumasta':</strong> the informal name for the shop act certificate or intimation receipt - not a separate licence.")),
        ("/ Practical points", "Getting registered and staying compliant.",
         ul("<strong>Count workers correctly:</strong> include all persons employed in the establishment as defined in the Act.",
            "<strong>Start early:</strong> banks and GST registration often need the certificate or Form G receipt as address proof.",
            "<strong>Display and records:</strong> keep the certificate or receipt at the premises and maintain registers required for registered establishments.",
            "<strong>Professional tax:</strong> get PTRC / PTEC alongside - see the Maharashtra PT page.",
            "<strong>Foreign-owned offices:</strong> liaison, branch and subsidiary offices in Maharashtra need the same check.",
            "<strong>Growing past 20:</strong> move from intimation to registration when headcount crosses the threshold.")
         + call_box("Shop act and registration help", ["Intimation (Form F) or registration filing",
                                                       "Professional tax PTRC / PTEC",
                                                       "GST registration with address proof",
                                                       "Labour code and payroll set-up",
                                                       "Renewal and closure"],
                    "Establishment type, address, workers, start date, existing registrations.")
         + sources("Maharashtra Shops and Establishments (Regulation of Employment and Conditions of Service) Act, 2017 and Rules, 2018 (India Code); Amendment Ordinance 2025 and replacement bill (PRS texts); Khaitan ERGO (9 October 2025), Lexplosion, FactoHR, Mondaq, India Briefing, Keka, IndiaFilings and AIFTP notes; Lokmat on the bill; site Maharashtra professional tax, Gujarat shop and PT, and labour code pages.")),
    ],
    faqs=[("Is a shop act licence mandatory in Maharashtra?", "Establishments with 20 or more workers need registration after the October 2025 amendment; those with fewer than 20 file an online intimation in Form F."),
          ("What is the Form F intimation?", "The online intimation of commencement of business for smaller establishments; a receipt is issued in Form G."),
          ("What changed on 1 October 2025?", "An amendment ordinance raised the registration threshold from ten to 20 workers. A replacement bill was introduced in December 2025 - check its final enactment."),
          ("How do I renew a shop act registration?", "Apply online at least 30 days before the registration expires."),
          ("What is gumasta?", "An informal name for the Maharashtra shop act certificate or intimation receipt."),
          ("What should I send to start?", "WhatsApp +91 78018 87130 or email info@bharatquantumprospera.com with establishment type, address, workers, start date and existing registrations. Or book a call directly.")],
    related=[("professional-tax-maharashtra-2026-ptec-vs-ptrc-difference-slab-men-women-25000-2500-per-year-due-date-employer-deduction-penalty.html", "Professional tax in Maharashtra"),
             ("professional-tax-and-shop-establishment-registration-gujarat-ahmedabad-2026.html", "Shop and PT registration in Gujarat"),
             ("sole-proprietorship-registration-india-documents-gst-udyam-shop-licence-online-2026.html", "Sole proprietorship registration"),
             ("labour-code-compliance-checklist-for-employers-india-2026-four-labour-codes-50-percent-wages-appointment-letter-fixed-term-gratuity-central-state-rules.html", "Labour code compliance checklist")],
    cta_h="Opening a shop or office in Maharashtra?", cta_b=C,
    keywords="shop act license maharashtra, gumasta license maharashtra, shop act registration online maharashtra, maharashtra shops and establishments act 2017, shop act 20 workers amendment 2025, form f intimation shop act, form g receipt, shop act renewal maharashtra, gumasta license online, shop act license for business mumbai pune",
    desc="Shop act licence (gumasta) in Maharashtra: registration for 20+ workers and Form F online intimation below 20 after the amendment ordinance effective 1 October 2025 (earlier threshold ten; replacement bill December 2025); Form G receipt; renewal 30 days before expiry; documents; PT and GST alongside.",
    howto={"name": "How to get a shop act licence in Maharashtra", "description": "Count, file, display, renew.", "steps": [
        {"name": "Count workers", "text": "Below 20: intimation; 20 or more: registration."},
        {"name": "File online", "text": "Form F intimation or registration application with documents."},
        {"name": "Keep the proof", "text": "Form G receipt or certificate at the premises; use it for bank and GST."},
        {"name": "Renew or update", "text": "Renew 30 days before expiry; move to registration when you cross 20."}]})]

for p in PAGES:
    html = page(slug=p["slug"], title=p["title"], description=p["desc"], keywords=p["keywords"], hero_kicker=p["kicker"],
                hero_title_html=f'{p["title"]}, <em>{p["em"]}</em>', hero_lead=p["lead"], sections=p["sections"], faqs=p["faqs"],
                related=[(h, "Related", t) for h, t in p["related"]], cta_headline=p["cta_h"], cta_body=p["cta_b"], howto=p["howto"])
    write_page(p["slug"], html)
print("Batch RP complete")
