# -*- coding: utf-8 -*-
"""Batch XF (3 Dec 2026): GST appeal against an order showing NIL or zero demand - GSTN advisory of 7 September 2026. Verified from 2+ sources:
GSTN advisory dated 7 September 2026 removes the portal validation that blocked APL-01 appeals against orders reflecting NIL or zero demand
(taxo.online; TaxGuru; VATupdate; KSandK; TeamLease RegTech; SAG Infotech) - advisory number reported as 671 by one source - not stated; it
replaces an earlier advisory of 3 April 2026 which required taxpayers to get a rectification order first (taxo.online; TaxGuru) -
attributed; typical case - liability disputed, tax paid before the order, order shows the demand as NIL or zero (TaxGuru; KSandK;
ebizfiling); the advisory removes a portal block and does not create a new right of appeal (KSandK) - attributed; if the portal still shows
an error, raise a GST helpdesk ticket (taxo.online; TeamLease). Appeal in FORM GST APL-01 under section 107 within the statutory time limit
(statute - not restated beyond three months, as on existing APL-01 page). Pre-deposit treatment NOT stated. No fees."""
import advisory_lib as A
from advisory_lib import ul, table, call_box, sources
from build_lib import page, write_page

A.UPDATED = "Last updated: 3 December 2026."
SLUG = "gst-appeal-against-nil-demand-or-zero-demand-order-apl-01-gstn-advisory-7-september-2026-tax-paid-before-order-liability-disputed-no-rectification-needed"

P = {
    "apl": "gst-appeal-apl-01-section-107-time-limit-pre-deposit-format-appellate-authority-2026.html",
    "drc07": "gst-demand-order-drc-07-what-to-do-time-barred-unsigned-order-rectification-section-161-payment-drc-03a-appeal-2026.html",
    "hub": "gst-notices-and-litigation-hub-india-2026-drc-01c-asmt-10-audit-summons-74a-drc-07-128a-appeal-apl-01-gstat-stage-by-stage-guide.html",
    "gstat": "gst-appellate-tribunal-gstat-2026-appeal-time-limit-three-months-30-june-2026-backlog-pre-deposit-10-percent-benches-e-courts-portal.html",
}
def L(k, t):
    return f'<a href="{P[k]}">{t}</a>'

C = ("WhatsApp +91 78018 87130 or email info@bharatquantumprospera.com with your GSTIN, the order (DRC-07 or other), the date you received "
     "it, how the tax was paid and the portal error you saw. Or book a call directly.")
