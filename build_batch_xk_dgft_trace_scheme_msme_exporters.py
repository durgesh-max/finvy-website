# -*- coding: utf-8 -*-
"""Batch XK (3 Dec 2026): DGFT TRACE scheme under the Export Promotion Mission - reimbursement of testing, inspection and certification costs
for MSME exporters. Verified from 2+ sources: TRACE (Trade Regulations, Accreditation and Compliance Enablement) launched by DGFT under Trade
Notice 26/2025-26 dated 20 February 2026 under the Export Promotion Mission (TaxGuru; PIB backgrounder; Texprocil) - support prospective for
certifications, testing or inspections on or after 20 February 2026 (TaxGuru; PIB); covers testing, inspection, certification, audits and
traceability costs for international market access (PIB; TaxGuru; AngelOne); eligible - MSMEs with IEC and Udyam registration, applying online
with DGFT (TaxGuru; Texprocil); launch rates - 60% of eligible costs for the positive list and 75% for the priority positive list (TaxGuru;
AngelOne) - stated as launch rates; later revision reported raising support up to 95% for micro and small enterprises (KNN; busy.in; Texprocil
references Trade Notice 09/2026-27) - attributed; eligible list expanded from 462 to 600 entries in November 2026 (Taxscan; TaxGuru) -
trade notice number attributed. Rupee caps NOT stated. Applicability date of the later revision conflicts - NOT stated. No fees."""
import advisory_lib as A
from advisory_lib import ul, table, call_box, sources
from build_lib import page, write_page

A.UPDATED = "Last updated: 3 December 2026."
SLUG = "dgft-trace-scheme-msme-exporters-reimbursement-testing-inspection-certification-costs-export-promotion-mission-2026-positive-list-600-entries-iec-udyam"

P = {
    "start": "how-to-start-export-business-india-iec-gst-lut-rcmc-ad-code-documents-payment-realisation-2026.html",
    "rodtep": "rodtep-vs-duty-drawback-india-exporters-rodtep-rates-extended-31-december-2026-e-scrips-all-industry-drawback-rates-brand-rate-shipping-bill-2026.html",
    "aa": "advance-authorisation-scheme-india-ftp-2023-duty-free-inputs-sion-value-addition-export-obligation-igst-pre-import-condition-cosmo-films-2026.html",
    "returns": "ecommerce-export-returns-re-import-customs-india-2026-risk-based-courier-return-module-notification-08-2026-return-to-origin-uncleared-imports-15-days.html",
}
def L(k, t):
    return f'<a href="{P[k]}">{t}</a>'

C = ("WhatsApp +91 78018 87130 or email info@bharatquantumprospera.com with your IEC, Udyam number, the markets you export to and the "
     "tests or certifications you need or have done since February 2026. Or book a call directly.")
