# -*- coding: utf-8 -*-
"""Batch WW (2 Dec 2026): GST on post-sale discounts from 1 November 2026 - section 15(3)(b) and section 34 as amended by the Finance Act
2026. Verified from 2+ sources: Notification 03/2026-Central Tax dated 26 October 2026 brings sections 153, 154 and 155 of the Finance Act
2026 into force from 1 November 2026 (Taxscan; Lakshmikumaran & Sridharan; TaxGuru); section 15(3)(b) amended - the requirement of a prior
agreement and invoice-wise linking for post-sale discounts is removed; the discount is excluded from value where the supplier issues a
credit note and the recipient reverses the input tax credit attributable to the discount (Taxscan; Mondaq; TaxGuru; LKS); section 34(1)
amended to expressly allow credit notes for such discounts (LKS; TaxGuru); section 54 amended for inverted-duty refunds (LKS) - not detailed
(see November page); before 1 November 2026 the discount had to be agreed in writing before or at the time of supply (commentary) - stated as
the earlier position. Credit note time limit under section 34(2) NOT restated here. No fees, no rates."""
import advisory_lib as A
from advisory_lib import ul, table, call_box, sources
from build_lib import page, write_page

A.UPDATED = "Last updated: 2 December 2026."
SLUG = "gst-post-sale-discount-from-1-november-2026-section-15-3-b-no-prior-agreement-credit-note-section-34-itc-reversal-by-recipient-finance-act-2026"

P = {
    "ims": "gst-invoice-management-system-ims-accept-reject-pending-gstr-2b-gstr-3b-deemed-acceptance-credit-notes-14th-recompute-2026.html",
    "nov": "gst-changes-from-1-november-2026-57th-gst-council-cbic-circulars.html",
    "fmcg": "fmcg.html",
    "lock": "gstr-1a-amendment-return-and-gstr-3b-hard-locking-2026-notification-12-2024-july-2025-non-editable-liability-table-3-2-how-to-correct-errors.html",
}
def L(k, t):
    return f'<a href="{P[k]}">{t}</a>'

C = ("WhatsApp +91 78018 87130 or email info@bharatquantumprospera.com with your GSTIN, the discount schemes you run (target, volume, "
     "turnover or price-drop), how credit notes are issued today and any notice on discounts. Or book a call directly.")
