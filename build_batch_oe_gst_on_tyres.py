# -*- coding: utf-8 -*-
"""Batch OE (29 Nov 2026): GST on tyres in India after 22 September 2025 - new pneumatic tyres for cars, two-wheelers, buses and
trucks cut from 28% to 18%; tractor tyres and tractor tubes to 5%; bicycle tyres to 5%; retreading / retreaded tyres stay at 18%;
tubes and flaps for non-tractor use stay at 18%; dealer stock transition, MRP and credit; fleet operators and transporters claiming
credit; inverted duty for tractor tyre makers.
Demand: sweep ac305 (29 Nov 2026), all 7 markets: 'gst on tyres', 'gst on tyres in india' (coverage 0.50), 'gst on tyres reduced',
'gst on tyres and tubes' (0.33). No tyre page on the site. Tyre dealers, distributors, retreaders, fleet owners and transporters
need advice. User steer 26 Nov 2026.
Facts (verified by web search 29 Nov 2026 - Angel One rate summary, Axis Bank, Tyre-Trends on retreading, Autocar Pro on tractors,
Outlook Business on Apollo Tyres, CEAT price cut reports): new pneumatic tyres 28% -> 18% from 22 September 2025; tractor tyres and
tubes to 5% (earlier rate reported differently, so not quoted); retreading stays at 18%; non-tractor tubes and flaps at 18%; bicycle
tyres to 5%. Older pages still show 28% - the page notes the change. Price effects reported by companies are not quoted (no prices
rule). No prices or fees, no portal menu paths. advisory_lib.contact() is not used."""
import advisory_lib as A
from advisory_lib import ul, table, call_box, sources
from build_lib import page, write_page

A.UPDATED = "Last updated: 29 November 2026."
SLUG = "gst-on-tyres-india-28-to-18-percent-22-september-2025-tractor-tyres-5-percent-retreading-18-percent-tubes-dealers-itc-2026"

C = ("WhatsApp +91 78018 87130 or email info@bharatquantumprospera.com with whether you are a tyre dealer, distributor, "
     "retreader, fleet owner or transporter, the tyre categories you sell or buy, your stock and credit position around 22 "
     "September 2025, and your GST registration. Or book a call directly.")
