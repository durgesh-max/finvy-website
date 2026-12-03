# -*- coding: utf-8 -*-
"""Batch XD (3 Dec 2026): GST refund Annexure-B through the offline utility (JSON) for accumulated ITC refunds. Verified from 2+ sources:
GSTN advisory dated 18 May 2026 (Taxscan; taxo.online; StudyCafe; CAclubindia; a2ztaxcorp - advisory 660) - one source dates a related
utility advisory 19 May 2026 (Taxmann) - attributed; Annexure-B for refund applications involving accumulated ITC must be prepared in the
Excel-based offline utility that generates a JSON file for upload; the PDF upload option is withdrawn; Annexure-B in any other mode not
accepted after 18 May 2026 (Taxscan; StudyCafe; CAclubindia; thetaxcorp); covers refunds of accumulated ITC such as exports and SEZ supplies
without payment of tax and inverted duty structure (taxo.online; StudyCafe; KSandK); invoices validated against GSTR-2B, with an invalid
documents report for mismatches, and older periods possibly shown as not validated while filing can proceed (TaxGuru; StudyCafe
auto-validation article) - attributed; line-item and file limits per application (TaxGuru) - single source, numbers NOT restated. Revised
RFD-01 from 1 December 2026 - see existing page. No fees."""
import advisory_lib as A
from advisory_lib import ul, table, call_box, sources
from build_lib import page, write_page

A.UPDATED = "Last updated: 3 December 2026."
SLUG = "gst-refund-annexure-b-offline-utility-json-mandatory-from-18-may-2026-accumulated-itc-export-lut-sez-inverted-duty-gstr-2b-validation-invalid-documents-report"

P = {
    "rfd": "revised-gst-refund-form-rfd-01-from-1-december-2026-notification-05-2026-rule-89-2-structured-invoice-details-1-5-times-cap-removed-90-percent-provisional-refund.html",
    "exp": "gst-refund-for-exporters-igst-paid-or-lut-unused-itc-rfd-01-shipping-bill-time-limit-documents-2026.html",
    "inv": "gst-inverted-duty-structure-refund-rule-89-5-formula-inputs-only-2-years-rfd-01-90-percent-provisional-2026.html",
    "rej": "gst-refund-rejected-what-to-do-rfd-08-show-cause-notice-reply-rfd-09-rule-92-3-rfd-06-rejection-order-pmt-03-recredit-appeal-2026.html",
}
def L(k, t):
    return f'<a href="{P[k]}">{t}</a>'

C = ("WhatsApp +91 78018 87130 or email info@bharatquantumprospera.com with your GSTIN, the refund type (LUT export, SEZ supply or "
     "inverted duty), the period, and any error from the Annexure-B utility or invalid documents report. Or book a call directly.")