PAGES = [dict(
    slug=SLUG,
    title="GST on Post-Sale Discounts From 1 November 2026: Section 15(3)(b) No Longer Needs a Prior Agreement, Credit Notes Under Section 34 and ITC Reversal by the Buyer",
    em="year-end and target discounts no longer need to be agreed before the sale - but the buyer must reverse credit.",
    kicker="/ Manufacturers, distributors, dealers and FMCG brands &middot; GST valuation &middot; Updated 2026-12-02",
    lead=("<strong>Notification 03/2026-Central Tax of 26 October 2026 brought sections 153 to 155 of the Finance Act 2026 into force from 1 November 2026. "
          "Section 15(3)(b) of the CGST Act no longer requires a post-sale discount to be agreed before or at the time of supply or linked to specific invoices; the discount can be kept out of the taxable value where the supplier issues a credit note and the buyer reverses the input tax credit attributable to it. "
          "Section 34 now expressly allows credit notes for such discounts. For brands and distributors running target, volume and turnover schemes, the documentation question moves from the agreement to the credit note and the buyer's reversal.</strong>"),
    sections=[
        ("/ The change at a glance", "Before and after 1 November 2026.",
         table(["Point", "Position"], [
             ["Legal basis", "Finance Act 2026 sections 153-155, in force from 1 November 2026 (Notification 03/2026-Central Tax)"],
             ["Before", "Discount had to be agreed before or at the time of supply and linked to invoices"],
             ["Now", "No prior agreement or invoice-wise linking required"],
             ["Condition 1", "Supplier issues a credit note"],
             ["Condition 2", "Buyer reverses the input tax credit attributable to the discount"],
             ["Credit note", "Section 34 expressly allows a credit note for such discounts"],
             ["Refunds", "Section 54 also amended for inverted-duty refunds - see the November changes page"]])
         + ul("<strong>Buyer side:</strong> credit notes flow through IMS - see the " + L("ims", "Invoice Management System") + ".",
              "<strong>Return locks:</strong> see " + L("lock", "GSTR-1A and GSTR-3B hard locking") + ".",
              "<strong>Other November changes:</strong> see " + L("nov", "GST changes from 1 November 2026") + ".")),
        ("/ What suppliers and buyers should do", "Practical points.",
         ul("<strong>Map your schemes:</strong> list target, volume, turnover and price-protection discounts and how they are settled.",
            "<strong>Credit note process:</strong> issue GST credit notes for discounts you want kept out of value, within the time allowed.",
            "<strong>Buyer reversal:</strong> agree how distributors will reverse credit and confirm it - your value depends on it.",
            "<strong>Financial credit notes:</strong> review cases where discounts were settled without GST credit notes.",
            "<strong>Old disputes:</strong> take advice before applying the new position to supplies before 1 November 2026.",
            "<strong>FMCG and brands:</strong> see " + L("fmcg", "FMCG tax and compliance") + ".")
         + call_box("post-sale discounts under GST", ["Discount scheme review",
                                                      "Credit note process design",
                                                      "Buyer ITC reversal tracking",
                                                      "Distributor agreements",
                                                      "Notice replies on discounts"],
                    "GSTIN, schemes, credit note practice, notices.")
         + sources("CGST Act sections 15(3), 34 and 54 as amended by the Finance Act 2026 (sections 153-155); Notification 03/2026-Central Tax dated 26 October 2026; Taxscan, Lakshmikumaran & Sridharan, TaxGuru, Mondaq, ICAI journal.")),
    ],
    faqs=[("Do post-sale discounts still need a prior agreement under GST?", "No. From 1 November 2026, section 15(3)(b) no longer requires the discount to be agreed before or at the time of supply."),
          ("What conditions apply now?", "The supplier issues a credit note and the buyer reverses the input tax credit attributable to the discount."),
          ("Can a GST credit note be issued for a post-sale discount?", "Yes. Section 34 as amended expressly allows a credit note for such discounts."),
          ("From when do the changes apply?", "From 1 November 2026, under Notification 03/2026-Central Tax bringing Finance Act 2026 sections 153-155 into force."),
          ("Does this apply to discounts before 1 November 2026?", "The amendment applies from 1 November 2026; take advice before applying it to earlier supplies."),
          ("What should I send to start?", "WhatsApp +91 78018 87130 or email info@bharatquantumprospera.com with your GSTIN and discount schemes. Or book a call directly.")],
    related=[(P["ims"], "GST Invoice Management System"),
             (P["nov"], "GST changes from 1 November 2026"),
             (P["lock"], "GSTR-1A and GSTR-3B hard locking"),
             (P["fmcg"], "FMCG tax and compliance")],
    cta_h="Running discount schemes with distributors?", cta_b=C,
    keywords="post sale discount gst 2026, section 15(3)(b) amendment, gst discount without prior agreement, credit note post sale discount gst, finance act 2026 gst discount, notification 03/2026 central tax, itc reversal discount buyer, target discount gst credit note, turnover discount gst 1 november 2026, section 34 credit note discount",
    desc="GST on post-sale discounts from 1 November 2026: Finance Act 2026 sections 153-155 in force (Notification 03/2026-Central Tax); section 15(3)(b) no longer needs a prior agreement or invoice linking; supplier credit note plus buyer ITC reversal; section 34 expressly allows credit notes for such discounts.",
    howto={"name": "How to handle post-sale discounts under the new rules", "description": "Map, issue, reverse, document.", "steps": [
        {"name": "Map", "text": "List all post-sale discount schemes."},
        {"name": "Issue", "text": "Issue GST credit notes for the discounts."},
        {"name": "Reverse", "text": "Make sure buyers reverse the attributable credit."},
        {"name": "Document", "text": "Keep scheme terms, credit notes and reversal confirmations."}]})]

for p in PAGES:
    html = page(slug=p["slug"], title=p["title"], description=p["desc"], keywords=p["keywords"], hero_kicker=p["kicker"],
                hero_title_html=f'{p["title"]}, <em>{p["em"]}</em>', hero_lead=p["lead"], sections=p["sections"], faqs=p["faqs"],
                related=[(h, "Related", t) for h, t in p["related"]], cta_headline=p["cta_h"], cta_body=p["cta_b"], howto=p["howto"])
    write_page(p["slug"], html)
print("Batch WW complete")
