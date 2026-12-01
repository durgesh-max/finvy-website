# -*- coding: utf-8 -*-
"""Batch VF (1 Dec 2026): Is income from dairy farming / milk sale taxable? Verified from 2+ sources: dairy farming is not an agricultural
operation and milk sale income is business income, not exempt agricultural income - Supreme Court in State of Orissa v. Raja Benoy Kumar
Sahas Roy (1957) as cited (ITAT Online Q&A; Tax Garden AY 2026-27 dairy guide; site agricultural income page "dairy, poultry, fisheries
... generally not agricultural income"); older contrary rulings where cattle were largely pastured on agricultural land - attributed as
fact-dependent; crop income on agricultural land stays exempt (site agri page). 44AD presumptive available (Tax Garden; site shop page
rates and limits). GST: fresh milk exempt; UHT milk and pre-packaged paneer nil, butter / ghee / cheese 5% from 22 September 2025 (site
dairy GST page; Tally; ClearTax); person exclusively supplying wholly exempt goods not liable to register - CGST Act section 23 (statute;
TaxGuru DRC-07 discussion). Cash receipt bar of INR 2 lakh (site shop page). No fees, no amounts."""
import advisory_lib as A
from advisory_lib import ul, table, call_box, sources
from build_lib import page, write_page

A.UPDATED = "Last updated: 1 December 2026."
SLUG = "is-dairy-farming-income-taxable-india-2026-milk-sale-not-agricultural-income-business-income-44ad-gst-fresh-milk-exempt-no-registration-ghee-paneer"

P = {
    "agri": "agricultural-income-tax-india-2026-exempt-partial-integration-5000-calculation-farmland-sale.html",
    "dgst": "gst-on-dairy-milk-products-india-22-september-2025-uht-milk-paneer-nil-butter-ghee-cheese-5-percent-ice-cream-itc-reversal-2026.html",
    "shop": "income-tax-for-shop-owners-small-traders-india-section-44ad-8-percent-6-percent-digital-3-crore-limit-itr-4-upi-notice-gst-2026.html",
    "agst": "gst-on-agricultural-produce-india-farm-produce-exemption-warehousing-storage-transport-gta-definition-processing-agriculturist-2026.html",
    "fssai": "fssai-registration-vs-state-licence-vs-central-licence-2026-new-turnover-limits-1-5-crore-50-crore-perpetual-validity-home-cloud-kitchen-zomato.html",
    "upi": "gst-notice-for-upi-transactions-small-traders-bank-receipts-registration-threshold-exempt-goods-how-to-reply-2026.html",
    "biz": "business-owner-professional-tax-hub-india-2026-presumptive-44ad-44ada-44ae-books-44aa-tax-audit-form-26-doctors-lawyers-shop-owners.html",
}
def L(k, t):
    return f'<a href="{P[k]}">{t}</a>'

C = ("WhatsApp +91 78018 87130 or email info@bharatquantumprospera.com with your yearly milk and product sales, dairy or society payment "
     "statements, bank statements, crop income details and any notice received. Or book a call directly.")
