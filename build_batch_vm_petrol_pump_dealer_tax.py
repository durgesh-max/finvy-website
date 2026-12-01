# -*- coding: utf-8 -*-
"""Batch VM (1 Dec 2026): Petrol pump dealers - income tax and GST. Verified: petrol and diesel outside GST until the GST Council recommends
(CGST Act section 9(2); site petrol GST page); no input tax credit on fuel (site page); aggregate turnover includes exempt supplies and
exempt supply includes non-taxable supply (CGST Act sections 2(6), 2(47) - statute) - so fuel sales count when judging the registration
threshold for taxable items such as lubricants; persons supplying only exempt / non-taxable goods not liable to register (section 23).
Lubricant GST rate NOT stated. Income tax: dealer margin is business income; 44AD excludes agency business and commission / brokerage
(statute; Income Tax Department 44AD page) - eligibility depends on the dealership agreement; Tax Garden AY 2026-27 guide: most pumps keep
regular books, tax audit where applicable, ITR-3 / ITR-5 - attributed; 194Q TDS on fuel purchases by dealers above INR 10 crore turnover
(statute; Tax Garden; site 194Q page); tax audit report Form 26 under section 63 of the Income-tax Act 2025 (site page); INR 2 lakh cash
receipt bar (site). Audit threshold NOT stated. No fees."""
import advisory_lib as A
from advisory_lib import ul, table, call_box, sources
from build_lib import page, write_page

A.UPDATED = "Last updated: 1 December 2026."
SLUG = "petrol-pump-dealer-tax-india-2026-income-tax-44ad-agency-exclusion-books-tax-audit-194q-tds-fuel-purchases-petrol-diesel-outside-gst-lubricants-registration"

P = {
    "pgst": "gst-on-petrol-diesel-alcohol-india-outside-gst-section-9-2-article-366-12a-atf-natural-gas-no-itc-fuel-bars-restaurants-2026.html",
    "q": "section-194q-tds-purchase-goods-india.html",
    "audit": "form-26-tax-audit-report-income-tax-act-2025-section-63-replaces-form-3ca-3cb-3cd-44ab-rule-47-tax-year-2026-27.html",
    "books": "books-of-accounts-for-sole-proprietorship-india-section-44aa-limits-2-5-lakh-25-lakh-specified-profession-rule-6f-retention-penalty-271a-2026.html",
    "shop": "income-tax-for-shop-owners-small-traders-india-section-44ad-8-percent-6-percent-digital-3-crore-limit-itr-4-upi-notice-gst-2026.html",
    "gsthub": "gst-hub-small-business-india-2026-registration-composition-1-5-crore-rates-returns-gstr-1-3b-itc-17-5-e-invoice-cancellation-notices.html",
    "biz": "business-owner-professional-tax-hub-india-2026-presumptive-44ad-44ada-44ae-books-44aa-tax-audit-form-26-doctors-lawyers-shop-owners.html",
}
def L(k, t):
    return f'<a href="{P[k]}">{t}</a>'

C = ("WhatsApp +91 78018 87130 or email info@bharatquantumprospera.com with your dealership agreement, yearly fuel and lubricant sales, "
     "oil company statements, bank statements, Form 26AS / AIS and any notice received. Or book a call directly.")
