# -*- coding: utf-8 -*-
"""Batch QD (30 Nov 2026): Income tax on commercial property rent and lease premium in India - rent from a commercial property owned by
the taxpayer is generally income from house property (annual value less municipal taxes, 30% standard deduction, interest on borrowed
capital) even when let to a business; but where letting is the taxpayer's business itself (for example a company whose main object is
leasing property), rent is business income (Supreme Court in Chennai Properties and Investments, 2015, and Rayala Corporation, 2016);
property used for the owner's own business is outside house property; composite lettings with substantial services can be business
income; lease premium / salami for a long lease that transfers substantial rights is generally a capital receipt taxed as capital
gains in the lessor's hands, while premium linked to short tenancy or rent substitute is revenue - facts decide; for the lessee, the
premium is generally capital, and leasehold land is not depreciable; TDS on rent: payers other than individuals / HUFs deduct under the
rent TDS provision (old section 194-I) where rent exceeds 50,000 per month or part of a month from 1 April 2025 (10% on land and building,
2% on plant and machinery as published), and individuals / HUFs not covered by audit deduct under old section 194-IB above the same
monthly limit; GST at 18% on commercial rent where the landlord is registered, and reverse charge for registered tenants of residential
property (site GST on rent page); Income-tax Act, 2025 from 1 April 2026 - provisions continue under new section numbers.
Demand: sweep ac322 (30 Nov 2026), all 7 markets: 'rental income from commercial property taxable under which head (in india)', 'gst on
rental income from commercial property', 'tax relief on lease premium', 'tax on lease extension premium' (coverage 0.50). Site has a
general house property page and GST on rent page, but no commercial rent / lease premium income tax page. Landlords, companies and HNIs
hire CAs. User steer 26 Nov 2026.
Facts (verified by web search 30 Nov 2026 - Finance Act 2025 TDS threshold via Taxmann, StudyCafe, CAclubindia, Upstox, IndiaFilings,
Bajaj Finserv, Motilal Oswal; Supreme Court case names from settled case law). Rates 10% / 2% as published in TDS charts; GST registration
threshold not quoted; no prices or fees, no portal menu paths. advisory_lib.contact() is not used."""
import advisory_lib as A
from advisory_lib import ul, table, call_box, sources
from build_lib import page, write_page

A.UPDATED = "Last updated: 30 November 2026."
SLUG = "income-tax-on-commercial-property-rent-india-house-property-or-business-income-chennai-properties-lease-premium-capital-receipt-tds-194i-2026"

C = ("WhatsApp +91 78018 87130 or email info@bharatquantumprospera.com with who owns the property (individual, firm or company and its "
     "main business), the lease agreement (term, rent, premium or deposit, services provided), municipal taxes, any loan on the "
     "property, the tenant's TDS and your GST status. Or book a call directly.")
