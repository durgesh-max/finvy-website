# -*- coding: utf-8 -*-
"""Batch WF (1 Dec 2026): 100% Export Oriented Unit (EOU) scheme under Chapter 6 of the Foreign Trade Policy 2023. Verified: units that
undertake to export their entire production of goods and services, except permissible sales in the Domestic Tariff Area (DTA), may be
set up as EOUs (DGFT FTP Chapter 6 text; projectexports copy of FTP 2023 Chapter 6); duty-free import / procurement of capital goods and
inputs (FTP Chapter 6; Taxmann / TaxTMI commentary); applications considered by the Unit Approval Committee / Board of Approval and the
Letter of Permission issued by the jurisdictional Development Commissioner (SEEPZ EOU page; KASEZ LoP format; eximguru); the unit must be
a positive net foreign exchange earner (HBP 2026 Chapter 6), calculated cumulatively over the block period - five years as most sources
describe (SEEPZ; TaxTMI; DGFT public notice) - stated with attribution; shortfall leads to recovery of proportionate duty / penal action
as reported (TaxTMI; DGFT PN) - attributed; legal undertaking with the Development Commissioner and customs bonding as reported (SEEPZ;
eximguru); goods procured or imported for trading are not counted for NFE or DTA entitlement and cannot be sold in DTA (FTP Chapter 6);
section 10B holiday ended after FY 2010-11 as reported. LoP validity NOT stated. No fees."""
import advisory_lib as A
from advisory_lib import ul, table, call_box, sources
from build_lib import page, write_page

A.UPDATED = "Last updated: 1 December 2026."
SLUG = "100-percent-eou-scheme-india-2026-export-oriented-unit-ftp-chapter-6-letter-of-permission-nfe-positive-dta-sales-duty-free-import-vs-sez-vs-stpi"

P = {
    "sez": "sez-unit-setup-india-2026-letter-of-approval-unit-approval-committee-nfe-positive-five-years-rule-53-annual-performance-report-gst-zero-rated-foreign-company.html",
    "stpi": "stpi-registration-india-2026-stp-scheme-vs-non-stp-letter-of-permission-customs-bonding-duty-free-import-nfe-edf-softex-software-exporters.html",
    "deemed": "deemed-exports-under-gst-notification-48-2017-refund-advance-authorisation-eou-epcg-0-1-percent-merchant-export-2026.html",
    "refund": "gst-refund-for-exporters-igst-paid-or-lut-unused-itc-rfd-01-shipping-bill-time-limit-documents-2026.html",
    "dbg": "doing-business-in-india-2026-guide-for-foreign-companies-entity-tax-fdi-compliance-repatriation.html",
}
def L(k, t):
    return f'<a href="{P[k]}">{t}</a>'

C = ("WhatsApp +91 78018 87130 or email info@bharatquantumprospera.com with your product or service, planned location, expected exports, "
     "imports and domestic sales, and whether you are comparing EOU with SEZ or STPI. Or book a call directly.")
