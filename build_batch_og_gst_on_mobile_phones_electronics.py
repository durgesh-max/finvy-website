# -*- coding: utf-8 -*-
"""Batch OG (29 Nov 2026): GST on mobile phones and electronics in India after 22 September 2025 - mobile phones stay at 18%
whatever the price (industry sought 5%; Council kept 18%); laptops and computers 18%; televisions now 18% across screen sizes
(large screens earlier 28%); air conditioners and dishwashers 28% -> 18%; monitors and projectors 28% -> 18%; repair services;
input tax credit for businesses buying phones and laptops (allowed for business use, apportion personal use); dealers' stock
transition.
Demand: sweep ac305 (29 Nov 2026), all 7 markets: 'gst on mobile phones' (coverage 0.33), 'gst on mobile phones 2026' (0.50),
'gst on mobile phones above 20000', 'gst on mobile phones above 100000' (0.40), 'gst on electronics items', 'gst on electronics
reduced', 'gst on electronics laptop' (0.33). No electronics page on the site. Retailers, distributors, repair shops and businesses
buying devices need advice. User steer 26 Nov 2026.
Facts (verified by web search 29 Nov 2026 - Business Standard on smartphones at 18%, Hans India, Angel One, Free Press Journal,
Motilal Oswal, Digit, Tally, PIB document): mobile phones and laptops unchanged at 18%; televisions cut from 28% to 18% (all sizes
now 18%); air conditioners and dishwashers 28% -> 18%; monitors and projectors 28% -> 18% (one source limits to certain sizes -
'check the entry' noted). A source listing phones at 12% is treated as an error. No single price-based rate for phones exists - the
'above 20,000 / 1 lakh' queries are answered as 'same 18%'. Credit eligibility and repair services at 18% stated generally. No
prices or fees, no portal menu paths. advisory_lib.contact() is not used."""
import advisory_lib as A
from advisory_lib import ul, table, call_box, sources
from build_lib import page, write_page

A.UPDATED = "Last updated: 29 November 2026."
SLUG = "gst-on-mobile-phones-electronics-india-18-percent-laptops-tv-ac-28-to-18-22-september-2025-monitors-itc-business-2026"

C = ("WhatsApp +91 78018 87130 or email info@bharatquantumprospera.com with whether you sell, distribute or repair devices or "
     "are buying them for your business, the product categories involved, your stock and credit position around 22 September "
     "2025, and your GST registration. Or book a call directly.")