PAGES = [dict(
    slug=SLUG,
    title="GST on Tyres in India (2026): New Tyres Cut From 28% to 18%, Tractor Tyres at 5%, Retreading at 18%, Tubes, and Dealer Credit After 22 September 2025",
    em="most new tyres dropped a slab; retreading did not.",
    kicker="/ Tyre dealers, distributors, retreaders, fleet owners and transporters &middot; GST on tyres &middot; Updated 2026-11-29",
    lead=("<strong>From 22 September 2025, new pneumatic tyres for cars, two-wheelers, buses and trucks moved from 28% to 18% GST. "
          "Tractor tyres and tractor tubes moved to 5%, and bicycle tyres to 5%. "
          "Retreading stays at 18%, as do tubes and flaps for non-tractor use. Dealers should update billing, review stock bought at the old rate and check credit.</strong>"),
    sections=[
        ("/ Rates after 22 September 2025", "By tyre category.",
         table(["Product or service", "GST position"], [
             ["New pneumatic tyres for cars, two-wheelers, buses and trucks", "18% (earlier 28%)"],
             ["Tractor tyres and tractor tubes", "5%"],
             ["Bicycle tyres", "5%"],
             ["Tubes and flaps for non-tractor use", "18%"],
             ["Retreading / retreaded tyres", "18% (no change)"]])
         + ul("<strong>Old tables:</strong> many published rate lists still show 28% for new tyres - they predate the September 2025 change.",
              "<strong>Classification:</strong> tractor, agricultural, off-road and specialty tyres sit in different entries; confirm the HSN for each product line.")),
        ("/ Practical points for dealers, retreaders and fleets", "Transition, credit and compliance.",
         ul("<strong>Stock transition:</strong> invoices from 22 September 2025 carry the new rate even for stock bought earlier at 28%; credit already taken on that stock remains usable against output tax.",
            "<strong>Accumulated credit:</strong> dealers holding high-rate stock may build up credit after the cut; refund under the inverted duty rules covers inputs only and is subject to conditions.",
            "<strong>Tractor tyre makers:</strong> with output at 5% and inputs such as rubber and chemicals at higher rates, inverted duty refunds may apply.",
            "<strong>Retreaders:</strong> retreading remains at 18%, so price differences with new tyres have narrowed; review pricing and credit on rubber and materials.",
            "<strong>Fleet owners and transporters:</strong> credit on tyres depends on your output - transporters paying GST at 5% without credit, or operating under the 5% GTA option, generally cannot claim it.",
            "<strong>Billing systems:</strong> update item master rates, price lists and e-invoices; mismatches between rate and HSN draw notices.")
         + call_box("GST for tyre businesses", ["Rate mapping by tyre category",
                                                "Stock and credit transition",
                                                "Inverted duty refund review",
                                                "Retreading pricing and credit",
                                                "Fleet and GTA credit eligibility"],
                    "Role, tyre categories, stock and credit position, registration.")
         + sources("Rate notifications effective 22 September 2025; outcome of the 56th GST Council meeting; Angel One and Axis Bank rate summaries; Tyre-Trends on retreading; Autocar Pro on tractor parts; Apollo Tyres and CEAT announcements; site GST 2.0 rates, inverted duty refund and goods transport pages.")),
    ],
    faqs=[("What is the GST rate on tyres now?", "New pneumatic tyres for cars, two-wheelers, buses and trucks are taxed at 18% from 22 September 2025, down from 28%. Tractor tyres and tubes, and bicycle tyres, are at 5%."),
          ("Has GST on tyres been reduced?", "Yes. The GST Council cut the rate on new pneumatic tyres from 28% to 18%, effective 22 September 2025."),
          ("What is the GST on tractor tyres?", "Tractor tyres and tubes for tractor tyres are taxed at 5% from 22 September 2025."),
          ("What is the GST on tyre retreading?", "Retreading remains at 18%; it was not cut in the September 2025 changes."),
          ("What is the GST on tubes?", "Tubes for tractor tyres are at 5%; tubes and flaps for other uses remain at 18%."),
          ("What should I send to start?", "WhatsApp +91 78018 87130 or email info@bharatquantumprospera.com with your role, tyre categories, stock and credit position around 22 September 2025 and your GST registration. Or book a call directly.")],
    related=[("gst-2-0-new-gst-rates-22-september-2025-5-18-40-percent-cars-cement-medicines-insurance-gym-what-changed-for-businesses-2026.html", "GST 2.0 new rates"),
             ("gst-inverted-duty-structure-refund-rule-89-5-formula-inputs-only-2-years-rfd-01-90-percent-provisional-2026.html", "Inverted duty structure refund"),
             ("gst-on-rent-a-cab-renting-motor-vehicle-india-5-percent-18-percent-rcm-body-corporate-itc-section-17-5-22-september-2025.html", "GST on rent-a-cab services"),
             ("gst-on-sale-of-used-car-by-company-registered-person-margin-scheme-18-percent-depreciated-value-notification-8-2018-2026.html", "GST on sale of used cars")],
    cta_h="Selling, retreading or buying tyres?", cta_b=C,
    keywords="gst on tyres, gst on tyres in india, gst on tyres reduced, gst on tyres and tubes, gst on tyres 18 percent, tractor tyre gst 5 percent, retreading gst 18 percent, gst on bicycle tyres, tyre dealer gst, gst rate on tyres 2026",
    desc="GST on tyres in India from 22 September 2025: new pneumatic tyres for cars, two-wheelers, buses and trucks 18% (earlier 28%); tractor tyres and tubes 5%; bicycle tyres 5%; retreading 18%; non-tractor tubes 18%; dealer stock and credit transition.",
    howto={"name": "How to apply GST on tyres", "description": "Classify, rate, stock, credit.", "steps": [
        {"name": "Classify each tyre", "text": "New pneumatic, tractor, bicycle, tube or retreading - confirm the HSN."},
        {"name": "Apply the new rate", "text": "18% for most new tyres, 5% for tractor and bicycle tyres."},
        {"name": "Handle old stock", "text": "Bill at the new rate from 22 September 2025; keep credit records."},
        {"name": "Review credit and refunds", "text": "Check accumulated credit and inverted duty refunds."}]})]

for p in PAGES:
    html = page(slug=p["slug"], title=p["title"], description=p["desc"], keywords=p["keywords"], hero_kicker=p["kicker"],
                hero_title_html=f'{p["title"]}, <em>{p["em"]}</em>', hero_lead=p["lead"], sections=p["sections"], faqs=p["faqs"],
                related=[(h, "Related", t) for h, t in p["related"]], cta_headline=p["cta_h"], cta_body=p["cta_b"], howto=p["howto"])
    write_page(p["slug"], html)
print("Batch OE complete")
