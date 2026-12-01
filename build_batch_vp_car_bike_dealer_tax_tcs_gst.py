# -*- coding: utf-8 -*-
"""Batch VP (1 Dec 2026): Car and two-wheeler dealers - GST rates after GST 2.0, TCS on vehicles above INR 10 lakh, used vehicles and income
tax. Verified: from 22 September 2025 small cars and two-wheelers up to 350cc 18%, large cars and bikes above 350cc 40%, compensation cess
removed (Autocar India; Business Today; CarDekho; AutocarPro; Upstox; site two-wheeler and GST 2.0 pages) - size definitions differ between
sources, so not stated in detail; TCS 1% on sale of a motor vehicle above INR 10 lakh, on the whole consideration, continues under section
394 of the Income-tax Act 2025 (ClearTax s.394 page; Business Today May 2026; TDSMAN; Taxaj; Income Tax Department TCS rates page) -
sub-section disputed, not stated; notified luxury goods above INR 10 lakh also covered from 22 April 2025 (Business Standard; TaxGuru;
CAclubindia); return form NOT stated. Used vehicles - site used car margin page. 194Q per site page; 44AD per site shop page. No fees,
no prices."""
import advisory_lib as A
from advisory_lib import ul, table, call_box, sources
from build_lib import page, write_page

A.UPDATED = "Last updated: 1 December 2026."
SLUG = "car-and-bike-dealer-tax-india-2026-gst-18-40-percent-cess-removed-tcs-1-percent-vehicle-above-10-lakh-section-394-used-vehicle-margin-194q-income-tax"

P = {
    "tw": "gst-on-two-wheelers-bicycles-india-22-september-2025-bikes-up-to-350cc-18-percent-above-40-percent-ev-5-percent-spare-parts-service-2026.html",
    "gst20": "gst-2-0-new-gst-rates-22-september-2025-5-18-40-percent-cars-cement-medicines-insurance-gym-what-changed-for-businesses-2026.html",
    "used": "gst-on-sale-of-used-car-by-company-registered-person-margin-scheme-18-percent-depreciated-value-notification-8-2018-2026.html",
    "q": "section-194q-tds-purchase-goods-india.html",
    "carsale": "tax-on-sale-of-car-by-individual-india-personal-effects-not-capital-asset-no-capital-gains-vintage-car-business-car-block-of-assets-tcs-2026.html",
    "audit": "form-26-tax-audit-report-income-tax-act-2025-section-63-replaces-form-3ca-3cb-3cd-44ab-rule-47-tax-year-2026-27.html",
    "biz": "business-owner-professional-tax-hub-india-2026-presumptive-44ad-44ada-44ae-books-44aa-tax-audit-form-26-doctors-lawyers-shop-owners.html",
}
def L(k, t):
    return f'<a href="{P[k]}">{t}</a>'

C = ("WhatsApp +91 78018 87130 or email info@bharatquantumprospera.com with your dealership type (new, used, two-wheeler, car), yearly sales, "
     "TCS collected, stock records, bank statements and any notice received. Or book a call directly.")
