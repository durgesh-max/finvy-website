# -*- coding: utf-8 -*-
"""Batch WY (2 Dec 2026): GST refund for courier and postal exporters - the Rs 1,000 minimum under section 54(14) of the CGST Act no longer
applies to refunds on goods exported with payment of tax, from 1 November 2026. Verified from 2+ sources: section 54(14) earlier barred
refunds under sub-sections (5) and (6) below one thousand rupees (statute text; Taxscan; CAclubindia); the Finance Act 2026 amendment removes
that threshold for refunds relating to goods exported out of India with payment of tax (Taxscan; CAclubindia; TaxGuru; AMLegals); in force
from 1 November 2026 under Notification 03/2026-Central Tax dated 26 October 2026 (Taxscan; Lakshmikumaran & Sridharan; TaxGuru); the GST
Council presented it as relief for low-value courier and postal / e-commerce exports (CAclubindia; FreePressJournal; BizzBuzz); the
threshold is not removed for all other refunds (commentary) - attributed. Customs: the Rs 10 lakh per-consignment value cap on courier
exports removed from 1 April 2026 (Notification 34/2026-Customs (N.T.) dated 31 March 2026 as one circular reports; Tribune; CAclubindia;
TaxGuru; FreePressJournal) - notification number attributed. No fees. No refund timelines restated."""
import advisory_lib as A
from advisory_lib import ul, table, call_box, sources
from build_lib import page, write_page

A.UPDATED = "Last updated: 2 December 2026."
SLUG = "gst-refund-for-courier-and-postal-exporters-from-1-november-2026-rs-1000-minimum-removed-section-54-14-igst-paid-exports-etsy-amazon-global-small-exporters"

P = {
    "refund": "gst-refund-for-exporters-igst-paid-or-lut-unused-itc-rfd-01-shipping-bill-time-limit-documents-2026.html",
    "lut": "is-lut-mandatory-for-export-of-goods-gst-rfd-11-rule-96a-export-without-igst-vs-igst-refund-3-months-sez-eligibility-2026.html",
    "nov": "gst-changes-from-1-november-2026-57th-gst-council-cbic-circulars.html",
    "artisan": "gst-for-artisans-handicraft-sellers-india-2026-inter-state-registration-exemption-notification-3-2018-pan-e-way-bill-etsy-amazon-instagram-44ad.html",
    "r9610": "rule-96-10-omitted-retrospectively-exporters-igst-refund-circular-264-2026.html",
}
def L(k, t):
    return f'<a href="{P[k]}">{t}</a>'

C = ("WhatsApp +91 78018 87130 or email info@bharatquantumprospera.com with your GSTIN, how you export (courier, post or cargo), "
     "whether you pay IGST or use an LUT, and any refunds stuck or rejected. Or book a call directly.")
