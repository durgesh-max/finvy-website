# -*- coding: utf-8 -*-
"""Batch VE (1 Dec 2026): Artisans and handicraft sellers - GST registration and income tax. Verified: Notification 3/2018-Integrated Tax
dated 22 October 2018 (superseding 8/2017-IT) exempts persons making inter-State taxable supplies of specified handicraft goods from
compulsory registration, subject to PAN and e-way bills under rule 138 (ICAI Navi Mumbai copy; GST Council; Taxmanagementindia; TaxGuru;
abcaus); companion Notification 56/2018-Central Tax extends it to listed hand-made products made predominantly by hand; turnover limit
INR 20 lakh (INR 10 lakh in special category states) as reported (Taxscan; Taxaj) - attributed "as reported". E-way bill needed even when
exempt (ClearTax; notification). E-commerce: small intra-state sellers can sell without registration since 1 October 2023 subject to
conditions (site e-commerce page); platforms may still ask for GSTIN (ClearTax) - stated. GST rate cuts on many handicraft items from
22 September 2025 (Taxaj) - check HSN, no rates stated. Exports zero-rated with LUT (site LUT page); IEC per site export page. Income tax
44AD per site shop page. No fees."""
import advisory_lib as A
from advisory_lib import ul, table, call_box, sources
from build_lib import page, write_page

A.UPDATED = "Last updated: 1 December 2026."
SLUG = "gst-for-artisans-handicraft-sellers-india-2026-inter-state-registration-exemption-notification-3-2018-pan-e-way-bill-etsy-amazon-instagram-44ad"

P = {
    "ecom": "ecommerce-seller-tax-tds-194o-0-1-percent-gst-tcs-section-52-0-5-percent-gstr-8-claim-credit-2026.html",
    "lut": "is-lut-mandatory-for-export-of-goods-gst-rfd-11-rule-96a-export-without-igst-vs-igst-refund-3-months-sez-eligibility-2026.html",
    "exp": "how-to-start-export-business-india-iec-gst-lut-rcmc-ad-code-documents-payment-realisation-2026.html",
    "shop": "income-tax-for-shop-owners-small-traders-india-section-44ad-8-percent-6-percent-digital-3-crore-limit-itr-4-upi-notice-gst-2026.html",
    "gsthub": "gst-hub-small-business-india-2026-registration-composition-1-5-crore-rates-returns-gstr-1-3b-itc-17-5-e-invoice-cancellation-notices.html",
    "udyam": "udyam-msme-registration-benefits-india-2026.html",
    "tex": "gst-on-textiles-garments-india-22-september-2025-mmf-fibre-yarn-5-percent-apparel-2500-per-piece-18-percent-inverted-duty-2026.html",
    "baker": "home-baker-tax-india-2026-fssai-registration-gst-5-percent-cakes-40-lakh-threshold-44ad-presumptive-income-tax-instagram-swiggy-zomato-home-food-business.html",
}
def L(k, t):
    return f'<a href="{P[k]}">{t}</a>'

C = ("WhatsApp +91 78018 87130 or email info@bharatquantumprospera.com with what you make, where your buyers are (your state, other states, "
     "abroad), how you sell (Instagram, Etsy, Amazon, exhibitions), yearly sales and any notice received. Or book a call directly.")