PAGES = [dict(
    slug=SLUG,
    title="GST Refund Annexure-B Through the Offline Utility (JSON): Mandatory From 18 May 2026 for Accumulated ITC Refunds - LUT Exports, SEZ Supplies and Inverted Duty",
    em="the PDF Annexure-B is gone - invoice data now has to pass GSTR-2B checks.",
    kicker="/ Exporters under LUT, SEZ suppliers, inverted-duty manufacturers &middot; GST refunds &middot; Updated 2026-12-03",
    lead=("<strong>A GSTN advisory dated 18 May 2026 requires Annexure-B - the statement of invoices supporting a refund of accumulated input tax credit - to be prepared in the Excel-based offline utility, which generates a JSON file for upload to the GST portal. "
          "The option to upload Annexure-B as a PDF has been withdrawn, and Annexure-B in any other mode is not accepted. "
          "It applies to refunds of accumulated credit such as exports and SEZ supplies without payment of tax and inverted duty structure claims. "
          "Reports say invoices are checked against GSTR-2B, with mismatches listed in an invalid documents report. With the revised RFD-01 from 1 December 2026 on top, clean invoice data now decides how smoothly a refund moves.</strong>"),
    sections=[
        ("/ The advisory at a glance", "What changed for Annexure-B.",
         table(["Point", "Position"], [
             ["Advisory", "GSTN, 18 May 2026 (one source dates a related advisory 19 May)"],
             ["Who", "Refund applicants claiming accumulated input tax credit"],
             ["Refund types", "Exports and SEZ supplies without payment of tax; inverted duty structure"],
             ["How", "Prepare Annexure-B in the Excel offline utility, generate JSON, upload"],
             ["PDF option", "Withdrawn"],
             ["Other modes", "Not accepted after 18 May 2026"],
             ["Validation", "Invoices checked against GSTR-2B; mismatches in an invalid documents report, as reported"],
             ["Limits", "Line-item and file limits apply per application - check the advisory"]])
         + ul("<strong>New refund form:</strong> see " + L("rfd", "revised RFD-01 from 1 December 2026") + ".",
              "<strong>Exporters:</strong> see " + L("exp", "GST refund for exporters") + ".",
              "<strong>Inverted duty:</strong> see " + L("inv", "inverted duty structure refund") + ".")),
        ("/ What refund claimants should do", "Practical points.",
         ul("<strong>Reconcile with GSTR-2B first:</strong> invoices missing or mismatched in GSTR-2B will show up as invalid.",
            "<strong>Use the latest utility:</strong> download the current offline utility from the GST portal before each claim.",
            "<strong>Check the invalid documents report:</strong> fix supplier filing gaps or remove invalid invoices before filing.",
            "<strong>Large claims:</strong> check the line-item and file limits and split data as the advisory allows.",
            "<strong>Keep the Excel:</strong> keep the working file with the JSON for any deficiency memo or audit.",
            "<strong>Refund cut or rejected:</strong> see " + L("rej", "GST refund rejected - what to do") + ".")
         + call_box("GST refund Annexure-B", ["GSTR-2B reconciliation",
                                              "Annexure-B utility preparation",
                                              "Invalid documents clean-up",
                                              "Refund filing in the revised RFD-01",
                                              "Deficiency memo replies"],
                    "GSTIN, refund type, period, utility errors.")
         + sources("GSTN advisory dated 18 May 2026 on filing Annexure-B through the offline utility; CGST Rules 89 and 90; Taxscan, taxo.online, StudyCafe, CAclubindia, Taxmann, a2ztaxcorp, TaxGuru, KSandK, thetaxcorp.")),
    ],
    faqs=[("Can I upload Annexure-B as a PDF for a GST refund?", "No. From the GSTN advisory of 18 May 2026, Annexure-B must be prepared in the offline utility and uploaded as JSON; the PDF option is withdrawn."),
          ("Which refunds need Annexure-B through the utility?", "Refunds of accumulated input tax credit, such as exports and SEZ supplies without payment of tax and inverted duty structure claims."),
          ("Are Annexure-B invoices checked against GSTR-2B?", "Reports say yes, with mismatches listed in an invalid documents report."),
          ("What if my claim has many invoices?", "Line-item and file limits apply per application; check the advisory and split the data as allowed."),
          ("Does the revised RFD-01 change this?", "The revised RFD-01 from 1 December 2026 adds structured details; Annexure-B through the utility continues."),
          ("What should I send to start?", "WhatsApp +91 78018 87130 or email info@bharatquantumprospera.com with your GSTIN and refund type. Or book a call directly.")],
    related=[(P["rfd"], "Revised GST refund form RFD-01"),
             (P["exp"], "GST refund for exporters"),
             (P["inv"], "Inverted duty structure refund"),
             (P["rej"], "GST refund rejected - what to do")],
    cta_h="Stuck on Annexure-B for a GST refund?", cta_b=C,
    keywords="annexure b offline utility gst refund, annexure-b json upload, gst refund annexure b 2026, accumulated itc refund annexure b, gstn advisory 18 may 2026 refund, invalid documents report gst refund, lut export refund annexure b, inverted duty refund annexure b, annexure b pdf not accepted, gstr-2b validation refund",
    desc="GST refund Annexure-B through the offline utility: a GSTN advisory of 18 May 2026 requires JSON upload via the Excel utility for accumulated ITC refunds (LUT exports, SEZ supplies, inverted duty); PDF upload withdrawn; invoices checked against GSTR-2B with an invalid documents report.",
    howto={"name": "How to file Annexure-B through the offline utility", "description": "Reconcile, prepare, validate, upload.", "steps": [
        {"name": "Reconcile", "text": "Match refund invoices with GSTR-2B."},
        {"name": "Prepare", "text": "Fill the Excel offline utility and generate JSON."},
        {"name": "Validate", "text": "Review the invalid documents report and fix gaps."},
        {"name": "Upload", "text": "Upload the JSON with the refund application."}]})]

for p in PAGES:
    html = page(slug=p["slug"], title=p["title"], description=p["desc"], keywords=p["keywords"], hero_kicker=p["kicker"],
                hero_title_html=f'{p["title"]}, <em>{p["em"]}</em>', hero_lead=p["lead"], sections=p["sections"], faqs=p["faqs"],
                related=[(h, "Related", t) for h, t in p["related"]], cta_headline=p["cta_h"], cta_body=p["cta_b"], howto=p["howto"])
    write_page(p["slug"], html)
print("Batch XD complete")
