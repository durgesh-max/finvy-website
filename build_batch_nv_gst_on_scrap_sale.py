# -*- coding: utf-8 -*-
"""Batch NV (29 Nov 2026): GST on scrap sales in India - rate follows the HSN of the scrap (metal scrap of iron, steel, copper and
aluminium commonly 18%); reverse charge on metal scrap supplied by unregistered persons to registered persons from 10 October 2024
(Notification 06/2024-Central Tax (Rate), Chapters 72 to 81); 2% GST TDS on business-to-business metal scrap supplies by registered
persons; unregistered suppliers still subject to registration rules (inter-state supplies need registration); sale of used
capital goods or fixed assets as scrap (section 18(6) - higher of credit taken less the prescribed reduction, or tax on the
transaction value); income tax TCS on scrap under section 206C(1); e-way bills and records.
Demand: sweep ac304 (29 Nov 2026), all 7 markets: 'gst on scrap sales in india' (coverage 0.33), 'gst on scrap sale of fixed
assets', 'gst on scrap sale of corrugated box' (0.40). No scrap page on the site. Manufacturers selling factory scrap, scrap dealers
and businesses disposing of old assets need rate, RCM and TDS advice. User steer 26 Nov 2026.
Facts (verified by web search 29 Nov 2026 - ClearTax on GST on scrap and TDS on metal scrap, Taxmann on the RCM notification,
StudyCafe on the government clarification, TaxTMI, Taxscan, CAclubindia): from 10 October 2024 registered recipients of metal scrap
(Chapters 72 to 81) from unregistered suppliers pay GST under reverse charge (Notification 06/2024-CT(R)); unregistered metal scrap
suppliers are not exempt from registration merely because the buyer pays under reverse charge, and inter-state supplies need
registration regardless of turnover; 2% TDS (1% CGST + 1% SGST or 2% IGST) applies on B2B supplies of metal scrap by registered
persons, not on purchases from unregistered suppliers; metal scrap commonly at 18%. Section 18(6) of the CGST Act and income tax
TCS at 1% on scrap under section 206C(1) are standard rules stated generally. Rates for non-metal scrap (paper, plastic) not
quoted - depend on HSN. No prices or fees, no portal menu paths. advisory_lib.contact() is not used."""
import advisory_lib as A
from advisory_lib import ul, table, call_box, sources
from build_lib import page, write_page

A.UPDATED = "Last updated: 29 November 2026."
SLUG = "gst-on-scrap-sale-india-metal-scrap-18-percent-rcm-unregistered-10-october-2024-2-percent-tds-fixed-assets-section-18-6-tcs-2026"

C = ("WhatsApp +91 78018 87130 or email info@bharatquantumprospera.com with what scrap you sell or buy (metal, paper, plastic, "
     "old machinery), whether your suppliers or buyers are registered, whether supplies are inter-state, whether the scrap includes "
     "used capital goods, and your current GST and TCS practice. Or book a call directly.")