PAGES = [dict(
    slug=SLUG,
    title="GST Appeal Against a NIL or Zero Demand Order: GSTN Advisory of 7 September 2026 Lets You File APL-01 Without a Rectification Order",
    em="paid the tax under protest and the order shows nil? You can now appeal on the portal.",
    kicker="/ Businesses that paid disputed GST before the order &middot; GST appeals &middot; Updated 2026-12-03",
    lead=("<strong>Many taxpayers pay a disputed GST amount before the order is passed - to stop interest - and then receive an order confirming the liability but showing the demand as NIL or zero because the tax is already paid. "
          "The GST portal used to block an appeal in FORM GST APL-01 against such orders, and an advisory of 3 April 2026 asked taxpayers to get a rectification order first. "
          "A GSTN advisory dated 7 September 2026 removed that validation, so the appeal can now be filed directly. "
          "One firm notes the advisory removes a portal block and does not create a new right of appeal - the usual appeal time limit still runs from the order.</strong>"),
    sections=[
        ("/ The advisory at a glance", "What changed.",
         table(["Point", "Position"], [
             ["Advisory", "GSTN, 7 September 2026"],
             ["Problem", "Portal blocked APL-01 against orders showing NIL or zero demand"],
             ["Earlier route", "Advisory of 3 April 2026 - get a rectification order first, as reported"],
             ["Now", "Validation removed - appeal can be filed directly"],
             ["Typical case", "Liability disputed, tax paid before the order, order shows NIL or zero demand"],
             ["Right of appeal", "Not new - portal block removed, as one firm notes"],
             ["Still stuck?", "Raise a GST helpdesk ticket with screenshots"]])
         + ul("<strong>Appeal basics:</strong> see " + L("apl", "GST appeal in APL-01") + ".",
              "<strong>Demand orders:</strong> see " + L("drc07", "DRC-07 demand order - what to do") + ".",
              "<strong>Tribunal stage:</strong> see " + L("gstat", "GST Appellate Tribunal") + ".")),
        ("/ What to do with a NIL-demand order", "Practical points.",
         ul("<strong>Check the date:</strong> the appeal time limit runs from the order - do not wait for a rectification.",
            "<strong>Read the order:</strong> confirm what liability is confirmed and how your payment was adjusted.",
            "<strong>File APL-01:</strong> prepare grounds, statement of facts and payment details.",
            "<strong>Keep payment proof:</strong> keep DRC-03 or ledger entries showing the tax paid before the order.",
            "<strong>Portal error:</strong> if the portal still blocks the appeal, raise a helpdesk ticket and keep the reference.",
            "<strong>Full map:</strong> see the " + L("hub", "GST notices and litigation hub") + ".")
         + call_box("GST appeals against NIL-demand orders", ["Order review and grounds",
                                                              "APL-01 drafting and filing",
                                                              "Payment and ledger reconciliation",
                                                              "Helpdesk escalation",
                                                              "Hearing representation"],
                    "GSTIN, order, payment details, portal error.")
         + sources("GSTN advisory dated 7 September 2026 on appeals against orders reflecting NIL or zero demand; CGST Act section 107; taxo.online, TaxGuru, VATupdate, KSandK, TeamLease RegTech, SAG Infotech, ebizfiling.")),
    ],
    faqs=[("Can I file a GST appeal against an order showing NIL demand?", "Yes. A GSTN advisory of 7 September 2026 removed the portal validation that blocked APL-01 against NIL or zero demand orders."),
          ("Do I need a rectification order first?", "Not any more. The earlier April 2026 route of getting a rectification first has been replaced."),
          ("Why would an order show NIL demand?", "Usually because the disputed tax was paid before the order, so the confirmed demand shows as NIL or zero."),
          ("Does the time limit for appeal still apply?", "Yes. The advisory removes a portal block; the usual appeal time limit runs from the order."),
          ("What if the portal still shows an error?", "Raise a GST helpdesk ticket with screenshots and keep the reference."),
          ("What should I send to start?", "WhatsApp +91 78018 87130 or email info@bharatquantumprospera.com with your GSTIN and the order. Or book a call directly.")],
    related=[(P["apl"], "GST appeal in APL-01"),
             (P["drc07"], "DRC-07 demand order"),
             (P["hub"], "GST notices and litigation hub"),
             (P["gstat"], "GST Appellate Tribunal")],
    cta_h="Order shows nil demand but you dispute the liability?", cta_b=C,
    keywords="gst appeal nil demand order, apl-01 zero demand, gstn advisory 7 september 2026 appeal, appeal when tax already paid gst, nil demand order appeal portal error, rectification not required gst appeal, drc-07 nil demand appeal, gst appeal paid under protest, apl-01 validation removed, gst appeal zero demand 2026",
    desc="GST appeal against a NIL or zero demand order: a GSTN advisory of 7 September 2026 removed the portal validation blocking APL-01 where the order shows NIL demand (tax paid before the order); no rectification order needed; usual appeal time limit applies; helpdesk if errors persist.",
    howto={"name": "How to appeal a NIL-demand GST order", "description": "Review, prepare, file, escalate.", "steps": [
        {"name": "Review", "text": "Read the order and note the date."},
        {"name": "Prepare", "text": "Draft grounds and attach payment proof."},
        {"name": "File", "text": "File APL-01 within the time limit."},
        {"name": "Escalate", "text": "Raise a helpdesk ticket if the portal blocks it."}]})]

for p in PAGES:
    html = page(slug=p["slug"], title=p["title"], description=p["desc"], keywords=p["keywords"], hero_kicker=p["kicker"],
                hero_title_html=f'{p["title"]}, <em>{p["em"]}</em>', hero_lead=p["lead"], sections=p["sections"], faqs=p["faqs"],
                related=[(h, "Related", t) for h, t in p["related"]], cta_headline=p["cta_h"], cta_body=p["cta_b"], howto=p["howto"])
    write_page(p["slug"], html)
print("Batch XF complete")
