# -*- coding: utf-8 -*-
"""Batch VL (1 Dec 2026): Mobile phone shop and repair shop owners - GST and income tax. Verified: mobile phones 18% GST, unchanged in the
22 September 2025 rate changes (site mobile GST page; Tally Solutions; IndiaFilings); repair services 18% (site mobile GST page; ClearTax
SAC 9987 page; busy.in; GimBooks) - SAC code disputed between sources, NOT stated; second-hand goods margin valuation under rule 32(5) of
the CGST Rules where no input tax credit was taken (statute; site jewellery and used car pages). Composition limits per site page
(INR 1.5 crore goods, INR 50 lakh services); 44AD per site shop page; goods registration INR 40 lakh, services INR 20 lakh (site UPI
page). No fees, no prices."""
import advisory_lib as A
from advisory_lib import ul, table, call_box, sources
from build_lib import page, write_page

A.UPDATED = "Last updated: 1 December 2026."
SLUG = "mobile-phone-shop-and-repair-shop-tax-india-2026-gst-18-percent-phones-repair-services-second-hand-margin-scheme-rule-32-5-composition-44ad"

P = {
    "mob": "gst-on-mobile-phones-electronics-india-18-percent-laptops-tv-ac-28-to-18-22-september-2025-monitors-itc-business-2026.html",
    "comp": "gst-composition-scheme-turnover-limit-1-5-crore-rates-service-providers-6-percent-rules-2026.html",
    "shop": "income-tax-for-shop-owners-small-traders-india-section-44ad-8-percent-6-percent-digital-3-crore-limit-itr-4-upi-notice-gst-2026.html",
    "ecom": "ecommerce-seller-tax-tds-194o-0-1-percent-gst-tcs-section-52-0-5-percent-gstr-8-claim-credit-2026.html",
    "car": "gst-on-sale-of-used-car-by-company-registered-person-margin-scheme-18-percent-depreciated-value-notification-8-2018-2026.html",
    "upi": "gst-notice-for-upi-transactions-small-traders-bank-receipts-registration-threshold-exempt-goods-how-to-reply-2026.html",
    "gsthub": "gst-hub-small-business-india-2026-registration-composition-1-5-crore-rates-returns-gstr-1-3b-itc-17-5-e-invoice-cancellation-notices.html",
}
def L(k, t):
    return f'<a href="{P[k]}">{t}</a>'

C = ("WhatsApp +91 78018 87130 or email info@bharatquantumprospera.com with your yearly sales of phones and accessories, repair income, "
     "used-phone trading, purchase bills, bank or UPI statements and any notice received. Or book a call directly.")
