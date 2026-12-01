# -*- coding: utf-8 -*-
"""Batch UR (1 Dec 2026): Airbnb / homestay host tax in India - income tax and GST. Verified from 2+ sources: Airbnb remits GST collected from
guests for hosts not registered under GST, accommodation via platforms falls under section 9(5) of the CGST Act (Airbnb India help article
1991 / 2286; casahuja practitioner guide; calcguru homestay guide); GST rate for accommodation up to INR 7,500 per unit per day 5% without
ITC, above 18% from 22 September 2025 (casahuja; Airbnb Thai-language help page; site GST hotel page) - older Airbnb page showing 12% treated
as outdated; Airbnb income appears in AIS and TDS at 0.1% of gross receipts by the platform (old 194-O, per site e-commerce TDS pages and
casahuja); classification - income from letting may be house property, while running rentals like a business with services can be business
income (housing.com; casahuja) - attributed, depends on facts; state homestay schemes commonly cap rooms with owner residing (calcguru) -
stated generally. No fees; no amounts beyond tax rates and thresholds as reported."""
import advisory_lib as A
from advisory_lib import ul, table, call_box, sources
from build_lib import page, write_page

A.UPDATED = "Last updated: 1 December 2026."
SLUG = "airbnb-homestay-host-tax-india-2026-house-property-or-business-income-gst-section-9-5-airbnb-pays-5-percent-7500-tds-0-1-percent-ais"

P = {
    "hotel": "gst-on-hotel-rooms-and-restaurants-india-7500-tariff-5-percent-18-percent-specified-premises-itc-gst-2-0-22-september-2025.html",
    "eco": "ecommerce-seller-tax-tds-194o-0-1-percent-gst-tcs-section-52-0-5-percent-gstr-8-claim-credit-2026.html",
    "hp": "income-from-house-property-calculation-deductions-30-percent-home-loan-interest-new-regime-2026.html",
    "gstr": "gst-on-rent-residential-commercial-property-reverse-charge-18-percent-registered-tenant-landlord-2026.html",
    "biz": "business-owner-professional-tax-hub-india-2026-presumptive-44ad-44ada-44ae-books-44aa-tax-audit-form-26-doctors-lawyers-shop-owners.html",
    "ais": "form-26as-vs-ais-vs-tis-india-2026.html",
}
def L(k, t):
    return f'<a href="{P[k]}">{t}</a>'

C = ("WhatsApp +91 78018 87130 or email info@bharatquantumprospera.com with your platform payout statements, AIS, property details and "
     "the services you provide to guests. Or book a call directly.")
