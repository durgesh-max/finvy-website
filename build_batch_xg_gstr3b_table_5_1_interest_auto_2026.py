# -*- coding: utf-8 -*-
"""Batch XG (3 Dec 2026): GSTR-3B Table 5.1 interest auto-populated and non-editable downward from January 2026. Verified from 2+ sources:
GSTN advisory dated 30 January 2026 on interest collection and related enhancements in GSTR-3B (Taxscan; CAclubindia; KSandK; Taxmann;
MahaGST copy); portal computes interest on delayed GSTR-3B and auto-populates it in Table 5.1; the figure cannot be reduced - it is the
minimum interest payable and can be increased (Taxscan; KSandK; Taxmann); computation gives the benefit of the minimum cash balance in the
electronic cash ledger (Taxscan 'big relief'; CAclubindia; ClearTax); applies to delayed returns for the January 2026 tax period, interest
auto-populated in the February 2026 GSTR-3B (Taxscan; ClearTax; CAclubindia); tax liability breakup table auto-populated for earlier-period
supplies reported later in GSTR-1 / IFF (Taxmann; Masters India); clarification dated 19 February 2026 and a re-compute interest option
under Table 5.1 per a 16 April 2026 advisory (search summaries; TaxGuru) - attributed. Interest under section 50 - rate not restated (see
existing page). No fees."""
import advisory_lib as A
from advisory_lib import ul, table, call_box, sources
from build_lib import page, write_page

A.UPDATED = "Last updated: 3 December 2026."
SLUG = "gstr-3b-table-5-1-interest-auto-populated-non-editable-from-january-2026-gstn-advisory-minimum-cash-ledger-balance-re-compute-interest-late-filing"

P = {
    "int": "gst-interest-on-late-payment-section-50-18-percent-net-cash-liability-wrong-itc-rule-88b-2026.html",
    "lock": "gstr-1a-amendment-return-and-gstr-3b-hard-locking-2026-notification-12-2024-july-2025-non-editable-liability-table-3-2-how-to-correct-errors.html",
    "returns": "gst-return-filing-2026-due-dates-gstr-1-gstr-3b-qrmp-cmp-08-gstr-9-process-late-fee.html",
    "ewb": "e-way-bill-blocked-gstr-3b-not-filed-rule-138e-gstr-1-blocked-rule-59-6-cmp-08-how-to-unblock-2026.html",
}
def L(k, t):
    return f'<a href="{P[k]}">{t}</a>'

C = ("WhatsApp +91 78018 87130 or email info@bharatquantumprospera.com with your GSTIN, the return periods filed late, the interest the "
     "portal shows in Table 5.1 and your cash ledger history. Or book a call directly.")
