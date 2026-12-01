# -*- coding: utf-8 -*-
"""Batch VN (1 Dec 2026): Jewellery shop owners - income tax, cash rules and GST. Verified: receiving INR 2 lakh or more in cash from one
person in a day, in one transaction or for one event is barred, penalty equal to the amount received (section 269ST / 271DA - TaxGuru
examples; WIRC-ICAI material; LegalKart; site cash limits page), under new section numbers in the Income-tax Act 2025 (site cash page:
269ST -> 186); TCS on cash sale of jewellery under section 206C(1D) was scrapped by the Finance Act 2017 (TaxGuru; Taxscan history) -
stated as no longer applicable; PAN-for-jewellery threshold NOT stated (unverified). GST: gold and jewellery 3% unchanged by GST 2.0;
making charges billed with jewellery 3%; separate goldsmith job work commonly 5%; old gold bought from individuals and margin scheme
rule 32(5) (site jewellery GST page). 194Q per site page; 44AD per site shop page; search and seizure page on site. No fees."""
import advisory_lib as A
from advisory_lib import ul, table, call_box, sources
from build_lib import page, write_page

A.UPDATED = "Last updated: 1 December 2026."
SLUG = "jewellery-shop-owner-tax-india-2026-cash-sale-2-lakh-limit-269st-penalty-gst-3-percent-making-charges-old-gold-stock-records-44ad-194q"

P = {
    "jgst": "gst-on-gold-jewellery-india-3-percent-making-charges-5-percent-old-gold-exchange-margin-scheme-rule-32-5-jewellers-2026.html",
    "cash": "cash-transaction-limit-income-tax-india-2026-2-lakh-receipt-section-269st-now-186-loan-20000-269ss-269t-now-185-188-cash-expense-10000-40a-3-penalty.html",
    "raid": "income-tax-search-seizure-section-132-raid-what-to-do-rights-statement-jewellery-block-assessment-2026.html",
    "q": "section-194q-tds-purchase-goods-india.html",
    "shop": "income-tax-for-shop-owners-small-traders-india-section-44ad-8-percent-6-percent-digital-3-crore-limit-itr-4-upi-notice-gst-2026.html",
    "pan": "pan-quoting-rules-2026-when-pan-is-mandatory-rule-159-old-114b-cash-deposit-10-lakh-hotel-1-lakh-property-form-97-replaces-form-60.html",
    "gold": "tax-on-gold-india-2026-jewellery-digital-gold-etf-sovereign-gold-bond-ltcg-12-5-percent.html",
}
def L(k, t):
    return f'<a href="{P[k]}">{t}</a>'

C = ("WhatsApp +91 78018 87130 or email info@bharatquantumprospera.com with your yearly sales, cash and digital receipt split, stock "
     "records, old gold purchase records, bank statements and any notice received. Or book a call directly.")
