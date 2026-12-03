# -*- coding: utf-8 -*-
"""Batch XJ (3 Dec 2026): customs reforms for courier and e-commerce trade from 1 April 2026 - re-import of returned / rejected export goods
(including e-commerce returns), return to origin for uncleared imports, courier export value cap removed. Verified from 2+ sources: CBIC
operationalised courier / e-commerce reforms from 1 April 2026 (Tribune; Lokmat; Swarajya; TaxGuru; PIB document); goods uncleared or
unclaimed for more than 15 days and not prohibited, restricted or under enforcement hold may be returned to origin under a simplified
procedure (Tribune; Swarajya; TaxTMI); re-import of returned or rejected goods, including e-commerce returns, moved to a risk-based approach
with a dedicated return module in the Express Cargo Clearance System (Tribune; Lokmat; TaxGuru); re-import exemption Notification
45/2017-Customs amended by Notification 08/2026-Customs dated 30 March 2026 (Texprocil E-Serve; search summary of TaxTMI) - attributed; per-
consignment value cap on courier exports removed (Tribune; TaxGuru; CAclubindia - see existing page); circular number differs across
sources (17/2026 vs 1/2026) - NOT stated. Circular 21/2026-Customs on Hormuz-returned containers - temporary, NOT covered. No fees."""
import advisory_lib as A
from advisory_lib import ul, table, call_box, sources
from build_lib import page, write_page

A.UPDATED = "Last updated: 3 December 2026."
SLUG = "ecommerce-export-returns-re-import-customs-india-2026-risk-based-courier-return-module-notification-08-2026-return-to-origin-uncleared-imports-15-days"

P = {
    "courier": "gst-refund-for-courier-and-postal-exporters-from-1-november-2026-rs-1000-minimum-removed-section-54-14-igst-paid-exports-etsy-amazon-global-small-exporters.html",
    "start": "how-to-start-export-business-india-iec-gst-lut-rcmc-ad-code-documents-payment-realisation-2026.html",
    "d2c": "best-ca-d2c-ecommerce-india-2026.html",
    "artisan": "gst-for-artisans-handicraft-sellers-india-2026-inter-state-registration-exemption-notification-3-2018-pan-e-way-bill-etsy-amazon-instagram-44ad.html",
}
def L(k, t):
    return f'<a href="{P[k]}">{t}</a>'

C = ("WhatsApp +91 78018 87130 or email info@bharatquantumprospera.com with your IEC, GSTIN, how you ship (courier, post or cargo), "
     "the marketplaces you sell on and how many returns come back. Or book a call directly.")
