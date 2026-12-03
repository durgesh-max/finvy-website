# -*- coding: utf-8 -*-
"""Batch XL (3 Dec 2026): Export Promotion Mission - Niryat Protsahan export credit support for MSME exporters (interest subvention on pre-
and post-shipment rupee export credit; CGTMSE collateral guarantee). Verified from 2+ sources: Export Promotion Mission approved by Cabinet on
12 November 2025 with two sub-schemes - Niryat Protsahan (trade finance: interest subvention, export factoring, collateral guarantee) and
Niryat Disha (non-financial enablers) (PIB backgrounder; Vikaspedia; Drishti); first interventions launched early January 2026 - interest
subvention on pre- and post-shipment rupee export credit from eligible lenders, and collateral guarantee support for export credit with
CGTMSE (News On Air; AngelOne; IBEF); interest subvention of 2.75% on interest cost (PIB backgrounder; IIBF interest support brochure) -
stated with source; seven more interventions launched in February 2026, including TRACE (Business Today; AngelOne; Drishti); credit card for
e-commerce exporters listed as a sub-component - terms NOT found - stated as listed only. Total outlay and caps NOT stated. Validity period
conflicts across sources - NOT stated. No fees."""
import advisory_lib as A
from advisory_lib import ul, table, call_box, sources
from build_lib import page, write_page

A.UPDATED = "Last updated: 3 December 2026."
SLUG = "export-promotion-mission-niryat-protsahan-msme-exporters-interest-subvention-pre-post-shipment-rupee-export-credit-cgtmse-collateral-guarantee-2026"

P = {
    "trace": "dgft-trace-scheme-msme-exporters-reimbursement-testing-inspection-certification-costs-export-promotion-mission-2026-positive-list-600-entries-iec-udyam.html",
    "udyam": "udyam-msme-registration-benefits-india-2026.html",
    "start": "how-to-start-export-business-india-iec-gst-lut-rcmc-ad-code-documents-payment-realisation-2026.html",
    "rodtep": "rodtep-vs-duty-drawback-india-exporters-rodtep-rates-extended-31-december-2026-e-scrips-all-industry-drawback-rates-brand-rate-shipping-bill-2026.html",
}
def L(k, t):
    return f'<a href="{P[k]}">{t}</a>'

C = ("WhatsApp +91 78018 87130 or email info@bharatquantumprospera.com with your IEC, Udyam number, your bank and the export credit "
     "you use or plan to use (pre-shipment or post-shipment). Or book a call directly.")
