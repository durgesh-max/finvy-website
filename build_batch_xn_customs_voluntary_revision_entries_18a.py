# -*- coding: utf-8 -*-
"""Batch XN (3 Dec 2026): correcting a bill of entry or shipping bill after clearance - section 18A of the Customs Act and the Customs (Voluntary
Revision of Entries Post Clearance) Regulations 2025. Verified from 2+ sources: regulations notified by Notification 70/2025-Customs (N.T.)
dated 30 October 2025, effective 1 November 2025, under sections 18A and 157 (PDICAI notification copy; Mondaq; SCC Online; Taxscan; Business
Standard); section 18A lets the importer or exporter file an electronic application to revise a bill of entry or shipping bill after
clearance, self-assess the duty and interest, with excess duty treated as a refund claim (TaxTMI; SCC Online; Mondaq); applications go through
the common portal to the proper officer at the port where duty was paid (SCC Online; TaxTMI); revision not allowed where audit, search or
similar proceedings are pending (CBIC Circular 26/2025-Customs - PDICAI copy; SCC Online; TaxGuru); certain refund cases under section 27 carved
out of the electronic route (TaxGuru; TaxTMI) - attributed; regulations prescribe time limits (Business Standard) - periods NOT restated;
application fee NOT stated. No fees."""
import advisory_lib as A
from advisory_lib import ul, table, call_box, sources
from build_lib import page, write_page

A.UPDATED = "Last updated: 3 December 2026."
SLUG = "correct-bill-of-entry-after-customs-clearance-section-18a-voluntary-revision-of-entries-post-clearance-regulations-2025-self-assess-duty-refund-importers-exporters"

P = {
    "aar": "customs-advance-ruling-india-validity-extended-three-to-five-years-section-28j-finance-act-2026-caar-classification-valuation-foreign-supplier-importer.html",
    "igst": "igst-on-import-of-goods-india-calculation-assessable-value-bcd-social-welfare-surcharge-can-i-claim-gst-credit-on-imports-bill-of-entry-2026.html",
    "emi": "eligible-manufacturer-importer-emi-scheme-deferred-customs-duty-payment-india-2026-section-47-circular-08-2026-aeo-portal-monthly-payment-till-march-2028.html",
    "iec": "india-iec-gst-customs-foreign-exporter-importer-2026.html",
}
def L(k, t):
    return f'<a href="{P[k]}">{t}</a>'

C = ("WhatsApp +91 78018 87130 or email info@bharatquantumprospera.com with your IEC, the bill of entry or shipping bill, what was declared, "
     "what it should have been and any audit or notice pending. Or book a call directly.")
