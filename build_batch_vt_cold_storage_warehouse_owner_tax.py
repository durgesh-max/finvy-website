# -*- coding: utf-8 -*-
"""Batch VT (1 Dec 2026): Cold storage and warehouse owners - GST and income tax. Verified: storage or warehousing of agricultural produce
exempt under entry 54(e) of Notification 12/2017-Central Tax (Rate) (site agri GST page; GST Council AAR copies; TaxGuru); the entry is
service-specific - applies to produce of both farmers and traders (Tamil Nadu AAR 07/2020; other AAR as reported by Taxmanagementindia);
leasing out the cold store on rent is not storage service - taxable at 18% (Telangana AAR - Gubba Cold Storage; separate ruling under SAC
997212 as reported); storing goods that are not agricultural produce falls outside the exemption (appellate order as reported) - rate
for those NOT stated; mixed exempt / taxable operations need credit reversal under rule 42 (TaxTMI). Section 23 - no registration if only
wholly exempt services (statute). Income tax: storage charges business income; 44AD per site shop page; depreciation with books (site
books page). No fees."""
import advisory_lib as A
from advisory_lib import ul, table, call_box, sources
from build_lib import page, write_page

A.UPDATED = "Last updated: 1 December 2026."
SLUG = "cold-storage-warehouse-owner-tax-india-2026-gst-exempt-agricultural-produce-entry-54e-leasing-space-18-percent-farmers-traders-44ad-depreciation"

P = {
    "agst": "gst-on-agricultural-produce-india-farm-produce-exemption-warehousing-storage-transport-gta-definition-processing-agriculturist-2026.html",
    "dairy": "is-dairy-farming-income-taxable-india-2026-milk-sale-not-agricultural-income-business-income-44ad-gst-fresh-milk-exempt-no-registration-ghee-paneer.html",
    "poultry": "is-poultry-farming-fish-farming-income-taxable-india-2026-not-agricultural-income-business-income-44ad-gst-live-poultry-fresh-fish-eggs-exempt.html",
    "books": "books-of-accounts-for-sole-proprietorship-india-section-44aa-limits-2-5-lakh-25-lakh-specified-profession-rule-6f-retention-penalty-271a-2026.html",
    "shop": "income-tax-for-shop-owners-small-traders-india-section-44ad-8-percent-6-percent-digital-3-crore-limit-itr-4-upi-notice-gst-2026.html",
    "gsthub": "gst-hub-small-business-india-2026-registration-composition-1-5-crore-rates-returns-gstr-1-3b-itc-17-5-e-invoice-cancellation-notices.html",
    "biz": "business-owner-professional-tax-hub-india-2026-presumptive-44ad-44ada-44ae-books-44aa-tax-audit-form-26-doctors-lawyers-shop-owners.html",
}
def L(k, t):
    return f'<a href="{P[k]}">{t}</a>'

C = ("WhatsApp +91 78018 87130 or email info@bharatquantumprospera.com with what you store (produce, processed goods), whether you lease space "
     "or provide storage, yearly receipts, asset details, bank statements and any notice received. Or book a call directly.")