PAGES = [dict(
    slug=SLUG,
    title="Airbnb and Homestay Host Tax in India (2026): House Property or Business Income, GST Paid by Airbnb under Section 9(5), 5% up to INR 7,500 a Night and 0.1% TDS in AIS",
    em="the platform may pay your GST - but the income is still yours to report.",
    kicker="/ Airbnb hosts, homestay owners and short-stay landlords &middot; Income tax and GST &middot; Updated 2026-12-01",
    lead=("<strong>Income from hosting guests on Airbnb or similar platforms is taxable in India and shows up in your AIS, with 0.1% TDS deducted by the platform on gross receipts. "
          "Whether it is house property or business income depends on how you run it - simple letting points to house property, while a service-heavy, multi-property operation points to business income. "
          "For GST, platforms pay the tax on bookings for hosts who are not registered, under section 9(5); accommodation up to INR 7,500 a night is reported at 5% without input tax credit.</strong>"),
    sections=[
        ("/ The rules at a glance", "Income tax and GST.",
         table(["Point", "Position (as reported)"], [
             ["Income reporting", "Taxable; platform receipts appear in AIS"],
             ["TDS by platform", "0.1% of gross receipts (old section 194-O)"],
             ["Income head", "House property for simple letting; business income where run like a business with services"],
             ["GST - unregistered host", "Platform pays GST on bookings under section 9(5)"],
             ["GST rate", "5% without ITC up to INR 7,500 per night; 18% above (from 22 September 2025)"],
             ["Registered host", "Own GST compliance - see " + L("hotel", "GST on hotel rooms")]])
         + ul("<strong>Older figures:</strong> some platform pages still show 12% for the lower band - the rate changed in September 2025.",
              "<strong>TDS credit:</strong> claim the platform's TDS in your return - see " + L("eco", "e-commerce TDS") + ".",
              "<strong>State rules:</strong> homestay schemes often limit rooms and require the owner to live on the property.")),
        ("/ Getting it right", "Practical points.",
         ul("<strong>Decide the head:</strong> services, scale and intent decide house property versus business - see " + L("hp", "house property tax") + ".",
            "<strong>Business route:</strong> expenses, books and presumptive options - see the " + L("biz", "business owner tax hub") + ".",
            "<strong>Long-term tenants:</strong> regular residential letting follows different GST rules - see " + L("gstr", "GST on rent") + ".",
            "<strong>Match AIS:</strong> reconcile payouts with AIS before filing - see " + L("ais", "26AS vs AIS") + ".",
            "<strong>Direct bookings:</strong> bookings outside the platform are not covered by its GST payment.",
            "<strong>Keep records:</strong> payout statements, guest invoices, expenses and registrations.")
         + call_box("Airbnb and homestay tax", ["Income head decision",
                                                "AIS and TDS reconciliation",
                                                "GST position review",
                                                "Expense and depreciation claims",
                                                "Return filing"],
                    "Payout statements, AIS, property and service details.")
         + sources("Income-tax Act, 2025 and old section 194-O (as on site pages); CGST Act section 9(5); GST rate changes from 22 September 2025 (site GST hotel page); Airbnb India host help articles; casahuja, calcguru, housing.com.")),
    ],
    faqs=[("Is Airbnb income taxable in India?", "Yes. It is taxable and appears in your AIS; the platform deducts 0.1% TDS on gross receipts."),
          ("Is Airbnb income house property or business income?", "Simple letting points to house property; a service-heavy or multi-property operation points to business income."),
          ("Do Airbnb hosts need GST registration?", "Hosts not otherwise liable to register can rely on the platform paying GST on bookings under section 9(5)."),
          ("What is the GST rate on Airbnb stays?", "5% without ITC for accommodation up to INR 7,500 a night, 18% above, from 22 September 2025."),
          ("Does the platform pay GST on direct bookings?", "No. Bookings outside the platform are outside its GST payment."),
          ("What should I send to start?", "WhatsApp +91 78018 87130 or email info@bharatquantumprospera.com with payout statements and AIS. Or book a call directly.")],
    related=[(P["hotel"], "GST on hotel rooms"),
             (P["eco"], "E-commerce TDS and TCS"),
             (P["hp"], "House property income"),
             (P["biz"], "Business owner tax hub")],
    cta_h="Hosting guests on Airbnb?", cta_b=C,
    keywords="airbnb income tax india, airbnb host tax india 2026, homestay income tax, airbnb gst india, section 9(5) airbnb gst, airbnb tds 0.1 percent, homestay gst 5 percent 7500, airbnb house property or business income, short term rental tax india, airbnb ais income",
    desc="Airbnb and homestay host tax in India: income taxable and in AIS with 0.1% platform TDS; house property or business income depending on services and scale; platform pays GST for unregistered hosts under section 9(5); 5% without ITC up to INR 7,500 a night.",
    howto={"name": "How to handle tax as an Airbnb host", "description": "Classify, reconcile, check GST, file.", "steps": [
        {"name": "Classify", "text": "House property or business income based on services and scale."},
        {"name": "Reconcile", "text": "Match payouts and TDS with AIS."},
        {"name": "Check GST", "text": "Platform pays for unregistered hosts; direct bookings need review."},
        {"name": "File", "text": "Report income and claim TDS in your return."}]})]

for p in PAGES:
    html = page(slug=p["slug"], title=p["title"], description=p["desc"], keywords=p["keywords"], hero_kicker=p["kicker"],
                hero_title_html=f'{p["title"]}, <em>{p["em"]}</em>', hero_lead=p["lead"], sections=p["sections"], faqs=p["faqs"],
                related=[(h, "Related", t) for h, t in p["related"]], cta_headline=p["cta_h"], cta_body=p["cta_b"], howto=p["howto"])
    write_page(p["slug"], html)
print("Batch UR complete")
