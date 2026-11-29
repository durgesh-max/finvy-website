# -*- coding: utf-8 -*-
"""Batch OC (29 Nov 2026): GST on gold jewellery in India - 3% on the value of gold and gold jewellery (1.5% CGST + 1.5% SGST,
or 3% IGST), unchanged by the 56th GST Council (September 2025); making charges included in the jewellery price form part of the
value taxed at 3%; separate making / job work services by goldsmiths on customer gold taxed separately (commonly cited at 5% -
check the entry); old gold exchange (advance rulings treat it as barter with GST on the value of the new jewellery - treatment
debated); jeweller buying old gold from individuals; margin scheme under rule 32(5) where old jewellery is resold without changing
its form; PAN requirement on large purchases.
Demand: sweep ac305 (29 Nov 2026), all 7 markets: 'gst on gold jewellery making charges' (coverage 0.40), 'gst on gold jewellery
purchase', 'gst on gold jewellery purchase in india' (0.50). The site's gold page covers income tax, not GST. Jewellers, buyers and
NRIs buying jewellery need advice. User steer 26 Nov 2026.
Facts (verified by web search 29 Nov 2026 - Tally gold GST calculation, Taxscan, Razorpay, Bajaj Finserv, Motilal Oswal, Pine Labs
2026 note, Paytm, Aditya Birla Capital): 3% on gold value continues after the 56th GST Council; making charges billed as part of
the jewellery price are generally taxed at 3% on the total; separately billed making charges commonly at 5%; sources disagree on
old gold exchange mechanics - the page presents it as debated and points to advance rulings treating exchange as barter. Rule 32(5)
margin scheme for second-hand goods and PAN quoting for large purchases (rule 114B) are standard rules stated generally. No prices
or fees, no portal menu paths. advisory_lib.contact() is not used."""
import advisory_lib as A
from advisory_lib import ul, table, call_box, sources
from build_lib import page, write_page

A.UPDATED = "Last updated: 29 November 2026."
SLUG = "gst-on-gold-jewellery-india-3-percent-making-charges-5-percent-old-gold-exchange-margin-scheme-rule-32-5-jewellers-2026"

C = ("WhatsApp +91 78018 87130 or email info@bharatquantumprospera.com with whether you are a jeweller, goldsmith, karigar or "
     "buyer, how you bill making charges, whether you take old gold in exchange or buy it from individuals, whether you resell "
     "old jewellery, and your GST registration. Or book a call directly.")
