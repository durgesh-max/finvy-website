# -*- coding: utf-8 -*-
"""Batch WL (2 Dec 2026): Export of services paid in INR - CBIC Circular 263/09/2026-GST dated 26 October 2026 on receipt of export proceeds.
Verified from 2+ sources: the circular clarifies the receipt-of-payment condition in section 2(6)(iv) of the IGST Act for export of services
(circular copies on caalley / abcaus / a2ztaxcorp; CorpLawUpdates; worldtradescanner; Taxscan; A2Z Taxcorp); rupee payments are a valid
settlement mode under FEMA, and receipts in Special Rupee Vostro and SNRR accounts are permissible for export proceeds (abcaus copy;
CorpLawUpdates); this extends the logic of Circular 202/14/2023-GST, which covered Special Rupee Vostro accounts (CorpLawUpdates; Taxmann
on 202) - INR Nostro named by one source - attributed; set-off of export receivables against import payables / net arrangements reported
to qualify (Taxscan title; worldtradescanner) - attributed; no refund recovery where non-realisation written off by the AD bank / RBI on
merits, as reported (worldtradescanner) - attributed; link to FEMA export regulations from 1 October 2026 as reported (TaxGuru) - noted
generally. No fees, no thresholds."""
import advisory_lib as A
from advisory_lib import ul, table, call_box, sources
from build_lib import page, write_page

A.UPDATED = "Last updated: 2 December 2026."
SLUG = "export-of-services-paid-in-inr-circular-263-09-2026-gst-snrr-special-rupee-vostro-section-2-6-iv-igst-receipt-of-payment-set-off-refund"

P = {
    "exp": "gst-on-export-of-services-lut-without-lut-invoice-format-refund-freelancer-startup-2026.html",
    "fema": "fema-export-rules-1-october-2026-nine-month-realisation-edf-services.html",
    "snrr": "foreign-company-bank-account-in-india-snrr-current-account-demat-2026.html",
    "refund": "gst-refund-for-exporters-igst-paid-or-lut-unused-itc-rfd-01-shipping-bill-time-limit-documents-2026.html",
    "nov": "gst-changes-from-1-november-2026-57th-gst-council-cbic-circulars.html",
}
def L(k, t):
    return f'<a href="{P[k]}">{t}</a>'

C = ("WhatsApp +91 78018 87130 or email info@bharatquantumprospera.com with your GSTIN, the account the foreign client pays into, the "
     "currency of invoices and any refund or notice that turned on the foreign-exchange condition. Or book a call directly.")
