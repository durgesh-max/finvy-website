# -*- coding: utf-8 -*-
"""Batch VJ (1 Dec 2026): Medical store / pharmacy owner - drug licence, GST and income tax. Verified: retail drug licence under the Drugs
and Cosmetics Rules, 1945 - Form 20 (allopathic drugs other than Schedules C, C(1) and X), Form 21 (Schedule C and C(1) drugs), Form 20-F
(Schedule X) (Delhi Drugs Control Department procedure; Meghalaya Form 21; Telangana DCA checklist; Nagaland EoDB checklist); registered
pharmacist required as technical person for retail sale (Delhi checklist; Telangana checklist). Premises area - state-specific, no figure.
GST: most medicines 5% after 22 September 2025, specified life-saving drugs nil (site pharma GST page; site GST 2.0 page); composition
scheme limit INR 1.5 crore with rates 1% / 5% / 6% (site composition page); goods registration threshold INR 40 lakh in most states (site
UPI notice page). Income tax: 44AD per site shop page (6% / 8%; INR 2 crore / INR 3 crore; cash receipt bar INR 2 lakh), now under new
section numbers in the Income-tax Act, 2025. No fees."""
import advisory_lib as A
from advisory_lib import ul, table, call_box, sources
from build_lib import page, write_page

A.UPDATED = "Last updated: 1 December 2026."
SLUG = "medical-store-pharmacy-owner-tax-india-2026-drug-licence-form-20-21-registered-pharmacist-gst-5-percent-medicines-composition-44ad-income-tax"

P = {
    "pgst": "gst-on-pharma-products-india-medicines-5-percent-life-saving-drugs-nil-api-18-percent-inverted-duty-refund-pharmacy-hospital-2026.html",
    "comp": "gst-composition-scheme-turnover-limit-1-5-crore-rates-service-providers-6-percent-rules-2026.html",
    "shop": "income-tax-for-shop-owners-small-traders-india-section-44ad-8-percent-6-percent-digital-3-crore-limit-itr-4-upi-notice-gst-2026.html",
    "doc": "income-tax-for-doctors-india-2026-section-44ada-presumptive-50-percent-75-lakh-tax-audit-books-44aa-consultant-tds-salaried-doctor-itr.html",
    "gst20": "gst-2-0-new-gst-rates-22-september-2025-5-18-40-percent-cars-cement-medicines-insurance-gym-what-changed-for-businesses-2026.html",
    "prop": "sole-proprietorship-registration-india-documents-gst-udyam-shop-licence-online-2026.html",
    "upi": "gst-notice-for-upi-transactions-small-traders-bank-receipts-registration-threshold-exempt-goods-how-to-reply-2026.html",
    "gsthub": "gst-hub-small-business-india-2026-registration-composition-1-5-crore-rates-returns-gstr-1-3b-itc-17-5-e-invoice-cancellation-notices.html",
}
def L(k, t):
    return f'<a href="{P[k]}">{t}</a>'

C = ("WhatsApp +91 78018 87130 or email info@bharatquantumprospera.com with your drug licence status, yearly sales estimate, purchase bills, "
     "bank or UPI statements and any notice received. Or book a call directly.")