PAGES = [dict(
    slug=SLUG,
    title="Income Tax on Commercial Property Rent in India (2026): House Property or Business Income, Lease Premium as Capital Receipt, TDS on Rent and GST",
    em="usually house property - unless leasing is your business.",
    kicker="/ Landlords of shops, offices and warehouses; companies and HNIs &middot; Property income &middot; Updated 2026-11-30",
    lead=("<strong>Rent from a commercial property you own is generally income from house property - with the 30% standard deduction, municipal taxes and loan interest - even if the tenant is a business. "
          "Where leasing property is itself your business, as for a company whose main object is letting, the Supreme Court has held rent to be business income. "
          "A premium for a long lease that transfers substantial rights is generally a capital receipt, taxed as capital gains; tenants deduct TDS on rent above 50,000 a month from 1 April 2025.</strong>"),
    sections=[
        ("/ How commercial rent and premium are taxed", "Head of income and receipts.",
         table(["Situation", "Tax position"], [
             ["Commercial property let out by an owner", "Income from house property: annual value less municipal taxes, 30% standard deduction, interest"],
             ["Letting is the owner's business (e.g. company's main object)", "Business income (Supreme Court: Chennai Properties, 2015; Rayala Corporation, 2016)"],
             ["Property used for the owner's own business", "Not house property income"],
             ["Letting with substantial services (business centre, managed space)", "May be business income - depends on facts"],
             ["Premium for a long lease transferring substantial rights", "Generally capital receipt - capital gains for the lessor"],
             ["Premium that substitutes rent or for short tenancy", "Generally revenue income"]])
         + ul("<strong>TDS on rent:</strong> payers other than individuals / HUFs deduct where rent exceeds 50,000 per month or part of a month (from 1 April 2025) - 10% on land and building, 2% on plant and machinery as published; individuals / HUFs outside audit deduct under a separate provision above the same monthly limit.",
              "<strong>Law in force:</strong> from 1 April 2026 the Income-tax Act, 2025 applies; these provisions continue under new section numbers.")),
        ("/ Practical points", "For landlords and tenants.",
         ul("<strong>Check the head first:</strong> the head of income changes deductions - house property gives a flat 30%, business income allows actual expenses and depreciation.",
            "<strong>Lease drafting:</strong> describe premium, deposit, rent and services clearly; refundable deposits are not income, non-refundable ones may be.",
            "<strong>Tenant's side:</strong> rent is a business expense; lease premium is generally capital, and leasehold land is not depreciable.",
            "<strong>GST:</strong> commercial rent carries 18% GST where the landlord is registered; residential rent to a registered tenant is under reverse charge - see the GST on rent page.",
            "<strong>Match TDS:</strong> reconcile tenant TDS in Form 26AS / AIS with rent booked, including GST treatment.",
            "<strong>NRI landlords:</strong> higher TDS and repatriation rules apply - see the NRI rental income page.")
         + call_box("Commercial rent tax help", ["Head of income review",
                                                 "Lease premium and deposit treatment",
                                                 "TDS and AIS reconciliation",
                                                 "GST registration and invoicing",
                                                 "Lease drafting support with advocates"],
                    "Owner and business, lease terms, municipal taxes, loan, TDS, GST.")
         + sources("Income-tax Act, 1961 and Income-tax Act, 2025; Finance Act 2025 (TDS on rent threshold); Supreme Court in Chennai Properties and Investments Ltd (2015) and Rayala Corporation (2016); Taxmann, StudyCafe, CAclubindia, Upstox, IndiaFilings, Bajaj Finserv and Motilal Oswal notes; site house property, GST on rent and NRI rental income pages.")),
    ],
    faqs=[("Rental income from commercial property is taxable under which head?", "Generally income from house property, even if let to a business. Where letting property is the owner's business itself, rent is business income, as held by the Supreme Court in Chennai Properties and Rayala Corporation."),
          ("Is the 30% standard deduction available on commercial rent?", "Yes, when the rent is taxed as income from house property: annual value less municipal taxes, then the 30% standard deduction and interest on borrowed capital."),
          ("Is lease premium taxable?", "A premium for a long lease that transfers substantial rights is generally a capital receipt taxed as capital gains. A premium that substitutes rent or is tied to a short tenancy is generally revenue income."),
          ("What is the TDS limit on rent from 1 April 2025?", "TDS applies where rent exceeds 50,000 per month or part of a month - 10% on land and building and 2% on plant and machinery, as published."),
          ("Is GST payable on commercial rent?", "Yes, at 18% where the landlord is registered. Residential rent to a registered tenant is under reverse charge."),
          ("What should I send to start?", "WhatsApp +91 78018 87130 or email info@bharatquantumprospera.com with owner type and business, lease terms, municipal taxes, loan, TDS and GST status. Or book a call directly.")],
    related=[("income-from-house-property-calculation-deductions-30-percent-home-loan-interest-new-regime-2026.html", "Income from house property"),
             ("gst-on-rent-residential-commercial-property-reverse-charge-18-percent-registered-tenant-landlord-2026.html", "GST on rent"),
             ("nri-rental-income-india-tenant-tds-31-2-percent-tan-form-144-2026.html", "NRI rental income and TDS"),
             ("capital-gain-on-sale-of-land-and-building-together-factory-india-section-50-depreciable-short-term-land-long-term-50c-54ec-54g-2026.html", "Capital gain on land and building")],
    cta_h="Letting a shop, office or warehouse?", cta_b=C,
    keywords="rental income from commercial property taxable under which head, commercial property rent income tax india, house property or business income rent, chennai properties case, lease premium taxable, lease premium capital receipt, tds on rent 50000 per month, 194i tds rent, gst on commercial rent, salami tax",
    desc="Income tax on commercial property rent: generally house property income with 30% standard deduction; business income where letting is the business (Chennai Properties, Rayala Corporation); long-lease premium generally capital; TDS on rent above 50,000 a month from 1 April 2025; GST 18%.",
    howto={"name": "How to handle tax on commercial rent", "description": "Head, receipts, TDS, GST.", "steps": [
        {"name": "Decide the head of income", "text": "House property, or business income where letting is the business."},
        {"name": "Classify receipts", "text": "Rent, deposit and premium - capital or revenue on the facts."},
        {"name": "Match TDS", "text": "Reconcile tenant TDS above 50,000 a month with rent booked."},
        {"name": "Handle GST", "text": "Charge 18% on commercial rent if registered; check reverse charge cases."}]})]

for p in PAGES:
    html = page(slug=p["slug"], title=p["title"], description=p["desc"], keywords=p["keywords"], hero_kicker=p["kicker"],
                hero_title_html=f'{p["title"]}, <em>{p["em"]}</em>', hero_lead=p["lead"], sections=p["sections"], faqs=p["faqs"],
                related=[(h, "Related", t) for h, t in p["related"]], cta_headline=p["cta_h"], cta_body=p["cta_b"], howto=p["howto"])
    write_page(p["slug"], html)
print("Batch QD complete")
