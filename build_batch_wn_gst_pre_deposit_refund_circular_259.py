# -*- coding: utf-8 -*-
"""Batch WN (2 Dec 2026): Refund of GST appeal pre-deposit after CBIC Circular 259/05/2026-GST dated 26 October 2026 (sections 107(6) and
112(8)). Verified from 2+ sources: circular addresses pre-deposit issues under sections 107(6) and 112(8) of the CGST Act (circular copies on
caalley / a2ztaxcorp / abcaus; Taxscan; TaxGuru; CalcGuru; SAG Infotech; A2Z Taxcorp); refund of pre-deposit cannot be denied merely because
the department contemplates or has filed a further appeal (A2Z Taxcorp headline; CalcGuru; Taxscan); on full remand the pre-deposit is
refundable; on partial remand the confirmed demand and interest are recovered / adjusted first and the balance refunded (CalcGuru;
worldtradescanner; SAG Infotech); where pre-deposit is paid at both the appellate authority and tribunal stages, interest runs from the
date of each deposit (circular excerpt via Taxscan / TaxGuru); the circular does not change the pre-deposit percentages or caps and does
not settle payment through the electronic credit ledger for tribunal appeals (CalcGuru) - attributed. Interest rate NOT stated. No fees."""
import advisory_lib as A
from advisory_lib import ul, table, call_box, sources
from build_lib import page, write_page

A.UPDATED = "Last updated: 2 December 2026."
SLUG = "gst-pre-deposit-refund-circular-259-05-2026-section-107-6-112-8-remand-refund-not-denied-for-department-appeal-interest-from-each-deposit"

P = {
    "appeal": "gst-appeal-apl-01-section-107-time-limit-pre-deposit-format-appellate-authority-2026.html",
    "gstat": "gst-appellate-tribunal-gstat-2026-appeal-time-limit-three-months-30-june-2026-backlog-pre-deposit-10-percent-benches-e-courts-portal.html",
    "nhub": "gst-notices-and-litigation-hub-india-2026-drc-01c-asmt-10-audit-summons-74a-drc-07-128a-appeal-apl-01-gstat-stage-by-stage-guide.html",
    "scn": "gst-show-cause-notice-standards-circular-258-04-2026-what-a-valid-scn-must-contain-drc-01a-quantified-demand-evidence-how-to-reply.html",
}
def L(k, t):
    return f'<a href="{P[k]}">{t}</a>'

C = ("WhatsApp +91 78018 87130 or email info@bharatquantumprospera.com with the appeal order, the pre-deposit payment details at each "
     "stage and any refund application or rejection. Or book a call directly.")