PAGES = [dict(
    slug=SLUG,
    title="Medical Store and Pharmacy Owner Tax in India 2026: Drug Licence (Form 20 / 21), Registered Pharmacist, GST on Medicines at 5%, Composition Scheme and Presumptive Income Tax",
    em="licence first, then GST at 5% on most medicines and presumptive income tax.",
    kicker="/ Medical store, chemist and pharmacy owners &middot; Drug licence, GST and income tax &middot; Updated 2026-12-01",
    lead=("<strong>Opening a medical store in India needs a retail drug licence from the state drug controller under the Drugs and Cosmetics Rules, 1945 - Form 20 for most allopathic drugs, Form 21 for Schedule C and C(1) drugs and Form 20-F for Schedule X drugs - with a registered pharmacist as the technical person. "
          "Most medicines attract 5% GST after 22 September 2025, with specified life-saving drugs at nil; small pharmacies can consider the composition scheme up to INR 1.5 crore turnover. "
          "For income tax, a medical store is a trading business and can use presumptive section 44AD (6% of digital and 8% of cash receipts as profit), now under new section numbers in the Income-tax Act, 2025.</strong>"),
    sections=[
        ("/ The rules at a glance", "Licence, GST and income tax.",
         table(["Topic", "Rule for a medical store"], [
             ["Form 20", "Retail sale of allopathic drugs other than Schedules C, C(1) and X"],
             ["Form 21", "Retail sale of Schedule C and C(1) drugs"],
             ["Form 20-F", "Retail sale of Schedule X drugs"],
             ["Pharmacist", "Registered pharmacist required as the technical person"],
             ["Premises", "States set minimum area and storage conditions - check your state"],
             ["GST on medicines", "Most medicines 5% after 22 September 2025; specified life-saving drugs nil"],
             ["GST registration", "Sales of goods above INR 40 lakh a year in most states"],
             ["Composition", "Turnover up to INR 1.5 crore; no input tax credit"],
             ["Income tax", "44AD: 6% digital / 8% cash receipts; limit INR 2 crore, or INR 3 crore if cash is within 5%"]])
         + ul("<strong>Medicine rates:</strong> see " + L("pgst", "GST on pharma products") + " and " + L("gst20", "GST 2.0 changes") + ".",
              "<strong>Composition or regular:</strong> compare in " + L("comp", "the composition scheme guide") + ".",
              "<strong>Clinic with a pharmacy:</strong> doctors running a store - see " + L("doc", "income tax for doctors") + ".")),
        ("/ What pharmacy owners should do", "Practical points.",
         ul("<strong>Set up the business:</strong> see " + L("prop", "proprietorship registration") + " for GST, Udyam and shop licence.",
            "<strong>Keep stock and purchase records:</strong> batch-wise purchase bills support both drug law and tax records.",
            "<strong>Choose GST scheme carefully:</strong> regular registration allows credit; composition is simpler but has no credit.",
            "<strong>Income tax:</strong> presumptive tax avoids full books - see " + L("shop", "presumptive tax for shops") + ".",
            "<strong>UPI and card receipts:</strong> reconcile with GST and income tax returns - see " + L("upi", "notices on UPI receipts") + ".",
            "<strong>Cash:</strong> receiving INR 2 lakh or more in cash from one person in a day is barred.")
         + call_box("pharmacy tax and compliance", ["Business and GST registration",
                                                    "Composition vs regular review",
                                                    "GST returns",
                                                    "Presumptive income tax return",
                                                    "Notice replies"],
                    "Licence status, sales estimate, purchase bills, bank or UPI statements, notices.")
         + sources("Drugs and Cosmetics Act, 1940 and Rules, 1945 (retail licences); Delhi Drugs Control Department, Telangana DCA, Meghalaya and Nagaland drug licence procedures; GST rate changes effective 22 September 2025; Income-tax Act, 1961 and Income-tax Act, 2025 (presumptive taxation).")),
    ],
    faqs=[("Which drug licence is needed to open a medical store?", "A retail licence from the state drug controller - Form 20 for most allopathic drugs, Form 21 for Schedule C and C(1) drugs, and Form 20-F for Schedule X drugs."),
          ("Is a registered pharmacist mandatory for a medical store?", "Yes. State procedures require a registered pharmacist as the technical person for retail sale of drugs."),
          ("What is the GST rate on medicines in 2026?", "Most medicines attract 5% GST after 22 September 2025; specified life-saving drugs are nil."),
          ("Can a medical store opt for the composition scheme?", "Yes, if turnover is within INR 1.5 crore and other conditions are met; no input tax credit is available."),
          ("Can a pharmacy owner use presumptive income tax?", "Yes. A medical store is a trading business and can use 44AD, within the turnover limit."),
          ("What should I send to start?", "WhatsApp +91 78018 87130 or email info@bharatquantumprospera.com with your sales estimate and purchase bills. Or book a call directly.")],
    related=[(P["pgst"], "GST on pharma products"),
             (P["comp"], "GST composition scheme"),
             (P["shop"], "Presumptive tax for shops"),
             (P["gsthub"], "GST hub for small businesses")],
    cta_h="Running or opening a medical store?", cta_b=C,
    keywords="medical store income tax, pharmacy owner tax india, chemist shop gst, drug licence form 20 21, retail drug licence india, registered pharmacist medical store, gst on medicines 5 percent, medical store composition scheme, medical store 44ad, how to open medical store india",
    desc="Medical store and pharmacy owner tax in India 2026: retail drug licence Form 20 / 21 / 20-F with a registered pharmacist; most medicines 5% GST after 22 September 2025, life-saving drugs nil; composition up to INR 1.5 crore; presumptive income tax 6% / 8% under 44AD.",
    howto={"name": "How to set up and run a medical store compliantly", "description": "License, register, record, file.", "steps": [
        {"name": "License", "text": "Get the retail drug licence with a registered pharmacist."},
        {"name": "Register", "text": "Register for GST and pick composition or regular."},
        {"name": "Record", "text": "Keep batch-wise purchase and sales records."},
        {"name": "File", "text": "File GST returns and the income tax return."}]})]

for p in PAGES:
    html = page(slug=p["slug"], title=p["title"], description=p["desc"], keywords=p["keywords"], hero_kicker=p["kicker"],
                hero_title_html=f'{p["title"]}, <em>{p["em"]}</em>', hero_lead=p["lead"], sections=p["sections"], faqs=p["faqs"],
                related=[(h, "Related", t) for h, t in p["related"]], cta_headline=p["cta_h"], cta_body=p["cta_b"], howto=p["howto"])
    write_page(p["slug"], html)
print("Batch VJ complete")