PAGES = [dict(
    slug=SLUG,
    title="GST Refund for Courier and Postal Exporters From 1 November 2026: Rs 1,000 Minimum Removed Under Section 54(14) for IGST-Paid Exports",
    em="small parcels sold abroad no longer fall below the refund floor.",
    kicker="/ Etsy, Amazon Global and D2C exporters, artisans, small manufacturers &middot; GST export refunds &middot; Updated 2026-12-02",
    lead=("<strong>Section 54(14) of the CGST Act used to bar any refund below one thousand rupees - a problem for sellers shipping low-value parcels abroad by courier or post, where the IGST on each shipment is small. "
          "The Finance Act 2026 amendment removes that threshold for refunds on goods exported with payment of tax, and Notification 03/2026-Central Tax brought it into force from 1 November 2026. "
          "Separately, customs removed the per-consignment value cap on courier exports from 1 April 2026. Together, these make courier and postal exports more workable for small exporters - if the paperwork is right.</strong>"),
    sections=[
        ("/ The changes at a glance", "What applies now.",
         table(["Point", "Position"], [
             ["Earlier rule", "Section 54(14): no refund under sub-sections (5) and (6) if the amount was below one thousand rupees"],
             ["Change", "Threshold removed for refunds on goods exported out of India with payment of tax"],
             ["Legal basis", "Finance Act 2026 amendment to section 54, in force from 1 November 2026 (Notification 03/2026-Central Tax)"],
             ["Other refunds", "Commentary says the threshold is not removed for all other refunds"],
             ["Customs courier cap", "Per-consignment value cap on courier exports removed from 1 April 2026"],
             ["Who benefits", "Low-value courier, postal and e-commerce exporters paying IGST"]])
         + ul("<strong>General export refunds:</strong> see " + L("refund", "GST refund for exporters") + ".",
              "<strong>IGST or LUT:</strong> see " + L("lut", "is LUT mandatory for export of goods") + ".",
              "<strong>Rule 96(10):</strong> see " + L("r9610", "rule 96(10) omitted retrospectively") + ".")),
        ("/ What small exporters should do", "Practical points.",
         ul("<strong>Pick a route:</strong> export with IGST and claim refund, or under an LUT without tax - each has its own paperwork.",
            "<strong>Match the data:</strong> invoice, shipping bill or postal bill, and GSTR-1 export details must agree.",
            "<strong>Courier and post:</strong> check the export declaration filed by the courier or postal channel carries your GSTIN and invoice.",
            "<strong>Old small claims:</strong> take advice on refunds below the old floor for exports before 1 November 2026.",
            "<strong>Artisans and marketplace sellers:</strong> see " + L("artisan", "GST for artisans and handicraft sellers") + ".",
            "<strong>Other November changes:</strong> see " + L("nov", "GST changes from 1 November 2026") + ".")
         + call_box("GST refunds for small exporters", ["IGST vs LUT route choice",
                                                       "Export data reconciliation",
                                                       "Refund claims and follow-up",
                                                       "Rejected or stuck refunds",
                                                       "Courier and postal export paperwork"],
                    "GSTIN, export route, shipping data, refund status.")
         + sources("CGST Act section 54(14) as amended by the Finance Act 2026; Notification 03/2026-Central Tax dated 26 October 2026; 57th GST Council; customs courier export reforms effective 1 April 2026; Taxscan, CAclubindia, TaxGuru, AMLegals, Lakshmikumaran & Sridharan, Tribune, FreePressJournal.")),
    ],
    faqs=[("Is the Rs 1,000 minimum for GST refunds removed for exporters?", "Yes, for refunds on goods exported with payment of tax, from 1 November 2026 under the Finance Act 2026 amendment to section 54(14)."),
          ("Does this help courier and postal exporters?", "Yes. Low-value courier and postal shipments often had IGST below the old floor; the GST Council presented the change as relief for them."),
          ("Is the minimum removed for all GST refunds?", "Commentary says no - the relaxation covers refunds on goods exported with payment of tax."),
          ("From when does it apply?", "From 1 November 2026, under Notification 03/2026-Central Tax dated 26 October 2026."),
          ("Is there still a value cap on courier exports?", "The per-consignment value cap on courier exports was removed by customs from 1 April 2026."),
          ("What should I send to start?", "WhatsApp +91 78018 87130 or email info@bharatquantumprospera.com with your GSTIN and export route. Or book a call directly.")],
    related=[(P["refund"], "GST refund for exporters"),
             (P["lut"], "Is LUT mandatory for export of goods"),
             (P["artisan"], "GST for artisans and handicraft sellers"),
             (P["nov"], "GST changes from 1 November 2026")],
    cta_h="Exporting small parcels by courier or post?", cta_b=C,
    keywords="gst refund courier export 2026, rs 1000 minimum gst refund removed, section 54(14) amendment, igst refund small exporters, postal export gst refund, etsy seller gst refund india, ecommerce export igst refund, courier export 10 lakh cap removed, finance act 2026 gst refund export, notification 03/2026 central tax refund",
    desc="GST refund for courier and postal exporters from 1 November 2026: the Rs 1,000 minimum under section 54(14) no longer applies to refunds on goods exported with payment of tax (Finance Act 2026, Notification 03/2026-Central Tax); customs removed the courier export value cap from 1 April 2026.",
    howto={"name": "How small exporters can claim IGST refunds", "description": "Choose, match, file, follow up.", "steps": [
        {"name": "Choose", "text": "Decide between IGST-paid export and LUT."},
        {"name": "Match", "text": "Reconcile invoices, shipping or postal bills and GSTR-1."},
        {"name": "File", "text": "Claim the refund through the applicable route."},
        {"name": "Follow up", "text": "Track the claim and reply to any deficiency memo."}]})]

for p in PAGES:
    html = page(slug=p["slug"], title=p["title"], description=p["desc"], keywords=p["keywords"], hero_kicker=p["kicker"],
                hero_title_html=f'{p["title"]}, <em>{p["em"]}</em>', hero_lead=p["lead"], sections=p["sections"], faqs=p["faqs"],
                related=[(h, "Related", t) for h, t in p["related"]], cta_headline=p["cta_h"], cta_body=p["cta_b"], howto=p["howto"])
    write_page(p["slug"], html)
print("Batch WY complete")