PAGES = [dict(
    slug=SLUG,
    title="GST on Gold Jewellery in India (2026): 3% on Gold, Making Charges, Old Gold Exchange, Buying Old Gold and the Margin Scheme for Jewellers",
    em="3% on the jewellery, but billing choices change the answer.",
    kicker="/ Jewellers, goldsmiths, karigars and jewellery buyers &middot; GST on gold &middot; Updated 2026-11-29",
    lead=("<strong>Gold and gold jewellery are taxed at 3% GST (1.5% CGST + 1.5% SGST, or 3% IGST), and the 56th GST Council left this unchanged in September 2025. "
          "Making charges billed as part of the jewellery price are generally taxed at 3% with it, while separate making services by a goldsmith on the customer's own gold are taxed as a service, commonly at 5%. "
          "Old gold exchanges, purchases of old gold from individuals and resale of old jewellery each need care.</strong>"),
    sections=[
        ("/ How GST applies to gold jewellery", "Rates and billing.",
         table(["Situation", "GST position"], [
             ["Gold, gold coins, bars and jewellery", "3% (1.5% CGST + 1.5% SGST, or 3% IGST)"],
             ["Making charges billed as part of the jewellery price", "Part of the value - taxed at 3% with the jewellery"],
             ["Separate making / job work by a goldsmith on customer gold", "Taxed as a service - commonly cited at 5%; check the entry"],
             ["Old gold taken in exchange", "Treatment debated - advance rulings treat it as barter with GST on the new jewellery's value"],
             ["Old jewellery bought from individuals and resold without changing its form", "Margin scheme under rule 32(5) may apply"],
             ["GST 2.0 (22 September 2025)", "No change to the 3% rate on gold"]])
         + ul("<strong>Invoice clearly:</strong> show gold weight and value, making charges and stones separately even when one rate applies, so the taxable value is clear.",
              "<strong>Stones and diamonds:</strong> precious stones and diamonds studded in jewellery follow their own rate entries - check the classification of the whole article.")),
        ("/ Practical points for jewellers and buyers", "Exchange, old gold, credit and records.",
         ul("<strong>Old gold exchange:</strong> retailers often deduct old gold from the bill, but advance rulings have treated the exchange as a barter, with GST due on the full value of the new jewellery; follow a consistent, documented policy.",
            "<strong>Buying old gold from individuals:</strong> a purchase from an unregistered individual who is not in business generally carries no GST; keep identity records and purchase vouchers.",
            "<strong>Margin scheme:</strong> where old jewellery is resold without being melted or changed in form and no credit was taken, GST may be paid on the margin under rule 32(5); once melted and remade, the full value is taxed.",
            "<strong>Input tax credit:</strong> jewellers can claim credit on GST paid on gold, job work and other inputs used for taxable sales; keep supplier invoices matched.",
            "<strong>Karigars and job workers:</strong> registration depends on turnover and the nature of supplies; job work on gold owned by a registered jeweller has its own entry.",
            "<strong>PAN and cash:</strong> large jewellery purchases require the buyer's PAN under the income tax rules; cash receipts above the legal limit are not allowed.")
         + call_box("GST for jewellers", ["Billing structure for making charges",
                                          "Old gold exchange policy",
                                          "Margin scheme for old jewellery",
                                          "Job work and karigar arrangements",
                                          "Credit and stock reconciliation"],
                    "Role, billing of making charges, old gold practice, resale, registration.")
         + sources("GST rate notifications for gold and jewellery; outcome of the 56th GST Council meeting (September 2025); CGST Rules, 2017 (rule 32(5)); advance rulings on old gold exchange and margin scheme; Tally, Taxscan, Razorpay, Bajaj Finserv and Motilal Oswal notes; site income tax on gold, NRI gold and GST 2.0 pages.")),
    ],
    faqs=[("What is the GST rate on gold jewellery?", "Gold and gold jewellery are taxed at 3% - 1.5% CGST and 1.5% SGST, or 3% IGST for inter-state sales. The 56th GST Council did not change this rate in September 2025."),
          ("What is the GST on making charges for gold jewellery?", "When making charges are billed as part of the jewellery price, they form part of the value taxed at 3%. Where a goldsmith only provides making services on the customer's own gold, the service is taxed separately, commonly at 5%."),
          ("Is GST charged when exchanging old gold for new jewellery?", "Treatment is debated. Many retailers deduct old gold from the bill, but advance rulings have treated the exchange as a barter with GST due on the full value of the new jewellery. Jewellers should follow a consistent, documented approach."),
          ("Is GST charged when selling old gold jewellery to a jeweller?", "An individual selling personal jewellery is generally not making a business supply, so no GST is charged on that sale. Capital gains tax may apply under the income tax rules."),
          ("Can jewellers use the margin scheme on old jewellery?", "Where old jewellery is resold without being melted or changed in form and no credit was taken, GST may be paid on the margin under rule 32(5). Once it is melted and remade, GST applies to the full value."),
          ("What should I send to start?", "WhatsApp +91 78018 87130 or email info@bharatquantumprospera.com with your role, how you bill making charges, your old gold practice, any resale of old jewellery and your GST registration. Or book a call directly.")],
    related=[("tax-on-gold-india-2026-jewellery-digital-gold-etf-sovereign-gold-bond-ltcg-12-5-percent.html", "Income tax on gold"),
             ("can-nri-buy-gold-in-india-physical-digital-gold-etf-sgb-tax-repatriation-2026.html", "Can NRIs buy gold in India"),
             ("gst-2-0-new-gst-rates-22-september-2025-5-18-40-percent-cars-cement-medicines-insurance-gym-what-changed-for-businesses-2026.html", "GST 2.0 new rates"),
             ("gst-on-sale-of-used-car-by-company-registered-person-margin-scheme-18-percent-depreciated-value-notification-8-2018-2026.html", "Margin scheme example: used cars")],
    cta_h="Selling or making gold jewellery?", cta_b=C,
    keywords="gst on gold jewellery, gst on gold jewellery making charges, gst on gold jewellery purchase, gst on gold 3 percent, gst on making charges 5 percent, old gold exchange gst, margin scheme rule 32(5) gold, gst on gold jewellery purchase in india, jeweller gst, gold gst calculation",
    desc="GST on gold jewellery in India: 3% on gold and jewellery (unchanged by GST 2.0); making charges billed with jewellery taxed at 3%, separate goldsmith services commonly 5%; old gold exchange treatment debated; buying old gold from individuals; margin scheme under rule 32(5).",
    howto={"name": "How to apply GST on gold jewellery", "description": "Rate, making charges, exchange, resale.", "steps": [
        {"name": "Apply 3% on jewellery", "text": "Gold value plus making charges billed together at 3%."},
        {"name": "Separate making services", "text": "Goldsmith services on customer gold are taxed as a service."},
        {"name": "Set an exchange policy", "text": "Document how old gold exchanges are valued and invoiced."},
        {"name": "Check resale", "text": "Margin scheme only where old jewellery is resold unchanged and no credit was taken."}]})]

for p in PAGES:
    html = page(slug=p["slug"], title=p["title"], description=p["desc"], keywords=p["keywords"], hero_kicker=p["kicker"],
                hero_title_html=f'{p["title"]}, <em>{p["em"]}</em>', hero_lead=p["lead"], sections=p["sections"], faqs=p["faqs"],
                related=[(h, "Related", t) for h, t in p["related"]], cta_headline=p["cta_h"], cta_body=p["cta_b"], howto=p["howto"])
    write_page(p["slug"], html)
print("Batch OC complete")