PAGES = [dict(
    slug=SLUG,
    title="GST on Mobile Phones and Electronics in India (2026): Phones and Laptops at 18%, TVs, ACs and Monitors Cut From 28% to 18%, and Input Tax Credit for Businesses",
    em="phones stayed at 18%; big appliances came down to it.",
    kicker="/ Electronics retailers, distributors, repair shops and businesses buying devices &middot; GST on electronics &middot; Updated 2026-11-29",
    lead=("<strong>Mobile phones stay at 18% GST whatever their price - the GST Council kept the rate unchanged in September 2025 - and laptops and computers are also at 18%. "
          "From 22 September 2025, televisions, air conditioners, dishwashers, monitors and projectors moved from 28% to 18%. "
          "Businesses buying phones and laptops for work can generally claim input tax credit, apportioning any personal use.</strong>"),
    sections=[
        ("/ Rates after 22 September 2025", "Common electronics.",
         table(["Product", "GST position"], [
             ["Mobile phones (any price)", "18% - unchanged"],
             ["Laptops and computers", "18% - unchanged"],
             ["Televisions", "18% (large screens earlier 28%)"],
             ["Air conditioners and dishwashers", "18% (earlier 28%)"],
             ["Monitors and projectors", "18% (earlier 28%) - check the entry for your product"],
             ["Repair services for phones and electronics", "Generally 18%"]])
         + ul("<strong>No price slabs for phones:</strong> there is no separate GST rate for phones above a particular price - a budget phone and a premium phone both carry 18%.",
              "<strong>Old rate tables:</strong> some published lists still show 28% for TVs and ACs or other outdated rates for phones; they predate the September 2025 change.")),
        ("/ Credit and practical points", "For businesses, retailers and repairers.",
         ul("<strong>Business purchases:</strong> phones, laptops and monitors bought for business use are not blocked credits; credit is generally available, with apportionment where devices are also used personally.",
            "<strong>Employee devices:</strong> devices given to employees for work remain business assets; devices given as gifts follow the rules on gifts and may need credit reversal.",
            "<strong>Retailers and distributors:</strong> invoices from 22 September 2025 carry the new rates on TVs, ACs, dishwashers and monitors; credit on stock bought at 28% remains usable.",
            "<strong>Accumulated credit:</strong> dealers who bought high-rate stock may build up credit after the cut; refunds under the inverted duty rules are limited to inputs and subject to conditions.",
            "<strong>Repair shops:</strong> parts and labour may be billed separately or together; classify the supply and charge GST accordingly.",
            "<strong>Second-hand devices:</strong> dealers in used phones and laptops may be able to use the margin scheme for second-hand goods where no credit was taken.")
         + call_box("GST for electronics businesses", ["Rate mapping by product",
                                                       "Stock and credit transition",
                                                       "Credit on business devices",
                                                       "Repair billing structure",
                                                       "Margin scheme for used devices"],
                    "Role, product categories, stock and credit position, registration.")
         + sources("Rate notifications effective 22 September 2025; PIB document on rate changes (September 2025); Business Standard on smartphones at 18%; Angel One, Free Press Journal, Motilal Oswal, Digit and Tally rate summaries; CGST Act, 2017 (section 17(5)) and CGST Rules (rule 32(5)); site GST 2.0 rates and blocked credit pages.")),
    ],
    faqs=[("What is the GST rate on mobile phones?", "Mobile phones are taxed at 18%. The GST Council kept this rate unchanged in September 2025, despite industry requests for a cut."),
          ("Is GST different for mobile phones above 20,000 or above 1 lakh?", "No. There is no price-based slab for phones - all mobile phones carry 18% GST regardless of price."),
          ("What is the GST on laptops?", "Laptops and computers are taxed at 18%, unchanged by the September 2025 rate changes."),
          ("Has GST on TVs and ACs been reduced?", "Yes. From 22 September 2025, televisions, air conditioners and dishwashers moved from 28% to 18%. Monitors and projectors also moved to 18%."),
          ("Can a business claim input tax credit on phones and laptops?", "Generally yes, when bought for business use - they are not blocked credits. Where a device is also used personally, apportion the credit."),
          ("What should I send to start?", "WhatsApp +91 78018 87130 or email info@bharatquantumprospera.com with your role, product categories, stock and credit position around 22 September 2025 and your GST registration. Or book a call directly.")],
    related=[("gst-2-0-new-gst-rates-22-september-2025-5-18-40-percent-cars-cement-medicines-insurance-gym-what-changed-for-businesses-2026.html", "GST 2.0 new rates"),
             ("gst-blocked-credits-section-17-5-itc-on-car-food-insurance-construction-csr-gifts-exceptions-2026.html", "Blocked credits under section 17(5)"),
             ("gst-inverted-duty-structure-refund-rule-89-5-formula-inputs-only-2-years-rfd-01-90-percent-provisional-2026.html", "Inverted duty structure refund"),
             ("gst-on-gold-jewellery-india-3-percent-making-charges-5-percent-old-gold-exchange-margin-scheme-rule-32-5-jewellers-2026.html", "Margin scheme example: old jewellery")],
    cta_h="Selling, repairing or buying electronics?", cta_b=C,
    keywords="gst on mobile phones, gst on mobile phones 2026, gst on mobile phones above 20000, gst on mobile phones above 100000, gst on electronics items, gst on electronics reduced, gst on laptop, gst on tv 18 percent, gst on ac 18 percent, itc on mobile phone for business",
    desc="GST on mobile phones and electronics in India: phones and laptops 18% (unchanged, no price slabs); TVs, ACs, dishwashers, monitors and projectors 28% to 18% from 22 September 2025; repair services 18%; input tax credit on business devices; stock transition.",
    howto={"name": "How to apply GST on electronics", "description": "Rate, stock, credit, repairs.", "steps": [
        {"name": "Apply the current rate", "text": "Phones and laptops 18%; TVs, ACs, dishwashers and monitors now 18%."},
        {"name": "Handle stock", "text": "Bill at the new rate from 22 September 2025; keep credit on old stock."},
        {"name": "Claim credit correctly", "text": "Business devices: credit available; apportion personal use."},
        {"name": "Bill repairs", "text": "Classify parts and labour and charge GST accordingly."}]})]

for p in PAGES:
    html = page(slug=p["slug"], title=p["title"], description=p["desc"], keywords=p["keywords"], hero_kicker=p["kicker"],
                hero_title_html=f'{p["title"]}, <em>{p["em"]}</em>', hero_lead=p["lead"], sections=p["sections"], faqs=p["faqs"],
                related=[(h, "Related", t) for h, t in p["related"]], cta_headline=p["cta_h"], cta_body=p["cta_b"], howto=p["howto"])
    write_page(p["slug"], html)
print("Batch OG complete")