PAGES = [dict(
    slug=SLUG,
    title="DGFT TRACE Scheme for MSME Exporters (2026): Reimbursement of Testing, Inspection and Certification Costs Under the Export Promotion Mission",
    em="the cost of meeting foreign standards can now be partly reimbursed - if you claim it right.",
    kicker="/ MSME exporters with IEC and Udyam &middot; Export incentives &middot; Updated 2026-12-03",
    lead=("<strong>TRACE - Trade Regulations, Accreditation and Compliance Enablement - was launched by DGFT under the Export Promotion Mission through Trade Notice 26/2025-26 of 20 February 2026. "
          "It reimburses part of the cost MSME exporters incur on testing, inspection, certification, audits and traceability needed for foreign market access, for work done on or after 20 February 2026. "
          "At launch, support was 60% of eligible costs for the positive list and 75% for the priority positive list; a later revision is reported to raise support to up to 95% for micro and small enterprises. "
          "In November 2026 the eligible list was reported expanded from 462 to 600 entries. Eligibility needs IEC and Udyam registration and an online application with DGFT.</strong>"),
    sections=[
        ("/ The scheme at a glance", "What TRACE covers.",
         table(["Point", "Position"], [
             ["Scheme", "TRACE under the Export Promotion Mission (DGFT)"],
             ["Launched", "Trade Notice 26/2025-26, 20 February 2026"],
             ["Covers", "Testing, inspection, certification, audits and traceability for foreign market access"],
             ["Applies to", "Work done on or after 20 February 2026"],
             ["Who", "MSMEs with IEC and Udyam registration"],
             ["Launch support", "60% (positive list) and 75% (priority positive list) of eligible costs"],
             ["Later revision", "Up to 95% for micro and small enterprises, as reported"],
             ["Eligible list", "Expanded from 462 to 600 entries in November 2026, as reported"]])
         + ul("<strong>Starting out:</strong> see " + L("start", "how to start an export business") + ".",
              "<strong>Other export support:</strong> see " + L("rodtep", "RoDTEP and duty drawback") + ".",
              "<strong>Duty-free inputs:</strong> see " + L("aa", "Advance Authorisation") + ".")),
        ("/ How to claim it", "Practical points.",
         ul("<strong>Check the list:</strong> confirm the test or certification is on the positive or priority list for your market.",
            "<strong>Keep invoices:</strong> keep the lab or certifier invoice, payment proof and the certificate itself.",
            "<strong>Match dates:</strong> only work on or after 20 February 2026 qualifies; check which revision applies to your case.",
            "<strong>Apply online:</strong> file with DGFT using your IEC and Udyam details.",
            "<strong>Plan certifications:</strong> line up EU, US or other market tests knowing part of the cost may come back.",
            "<strong>E-commerce sellers:</strong> see " + L("returns", "export returns through customs") + ".")
         + call_box("TRACE claims for MSME exporters", ["Eligibility and list check",
                                                       "Claim preparation and filing",
                                                       "IEC and Udyam updates",
                                                       "Export incentive planning",
                                                       "Documentation reviews"],
                    "IEC, Udyam, markets, tests done.")
         + sources("DGFT Trade Notice 26/2025-26 dated 20 February 2026 and later trade notices under the Export Promotion Mission; PIB backgrounder; TaxGuru, Taxscan, KNN India, AngelOne, busy.in, Texprocil.")),
    ],
    faqs=[("What is the DGFT TRACE scheme?", "A scheme under the Export Promotion Mission that reimburses part of MSME exporters' testing, inspection, certification and traceability costs."),
          ("Who can claim TRACE support?", "MSMEs with IEC and Udyam registration, applying online with DGFT."),
          ("From when does TRACE apply?", "To certifications, testing or inspections done on or after 20 February 2026."),
          ("How much is reimbursed?", "At launch, 60% for the positive list and 75% for the priority positive list; a later revision reportedly raises support up to 95% for micro and small enterprises."),
          ("How many tests and certifications are eligible?", "The eligible list was reported expanded from 462 to 600 entries in November 2026."),
          ("What should I send to start?", "WhatsApp +91 78018 87130 or email info@bharatquantumprospera.com with your IEC, Udyam number and markets. Or book a call directly.")],
    related=[(P["start"], "How to start an export business"),
             (P["rodtep"], "RoDTEP and duty drawback"),
             (P["aa"], "Advance Authorisation"),
             (P["returns"], "E-commerce export returns")],
    cta_h="MSME exporter paying for tests and certifications?", cta_b=C,
    keywords="trace scheme dgft, export promotion mission trace, msme exporter certification reimbursement, testing inspection certification reimbursement export, trade notice 26/2025-26, trace scheme positive list, trace scheme 95 percent, dgft trace application, export compliance cost support msme, trace scheme 600 entries",
    desc="DGFT TRACE scheme 2026: Export Promotion Mission support reimbursing MSME exporters' testing, inspection, certification and traceability costs (Trade Notice 26/2025-26, from 20 February 2026); launch rates 60% / 75%, later reportedly up to 95% for micro and small; list expanded to 600 entries; IEC and Udyam needed.",
    howto={"name": "How MSME exporters claim TRACE reimbursement", "description": "Check, document, apply, track.", "steps": [
        {"name": "Check", "text": "Confirm the test or certification is on the eligible list."},
        {"name": "Document", "text": "Keep invoices, payment proof and certificates."},
        {"name": "Apply", "text": "Apply online with DGFT using IEC and Udyam."},
        {"name": "Track", "text": "Follow the claim to disbursement."}]})]

for p in PAGES:
    html = page(slug=p["slug"], title=p["title"], description=p["desc"], keywords=p["keywords"], hero_kicker=p["kicker"],
                hero_title_html=f'{p["title"]}, <em>{p["em"]}</em>', hero_lead=p["lead"], sections=p["sections"], faqs=p["faqs"],
                related=[(h, "Related", t) for h, t in p["related"]], cta_headline=p["cta_h"], cta_body=p["cta_b"], howto=p["howto"])
    write_page(p["slug"], html)
print("Batch XK complete")