PAGES = [dict(
    slug=SLUG,
    title="Is Dairy Farming Income Taxable in India 2026? Milk Sale Is Business Income, Not Agricultural Income - Presumptive 44AD, GST on Milk, Ghee and Paneer, and When Registration Is Needed",
    em="milk sale income is taxable business income - only crop income stays exempt.",
    kicker="/ Dairy farmers, milk producers, cattle owners and milk parlour owners &middot; Income tax and GST &middot; Updated 2026-12-01",
    lead=("<strong>Income from dairy farming - selling milk from your own cows or buffaloes - is generally taxable as business income in India, not exempt agricultural income; the Supreme Court held in 1957 that dairy farming is not an agricultural operation, as cited by tax sources. "
          "Crop income from agricultural land on the same farm stays exempt. Dairy income can be taxed under presumptive section 44AD (6% of digital and 8% of cash receipts as profit), now under new section numbers in the Income-tax Act, 2025. "
          "For GST, fresh milk is exempt, so a farmer selling only fresh milk does not need GST registration; products like ghee, butter and cheese attract 5% from 22 September 2025.</strong>"),
    sections=[
        ("/ The rules at a glance", "How dairy income is treated.",
         table(["Topic", "Position"], [
             ["Milk sale income", "Business income - not agricultural income"],
             ["Basis", "Supreme Court (1957): dairy farming is not an agricultural operation, as cited"],
             ["Contrary view", "Some older rulings differ where cattle were largely pastured on farmland - facts matter"],
             ["Crop income", "Still exempt agricultural income, reported separately"],
             ["Presumptive tax", "44AD: 6% digital / 8% cash receipts; limit INR 2 crore, or INR 3 crore if cash is within 5%"],
             ["GST on fresh milk", "Exempt"],
             ["GST on products", "UHT milk and pre-packaged paneer nil; butter, ghee and cheese 5% from 22 September 2025"],
             ["GST registration", "Not needed if you supply only wholly exempt goods (section 23)"],
             ["Cash", "Receiving INR 2 lakh or more in cash from one person in a day is barred"]])
         + ul("<strong>Agricultural income rules:</strong> see " + L("agri", "agricultural income tax") + ".",
              "<strong>Dairy product rates:</strong> see " + L("dgst", "GST on dairy products") + ".",
              "<strong>Selling products:</strong> making ghee, paneer or sweets for sale may need " + L("fssai", "FSSAI registration") + " and GST registration once taxable sales cross the threshold.")),
        ("/ What dairy farmers should do", "Practical points.",
         ul("<strong>Separate the two incomes:</strong> keep crop income and milk income records apart.",
            "<strong>Collect payment statements:</strong> dairy cooperative or society statements show your milk sales.",
            "<strong>Use presumptive tax if it suits:</strong> it avoids full books - see " + L("shop", "presumptive tax under 44AD") + ".",
            "<strong>Bank and UPI credits:</strong> large credits can trigger notices; reconcile them - see " + L("upi", "notices on bank receipts") + ".",
            "<strong>Value addition changes GST:</strong> processed products are taxable, so track them separately from fresh milk.",
            "<strong>File the return:</strong> show milk income as business income and crop income as exempt.")
         + call_box("dairy farming tax", ["Agricultural vs business income review",
                                          "Presumptive income tax return",
                                          "GST registration check for products",
                                          "Notice replies on bank credits",
                                          "Record-keeping setup"],
                    "Milk and product sales, society statements, bank statements, crop income, notices.")
         + sources("State of Orissa v. Raja Benoy Kumar Sahas Roy (Supreme Court, 1957) as cited; Income-tax Act, 1961 and Income-tax Act, 2025 (agricultural income, presumptive taxation); CGST Act 2017 section 23; GST rate changes effective 22 September 2025; ITAT Online, Tax Garden, TaxGuru, Tally Solutions, ClearTax.")),
    ],
    faqs=[("Is income from selling milk agricultural income?", "Generally no. Dairy farming is not an agricultural operation, so milk sale income is taxable business income; crop income stays exempt."),
          ("Can a dairy farmer use presumptive taxation?", "Yes. Section 44AD treats 6% of digital and 8% of cash receipts as profit, within the turnover limit."),
          ("Is GST payable on fresh milk?", "No. Fresh milk is exempt from GST."),
          ("Does a dairy farmer need GST registration?", "Not if only wholly exempt goods like fresh milk are supplied; selling taxable products like ghee or butter above the threshold needs registration."),
          ("What is the GST rate on ghee and paneer?", "From 22 September 2025, ghee and butter are 5% and pre-packaged paneer is nil."),
          ("What should I send to start?", "WhatsApp +91 78018 87130 or email info@bharatquantumprospera.com with your milk sales statements and bank statements. Or book a call directly.")],
    related=[(P["agri"], "Agricultural income tax"),
             (P["dgst"], "GST on dairy products"),
             (P["shop"], "Presumptive tax under 44AD"),
             (P["agst"], "GST on agricultural produce")],
    cta_h="Dairy farmer or milk producer?", cta_b=C,
    keywords="is dairy farming income taxable, milk sale income tax india, dairy income agricultural income, dairy farmer income tax 44ad, milk income itr, gst on milk dairy farmer, dairy farmer gst registration, gst on ghee paneer 2026, cattle farming income tax, milk society payment income tax",
    desc="Is dairy farming income taxable in India 2026? Milk sale is business income, not agricultural income (Supreme Court 1957, as cited); crop income stays exempt; presumptive 44AD 6% / 8%; fresh milk GST exempt so no registration if only exempt goods; ghee and butter 5% from 22 September 2025.",
    howto={"name": "How a dairy farmer can file taxes", "description": "Separate, total, choose, file.", "steps": [
        {"name": "Separate", "text": "Split crop income from milk income."},
        {"name": "Total", "text": "Add milk and product sales from society and bank statements."},
        {"name": "Choose", "text": "Use 44AD presumptive tax or regular books."},
        {"name": "File", "text": "Report milk income as business income and crop income as exempt."}]})]

for p in PAGES:
    html = page(slug=p["slug"], title=p["title"], description=p["desc"], keywords=p["keywords"], hero_kicker=p["kicker"],
                hero_title_html=f'{p["title"]}, <em>{p["em"]}</em>', hero_lead=p["lead"], sections=p["sections"], faqs=p["faqs"],
                related=[(h, "Related", t) for h, t in p["related"]], cta_headline=p["cta_h"], cta_body=p["cta_b"], howto=p["howto"])
    write_page(p["slug"], html)
print("Batch VF complete")