PAGES = [dict(
    slug=SLUG,
    title="GSTR-3B Table 5.1 Interest Now Auto-Populated and Cannot Be Reduced (From January 2026): GSTN Advisory, Cash Ledger Benefit and Re-Compute Interest",
    em="late GSTR-3B? The portal now fixes the minimum interest for you.",
    kicker="/ Businesses filing GSTR-3B late &middot; GST interest &middot; Updated 2026-12-03",
    lead=("<strong>A GSTN advisory dated 30 January 2026 changed how interest works in GSTR-3B. For delayed returns from the January 2026 tax period onwards, the portal computes interest and auto-populates it in Table 5.1 - first seen in the February 2026 return. "
          "The auto-populated figure is the minimum interest payable: you can increase it, but not reduce it. "
          "The computation gives the benefit of the minimum balance available in the electronic cash ledger, so cash kept there during the delay counts. "
          "A later clarification and a re-compute interest option followed, as reported. If the portal interest looks wrong, the fix is in the facts behind it - not in editing the figure down.</strong>"),
    sections=[
        ("/ The change at a glance", "What applies to late GSTR-3B.",
         table(["Point", "Position"], [
             ["Advisory", "GSTN, 30 January 2026 (clarification 19 February 2026, as reported)"],
             ["Applies to", "Delayed GSTR-3B from the January 2026 tax period onwards"],
             ["Where", "Interest auto-populated in Table 5.1"],
             ["Edit", "Can be increased, not reduced - it is the minimum payable"],
             ["Cash ledger", "Benefit of the minimum electronic cash ledger balance during the delay"],
             ["Liability breakup", "Auto-populated for earlier-period supplies reported later in GSTR-1 / IFF"],
             ["Re-compute", "A re-compute interest option under Table 5.1, per a later advisory, as reported"]])
         + ul("<strong>How GST interest works:</strong> see " + L("int", "GST interest on late payment") + ".",
              "<strong>Return locks:</strong> see " + L("lock", "GSTR-1A and GSTR-3B hard locking") + ".",
              "<strong>Due dates:</strong> see " + L("returns", "GST return due dates") + ".")),
        ("/ What to do if the interest looks wrong", "Practical points.",
         ul("<strong>Check the periods:</strong> confirm which returns were late and by how many days.",
            "<strong>Check the cash ledger:</strong> cash kept in the ledger during the delay should reduce the computed interest.",
            "<strong>Check reporting:</strong> supplies of earlier periods reported late in GSTR-1 can change the breakup.",
            "<strong>Use re-compute:</strong> where the option is shown, re-compute and compare with the system working.",
            "<strong>Do not under-pay:</strong> the auto-populated figure is the floor; pay more if your own working is higher.",
            "<strong>Keep filing on time:</strong> late GSTR-3B can also block e-way bills - see " + L("ewb", "e-way bill blocked") + ".")
         + call_box("GSTR-3B interest and late filing", ["Interest working review",
                                                        "Cash ledger reconciliation",
                                                        "Catch-up filing of late returns",
                                                        "Liability breakup checks",
                                                        "Notice replies on interest"],
                    "GSTIN, late periods, Table 5.1 figure.")
         + sources("GSTN advisory dated 30 January 2026 on interest collection and related enhancements in GSTR-3B and later clarifications; CGST Act section 50; Taxscan, CAclubindia, KSandK, Taxmann, ClearTax, Masters India, TaxGuru.")),
    ],
    faqs=[("Can I reduce the interest shown in GSTR-3B Table 5.1?", "No. From the January 2026 tax period, the auto-populated interest is the minimum payable; you can increase it but not reduce it."),
          ("From when does auto-populated interest apply?", "For delayed returns from the January 2026 tax period, with interest auto-populated from the February 2026 GSTR-3B."),
          ("Does cash in my electronic cash ledger count?", "Yes. The computation gives the benefit of the minimum cash ledger balance during the delay."),
          ("What if the interest looks wrong?", "Check late days, the cash ledger and late-reported supplies; use the re-compute option where shown."),
          ("Is there a re-compute interest option?", "A later advisory reportedly added a re-compute interest option under Table 5.1."),
          ("What should I send to start?", "WhatsApp +91 78018 87130 or email info@bharatquantumprospera.com with your GSTIN and the Table 5.1 figure. Or book a call directly.")],
    related=[(P["int"], "GST interest on late payment"),
             (P["lock"], "GSTR-1A and GSTR-3B hard locking"),
             (P["returns"], "GST return due dates"),
             (P["ewb"], "E-way bill blocked - GSTR-3B not filed")],
    cta_h="Interest in GSTR-3B Table 5.1 does not look right?", cta_b=C,
    keywords="gstr-3b table 5.1 interest auto populated, gstr-3b interest non editable 2026, gstn advisory 30 january 2026 interest, late gstr-3b interest calculation 2026, cash ledger balance interest gst, re-compute interest gstr-3b, gst interest system computed, table 5.1 interest cannot reduce, gstr-3b interest february 2026, gst late filing interest portal",
    desc="GSTR-3B Table 5.1 interest auto-populated from January 2026: a GSTN advisory of 30 January 2026 makes the system-computed interest on late GSTR-3B the minimum payable (can increase, not reduce), with credit for the minimum cash ledger balance; later clarification and re-compute option as reported.",
    howto={"name": "How to check auto-populated GSTR-3B interest", "description": "List, reconcile, re-compute, pay.", "steps": [
        {"name": "List", "text": "List late periods and days of delay."},
        {"name": "Reconcile", "text": "Check cash ledger balances during the delay."},
        {"name": "Re-compute", "text": "Use the re-compute option where shown."},
        {"name": "Pay", "text": "Pay at least the auto-populated interest."}]})]

for p in PAGES:
    html = page(slug=p["slug"], title=p["title"], description=p["desc"], keywords=p["keywords"], hero_kicker=p["kicker"],
                hero_title_html=f'{p["title"]}, <em>{p["em"]}</em>', hero_lead=p["lead"], sections=p["sections"], faqs=p["faqs"],
                related=[(h, "Related", t) for h, t in p["related"]], cta_headline=p["cta_h"], cta_body=p["cta_b"], howto=p["howto"])
    write_page(p["slug"], html)
print("Batch XG complete")