PAGES = [dict(
    slug=SLUG,
    title="Car and Bike Dealer Tax in India 2026: GST at 18% or 40% With Cess Removed, 1% TCS on Vehicles Above INR 10 Lakh Under Section 394, Used Vehicles and Income Tax",
    em="18% or 40% GST with no cess - and 1% TCS on every vehicle sold above INR 10 lakh.",
    kicker="/ Car dealers, two-wheeler dealers and used vehicle dealers &middot; GST, TCS and income tax &middot; Updated 2026-12-01",
    lead=("<strong>From 22 September 2025, small cars and two-wheelers up to 350cc attract 18% GST, while larger cars and bikes above 350cc attract 40%, and the compensation cess on vehicles was removed. "
          "Dealers must still collect 1% TCS on the whole sale price of any motor vehicle sold above INR 10 lakh, a rule that continues under section 394 of the Income-tax Act, 2025, and notified luxury goods above INR 10 lakh have been covered since 22 April 2025. "
          "Used vehicle dealers can use special valuation rules, and most dealers keep regular books given their turnover.</strong>"),
    sections=[
        ("/ The rules at a glance", "GST, TCS and income tax for vehicle dealers.",
         table(["Topic", "Rule"], [
             ["Small cars", "18% GST from 22 September 2025"],
             ["Two-wheelers up to 350cc", "18% GST"],
             ["Larger cars and bikes above 350cc", "40% GST"],
             ["Compensation cess", "Removed on vehicles"],
             ["TCS on vehicles", "1% of the whole sale price where the vehicle costs above INR 10 lakh"],
             ["New law reference", "Section 394 of the Income-tax Act 2025 from 1 April 2026"],
             ["Luxury goods", "Notified goods above INR 10 lakh also covered since 22 April 2025"],
             ["Used vehicles", "Special margin-based valuation can apply"],
             ["194Q", "Dealers above INR 10 crore turnover deduct 0.1% on purchases above INR 50 lakh from a seller"]])
         + ul("<strong>Two-wheeler rates:</strong> see " + L("tw", "GST on two-wheelers") + ".",
              "<strong>All rate changes:</strong> see " + L("gst20", "GST 2.0 changes") + ".",
              "<strong>Used vehicles:</strong> see " + L("used", "GST on used cars and margin valuation") + ".")),
        ("/ What dealers should do", "Practical points.",
         ul("<strong>Check the vehicle category:</strong> the 18% / 40% split depends on engine and size definitions in the notification.",
            "<strong>Collect TCS correctly:</strong> on the full price above INR 10 lakh, against the buyer PAN, and issue TCS certificates.",
            "<strong>Customers selling old cars:</strong> point them to " + L("carsale", "tax on sale of a personal car") + ".",
            "<strong>194Q on purchases:</strong> large dealers deduct TDS on purchases from manufacturers - see " + L("q", "194Q") + ".",
            "<strong>Books and audit:</strong> turnover usually requires regular books and a tax audit - see " + L("audit", "Form 26 tax audit") + ".",
            "<strong>Stock transition:</strong> keep records of stock and credit around the 22 September 2025 rate change.")
         + call_box("vehicle dealer tax", ["GST rate classification",
                                           "TCS collection and returns",
                                           "Used vehicle valuation",
                                           "Books, audit and income tax return",
                                           "Notice replies"],
                    "Dealership type, sales, TCS records, stock records, notices.")
         + sources("GST rate changes effective 22 September 2025; Income-tax Act, 2025 section 394 and Income-tax Act, 1961 section 206C(1F); notification on luxury goods (22 April 2025); Autocar India, Business Today, CarDekho, AutocarPro, ClearTax, TDSMAN, Taxaj, Business Standard, TaxGuru.")),
    ],
    faqs=[("What is the GST rate on cars in 2026?", "Small cars attract 18% and larger cars 40% from 22 September 2025, with the compensation cess removed."),
          ("What is the GST rate on bikes?", "Two-wheelers up to 350cc attract 18%, and bikes above 350cc attract 40%."),
          ("Is TCS collected on car sales?", "Yes. Dealers collect 1% TCS on the whole price of a motor vehicle sold above INR 10 lakh; it continues under section 394 of the 2025 Act."),
          ("Can the buyer get the TCS back?", "Yes. The buyer claims credit for the TCS in their income tax return."),
          ("Are other luxury goods covered by TCS?", "Notified luxury goods above INR 10 lakh have been covered since 22 April 2025."),
          ("What should I send to start?", "WhatsApp +91 78018 87130 or email info@bharatquantumprospera.com with your dealership details and TCS records. Or book a call directly.")],
    related=[(P["tw"], "GST on two-wheelers"),
             (P["used"], "GST on used cars"),
             (P["q"], "TDS on purchase of goods (194Q)"),
             (P["biz"], "Business owner tax hub")],
    cta_h="Running a car or bike dealership?", cta_b=C,
    keywords="car dealer tax india, gst on cars 2026, gst on bikes 350cc, cess removed cars gst 2.0, tcs on car above 10 lakh, section 394 tcs motor vehicle, 206c 1f tcs car dealer, used car dealer gst, two wheeler dealer gst, vehicle dealer income tax",
    desc="Car and bike dealer tax in India 2026: small cars and bikes up to 350cc 18% GST, larger cars and bikes above 350cc 40%, cess removed from 22 September 2025; 1% TCS on vehicles above INR 10 lakh continues under section 394; luxury goods from 22 April 2025; used vehicle valuation; 194Q; books and audit.",
    howto={"name": "How a vehicle dealer can stay compliant", "description": "Classify, collect, record, file.", "steps": [
        {"name": "Classify", "text": "Apply 18% or 40% GST by vehicle category."},
        {"name": "Collect", "text": "Collect 1% TCS on vehicles above INR 10 lakh."},
        {"name": "Record", "text": "Keep stock, TCS and purchase records."},
        {"name": "File", "text": "File GST returns, TCS returns and the income tax return."}]})]

for p in PAGES:
    html = page(slug=p["slug"], title=p["title"], description=p["desc"], keywords=p["keywords"], hero_kicker=p["kicker"],
                hero_title_html=f'{p["title"]}, <em>{p["em"]}</em>', hero_lead=p["lead"], sections=p["sections"], faqs=p["faqs"],
                related=[(h, "Related", t) for h, t in p["related"]], cta_headline=p["cta_h"], cta_body=p["cta_b"], howto=p["howto"])
    write_page(p["slug"], html)
print("Batch VP complete")