PAGES = [dict(
    slug=SLUG,
    title="E-Commerce Export Returns and Re-Import Through Customs (2026): Risk-Based Courier Return Module, Notification 08/2026 and Return to Origin for Uncleared Imports",
    em="returns from abroad used to be the costliest part of selling online - customs has simplified them.",
    kicker="/ Etsy, Amazon Global and D2C exporters, courier sellers &middot; Customs &middot; Updated 2026-12-03",
    lead=("<strong>From 1 April 2026, CBIC put in place a package of reforms for courier and e-commerce trade. Re-import of returned or rejected export goods - including e-commerce returns - now follows a risk-based approach with a dedicated return module in the Express Cargo Clearance System, and the re-import exemption notification was amended by Notification 08/2026-Customs, as reported. "
          "Goods that stay uncleared or unclaimed for more than 15 days, and are not prohibited, restricted or under an enforcement hold, can be returned to origin under a simplified procedure. "
          "The per-consignment value cap on courier exports was also removed. For small exporters, the paperwork on returns now decides whether they come back duty-free.</strong>"),
    sections=[
        ("/ The reforms at a glance", "What changed from 1 April 2026.",
         table(["Point", "Position"], [
             ["Effective", "1 April 2026"],
             ["Re-import of returns", "Risk-based approach for returned or rejected goods, including e-commerce returns"],
             ["System", "Dedicated return module in the Express Cargo Clearance System"],
             ["Notification", "Re-import exemption notification amended by Notification 08/2026-Customs, as reported"],
             ["Uncleared imports", "Return to origin under a simplified procedure after 15 days, if not prohibited, restricted or on hold"],
             ["Courier exports", "Per-consignment value cap removed"],
             ["Circular", "Circular number reported differently across sources - check the CBIC text"]])
         + ul("<strong>Small-parcel refunds:</strong> see " + L("courier", "GST refund for courier and postal exporters") + ".",
              "<strong>Starting exports:</strong> see " + L("start", "how to start an export business") + ".",
              "<strong>Marketplace sellers:</strong> see " + L("artisan", "GST for artisans and handicraft sellers") + ".")),
        ("/ What exporters should do", "Practical points.",
         ul("<strong>Keep export proof:</strong> keep the original export declaration, invoice and tracking for every parcel that may return.",
            "<strong>Match the return:</strong> make sure the returned item can be linked to the original export.",
            "<strong>GST side:</strong> account for returns in GSTR-1 with credit notes and check any refund already claimed.",
            "<strong>Export incentives:</strong> returned goods may affect incentives already availed - review before re-import.",
            "<strong>Imports stuck at customs:</strong> know the return-to-origin route for uncleared consignments.",
            "<strong>D2C brands:</strong> see " + L("d2c", "CA for D2C and e-commerce") + ".")
         + call_box("e-commerce export returns", ["Return documentation process",
                                                  "Re-import exemption checks",
                                                  "GST credit notes and refunds",
                                                  "Incentive reversal review",
                                                  "Courier export compliance"],
                    "IEC, GSTIN, shipping route, returns volume.")
         + sources("CBIC courier and e-commerce reforms effective 1 April 2026; Notification 45/2017-Customs as amended by Notification 08/2026-Customs; Tribune, Lokmat, Swarajya, TaxGuru, TaxTMI, Texprocil, CAclubindia.")),
    ],
    faqs=[("How are e-commerce export returns re-imported now?", "From 1 April 2026, through a risk-based approach with a dedicated return module in the Express Cargo Clearance System."),
          ("Which notification changed re-import of returned goods?", "The re-import exemption Notification 45/2017-Customs was amended by Notification 08/2026-Customs, as reported."),
          ("What happens to imports left uncleared at customs?", "Goods uncleared for more than 15 days and not prohibited, restricted or on hold can be returned to origin under a simplified procedure."),
          ("Is there still a value cap on courier exports?", "No. The per-consignment value cap on courier exports was removed from 1 April 2026."),
          ("Do returns affect GST?", "Yes. Returns need credit notes in GSTR-1 and a check of any refund already claimed."),
          ("What should I send to start?", "WhatsApp +91 78018 87130 or email info@bharatquantumprospera.com with your IEC and shipping route. Or book a call directly.")],
    related=[(P["courier"], "GST refund for courier exporters"),
             (P["start"], "How to start an export business"),
             (P["d2c"], "CA for D2C and e-commerce"),
             (P["artisan"], "GST for artisans and handicraft sellers")],
    cta_h="Selling abroad online and handling returns?", cta_b=C,
    keywords="ecommerce export returns customs india, re-import returned goods courier 2026, notification 08/2026 customs re-import, return to origin uncleared imports 15 days, express cargo clearance system return module, etsy returns india customs, amazon global returns re-import, courier export reforms april 2026, re-import exemption 45/2017 amended, rejected export goods re-import",
    desc="E-commerce export returns through customs from 1 April 2026: risk-based re-import of returned or rejected goods with a courier return module (re-import exemption amended by Notification 08/2026-Customs, as reported); return to origin for imports uncleared over 15 days; courier export value cap removed.",
    howto={"name": "How to handle e-commerce export returns", "description": "Record, link, account, review.", "steps": [
        {"name": "Record", "text": "Keep export documents for every parcel."},
        {"name": "Link", "text": "Link each return to its original export."},
        {"name": "Account", "text": "Issue GST credit notes and check refunds."},
        {"name": "Review", "text": "Check incentives already availed on returned goods."}]})]

for p in PAGES:
    html = page(slug=p["slug"], title=p["title"], description=p["desc"], keywords=p["keywords"], hero_kicker=p["kicker"],
                hero_title_html=f'{p["title"]}, <em>{p["em"]}</em>', hero_lead=p["lead"], sections=p["sections"], faqs=p["faqs"],
                related=[(h, "Related", t) for h, t in p["related"]], cta_headline=p["cta_h"], cta_body=p["cta_b"], howto=p["howto"])
    write_page(p["slug"], html)
print("Batch XJ complete")
