# -*- coding: utf-8 -*-
"""Batch YN (6 Dec 2026): dropshipping tax in India - demand sweep ac351 (6 Dec) found 'dropshipping tax india' in all 7 markets; site had
e-commerce seller TDS / TCS, IGST on imports and OIDAR pages but no dropshipping page.
Verified (2+ sources): international dropshipping where goods move from a supplier abroad to a customer abroad without entering India - Schedule
III of the CGST Act treats supply of goods from a place outside India to another place outside India (without entering India) as neither
supply of goods nor services, so outside GST, while profit remains taxable as income for residents (TaxGuru; TaxAdda; Taxwink; iPleaders; Corpbiz);
payment platforms such as PayPal often ask for GST registration before onboarding (TaxGuru) - stated as practical point; selling goods to Indian
customers - GST registration generally needed, compulsorily for inter-state supplies (TaxAdda; Shiprocket; Corpbiz); from 1 October 2023
unregistered persons may sell goods intra-state through an e-commerce operator with an enrolment number and PAN, no inter-state supply and in one
State only, without TCS (Notification 34/2023 and 37/2023-Central Tax; state gazettes) - subject to threshold; imports into India attract customs
duty and IGST (site page). No RBI dropshipping guidance found - merchanting trade NOT stated. Income tax and presumptive options per site pages.
No fees."""
import advisory_lib as A
from advisory_lib import ul, table, call_box, sources
from build_lib import page, write_page

A.UPDATED = "Last updated: 6 December 2026."
SLUG = "dropshipping-tax-india-2026-gst-registration-international-dropshipping-schedule-iii-outside-gst-ecommerce-operator-income-tax-paypal"

P = {
    "eco": "ecommerce-seller-tax-tds-194o-0-1-percent-gst-tcs-section-52-0-5-percent-gstr-8-claim-credit-2026.html",
    "reg": "is-gst-registration-mandatory-for-startup-new-small-business-threshold-2026.html",
    "igst": "igst-on-import-of-goods-india-calculation-assessable-value-bcd-social-welfare-surcharge-can-i-claim-gst-credit-on-imports-bill-of-entry-2026.html",
    "presump": "business-owner-professional-tax-hub-india-2026-presumptive-44ad-44ada-44ae-books-44aa-tax-audit-form-26-doctors-lawyers-shop-owners.html",
    "returns": "ecommerce-export-returns-re-import-customs-india-2026-risk-based-courier-return-module-notification-08-2026-return-to-origin-uncleared-imports-15-days.html",
}
def L(k, t):
    return f'<a href="{P[k]}">{t}</a>'

C = ("WhatsApp +91 78018 87130 or email info@bharatquantumprospera.com with where your suppliers and customers are, the platforms you sell on "
     "(own store, marketplace), how you get paid and your turnover band. Or book a call directly.")