PAGES = [dict(
    slug=SLUG,
    title="100% EOU Scheme in India (2026): Export Oriented Unit Under FTP Chapter 6, Letter of Permission, Positive Net Foreign Exchange, DTA Sales, Duty-Free Imports and How It Compares With SEZ and STPI",
    em="an EOU can be set up almost anywhere - but the export obligation follows it.",
    kicker="/ Manufacturers, exporters and foreign-owned plants &middot; Export Oriented Units &middot; Updated 2026-12-01",
    lead=("<strong>Under Chapter 6 of the Foreign Trade Policy 2023, a unit that undertakes to export its entire production of goods or services, apart from permitted sales into the Domestic Tariff Area, can be set up as a 100% Export Oriented Unit. "
          "Proposals go to the Unit Approval Committee or Board of Approval, and the jurisdictional Development Commissioner issues a Letter of Permission. The unit can then import or procure capital goods and inputs duty-free. "
          "In return it must be a positive net foreign exchange earner, calculated cumulatively over the block period (five years, as most sources describe). A shortfall can lead to recovery of proportionate duty. "
          "Unlike an SEZ unit, an EOU is not tied to a notified zone, which is why manufacturers with an existing site often compare the two routes.</strong>"),
    sections=[
        ("/ The EOU scheme at a glance", "Approval, benefits and obligations.",
         table(["Point", "Position"], [
             ["Who qualifies", "Units exporting their entire production of goods or services, except permitted DTA sales"],
             ["Policy", "Chapter 6 of the Foreign Trade Policy 2023 and Handbook of Procedures"],
             ["Approval", "Unit Approval Committee / Board of Approval; Letter of Permission from the Development Commissioner"],
             ["Main benefit", "Duty-free import and procurement of capital goods and inputs"],
             ["Core obligation", "Positive net foreign exchange, cumulatively over the block period (five years, as most sources describe)"],
             ["If NFE falls short", "Recovery of proportionate duty or penal action, as reported"],
             ["Traded goods", "Goods procured or imported for trading do not count for NFE or DTA sales and cannot be sold in DTA"],
             ["Income-tax holiday", "Section 10B holiday ended after FY 2010-11, as reported"]])
         + ul("<strong>Zone-based alternative:</strong> see " + L("sez", "SEZ unit setup") + ".",
              "<strong>Software and IT exporters:</strong> see " + L("stpi", "STPI registration") + ".",
              "<strong>Supplies to EOUs:</strong> see " + L("deemed", "deemed exports under GST") + ".")),
        ("/ EOU, SEZ or STPI - how to choose", "Practical points.",
         ul("<strong>Location:</strong> an EOU can use an existing factory site; an SEZ unit must sit inside a notified zone.",
            "<strong>Domestic sales:</strong> model how much you expect to sell in India and what duty that attracts before choosing.",
            "<strong>Bonding:</strong> expect a legal undertaking with the Development Commissioner and customs bonding of the premises.",
            "<strong>Track NFE monthly:</strong> keep export receipts, imports and other outflows reconciled for the block period.",
            "<strong>GST refunds:</strong> plan working capital around refunds - see " + L("refund", "GST refunds for exporters") + ".",
            "<strong>Entity and tax:</strong> see the " + L("dbg", "doing-business guide") + ".")
         + call_box("EOU setup and compliance", ["EOU vs SEZ vs STPI comparison",
                                                 "Application and approval documents",
                                                 "NFE projection and tracking",
                                                 "DTA sales and duty planning",
                                                 "GST refunds and deemed exports"],
                    "Product, location, export and DTA plan, imports.")
         + sources("Foreign Trade Policy 2023, Chapter 6, and Handbook of Procedures Chapter 6 (DGFT); SEEPZ and KASEZ EOU pages and Letter of Permission format; DGFT public notices; TaxTMI, Taxmann, TaxGuru, Eximguru.")),
    ],
    faqs=[("What is a 100% EOU?", "A unit that undertakes to export its entire production of goods or services, except permitted Domestic Tariff Area sales, under Chapter 6 of the Foreign Trade Policy 2023."),
          ("Who approves an EOU?", "The Unit Approval Committee or Board of Approval considers the proposal, and the jurisdictional Development Commissioner issues the Letter of Permission."),
          ("What is the NFE obligation for an EOU?", "The unit must be a positive net foreign exchange earner, calculated cumulatively over the block period - five years, as most sources describe."),
          ("Can an EOU sell in India?", "Yes, within the permitted Domestic Tariff Area sales, which carry duties and conditions; goods bought for trading cannot be sold in DTA."),
          ("Is an EOU better than an SEZ unit?", "It depends on location, domestic sales and import needs - an EOU is not tied to a notified zone, an SEZ unit is."),
          ("What should I send to start?", "WhatsApp +91 78018 87130 or email info@bharatquantumprospera.com with your product, location and export plan. Or book a call directly.")],
    related=[(P["sez"], "SEZ unit setup"),
             (P["stpi"], "STPI registration"),
             (P["deemed"], "Deemed exports under GST"),
             (P["dbg"], "Doing business in India guide")],
    cta_h="Comparing EOU, SEZ and STPI?", cta_b=C,
    keywords="100% eou scheme, export oriented unit india, eou registration process, eou letter of permission, eou nfe positive, eou dta sales, eou vs sez, eou vs stpi, ftp 2023 chapter 6 eou, eou duty free import",
    desc="100% EOU scheme 2026: units exporting entire production except permitted DTA sales under FTP 2023 Chapter 6; UAC / Board of Approval and Letter of Permission from the Development Commissioner; duty-free capital goods and inputs; positive NFE cumulatively over the block period; proportionate duty on shortfall as reported; compared with SEZ and STPI.",
    howto={"name": "How to set up a 100% EOU", "description": "Compare, apply, bond, track.", "steps": [
        {"name": "Compare", "text": "Weigh EOU against SEZ and STPI for your location and sales mix."},
        {"name": "Apply", "text": "Submit the proposal to the Development Commissioner for approval."},
        {"name": "Bond", "text": "Execute the legal undertaking and complete customs bonding."},
        {"name": "Track", "text": "Monitor NFE and DTA sales through the block period."}]})]

for p in PAGES:
    html = page(slug=p["slug"], title=p["title"], description=p["desc"], keywords=p["keywords"], hero_kicker=p["kicker"],
                hero_title_html=f'{p["title"]}, <em>{p["em"]}</em>', hero_lead=p["lead"], sections=p["sections"], faqs=p["faqs"],
                related=[(h, "Related", t) for h, t in p["related"]], cta_headline=p["cta_h"], cta_body=p["cta_b"], howto=p["howto"])
    write_page(p["slug"], html)
print("Batch WF complete")