PAGES = [dict(
    slug=SLUG,
    title="Mobile Phone Shop and Repair Shop Tax in India 2026: GST 18% on Phones and Repairs, Second-Hand Phones Under the Margin Scheme, Composition and Presumptive Income Tax",
    em="phones and repairs are both at 18% - used phones can be taxed only on your margin.",
    kicker="/ Mobile shops, repair shops and used-phone dealers &middot; GST and income tax &middot; Updated 2026-12-01",
    lead=("<strong>Mobile phones attract 18% GST, unchanged in the 22 September 2025 rate changes, and phone repair services are also at 18%. "
          "Dealers in second-hand phones who did not claim input tax credit can pay GST only on their margin under rule 32(5) of the CGST Rules. "
          "A mobile shop that also repairs phones is mixing goods and services, which matters for registration and the composition scheme, while income tax can use presumptive section 44AD (6% of digital and 8% of cash receipts as profit), now under new section numbers in the Income-tax Act, 2025.</strong>"),
    sections=[
        ("/ The rules at a glance", "Phones, repairs and used phones.",
         table(["Topic", "Rule"], [
             ["New phones", "18% GST (unchanged from 22 September 2025)"],
             ["Repair services", "18% GST"],
             ["Used phones", "Margin scheme under rule 32(5) if no input tax credit was claimed"],
             ["Registration - goods", "Above INR 40 lakh a year in most states"],
             ["Registration - services", "Above INR 20 lakh a year in most states"],
             ["Composition", "INR 1.5 crore for goods; INR 50 lakh for services - mixed shops check limits for services"],
             ["Income tax", "44AD: 6% digital / 8% cash receipts; limit INR 2 crore, or INR 3 crore if cash is within 5%"],
             ["Cash", "Receiving INR 2 lakh or more in cash from one person in a day is barred"]])
         + ul("<strong>Electronics rates:</strong> see " + L("mob", "GST on mobile phones and electronics") + ".",
              "<strong>Margin scheme example:</strong> the same idea for cars - see " + L("car", "GST on used cars") + ".",
              "<strong>Selling online:</strong> see " + L("ecom", "e-commerce seller tax and TCS") + ".")),
        ("/ What shop owners should do", "Practical points.",
         ul("<strong>Split sales and repairs:</strong> record phone and accessory sales separately from repair income.",
            "<strong>Used phones:</strong> keep purchase records with seller identity and price to support margin valuation.",
            "<strong>Regular or composition:</strong> regular registration allows credit on stock and parts - compare in " + L("comp", "the composition guide") + ".",
            "<strong>Income tax:</strong> presumptive tax covers both trading and repair income - see " + L("shop", "presumptive tax for shops") + ".",
            "<strong>UPI receipts:</strong> reconcile with your returns - see " + L("upi", "notices on UPI receipts") + ".",
            "<strong>Keep invoices:</strong> buyers often need GST invoices for warranty and credit claims.")
         + call_box("mobile shop tax", ["GST registration and scheme choice",
                                        "Used-phone margin scheme setup",
                                        "GST returns",
                                        "Presumptive income tax return",
                                        "Notice replies"],
                    "Sales and repair income, used-phone records, purchase bills, statements, notices.")
         + sources("GST rate changes effective 22 September 2025; CGST Rules rule 32(5); Income-tax Act, 1961 and Income-tax Act, 2025 (presumptive taxation); Tally Solutions, IndiaFilings, ClearTax, busy.in, GimBooks.")),
    ],
    faqs=[("What is the GST rate on mobile phones in 2026?", "18%. It was not changed in the 22 September 2025 rate revision."),
          ("What is the GST rate on mobile repair services?", "18%."),
          ("How is GST charged on second-hand phones?", "A dealer who did not claim input tax credit can pay GST only on the margin (selling price minus purchase price) under rule 32(5)."),
          ("When does a mobile shop need GST registration?", "When goods sales cross INR 40 lakh a year in most states; repair-only services have a lower INR 20 lakh threshold."),
          ("Can a mobile shop use presumptive income tax?", "Yes. Section 44AD covers trading and repair income within the turnover limit."),
          ("What should I send to start?", "WhatsApp +91 78018 87130 or email info@bharatquantumprospera.com with your sales and repair income figures. Or book a call directly.")],
    related=[(P["mob"], "GST on mobile phones and electronics"),
             (P["comp"], "GST composition scheme"),
             (P["shop"], "Presumptive tax for shops"),
             (P["gsthub"], "GST hub for small businesses")],
    cta_h="Running a mobile shop or repair shop?", cta_b=C,
    keywords="mobile shop gst, gst on mobile phones 18 percent, mobile repair gst rate, mobile repair shop income tax, second hand mobile gst margin scheme, rule 32(5) used phones, mobile shop composition scheme, mobile shop 44ad, phone accessories shop tax, used phone dealer gst",
    desc="Mobile phone shop and repair shop tax in India 2026: phones 18% GST (unchanged from 22 September 2025), repair services 18%, second-hand phones on margin under rule 32(5), registration and composition limits for mixed goods and services, presumptive 44AD 6% / 8%.",
    howto={"name": "How a mobile shop can stay compliant", "description": "Split, record, choose, file.", "steps": [
        {"name": "Split", "text": "Separate phone sales, accessories and repairs."},
        {"name": "Record", "text": "Keep purchase records, especially for used phones."},
        {"name": "Choose", "text": "Pick regular or composition GST and presumptive or books."},
        {"name": "File", "text": "File GST returns and the income tax return."}]})]

for p in PAGES:
    html = page(slug=p["slug"], title=p["title"], description=p["desc"], keywords=p["keywords"], hero_kicker=p["kicker"],
                hero_title_html=f'{p["title"]}, <em>{p["em"]}</em>', hero_lead=p["lead"], sections=p["sections"], faqs=p["faqs"],
                related=[(h, "Related", t) for h, t in p["related"]], cta_headline=p["cta_h"], cta_body=p["cta_b"], howto=p["howto"])
    write_page(p["slug"], html)
print("Batch VL complete")
