# -*- coding: utf-8 -*-
"""Batch VK (1 Dec 2026): Hardware and building material store owners - GST and income tax. Verified: cement 28% to 18% from 22 September
2025 (PIB factsheet; Business Standard; Taxscan; site GST 2.0 page); paints and varnishes 18% (taxclue guide; JK Cement guide) - stated;
bricks and PVC pipes - sources conflict - rates NOT stated, attributed as varying; TCS under section 206C(1H) on sale of goods not
applicable from 1 April 2025, section 194Q TDS applies instead (Income Tax Department TDS on purchase of goods page and tutorial;
TaxGuru FAQs; CAclubindia); 194Q - buyers with turnover above INR 10 crore deduct 0.1% on purchases above INR 50 lakh from a seller
(Income Tax Department page; site 194Q page). E-way bill page on site. Composition INR 1.5 crore (site). 44AD per site shop page.
Cash receipt bar INR 2 lakh (site). No fees, no prices."""
import advisory_lib as A
from advisory_lib import ul, table, call_box, sources
from build_lib import page, write_page

A.UPDATED = "Last updated: 1 December 2026."
SLUG = "hardware-building-material-store-tax-india-2026-gst-cement-18-percent-paints-tcs-206c-1h-removed-194q-tds-e-way-bill-composition-44ad"

P = {
    "gst20": "gst-2-0-new-gst-rates-22-september-2025-5-18-40-percent-cars-cement-medicines-insurance-gym-what-changed-for-businesses-2026.html",
    "q": "section-194q-tds-purchase-goods-india.html",
    "ewb": "e-way-bill-expired-extension-goods-detained-section-129-mov-07-penalty-release-2026.html",
    "comp": "gst-composition-scheme-turnover-limit-1-5-crore-rates-service-providers-6-percent-rules-2026.html",
    "shop": "income-tax-for-shop-owners-small-traders-india-section-44ad-8-percent-6-percent-digital-3-crore-limit-itr-4-upi-notice-gst-2026.html",
    "re": "gst-on-real-estate-india-under-construction-flat-1-percent-5-percent-affordable-housing-land-deduction-completion-certificate-brokerage-2026.html",
    "gsthub": "gst-hub-small-business-india-2026-registration-composition-1-5-crore-rates-returns-gstr-1-3b-itc-17-5-e-invoice-cancellation-notices.html",
}
def L(k, t):
    return f'<a href="{P[k]}">{t}</a>'

C = ("WhatsApp +91 78018 87130 or email info@bharatquantumprospera.com with your product list, yearly sales estimate, main buyers "
     "(contractors, builders, retail), purchase bills, bank statements and any notice received. Or book a call directly.")