PAGES = [dict(
    slug=SLUG,
    title="Export Promotion Mission for MSME Exporters (2026): Niryat Protsahan Interest Subvention on Export Credit and CGTMSE Collateral Guarantee",
    em="cheaper, collateral-light export credit - if your bank and paperwork are lined up.",
    kicker="/ MSME exporters, manufacturers and merchant exporters &middot; Export finance &middot; Updated 2026-12-03",
    lead=("<strong>The Export Promotion Mission, approved by the Cabinet on 12 November 2025, has two parts: Niryat Protsahan for trade finance and Niryat Disha for non-financial support. "
          "The first Niryat Protsahan interventions, launched in early January 2026, give interest subvention on pre- and post-shipment rupee export credit from eligible lenders - stated in the PIB backgrounder as 2.75% on interest cost - and a collateral guarantee for export credit run with CGTMSE. "
          "Seven more interventions followed in February 2026, including the TRACE certification support. "
          "For MSME exporters, the benefit flows through the bank, so getting the loan structured and documented correctly matters as much as eligibility.</strong>"),
    sections=[
        ("/ The support at a glance", "What Niryat Protsahan offers.",
         table(["Point", "Position"], [
             ["Mission", "Export Promotion Mission - approved 12 November 2025"],
             ["Sub-schemes", "Niryat Protsahan (trade finance) and Niryat Disha (non-financial enablers)"],
             ["Interest subvention", "On pre- and post-shipment rupee export credit from eligible lenders"],
             ["Rate", "2.75% on interest cost, per the PIB backgrounder"],
             ["Collateral", "Guarantee support for export credit with CGTMSE"],
             ["Launched", "Early January 2026; seven more interventions in February 2026"],
             ["Also listed", "Export factoring and a credit card for e-commerce exporters - terms to be checked"]])
         + ul("<strong>Certification support:</strong> see the " + L("trace", "DGFT TRACE scheme") + ".",
              "<strong>MSME registration:</strong> see " + L("udyam", "Udyam registration benefits") + ".",
              "<strong>Other export support:</strong> see " + L("rodtep", "RoDTEP and duty drawback") + ".")),
        ("/ How to use it", "Practical points.",
         ul("<strong>Talk to your bank:</strong> ask whether your packing credit or post-shipment credit qualifies for subvention.",
            "<strong>Keep Udyam and IEC current:</strong> MSME status and export credentials are the starting point.",
            "<strong>Collateral-light credit:</strong> ask about the CGTMSE-backed guarantee if collateral is the barrier.",
            "<strong>Track realisation:</strong> keep export proceeds realised on time so credit and benefits are not disturbed.",
            "<strong>Combine schemes:</strong> plan finance support alongside RoDTEP, drawback and TRACE.",
            "<strong>New exporters:</strong> see " + L("start", "how to start an export business") + ".")
         + call_box("export finance for MSMEs", ["Export credit structuring",
                                                "Bank documentation",
                                                "Udyam and IEC updates",
                                                "Export proceeds realisation",
                                                "Scheme planning across RoDTEP, TRACE and finance"],
                    "IEC, Udyam, bank, credit type.")
         + sources("Export Promotion Mission (Cabinet approval 12 November 2025); PIB backgrounder February 2026; News On Air, AngelOne, IBEF, Business Today, Drishti, Vikaspedia, IIBF interest support schemes note.")),
    ],
    faqs=[("What is Niryat Protsahan?", "The trade finance sub-scheme of the Export Promotion Mission, covering interest subvention, export factoring and collateral guarantees."),
          ("What interest support is available on export credit?", "Interest subvention on pre- and post-shipment rupee export credit from eligible lenders, stated in the PIB backgrounder as 2.75% on interest cost."),
          ("Is there help with collateral?", "Yes. A collateral guarantee for export credit is run with CGTMSE for MSME exporters."),
          ("When did these measures start?", "The first interventions launched in early January 2026, with seven more in February 2026."),
          ("How do I get the benefit?", "Through your lender - check eligibility of your export credit and keep Udyam and IEC current."),
          ("What should I send to start?", "WhatsApp +91 78018 87130 or email info@bharatquantumprospera.com with your IEC, Udyam and bank details. Or book a call directly.")],
    related=[(P["trace"], "DGFT TRACE scheme"),
             (P["udyam"], "Udyam registration benefits"),
             (P["start"], "How to start an export business"),
             (P["rodtep"], "RoDTEP and duty drawback")],
    cta_h="MSME exporter looking for cheaper export credit?", cta_b=C,
    keywords="export promotion mission niryat protsahan, interest subvention export credit 2026, msme exporter interest subvention 2.75, pre shipment post shipment credit subvention, cgtmse collateral guarantee export credit, niryat disha, export promotion mission msme, packing credit interest subvention 2026, export factoring msme india, credit card for e-commerce exporters",
    desc="Export Promotion Mission for MSME exporters: Niryat Protsahan interest subvention on pre- and post-shipment rupee export credit (2.75% on interest cost per the PIB backgrounder) and CGTMSE collateral guarantee, launched January 2026; Niryat Disha non-financial support; TRACE among February 2026 interventions.",
    howto={"name": "How MSME exporters can use Niryat Protsahan support", "description": "Check, ask, document, realise.", "steps": [
        {"name": "Check", "text": "Confirm MSME status, IEC and export credit type."},
        {"name": "Ask", "text": "Ask your lender about subvention and CGTMSE guarantee."},
        {"name": "Document", "text": "Keep export documents and bank papers in order."},
        {"name": "Realise", "text": "Realise export proceeds on time."}]})]

for p in PAGES:
    html = page(slug=p["slug"], title=p["title"], description=p["desc"], keywords=p["keywords"], hero_kicker=p["kicker"],
                hero_title_html=f'{p["title"]}, <em>{p["em"]}</em>', hero_lead=p["lead"], sections=p["sections"], faqs=p["faqs"],
                related=[(h, "Related", t) for h, t in p["related"]], cta_headline=p["cta_h"], cta_body=p["cta_b"], howto=p["howto"])
    write_page(p["slug"], html)
print("Batch XL complete")