PAGES = [dict(
    slug=SLUG,
    title="Petrol Pump Dealer Tax in India 2026: Income Tax on Dealer Margin, Why 44AD May Not Apply, Books and Tax Audit, 194Q TDS on Fuel Purchases, and GST on Lubricants",
    em="fuel is outside GST, but the pump is not outside tax.",
    kicker="/ Petrol pump and fuel station dealers &middot; Income tax and GST &middot; Updated 2026-12-01",
    lead=("<strong>A petrol pump dealer's margin on fuel is business income. Presumptive section 44AD does not cover agency business or commission income, so whether it can be used depends on the dealership agreement with the oil company, and many dealers keep regular books with a tax audit where applicable. "
          "Dealers with turnover above INR 10 crore deduct 0.1% TDS under section 194Q on fuel purchases above INR 50 lakh from the oil company. "
          "Petrol and diesel are outside GST and carry no input tax credit, but lubricants and other items sold at the pump are taxable - and because fuel sales count in aggregate turnover, most pumps selling such items need GST registration.</strong>"),
    sections=[
        ("/ The rules at a glance", "Income tax and GST for fuel stations.",
         table(["Topic", "Position"], [
             ["Dealer margin", "Business income"],
             ["44AD", "Excludes agency business and commission - depends on the dealership agreement"],
             ["Books and audit", "Many dealers keep regular books; tax audit report is Form 26 from tax year 2026-27"],
             ["194Q TDS", "Dealers above INR 10 crore turnover deduct 0.1% on purchases above INR 50 lakh from a seller"],
             ["Petrol and diesel", "Outside GST until the GST Council recommends - no input tax credit"],
             ["Lubricants and shop items", "Taxable under GST - check the rate for each item"],
             ["GST registration", "Aggregate turnover includes exempt and non-taxable supplies, so fuel sales count towards the threshold"],
             ["Only fuel, nothing else", "Persons supplying only non-taxable goods are not liable to register (section 23)"],
             ["Cash", "Receiving INR 2 lakh or more in cash from one person in a day is barred"]])
         + ul("<strong>Fuel and GST:</strong> see " + L("pgst", "GST on petrol and diesel") + ".",
              "<strong>194Q details:</strong> see " + L("q", "TDS on purchase of goods") + ".",
              "<strong>Tax audit:</strong> see " + L("audit", "Form 26 tax audit report") + ".")),
        ("/ What dealers should do", "Practical points.",
         ul("<strong>Read your dealership agreement:</strong> it decides whether income is trading margin or agency commission.",
            "<strong>Keep books:</strong> daily sales, tank stock, density and purchase records - see " + L("books", "books of accounts") + ".",
            "<strong>Reconcile TDS:</strong> match 194Q deductions and oil company statements with Form 26AS / AIS.",
            "<strong>Separate GST items:</strong> bill lubricants and shop items with GST; keep fuel sales separate.",
            "<strong>Common costs:</strong> credit on common inputs may need reversal because fuel is not taxed under GST.",
            "<strong>Cash handling:</strong> deposit cash promptly and keep shift-wise records to answer bank and tax queries.")
         + call_box("petrol pump tax", ["Dealership income review",
                                        "Books and tax audit",
                                        "194Q TDS compliance",
                                        "GST registration and returns",
                                        "Notice replies"],
                    "Dealership agreement, sales and stock records, oil company statements, notices.")
         + sources("CGST Act 2017 sections 2(6), 2(47), 9(2), 23; Income-tax Act, 1961 sections 44AD, 44AB, 194Q and Income-tax Act, 2025; Income Tax Department guidance on 44AD; Tax Garden AY 2026-27 guide for petrol pump owners.")),
    ],
    faqs=[("Is petrol pump dealer income taxable as business income?", "Yes. The dealer margin on fuel and other sales is business income."),
          ("Can a petrol pump dealer use section 44AD?", "44AD does not cover agency business or commission income, so it depends on the dealership agreement; many dealers keep regular books."),
          ("Do petrol pump dealers deduct TDS on fuel purchases?", "Dealers with turnover above INR 10 crore deduct 0.1% under section 194Q on purchases above INR 50 lakh from the oil company."),
          ("Is GST charged on petrol and diesel?", "No. Petrol and diesel are outside GST until the GST Council recommends otherwise, and no input tax credit is available on them."),
          ("Does a petrol pump need GST registration?", "If it sells taxable items like lubricants, usually yes - fuel sales count in aggregate turnover for the threshold."),
          ("What should I send to start?", "WhatsApp +91 78018 87130 or email info@bharatquantumprospera.com with your dealership agreement and sales records. Or book a call directly.")],
    related=[(P["pgst"], "GST on petrol and diesel"),
             (P["q"], "TDS on purchase of goods (194Q)"),
             (P["audit"], "Form 26 tax audit report"),
             (P["biz"], "Business owner tax hub")],
    cta_h="Running a petrol pump?", cta_b=C,
    keywords="petrol pump dealer income tax, petrol pump 44ad, fuel station tax india, petrol pump tax audit, 194q petrol pump, petrol pump gst registration, gst on lubricants petrol pump, petrol diesel outside gst, petrol pump dealer margin income, petrol pump itr",
    desc="Petrol pump dealer tax in India 2026: dealer margin is business income; 44AD excludes agency business so depends on the agreement; books and tax audit (Form 26); 194Q TDS on fuel purchases; petrol and diesel outside GST with no credit; lubricants taxable and fuel sales count towards registration threshold.",
    howto={"name": "How a petrol pump dealer can stay compliant", "description": "Review, record, reconcile, file.", "steps": [
        {"name": "Review", "text": "Check the dealership agreement for trading vs agency."},
        {"name": "Record", "text": "Keep daily sales, stock and purchase books."},
        {"name": "Reconcile", "text": "Match 194Q TDS and oil company statements with AIS."},
        {"name": "File", "text": "File GST returns for taxable items and the income tax return with audit if needed."}]})]

for p in PAGES:
    html = page(slug=p["slug"], title=p["title"], description=p["desc"], keywords=p["keywords"], hero_kicker=p["kicker"],
                hero_title_html=f'{p["title"]}, <em>{p["em"]}</em>', hero_lead=p["lead"], sections=p["sections"], faqs=p["faqs"],
                related=[(h, "Related", t) for h, t in p["related"]], cta_headline=p["cta_h"], cta_body=p["cta_b"], howto=p["howto"])
    write_page(p["slug"], html)
print("Batch VM complete")