PAGES = [dict(
    slug=SLUG,
    title="GST Appeal Pre-Deposit Refund After Circular 259/05/2026 (2026): Sections 107(6) and 112(8), Refund on Remand, No Denial Just Because the Department May Appeal, and Interest From Each Deposit",
    em="won your GST appeal? The pre-deposit should come back - even if the department plans to appeal.",
    kicker="/ Businesses with GST appeals, finance heads and tax teams &middot; GST litigation &middot; Updated 2026-12-02",
    lead=("<strong>CBIC Circular 259/05/2026-GST of 26 October 2026, clarifies how pre-deposits paid under sections 107(6) and 112(8) of the CGST Act are refunded. "
          "A refund cannot be denied merely because the department is considering, or has filed, a further appeal. On a full remand the pre-deposit is refundable; on a partial remand the confirmed demand and interest are adjusted first and the balance refunded. "
          "Where deposits were made at both the appellate authority and tribunal stages, interest runs from the date of each deposit. As commentators note, the circular does not change the pre-deposit percentages or caps.</strong>"),
    sections=[
        ("/ The clarifications at a glance", "What changed for pre-deposit refunds.",
         table(["Point", "Position"], [
             ["Circular", "259/05/2026-GST, 26 October 2026"],
             ["Provisions", "Sections 107(6) (first appeal) and 112(8) (tribunal) of the CGST Act"],
             ["Department may appeal", "Not a ground to deny the refund"],
             ["Full remand", "Pre-deposit refundable"],
             ["Partial remand", "Confirmed demand and interest adjusted first, balance refunded"],
             ["Deposits at two stages", "Interest from the date of each deposit"],
             ["Not changed", "Pre-deposit percentages and caps, as commentators note"]])
         + ul("<strong>First appeals:</strong> see " + L("appeal", "GST appeal in APL-01") + ".",
              "<strong>Tribunal appeals:</strong> see " + L("gstat", "GST Appellate Tribunal") + ".",
              "<strong>Notices and stages:</strong> see the " + L("nhub", "GST notices hub") + ".")),
        ("/ What businesses should do", "Practical points.",
         ul("<strong>Track each deposit:</strong> keep challans and dates for every pre-deposit at each stage.",
            "<strong>Claim promptly:</strong> apply for refund once the order in your favour is received.",
            "<strong>Cite the circular:</strong> where a refund is held back because the department may appeal.",
            "<strong>Remand orders:</strong> work out the confirmed portion and the balance before filing.",
            "<strong>Interest:</strong> compute interest from each deposit date and check it in the refund order.",
            "<strong>Notice stage:</strong> a strong reply avoids the appeal altogether - see " + L("scn", "GST SCN standards") + ".")
         + call_box("GST pre-deposit refunds", ["Refund eligibility review",
                                                "Refund application",
                                                "Remand computation",
                                                "Interest check",
                                                "Replies to refund rejection"],
                    "Appeal order, deposit details, refund status.")
         + sources("CBIC Circular 259/05/2026-GST dated 26 October 2026; CGST Act sections 107(6), 112(8) and 115; Taxscan, TaxGuru, CalcGuru, SAG Infotech, A2Z Taxcorp, worldtradescanner.")),
    ],
    faqs=[("Can the department hold my pre-deposit refund because it may appeal?", "No. Circular 259/05/2026-GST says the refund cannot be denied merely because the department contemplates or has filed a further appeal."),
          ("Is pre-deposit refunded if the case is remanded?", "On a full remand, yes; on a partial remand the confirmed demand and interest are adjusted first and the balance refunded."),
          ("From when is interest on pre-deposit calculated?", "From the date of each deposit, where deposits were made at more than one appellate stage."),
          ("Did Circular 259 change pre-deposit percentages?", "No, as commentators note - the percentages and caps are unchanged."),
          ("Can pre-deposit be paid from the credit ledger?", "Commentators note the circular does not settle this for tribunal appeals - take advice on your case."),
          ("What should I send to start?", "WhatsApp +91 78018 87130 or email info@bharatquantumprospera.com with the appeal order and deposit details. Or book a call directly.")],
    related=[(P["appeal"], "GST appeal in APL-01"),
             (P["gstat"], "GST Appellate Tribunal"),
             (P["nhub"], "GST notices hub"),
             (P["scn"], "GST SCN standards")],
    cta_h="Waiting for a GST pre-deposit refund?", cta_b=C,
    keywords="circular 259/05/2026, gst pre deposit refund, section 107(6) pre deposit refund, section 112(8) gstat pre deposit, pre deposit refund remand gst, department appeal pre deposit refund denied, interest on pre deposit refund gst, gst appeal won refund, cbic pre deposit clarification 2026, gst tribunal pre deposit refund",
    desc="GST appeal pre-deposit refund after CBIC Circular 259/05/2026-GST (26 October 2026): refund not to be denied merely because the department may appeal; full remand refundable, partial remand adjusted first; interest from each deposit date; percentages unchanged as commentators note.",
    howto={"name": "How to claim a GST pre-deposit refund", "description": "Collect, compute, apply, follow up.", "steps": [
        {"name": "Collect", "text": "Gather the order and deposit challans for each stage."},
        {"name": "Compute", "text": "Work out the refundable amount and interest."},
        {"name": "Apply", "text": "File the refund claim citing Circular 259."},
        {"name": "Follow up", "text": "Reply to any rejection or delay promptly."}]})]

for p in PAGES:
    html = page(slug=p["slug"], title=p["title"], description=p["desc"], keywords=p["keywords"], hero_kicker=p["kicker"],
                hero_title_html=f'{p["title"]}, <em>{p["em"]}</em>', hero_lead=p["lead"], sections=p["sections"], faqs=p["faqs"],
                related=[(h, "Related", t) for h, t in p["related"]], cta_headline=p["cta_h"], cta_body=p["cta_b"], howto=p["howto"])
    write_page(p["slug"], html)
print("Batch WN complete")
