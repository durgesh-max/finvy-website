# -*- coding: utf-8 -*-
"""Batch XE (3 Dec 2026): Aggregate Annual Turnover (AATO) on the GST portal - amendment window and automatic updation from 1 July 2026.
Verified from 2+ sources: GSTN advisory dated 1 July 2026 (Taxscan; taxo.online; CAclubindia; a2ztaxcorp; thetaxcorp; Jurishour) - advisory
number reported as 666 - not stated; FY 2025-26 AATO amendment requests allowed from 1 to 31 July 2026, with jurisdictional officers reviewing
amended details from 1 to 15 August 2026 (taxo.online; CAclubindia; Taxscan); AATO functionality upgraded from 1 July 2026 so that AATO
updates automatically on the basis of returns filed later, including after the amendment window (taxo.online; CAclubindia; a2ztaxcorp);
earlier the amendment window was in May under an advisory of 2 May 2022 (taxo.online) - attributed; AATO is computed from GSTR-1 / GSTR-3B
filings (gimbooks; CAclubindia) - stated generally. Uses of AATO (e-invoicing, GSTR-9 / 9C, QRMP) linked to existing pages - thresholds NOT
restated here. No fees."""
import advisory_lib as A
from advisory_lib import ul, table, call_box, sources
from build_lib import page, write_page

A.UPDATED = "Last updated: 3 December 2026."
SLUG = "gst-aato-aggregate-annual-turnover-wrong-on-gst-portal-automatic-updation-from-1-july-2026-amendment-window-fy-2025-26-e-invoice-gstr-9c-impact"

P = {
    "einv": "gst-e-invoicing-applicability-5-crore-30-day-reporting-limit-irn-exemptions-cancellation-2026.html",
    "gstr9": "gstr-9-gstr-9c-fy-2025-26-mandatory-optional-tables-notification-05-2026-due-31-december-2026.html",
    "returns": "gst-return-filing-2026-due-dates-gstr-1-gstr-3b-qrmp-cmp-08-gstr-9-process-late-fee.html",
    "lock": "gstr-1a-amendment-return-and-gstr-3b-hard-locking-2026-notification-12-2024-july-2025-non-editable-liability-table-3-2-how-to-correct-errors.html",
}
def L(k, t):
    return f'<a href="{P[k]}">{t}</a>'

C = ("WhatsApp +91 78018 87130 or email info@bharatquantumprospera.com with your GSTIN, the AATO the portal shows, the figure you "
     "expect, and which filings or obligations it is affecting. Or book a call directly.")