PAGES = [dict(
    slug=SLUG,
    title="Hardware and Building Material Store Tax in India 2026: GST on Cement Now 18%, Paints, TCS Removed and 194Q TDS, E-Way Bills, Composition and Presumptive Income Tax",
    em="cement dropped to 18% GST - and TCS on sales is gone, replaced by buyer-side TDS.",
    kicker="/ Hardware, cement, paint, sanitary and building material dealers &middot; GST and income tax &middot; Updated 2026-12-01",
    lead=("<strong>Hardware and building material stores saw two big changes: GST on cement fell from 28% to 18% from 22 September 2025, and paints and varnishes are at 18%; and TCS on sale of goods under section 206C(1H) stopped applying from 1 April 2025, with large buyers instead deducting TDS under section 194Q. "
          "Rates for items such as bricks and pipes vary by type, so check each HSN. "
          "Small stores can consider the GST composition scheme up to INR 1.5 crore turnover, and income can be taxed under presumptive section 44AD (6% of digital and 8% of cash receipts as profit), now under new section numbers in the Income-tax Act, 2025.</strong>"),
    sections=[
        ("/ The rules at a glance", "What a building material store must know.",
         table(["Topic", "Rule"], [
             ["Cement", "18% GST from 22 September 2025 (earlier 28%)"],
             ["Paints and varnishes", "18% GST"],
             ["Bricks, pipes, tiles, stone", "Rates vary by type - sources differ, check HSN"],
             ["TCS on sale of goods", "Section 206C(1H) not applicable from 1 April 2025"],
             ["TDS on purchases", "Section 194Q: buyers above INR 10 crore turnover deduct 0.1% on purchases above INR 50 lakh from a seller"],
             ["E-way bills", "Needed for moving goods above the consignment limit"],
             ["Composition", "Turnover up to INR 1.5 crore; no input tax credit"],
             ["Income tax", "44AD: 6% digital / 8% cash receipts; limit INR 2 crore, or INR 3 crore if cash is within 5%"],
             ["Cash", "Receiving INR 2 lakh or more in cash from one person in a day is barred"]])
         + ul("<strong>Rate changes:</strong> see " + L("gst20", "GST 2.0 changes from 22 September 2025") + ".",
              "<strong>194Q details:</strong> see " + L("q", "TDS on purchase of goods") + ".",
              "<strong>Goods detained:</strong> see " + L("ewb", "e-way bill detention and release") + ".")),
        ("/ What store owners should do", "Practical points.",
         ul("<strong>Update billing software:</strong> make sure cement and other revised items carry the new rates.",
            "<strong>Stop collecting old TCS:</strong> 206C(1H) no longer applies; check 194Q TDS deducted by large buyers in Form 26AS / AIS.",
            "<strong>Contractor sales:</strong> track credit sales and avoid large cash receipts.",
            "<strong>Composition or regular:</strong> builders and contractors may want tax invoices with credit - see " + L("comp", "composition scheme") + ".",
            "<strong>Income tax:</strong> presumptive tax avoids full books - see " + L("shop", "presumptive tax for shops") + ".",
            "<strong>Builder customers:</strong> GST on housing projects is explained in " + L("re", "GST on real estate") + ".")
         + call_box("building material store tax", ["GST rate review and billing",
                                                    "194Q TDS reconciliation",
                                                    "Composition vs regular review",
                                                    "GST returns and e-way bills",
                                                    "Income tax return"],
                    "Product list, sales estimate, buyer types, purchase bills, notices.")
         + sources("GST rate changes effective 22 September 2025; PIB factsheet on construction materials; Income-tax Act, 1961 sections 194Q and 206C(1H) as amended by Finance Act 2025; Income Tax Department guidance on TDS on purchase of goods; Business Standard, Taxscan, TaxGuru, CAclubindia, taxclue, JK Cement.")),
    ],
    faqs=[("What is the GST rate on cement in 2026?", "18%, reduced from 28% with effect from 22 September 2025."),
          ("What is the GST rate on paints?", "Paints and varnishes are at 18%."),
          ("Do hardware dealers still collect TCS on sales?", "No. TCS under section 206C(1H) stopped applying from 1 April 2025; large buyers deduct TDS under section 194Q instead."),
          ("When does a buyer deduct 194Q TDS?", "When the buyer's turnover is above INR 10 crore and purchases from a seller exceed INR 50 lakh in a year, at 0.1%."),
          ("Can a building material store use presumptive tax?", "Yes. Section 44AD treats 6% of digital and 8% of cash receipts as profit, within the turnover limit."),
          ("What should I send to start?", "WhatsApp +91 78018 87130 or email info@bharatquantumprospera.com with your product list and sales estimate. Or book a call directly.")],
    related=[(P["gst20"], "GST 2.0 rate changes"),
             (P["q"], "TDS on purchase of goods (194Q)"),
             (P["comp"], "GST composition scheme"),
             (P["shop"], "Presumptive tax for shops")],
    cta_h="Running a hardware or building material store?", cta_b=C,
    keywords="gst on cement 2026, cement gst 18 percent, hardware store gst, building material dealer tax, gst on paints 18 percent, tcs 206c 1h removed, 194q tds hardware dealer, cement dealer income tax, sanitary hardware shop gst, building material shop 44ad",
    desc="Hardware and building material store tax in India 2026: cement GST cut from 28% to 18% from 22 September 2025, paints 18%, bricks and pipes vary; TCS under 206C(1H) not applicable from 1 April 2025, 194Q TDS by large buyers; e-way bills, composition up to INR 1.5 crore, presumptive 44AD.",
    howto={"name": "How a building material store can stay compliant", "description": "Update, reconcile, choose, file.", "steps": [
        {"name": "Update", "text": "Apply revised GST rates in billing."},
        {"name": "Reconcile", "text": "Check 194Q TDS in Form 26AS / AIS."},
        {"name": "Choose", "text": "Pick composition or regular GST and presumptive or books."},
        {"name": "File", "text": "File GST returns and the income tax return."}]})]

for p in PAGES:
    html = page(slug=p["slug"], title=p["title"], description=p["desc"], keywords=p["keywords"], hero_kicker=p["kicker"],
                hero_title_html=f'{p["title"]}, <em>{p["em"]}</em>', hero_lead=p["lead"], sections=p["sections"], faqs=p["faqs"],
                related=[(h, "Related", t) for h, t in p["related"]], cta_headline=p["cta_h"], cta_body=p["cta_b"], howto=p["howto"])
    write_page(p["slug"], html)
print("Batch VK complete")