PAGES = [dict(
    slug=SLUG,
    title="Cold Storage and Warehouse Owner Tax in India 2026: GST Exemption for Storing Agricultural Produce (Entry 54(e)), Why Leasing Space Is 18%, and Income Tax",
    em="storing farm produce is GST-exempt - renting out the space is not.",
    kicker="/ Cold storage, warehouse and godown owners &middot; GST and income tax &middot; Updated 2026-12-01",
    lead=("<strong>Storage or warehousing of agricultural produce is exempt from GST under entry 54(e) of Notification 12/2017-Central Tax (Rate), and advance rulings have held that the exemption covers produce stored by traders as well as farmers. "
          "But leasing out the cold store or warehouse space on rent is a different supply - an advance ruling in Telangana held such leasing taxable at 18% - and storing goods that are not agricultural produce falls outside the exemption. "
          "Storage income is business income, which can be taxed under presumptive section 44AD or on actual profit with depreciation on the plant.</strong>"),
    sections=[
        ("/ The rules at a glance", "GST and income tax for storage owners.",
         table(["Topic", "Position"], [
             ["Storage of agricultural produce", "GST exempt - entry 54(e)"],
             ["Whose produce", "Farmers and traders alike - the entry is service-specific, per advance rulings"],
             ["Leasing out space on rent", "Not storage service - taxable at 18% (Telangana advance ruling)"],
             ["Non-agricultural goods", "Outside the exemption - taxable"],
             ["Mixed operations", "Credit on common inputs needs reversal under rule 42"],
             ["GST registration", "Not needed if only wholly exempt services; otherwise above the threshold"],
             ["Income tax", "Business income - 44AD or actual profit with depreciation"]])
         + ul("<strong>What counts as agricultural produce:</strong> see " + L("agst", "GST on agricultural produce") + ".",
              "<strong>Farmer customers:</strong> " + L("dairy", "dairy") + " and " + L("poultry", "poultry and fish") + " income rules.",
              "<strong>GST basics:</strong> see the " + L("gsthub", "GST hub for small businesses") + ".")),
        ("/ What storage owners should do", "Practical points.",
         ul("<strong>Structure your contracts:</strong> a storage service agreement and a lease of space are taxed differently.",
            "<strong>Keep goods-wise records:</strong> record what each customer stores to support the exemption.",
            "<strong>Separate taxable work:</strong> leasing and non-agricultural storage need GST invoices once registered.",
            "<strong>Plant and machinery:</strong> with books you can claim depreciation - see " + L("books", "books of accounts") + ".",
            "<strong>Presumptive tax:</strong> see " + L("shop", "44AD presumptive tax") + " for smaller operations.",
            "<strong>Check rulings:</strong> advance rulings bind only the applicant - take advice for your facts.")
         + call_box("storage owner tax", ["Exempt vs taxable storage review",
                                          "Contract structuring",
                                          "GST registration and returns",
                                          "Income tax and depreciation",
                                          "Notice replies"],
                    "What you store, contracts, receipts, asset details, notices.")
         + sources("Notification 12/2017-Central Tax (Rate) entry 54(e); CGST Act 2017 section 23; CGST Rules rule 42; Telangana AAR (Gubba Cold Storage); Tamil Nadu AAR 07/2020; Income-tax Act, 1961 and Income-tax Act, 2025; GST Council, TaxGuru, Taxmanagementindia, TaxTMI, busy.in.")),
    ],
    faqs=[("Is GST charged on cold storage of potatoes and other produce?", "No. Storage or warehousing of agricultural produce is exempt under entry 54(e) of Notification 12/2017-Central Tax (Rate)."),
          ("Does the exemption apply if a trader stores produce?", "Yes. Advance rulings have held the entry is service-specific, so it covers traders as well as farmers."),
          ("Is GST payable if I lease my cold store on rent?", "Yes. Leasing space is not a storage service; a Telangana advance ruling held it taxable at 18%."),
          ("Is storage of processed food exempt?", "No. Goods that are not agricultural produce fall outside the exemption."),
          ("How is cold storage income taxed?", "As business income, under 44AD or on actual profit with depreciation."),
          ("What should I send to start?", "WhatsApp +91 78018 87130 or email info@bharatquantumprospera.com with your storage details and receipts. Or book a call directly.")],
    related=[(P["agst"], "GST on agricultural produce"),
             (P["books"], "Books of accounts"),
             (P["shop"], "Presumptive tax under 44AD"),
             (P["biz"], "Business owner tax hub")],
    cta_h="Running a cold storage or warehouse?", cta_b=C,
    keywords="gst on cold storage, cold storage gst exemption, entry 54(e) storage agricultural produce, warehouse gst exemption farmers traders, cold storage rent gst 18 percent, leasing cold storage gst, cold storage income tax, warehouse owner tax india, godown rent gst agricultural produce, cold storage depreciation",
    desc="Cold storage and warehouse owner tax in India 2026: storage of agricultural produce GST exempt under entry 54(e) for farmers and traders; leasing space taxable at 18% (Telangana AAR); non-agricultural goods taxable; rule 42 reversal; storage income under 44AD or actual profit with depreciation.",
    howto={"name": "How a cold storage owner can stay compliant", "description": "Classify, contract, record, file.", "steps": [
        {"name": "Classify", "text": "Separate agricultural produce storage from leasing and other goods."},
        {"name": "Contract", "text": "Use storage service agreements where that is the real arrangement."},
        {"name": "Record", "text": "Keep customer-wise and goods-wise records."},
        {"name": "File", "text": "File GST returns if registered and the income tax return."}]})]

for p in PAGES:
    html = page(slug=p["slug"], title=p["title"], description=p["desc"], keywords=p["keywords"], hero_kicker=p["kicker"],
                hero_title_html=f'{p["title"]}, <em>{p["em"]}</em>', hero_lead=p["lead"], sections=p["sections"], faqs=p["faqs"],
                related=[(h, "Related", t) for h, t in p["related"]], cta_headline=p["cta_h"], cta_body=p["cta_b"], howto=p["howto"])
    write_page(p["slug"], html)
print("Batch VT complete")