PAGES = [dict(
    slug=SLUG,
    title="AATO Wrong on the GST Portal? Aggregate Annual Turnover Now Updates Automatically From 1 July 2026 - Amendment Window, FY 2025-26 and Why It Matters",
    em="the turnover figure the portal holds decides e-invoicing, annual returns and more.",
    kicker="/ Growing businesses, multi-GSTIN companies, e-commerce sellers &middot; GST portal &middot; Updated 2026-12-03",
    lead=("<strong>The GST portal holds an Aggregate Annual Turnover (AATO) figure for every PAN, built from returns filed. "
          "A GSTN advisory of 1 July 2026 opened a window from 1 to 31 July 2026 to request amendments of AATO for FY 2025-26, with jurisdictional officers reviewing changes from 1 to 15 August 2026. "
          "The same advisory upgraded the functionality so that, from 1 July 2026, AATO updates automatically on the basis of returns filed later - including after the window closes. "
          "Because the portal uses AATO for obligations such as e-invoicing and the annual return, a wrong figure can switch on - or off - compliance you did not expect.</strong>"),
    sections=[
        ("/ The advisory at a glance", "What changed for AATO.",
         table(["Point", "Position"], [
             ["Advisory", "GSTN, 1 July 2026"],
             ["AATO", "Aggregate Annual Turnover held on the portal for each PAN, computed from returns"],
             ["Amendment window (FY 2025-26)", "1 to 31 July 2026"],
             ["Officer review", "1 to 15 August 2026"],
             ["Automatic updation", "From 1 July 2026, AATO updates from returns filed later, even after the window"],
             ["Earlier practice", "Amendment window in May under a 2022 advisory, as reported"]])
         + ul("<strong>E-invoicing:</strong> see " + L("einv", "e-invoicing applicability") + ".",
              "<strong>Annual return:</strong> see " + L("gstr9", "GSTR-9 and GSTR-9C for FY 2025-26") + ".",
              "<strong>Return calendar:</strong> see " + L("returns", "GST return due dates") + ".")),
        ("/ What to do if your AATO looks wrong", "Practical points.",
         ul("<strong>Check the figure:</strong> compare the portal AATO with your books across all GSTINs on the PAN.",
            "<strong>Find the cause:</strong> wrong turnover in GSTR-1 or GSTR-3B usually explains a wrong AATO.",
            "<strong>Correct through returns:</strong> with automatic updation, corrected later filings feed the AATO - see " + L("lock", "GSTR-1A and GSTR-3B corrections") + ".",
            "<strong>Watch the knock-on effects:</strong> a higher AATO can trigger e-invoicing or annual return obligations.",
            "<strong>Keep evidence:</strong> keep reconciliations in case an officer queries the figure.",
            "<strong>Multi-state groups:</strong> AATO is PAN-wide, so one GSTIN's error affects all.")
         + call_box("AATO and turnover-linked GST obligations", ["AATO review across GSTINs",
                                                               "GSTR-1 and GSTR-3B corrections",
                                                               "E-invoicing applicability check",
                                                               "GSTR-9 and GSTR-9C filing",
                                                               "Officer queries"],
                    "GSTIN, AATO shown, expected figure, impact.")
         + sources("GSTN advisory dated 1 July 2026 on revision of timeline for amendment of AATO; Taxscan, taxo.online, CAclubindia, a2ztaxcorp, thetaxcorp, Jurishour, Gimbooks.")),
    ],
    faqs=[("What is AATO on the GST portal?", "Aggregate Annual Turnover held on the portal for each PAN, computed from returns filed."),
          ("What was the AATO amendment window for FY 2025-26?", "1 to 31 July 2026, with officer review from 1 to 15 August 2026, under the GSTN advisory of 1 July 2026."),
          ("Does AATO now update automatically?", "Yes. From 1 July 2026, AATO updates on the basis of returns filed later, even after the amendment window."),
          ("Why does a wrong AATO matter?", "The portal uses AATO for turnover-linked obligations such as e-invoicing and the annual return."),
          ("How do I fix a wrong AATO now?", "Correct the underlying returns where the law allows; automatic updation then feeds the corrected figure."),
          ("What should I send to start?", "WhatsApp +91 78018 87130 or email info@bharatquantumprospera.com with your GSTIN and the AATO shown. Or book a call directly.")],
    related=[(P["einv"], "E-invoicing applicability"),
             (P["gstr9"], "GSTR-9 and GSTR-9C for FY 2025-26"),
             (P["returns"], "GST return due dates"),
             (P["lock"], "GSTR-1A and GSTR-3B corrections")],
    cta_h="AATO on the portal does not match your books?", cta_b=C,
    keywords="aato gst portal wrong, aggregate annual turnover gst portal, aato amendment fy 2025-26, gstn advisory aato 1 july 2026, aato automatic updation, aato e-invoicing applicability, how to change aato on gst portal, aato gstr-9c, aato pan level turnover, aato amendment window july 2026",
    desc="AATO wrong on the GST portal: a GSTN advisory of 1 July 2026 set the FY 2025-26 AATO amendment window (1-31 July 2026, officer review 1-15 August) and made AATO update automatically from later returns; why AATO matters for e-invoicing and annual returns.",
    howto={"name": "How to deal with a wrong AATO on the GST portal", "description": "Check, trace, correct, monitor.", "steps": [
        {"name": "Check", "text": "Compare portal AATO with your books across GSTINs."},
        {"name": "Trace", "text": "Find the return figures causing the difference."},
        {"name": "Correct", "text": "Correct the returns where allowed."},
        {"name": "Monitor", "text": "Watch e-invoicing and annual return triggers."}]})]

for p in PAGES:
    html = page(slug=p["slug"], title=p["title"], description=p["desc"], keywords=p["keywords"], hero_kicker=p["kicker"],
                hero_title_html=f'{p["title"]}, <em>{p["em"]}</em>', hero_lead=p["lead"], sections=p["sections"], faqs=p["faqs"],
                related=[(h, "Related", t) for h, t in p["related"]], cta_headline=p["cta_h"], cta_body=p["cta_b"], howto=p["howto"])
    write_page(p["slug"], html)
print("Batch XE complete")