PAGES = [dict(
    slug=SLUG,
    title="Export of Services Paid in Indian Rupees (2026): Circular 263/09/2026-GST on SNRR and Special Rupee Vostro Receipts, the Section 2(6)(iv) IGST Payment Condition, Set-Off Arrangements and Refunds",
    em="getting paid in rupees through the right account no longer puts export status at risk.",
    kicker="/ Service exporters, IT and consulting firms, freelancers &middot; GST on exports &middot; Updated 2026-12-02",
    lead=("<strong>For a supply of services to count as an export under GST, section 2(6)(iv) of the IGST Act requires payment in convertible foreign exchange or in Indian rupees wherever permitted by the RBI. "
          "CBIC Circular 263/09/2026-GST of 26 October 2026 clarifies that rupee payments are a valid settlement mode under FEMA and that receipts in Special Rupee Vostro and SNRR accounts are permissible for export proceeds, extending the approach of Circular 202/14/2023-GST beyond Vostro accounts alone. "
          "Commentary reports that the circular also addresses set-off arrangements and refund recovery where non-realisation has been written off - points to check against the circular text for your facts.</strong>"),
    sections=[
        ("/ The clarification at a glance", "What changed for INR receipts.",
         table(["Point", "Position"], [
             ["Circular", "263/09/2026-GST, 26 October 2026"],
             ["Condition clarified", "Receipt of payment under section 2(6)(iv) of the IGST Act"],
             ["Rupee payments", "Valid settlement mode under FEMA"],
             ["Accounts named", "Special Rupee Vostro and SNRR accounts (INR Nostro named by one source)"],
             ["Earlier position", "Circular 202/14/2023-GST covered Special Rupee Vostro accounts"],
             ["Set-off arrangements", "Reported to qualify - check the circular for conditions"],
             ["Written-off realisation", "No refund recovery where written off on merits by the AD bank or RBI, as reported"]])
         + ul("<strong>Export of services basics:</strong> see " + L("exp", "GST on export of services and LUT") + ".",
              "<strong>FEMA side:</strong> see " + L("fema", "FEMA export rules from 1 October 2026") + ".",
              "<strong>SNRR accounts:</strong> see " + L("snrr", "SNRR and company accounts") + ".")),
        ("/ What service exporters should do", "Practical points.",
         ul("<strong>Check the account:</strong> confirm the foreign client pays into a Vostro, SNRR or other permitted channel.",
            "<strong>Keep bank evidence:</strong> retain FIRCs or bank advices showing the account and source of funds.",
            "<strong>Pending refunds:</strong> cite the circular where a refund was held for rupee receipts - see " + L("refund", "GST refunds for exporters") + ".",
            "<strong>Set-offs:</strong> document any netting of receivables and payables and the FEMA basis for it.",
            "<strong>Invoices and LUT:</strong> keep the export invoice and LUT in order for each period.",
            "<strong>Other October circulars:</strong> see " + L("nov", "GST changes from 1 November 2026") + ".")
         + call_box("export of services and INR receipts", ["Export status check",
                                                           "Bank evidence and FIRC review",
                                                           "Refund applications and replies",
                                                           "Set-off documentation",
                                                           "FEMA export reporting"],
                    "GSTIN, receiving account, invoices, refunds or notices.")
         + sources("CBIC Circular 263/09/2026-GST dated 26 October 2026; Circular 202/14/2023-GST; IGST Act section 2(6); FEMA export regulations 2026; CorpLawUpdates, Taxscan, A2Z Taxcorp, TaxGuru, Taxmann, worldtradescanner.")),
    ],
    faqs=[("Is export of services paid in INR still an export under GST?", "Yes, where payment is received in a manner permitted by the RBI; Circular 263/09/2026-GST confirms receipts in Special Rupee Vostro and SNRR accounts qualify."),
          ("What did Circular 263/09/2026 add to Circular 202/14/2023?", "Circular 202 covered Special Rupee Vostro accounts; Circular 263 extends the approach to other repatriable rupee accounts such as SNRR."),
          ("Which GST provision does this relate to?", "The receipt-of-payment condition in section 2(6)(iv) of the IGST Act."),
          ("Can export receivables be set off against payables?", "Commentary reports the circular accepts set-off arrangements - check the conditions and FEMA basis for your case."),
          ("What if realisation was written off?", "As reported, no refund recovery should start where the non-realisation was written off on merits by the AD bank or RBI."),
          ("What should I send to start?", "WhatsApp +91 78018 87130 or email info@bharatquantumprospera.com with your receiving account and refund status. Or book a call directly.")],
    related=[(P["exp"], "GST on export of services"),
             (P["fema"], "FEMA export rules from 1 October 2026"),
             (P["refund"], "GST refunds for exporters"),
             (P["snrr"], "SNRR and company accounts")],
    cta_h="Paid in rupees by foreign clients?", cta_b=C,
    keywords="circular 263/09/2026, export of services inr payment gst, snrr account export of services, special rupee vostro gst export, section 2(6)(iv) igst, export proceeds in rupees gst, gst refund inr receipt export, circular 202/14/2023 vostro, set off export receivables gst, service export payment condition gst 2026",
    desc="Export of services paid in INR 2026: CBIC Circular 263/09/2026-GST (26 October 2026) clarifies section 2(6)(iv) IGST - rupee receipts in Special Rupee Vostro and SNRR accounts qualify; extends Circular 202/14/2023; set-off and written-off realisation points as reported; what exporters should do.",
    howto={"name": "How service exporters should apply Circular 263", "description": "Check, evidence, claim, document.", "steps": [
        {"name": "Check", "text": "Confirm the client pays into a permitted rupee account."},
        {"name": "Evidence", "text": "Keep bank advices showing the account and source."},
        {"name": "Claim", "text": "File or pursue refunds citing the circular."},
        {"name": "Document", "text": "Record any set-off and its FEMA basis."}]})]

for p in PAGES:
    html = page(slug=p["slug"], title=p["title"], description=p["desc"], keywords=p["keywords"], hero_kicker=p["kicker"],
                hero_title_html=f'{p["title"]}, <em>{p["em"]}</em>', hero_lead=p["lead"], sections=p["sections"], faqs=p["faqs"],
                related=[(h, "Related", t) for h, t in p["related"]], cta_headline=p["cta_h"], cta_body=p["cta_b"], howto=p["howto"])
    write_page(p["slug"], html)
print("Batch WL complete")