PAGES = [dict(
    slug=SLUG,
    title="Dropshipping Tax in India (2026): GST Registration, International Dropshipping Outside GST, Selling Through Marketplaces, Imports, and Income Tax",
    em="where the goods travel decides the GST - and the profit is taxable in India either way.",
    kicker="/ Dropshippers, Shopify and marketplace sellers, students and side-business founders &middot; E-commerce tax &middot; Updated 2026-12-06",
    lead=("<strong>Dropshipping tax in India turns on where the goods move. "
          "If a supplier abroad ships straight to a customer abroad and the goods never enter India, Schedule III of the CGST Act treats it as neither a supply of goods nor of services - outside GST - but the profit is still taxable in India as business income for a resident. "
          "Selling to customers in India brings GST in: registration is generally needed, and compulsory for inter-state sales, although small sellers can sell within one state through a marketplace without registering if they meet the conditions in force since October 2023. "
          "Goods imported into India attract customs duty and IGST, and payment platforms often ask for GST registration before they onboard you.</strong>"),
    sections=[
        ("/ Which model, which tax", "As commonly applied.",
         table(["Model", "GST", "Income tax"], [
             ["Supplier abroad to customer abroad (goods never enter India)", "Outside GST under Schedule III", "Profit taxable in India for a resident"],
             ["Indian supplier to Indian customer via your store", "Registration generally needed; compulsory for inter-state sales", "Business income"],
             ["Small seller via a marketplace within one state", "Can sell unregistered with an enrolment number and PAN, if conditions are met", "Business income"],
             ["Imported goods sold in India", "Customs duty and IGST at import; GST on sale", "Business income"],
             ["Indian goods shipped to customers abroad", "Export - zero-rated with LUT or IGST refund", "Business income"]])
         + ul("<strong>Marketplace TDS and TCS:</strong> see " + L("eco", "e-commerce seller TDS and GST TCS") + ".",
              "<strong>Do you need GST registration?</strong> see " + L("reg", "is GST registration mandatory") + ".",
              "<strong>Imports:</strong> see " + L("igst", "IGST on import of goods") + ".")),
        ("/ Getting set up properly", "Practical steps.",
         ul("<strong>Map the flow of goods:</strong> supplier location, warehouse, customer location - it decides GST.",
            "<strong>Register where needed:</strong> payment platforms and marketplaces often ask for GST registration even for exports.",
            "<strong>Keep platform statements:</strong> Shopify, PayPal, Stripe-type payouts and refunds support your income.",
            "<strong>Choose a tax method:</strong> books of account or a presumptive scheme - see " + L("presump", "presumptive taxation for small businesses") + ".",
            "<strong>Returns and refunds:</strong> customer returns crossing borders need customs handling - see " + L("returns", "e-commerce export returns") + ".",
            "<strong>Foreign currency receipts:</strong> keep bank advices and purpose codes for money coming in.")
         + call_box("dropshipping businesses", ["GST registration and model review",
                                                "Income tax and presumptive options",
                                                "Marketplace TDS / TCS reconciliation",
                                                "Export, LUT and import paperwork",
                                                "Company or LLP setup when you scale"],
                    "Supplier and customer locations, platforms, turnover band.")
         + sources("CGST Act 2017 Schedule III; Notifications 34/2023 and 37/2023-Central Tax (unregistered sellers through e-commerce operators, from 1 October 2023); TaxGuru; TaxAdda; Taxwink; iPleaders; Corpbiz; Shiprocket.")),
    ],
    faqs=[("Is dropshipping taxable in India?", "Yes - profit is taxable as business income for a resident; GST depends on where the goods move."),
          ("Do I need GST registration for international dropshipping?", "If goods move from a supplier abroad straight to a customer abroad, the sale is outside GST under Schedule III, but payment platforms often ask for GST registration anyway."),
          ("Do I need GST to dropship within India?", "Generally yes, and compulsorily for inter-state sales; small sellers can sell within one state through a marketplace without registering if they meet the October 2023 conditions."),
          ("What tax applies to goods imported for Indian customers?", "Customs duty and IGST at import, then GST on the sale in India."),
          ("Can I use a presumptive scheme for dropshipping income?", "Often yes for small businesses within the limits; otherwise keep books of account."),
          ("What should I send to start?", "WhatsApp +91 78018 87130 or email info@bharatquantumprospera.com with supplier and customer locations and platforms. Or book a call directly.")],
    related=[(P["eco"], "E-commerce seller TDS and TCS"),
             (P["reg"], "Is GST registration mandatory"),
             (P["igst"], "IGST on import of goods"),
             (P["presump"], "Presumptive taxation for small businesses")],
    cta_h="Running a dropshipping store from India?", cta_b=C,
    keywords="dropshipping tax india, dropshipping gst india, international dropshipping gst, schedule iii goods outside india gst, gst registration for dropshipping, shopify dropshipping india tax, dropshipping income tax india, unregistered seller ecommerce operator 2023, paypal gst registration dropshipping, dropshipping from china to india customs",
    desc="Dropshipping tax in India (2026): supplier-abroad-to-customer-abroad sales are outside GST under Schedule III but profit is taxable; selling in India needs GST (compulsory inter-state; small one-state marketplace sellers may stay unregistered under 2023 rules); imports attract customs and IGST.",
    howto={"name": "How to set up dropshipping tax in India", "description": "Map, register, record, file.", "steps": [
        {"name": "Map", "text": "Map where suppliers, goods and customers are."},
        {"name": "Register", "text": "Take GST registration where the model or platforms require it."},
        {"name": "Record", "text": "Keep platform payouts, refunds and supplier invoices."},
        {"name": "File", "text": "File GST returns where registered and declare profit in the income-tax return."}]})]

for p in PAGES:
    html = page(slug=p["slug"], title=p["title"], description=p["desc"], keywords=p["keywords"], hero_kicker=p["kicker"],
                hero_title_html=f'{p["title"]}, <em>{p["em"]}</em>', hero_lead=p["lead"], sections=p["sections"], faqs=p["faqs"],
                related=[(h, "Related", t) for h, t in p["related"]], cta_headline=p["cta_h"], cta_body=p["cta_b"], howto=p["howto"])
    write_page(p["slug"], html)
print("Batch YN complete")