PAGES = [dict(
    slug=SLUG,
    title="GST on Scrap Sale in India (2026): Metal Scrap at 18%, Reverse Charge on Purchases From Unregistered Sellers, 2% GST TDS, Sale of Fixed Assets as Scrap (Section 18(6)) and TCS",
    em="the HSN sets the rate; who sells decides who pays.",
    kicker="/ Manufacturers selling factory scrap, scrap dealers and businesses disposing of old assets &middot; GST on scrap &middot; Updated 2026-11-29",
    lead=("<strong>Scrap is taxed under GST at the rate for its HSN - metal scrap of iron, steel, copper and aluminium is commonly taxed at 18%. "
          "From 10 October 2024, a registered business buying metal scrap from an unregistered seller pays the GST under reverse charge, and business-to-business metal scrap sales by registered sellers carry 2% GST TDS deducted by the buyer. "
          "Selling old machinery or other fixed assets as scrap follows section 18(6): GST is the higher of the credit originally taken (reduced as prescribed) and tax on the sale value. Income tax TCS on scrap sales also applies.</strong>"),
    sections=[
        ("/ How GST applies to scrap", "Rate, reverse charge and TDS.",
         table(["Situation", "GST position"], [
             ["Metal scrap (iron, steel, copper, aluminium)", "Commonly 18%"],
             ["Other scrap (paper, plastic, rubber and so on)", "Rate depends on the HSN of the scrap"],
             ["Metal scrap bought by a registered business from an unregistered seller", "Reverse charge - buyer pays GST (from 10 October 2024)"],
             ["Metal scrap sold B2B by a registered seller", "2% GST TDS deducted by the buyer (1% CGST + 1% SGST, or 2% IGST)"],
             ["Purchases from unregistered sellers", "No GST TDS; reverse charge applies instead"],
             ["Inter-state supply of metal scrap", "Seller must register regardless of turnover"]])
         + ul("<strong>Notification:</strong> reverse charge on metal scrap covers Chapters 72 to 81 of the Customs Tariff under Notification 06/2024-Central Tax (Rate).",
              "<strong>Registration still matters:</strong> unregistered scrap suppliers are not exempt from registration just because buyers pay under reverse charge.")),
        ("/ Fixed assets, TCS and compliance", "Selling old assets and other obligations.",
         ul("<strong>Old machinery and assets sold as scrap (section 18(6)):</strong> pay the higher of the input tax credit taken on the asset, reduced by the prescribed percentage for the period used, and the tax on the transaction value.",
            "<strong>Assets without credit:</strong> where no credit was taken on the asset, tax is generally charged on the transaction value at the applicable rate.",
            "<strong>Income tax TCS:</strong> sellers of scrap collect TCS under section 206C(1) from buyers, alongside GST; buyers can claim credit for it.",
            "<strong>E-way bills:</strong> movement of scrap above the threshold needs an e-way bill; mismatches between vehicle movement and invoices draw scrutiny.",
            "<strong>Factory scrap:</strong> manufacturers should record scrap generation and sales, charge the correct HSN rate, and reconcile scrap income in returns.",
            "<strong>Fake invoice risk:</strong> scrap trade sees frequent fake invoice cases; verify supplier GSTINs and keep proof of movement before claiming credit.")
         + call_box("GST and TCS on scrap", ["HSN rate review for scrap types",
                                             "Reverse charge and GST TDS set-up",
                                             "Section 18(6) on disposal of old assets",
                                             "TCS under section 206C(1)",
                                             "Notices on scrap transactions"],
                    "Scrap types, supplier / buyer registration, inter-state supplies, capital goods, current GST and TCS practice.")
         + sources("CGST Act, 2017 (sections 9(4), 18(6) and 51); Notification 06/2024-Central Tax (Rate) and related GST TDS notification effective 10 October 2024; Income-tax Act (section 206C(1)); ClearTax, Taxmann, StudyCafe, Taxscan and TaxTMI notes; site GST reverse charge, blocked credits and GST notice pages.")),
    ],
    faqs=[("What is the GST rate on scrap sale in India?", "It depends on the HSN of the scrap. Metal scrap of iron, steel, copper and aluminium is commonly taxed at 18%; other scrap such as paper or plastic follows its own HSN rate."),
          ("Is GST on metal scrap under reverse charge?", "Yes, from 10 October 2024, when a registered business buys metal scrap (Chapters 72 to 81) from an unregistered seller - the buyer pays GST under reverse charge (Notification 06/2024-Central Tax (Rate))."),
          ("Is TDS deducted on metal scrap under GST?", "Yes. On business-to-business supplies of metal scrap by registered sellers, the buyer deducts 2% GST TDS (1% CGST + 1% SGST, or 2% IGST). It does not apply to purchases from unregistered sellers."),
          ("How is GST charged on sale of fixed assets as scrap?", "Under section 18(6), the seller pays the higher of the input tax credit taken on the asset (reduced by the prescribed percentage for the period of use) and the tax on the transaction value."),
          ("Is TCS collected on scrap sales?", "Yes. Income tax TCS under section 206C(1) applies to sales of scrap, separately from GST, and the buyer can claim credit for it."),
          ("What should I send to start?", "WhatsApp +91 78018 87130 or email info@bharatquantumprospera.com with your scrap types, supplier and buyer registration status, inter-state supplies, any capital goods involved and your current GST and TCS practice. Or book a call directly.")],
    related=[("gst-reverse-charge-import-of-services-india-rcm-self-invoice-itc-2026.html", "GST reverse charge"),
             ("gst-blocked-credits-section-17-5-itc-on-car-food-insurance-construction-csr-gifts-exceptions-2026.html", "Blocked credits under section 17(5)"),
             ("gst-on-sale-of-used-car-by-company-registered-person-margin-scheme-18-percent-depreciated-value-notification-8-2018-2026.html", "GST on sale of used cars by companies"),
             ("gst-notice-response-india-asmt-drc-gstr.html", "GST notice response")],
    cta_h="Selling or buying scrap?", cta_b=C,
    keywords="gst on scrap sale, gst on scrap sales in india, gst on metal scrap, gst rcm on metal scrap, gst tds on metal scrap 2 percent, gst on scrap sale of fixed assets, section 18(6) gst, tcs on scrap sale 206c, gst on scrap sale of corrugated box, scrap hsn gst rate",
    desc="GST on scrap sale in India: rate by HSN (metal scrap commonly 18%); reverse charge on metal scrap bought from unregistered sellers from 10 October 2024; 2% GST TDS on B2B metal scrap; section 18(6) on old assets sold as scrap; income tax TCS under section 206C(1).",
    howto={"name": "How to handle GST on scrap", "description": "Classify, check seller, deduct, record.", "steps": [
        {"name": "Classify the scrap", "text": "Find the HSN and its GST rate; metal scrap is commonly 18%."},
        {"name": "Check the seller", "text": "Unregistered seller of metal scrap: buyer pays under reverse charge."},
        {"name": "Deduct and collect", "text": "2% GST TDS on B2B metal scrap; TCS under section 206C(1) by the seller."},
        {"name": "Record old assets", "text": "Apply section 18(6) when selling used capital goods as scrap."}]})]

for p in PAGES:
    html = page(slug=p["slug"], title=p["title"], description=p["desc"], keywords=p["keywords"], hero_kicker=p["kicker"],
                hero_title_html=f'{p["title"]}, <em>{p["em"]}</em>', hero_lead=p["lead"], sections=p["sections"], faqs=p["faqs"],
                related=[(h, "Related", t) for h, t in p["related"]], cta_headline=p["cta_h"], cta_body=p["cta_b"], howto=p["howto"])
    write_page(p["slug"], html)
print("Batch NV complete")