PAGES = [dict(
    slug=SLUG,
    title="Made a Mistake in a Bill of Entry or Shipping Bill? Correct It After Customs Clearance Under Section 18A - Voluntary Revision of Entries Regulations 2025",
    em="fix classification, value or duty errors yourself - before customs finds them.",
    kicker="/ Importers, exporters, customs brokers &middot; Customs compliance &middot; Updated 2026-12-03",
    lead=("<strong>Section 18A of the Customs Act, with the Customs (Voluntary Revision of Entries Post Clearance) Regulations 2025 in force from 1 November 2025, lets an importer or exporter revise a bill of entry or shipping bill after the goods are cleared. "
          "The application is filed electronically on the common portal to the officer at the port where duty was paid; you self-assess the revised duty and interest, and any excess duty paid is treated as a refund claim. "
          "Revision is not available where an audit, search or similar proceeding is pending, and the regulations set time limits. "
          "For businesses that find a classification, valuation or exemption error after clearance, this offers a cleaner route than waiting for a demand notice.</strong>"),
    sections=[
        ("/ The facility at a glance", "What section 18A allows.",
         table(["Point", "Position"], [
             ["Law", "Section 18A, Customs Act 1962; Voluntary Revision of Entries Post Clearance Regulations 2025"],
             ["Notified", "Notification 70/2025-Customs (N.T.), 30 October 2025"],
             ["Effective", "1 November 2025"],
             ["What can be revised", "Bills of entry and shipping bills after clearance"],
             ["How", "Electronic application on the common portal to the officer at the port"],
             ["Duty", "Self-assess revised duty and interest; excess treated as a refund claim"],
             ["Not available", "Where audit, search or similar proceedings are pending (Circular 26/2025-Customs)"],
             ["Time limits", "Set by the regulations - check before filing"]])
         + ul("<strong>Avoid errors upfront:</strong> see " + L("aar", "customs advance rulings") + ".",
              "<strong>Duty and IGST on imports:</strong> see " + L("igst", "IGST on import of goods") + ".",
              "<strong>Import basics:</strong> see " + L("iec", "IEC, GST and customs for importers") + ".")),
        ("/ When and how to use it", "Practical points.",
         ul("<strong>Spot errors early:</strong> review bills of entry after clearance for classification, value and exemption mistakes.",
            "<strong>Check eligibility:</strong> make sure no audit, search or proceeding is pending on the entry.",
            "<strong>Work out the duty:</strong> compute revised duty and interest accurately before self-assessing.",
            "<strong>GST side:</strong> revised IGST on imports affects input tax credit - reconcile it.",
            "<strong>Refunds:</strong> where duty was overpaid, track the refund that follows the revision.",
            "<strong>Manufacturer-importers:</strong> see " + L("emi", "EMI deferred customs duty") + ".")
         + call_box("post-clearance corrections", ["Entry review and error mapping",
                                                    "Section 18A application",
                                                    "Duty and interest computation",
                                                    "IGST credit reconciliation",
                                                    "Refund follow-up"],
                    "IEC, entry details, error, pending proceedings.")
         + sources("Customs Act 1962 section 18A; Customs (Voluntary Revision of Entries Post Clearance) Regulations 2025 (Notification 70/2025-Customs (N.T.)); CBIC Circular 26/2025-Customs; Mondaq, SCC Online, TaxTMI, TaxGuru, Taxscan, Business Standard.")),
    ],
    faqs=[("Can I correct a bill of entry after customs clearance?", "Yes. Section 18A and the 2025 regulations allow electronic revision of bills of entry and shipping bills after clearance, from 1 November 2025."),
          ("How is the revised duty paid?", "You self-assess the revised duty and interest; any excess duty paid is treated as a refund claim."),
          ("Where is the application filed?", "Electronically on the common portal to the officer at the port where duty was paid."),
          ("When is revision not allowed?", "Where an audit, search or similar proceeding is pending on the entry."),
          ("Is there a time limit?", "Yes. The regulations set time limits - check them before filing."),
          ("What should I send to start?", "WhatsApp +91 78018 87130 or email info@bharatquantumprospera.com with your IEC and entry details. Or book a call directly.")],
    related=[(P["aar"], "Customs advance ruling"),
             (P["igst"], "IGST on import of goods"),
             (P["emi"], "EMI deferred customs duty"),
             (P["iec"], "IEC, GST and customs for importers")],
    cta_h="Found an error in a cleared bill of entry?", cta_b=C,
    keywords="correct bill of entry after clearance, section 18a customs, voluntary revision of entries post clearance regulations 2025, amend bill of entry after out of charge, revise shipping bill after export, notification 70/2025 customs nt, circular 26/2025 customs, customs self assessment revision, customs refund after revision, bill of entry mistake correction india",
    desc="Correct a bill of entry or shipping bill after customs clearance: section 18A and the Voluntary Revision of Entries Post Clearance Regulations 2025 (Notification 70/2025-Customs (N.T.), from 1 November 2025) allow electronic revision with self-assessed duty and interest; excess treated as refund; barred during audit or search.",
    howto={"name": "How to revise a customs entry after clearance", "description": "Review, check, compute, file.", "steps": [
        {"name": "Review", "text": "Identify the error in the cleared entry."},
        {"name": "Check", "text": "Confirm no audit, search or proceeding is pending and the time limit is open."},
        {"name": "Compute", "text": "Work out revised duty and interest."},
        {"name": "File", "text": "File the electronic revision application on the common portal."}]})]

for p in PAGES:
    html = page(slug=p["slug"], title=p["title"], description=p["desc"], keywords=p["keywords"], hero_kicker=p["kicker"],
                hero_title_html=f'{p["title"]}, <em>{p["em"]}</em>', hero_lead=p["lead"], sections=p["sections"], faqs=p["faqs"],
                related=[(h, "Related", t) for h, t in p["related"]], cta_headline=p["cta_h"], cta_body=p["cta_b"], howto=p["howto"])
    write_page(p["slug"], html)
print("Batch XN complete")