PAGES = [dict(
    slug=SLUG,
    title="GST for Artisans and Handicraft Sellers in India 2026: Inter-State Registration Exemption (Notification 3/2018), PAN and E-Way Bill, Selling on Etsy, Amazon and Instagram, and Income Tax",
    em="handicraft makers can sell to other states without GST registration - with a PAN and e-way bills.",
    kicker="/ Artisans, craftspeople, handloom weavers and handmade-product sellers &middot; GST and income tax &middot; Updated 2026-12-01",
    lead=("<strong>Normally anyone selling goods to another state must register for GST whatever their turnover, but artisans and sellers of specified handicraft goods are exempt from that compulsory registration under Notification 3/2018-Integrated Tax (22 October 2018), with a companion notification covering listed hand-made products made predominantly by hand. "
          "The exemption is reported to apply up to INR 20 lakh turnover (INR 10 lakh in special category states), and the seller must still hold a PAN and generate e-way bills. "
          "Selling abroad through Etsy or exhibitions is an export of goods, and income can be taxed under presumptive section 44AD.</strong>"),
    sections=[
        ("/ The rules at a glance", "What applies to handmade goods.",
         table(["Topic", "Rule for artisans"], [
             ["General rule", "Inter-state supply of goods needs GST registration regardless of turnover"],
             ["Handicraft exemption", "Notification 3/2018-Integrated Tax exempts specified handicraft goods from that rule"],
             ["Hand-made products", "Companion Notification 56/2018-Central Tax covers listed items made predominantly by hand"],
             ["Turnover limit", "INR 20 lakh (INR 10 lakh in special category states), as reported"],
             ["Conditions", "PAN and e-way bills for inter-state movement"],
             ["Online platforms", "Small intra-state sellers can sell without registration since 1 October 2023, subject to conditions; platforms may still ask for a GSTIN"],
             ["GST rates", "Many handicraft items moved to lower rates from 22 September 2025 - check your HSN"],
             ["Exports", "Zero-rated export of goods, usually under an LUT"]])
         + ul("<strong>Marketplace selling:</strong> see " + L("ecom", "e-commerce seller tax and TCS") + ".",
              "<strong>Fabric and garments:</strong> textile items have their own rates - see " + L("tex", "GST on textiles") + ".",
              "<strong>Above the limit:</strong> register normally - see the " + L("gsthub", "GST hub for small businesses") + ".")),
        ("/ What artisans should do", "Practical points.",
         ul("<strong>Check your product is covered:</strong> the exemption lists specific handicraft goods and hand-made items.",
            "<strong>Get a PAN and use e-way bills:</strong> both are conditions of the exemption for inter-state sales.",
            "<strong>Selling abroad:</strong> see " + L("exp", "starting an export business") + " and " + L("lut", "LUT for export of goods") + ".",
            "<strong>Income tax:</strong> presumptive 6% / 8% under 44AD can avoid full books - see " + L("shop", "presumptive tax for small sellers") + ".",
            "<strong>MSME benefits:</strong> " + L("udyam", "Udyam registration") + " can help with schemes and credit.",
            "<strong>Keep records:</strong> sale bills, courier receipts, e-way bills and platform payout statements.")
         + call_box("artisan and handicraft tax", ["Handicraft exemption check",
                                                   "GST registration when needed",
                                                   "Marketplace onboarding documents",
                                                   "Export and LUT setup",
                                                   "Income tax return"],
                    "Product list, buyer locations, sales channels, yearly sales, notices.")
         + sources("Notification 3/2018-Integrated Tax dated 22 October 2018; Notification 56/2018-Central Tax; CGST Act 2017 section 24; CGST Rules rule 138; Income-tax Act, 1961 and Income-tax Act, 2025 (presumptive taxation); ICAI Navi Mumbai, GST Council, Taxmanagementindia, TaxGuru, Taxscan, Taxaj, ClearTax.")),
    ],
    faqs=[("Do artisans need GST registration to sell to other states?", "Sellers of specified handicraft goods are exempt from compulsory registration for inter-state supply under Notification 3/2018-Integrated Tax, within the turnover limit."),
          ("What is the turnover limit for the handicraft exemption?", "INR 20 lakh a year, or INR 10 lakh in special category states, as reported."),
          ("Is an e-way bill needed if I am exempt from registration?", "Yes. A PAN and e-way bills are conditions of the exemption."),
          ("Can I sell handicrafts on Amazon without GST?", "Small intra-state sellers can sell without registration since 1 October 2023 subject to conditions; for inter-state sales check whether the handicraft exemption covers you and what the platform requires."),
          ("Is selling on Etsy to foreign buyers an export?", "Yes, it is an export of goods, zero-rated for GST, usually under an LUT."),
          ("What should I send to start?", "WhatsApp +91 78018 87130 or email info@bharatquantumprospera.com with your product list and yearly sales. Or book a call directly.")],
    related=[(P["ecom"], "E-commerce seller tax and TCS"),
             (P["exp"], "Start an export business"),
             (P["shop"], "Presumptive tax for small sellers"),
             (P["baker"], "Home baker tax")],
    cta_h="Selling handmade or handicraft goods?", cta_b=C,
    keywords="gst for artisans india, handicraft gst registration exemption, notification 3/2018 integrated tax handicraft, handmade products gst inter state, handicraft seller e-way bill pan, sell handicrafts on amazon without gst, etsy seller india tax, instagram handmade seller gst, handloom weaver gst, artisan income tax 44ad",
    desc="GST for artisans and handicraft sellers in India 2026: Notification 3/2018-Integrated Tax exempts specified handicraft goods from compulsory registration for inter-state supply (reported limit INR 20 lakh), subject to PAN and e-way bills; e-commerce, Etsy exports with LUT and 44AD income tax.",
    howto={"name": "How an artisan can sell across India and abroad", "description": "Check, document, sell, file.", "steps": [
        {"name": "Check", "text": "Confirm your product is a covered handicraft or hand-made item."},
        {"name": "Document", "text": "Get a PAN and generate e-way bills for inter-state sales."},
        {"name": "Sell", "text": "Use platforms or export with an LUT."},
        {"name": "File", "text": "File the income tax return, using 44AD if it suits."}]})]

for p in PAGES:
    html = page(slug=p["slug"], title=p["title"], description=p["desc"], keywords=p["keywords"], hero_kicker=p["kicker"],
                hero_title_html=f'{p["title"]}, <em>{p["em"]}</em>', hero_lead=p["lead"], sections=p["sections"], faqs=p["faqs"],
                related=[(h, "Related", t) for h, t in p["related"]], cta_headline=p["cta_h"], cta_body=p["cta_b"], howto=p["howto"])
    write_page(p["slug"], html)
print("Batch VE complete")