PAGES = [dict(
    slug=SLUG,
    title="Jewellery Shop Owner Tax in India 2026: Cash Sales and the INR 2 Lakh Limit, GST 3% and Making Charges, Old Gold Purchases, Stock Records and Income Tax",
    em="the cash limit is per customer per day - and the penalty equals the cash taken.",
    kicker="/ Jewellers, gold and silver shop owners and goldsmiths &middot; Income tax and GST &middot; Updated 2026-12-01",
    lead=("<strong>Jewellery shop owners cannot receive INR 2 lakh or more in cash from one customer in a day, in one transaction or for one event; the penalty equals the amount received, and the rule now sits under new section numbers in the Income-tax Act, 2025. "
          "The old TCS on cash jewellery sales was scrapped by the Finance Act 2017. "
          "For GST, gold and jewellery stay at 3% after GST 2.0, making charges billed with jewellery are taxed at 3%, and old gold bought from individuals needs careful treatment. "
          "Income tax can use presumptive section 44AD within its limits, but stock records matter in any scrutiny or search.</strong>"),
    sections=[
        ("/ The rules at a glance", "Cash, GST and income tax.",
         table(["Topic", "Rule"], [
             ["Cash receipts", "Below INR 2 lakh from one customer per day, per transaction and per event"],
             ["Penalty", "Equal to the cash received in breach"],
             ["TCS on cash jewellery sales", "Scrapped by the Finance Act 2017 - no longer applies"],
             ["GST on gold and jewellery", "3% (unchanged by GST 2.0)"],
             ["Making charges", "3% when billed with jewellery; separate goldsmith job work commonly 5%"],
             ["Old gold from individuals", "Unregistered sellers - margin scheme under rule 32(5) can apply when buying used jewellery for resale"],
             ["194Q TDS", "Large buyers deduct 0.1% on purchases above INR 50 lakh from a seller"],
             ["Income tax", "44AD: 6% digital / 8% cash receipts; limit INR 2 crore, or INR 3 crore if cash is within 5%"]])
         + ul("<strong>Cash rules:</strong> see " + L("cash", "cash transaction limits") + ".",
              "<strong>GST details:</strong> see " + L("jgst", "GST on gold and jewellery") + ".",
              "<strong>PAN quoting:</strong> see " + L("pan", "PAN rules 2026") + ".")),
        ("/ What jewellers should do", "Practical points.",
         ul("<strong>Split large bills:</strong> do not split one sale to dodge the cash limit - the per-transaction and per-event tests still apply.",
            "<strong>Keep stock records:</strong> weight-wise stock, purity and purchase records support your books in any enquiry - see " + L("raid", "search and seizure") + ".",
            "<strong>Old gold:</strong> record seller identity, weight and price for each purchase from customers.",
            "<strong>Presumptive or books:</strong> see " + L("shop", "presumptive tax for shops") + "; larger jewellers usually keep full books.",
            "<strong>194Q:</strong> check TDS by large buyers and on your own bullion purchases - see " + L("q", "194Q") + ".",
            "<strong>Customers asking about gold tax:</strong> point them to " + L("gold", "tax on gold") + ".")
         + call_box("jewellery shop tax", ["Cash receipt compliance review",
                                           "GST on sales, making charges and old gold",
                                           "Stock and books setup",
                                           "Income tax return",
                                           "Notice and search support"],
                    "Sales and cash split, stock records, old gold purchases, statements, notices.")
         + sources("Income-tax Act, 1961 sections 269ST, 271DA, 194Q, 44AD and Income-tax Act, 2025; Finance Act 2017 (206C(1D) omitted); CGST Rules rule 32(5); GST rates on gold and jewellery; TaxGuru, WIRC-ICAI, LegalKart, Taxscan.")),
    ],
    faqs=[("How much cash can a jeweller accept from a customer?", "Less than INR 2 lakh from one customer in a day, in one transaction or for one event."),
          ("What is the penalty for accepting INR 2 lakh or more in cash?", "A penalty equal to the amount of cash received."),
          ("Is TCS still collected on cash jewellery sales?", "No. TCS on cash sale of jewellery was scrapped by the Finance Act 2017."),
          ("What is the GST rate on gold jewellery in 2026?", "3%, unchanged by GST 2.0; making charges billed with jewellery are also taxed at 3%."),
          ("Can a jewellery shop use presumptive income tax?", "Yes, within the 44AD turnover limits, though larger jewellers usually keep full books."),
          ("What should I send to start?", "WhatsApp +91 78018 87130 or email info@bharatquantumprospera.com with your sales and stock records. Or book a call directly.")],
    related=[(P["jgst"], "GST on gold and jewellery"),
             (P["cash"], "Cash transaction limits"),
             (P["raid"], "Search and seizure"),
             (P["shop"], "Presumptive tax for shops")],
    cta_h="Running a jewellery shop?", cta_b=C,
    keywords="jewellery shop income tax, jeweller cash limit 2 lakh, 269st jewellery sale, cash sale jewellery penalty, gst on jewellery 3 percent, making charges gst, old gold purchase gst, tcs on cash jewellery sale, jeweller 44ad, jewellery shop stock records",
    desc="Jewellery shop owner tax in India 2026: no cash receipt of INR 2 lakh or more from one customer per day / transaction / event, penalty equal to amount; TCS on cash jewellery sales scrapped in 2017; GST 3% on jewellery and making charges, old gold margin scheme; stock records; 44AD and 194Q.",
    howto={"name": "How a jewellery shop can stay compliant", "description": "Limit, bill, record, file.", "steps": [
        {"name": "Limit", "text": "Keep cash receipts below INR 2 lakh per customer per day and per event."},
        {"name": "Bill", "text": "Charge 3% GST on jewellery and making charges."},
        {"name": "Record", "text": "Maintain weight-wise stock and old gold purchase records."},
        {"name": "File", "text": "File GST returns and the income tax return."}]})]

for p in PAGES:
    html = page(slug=p["slug"], title=p["title"], description=p["desc"], keywords=p["keywords"], hero_kicker=p["kicker"],
                hero_title_html=f'{p["title"]}, <em>{p["em"]}</em>', hero_lead=p["lead"], sections=p["sections"], faqs=p["faqs"],
                related=[(h, "Related", t) for h, t in p["related"]], cta_headline=p["cta_h"], cta_body=p["cta_b"], howto=p["howto"])
    write_page(p["slug"], html)
print("Batch VN complete")
