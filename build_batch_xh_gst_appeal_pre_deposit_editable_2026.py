# -*- coding: utf-8 -*-
"""Batch XH (3 Dec 2026): GST appeal pre-deposit on the portal - editable pre-deposit percentage in APL-01 from 6 April 2026 and DRC-03
payments counted towards pre-deposit. Verified from 2+ sources: until April 2026 the portal fixed the pre-deposit at 10% of disputed tax under
section 107(6) (Taxscan; KSandK; TaxGuru); system update from 6 April 2026 lets taxpayers edit the pre-deposit percentage while filing APL-01
(Taxscan; KSandK; TaxGuru; Taxmann); per the advisory of 10 April 2026, the appellate authority verifies the correctness of the pre-deposit
amount and mode of payment while deciding the appeal (KSandK; Taxscan); a March 2026 advisory on payment of pre-deposit - amounts paid
through DRC-03 during investigation are reflected in the electronic liability register and considered when computing the mandatory
pre-deposit (MahaGST advisory 398 copy; search summary of Taxmann / TaxGuru) - attributed as reported; DRC-03A to link DRC-03 payments to a
demand (CAclubindia; existing site page). Monetary cap on pre-deposit NOT restated. 10% is the statutory deposit rate under section 107(6).
No fees."""
import advisory_lib as A
from advisory_lib import ul, table, call_box, sources
from build_lib import page, write_page

A.UPDATED = "Last updated: 3 December 2026."
SLUG = "gst-appeal-pre-deposit-percentage-editable-in-apl-01-from-6-april-2026-drc-03-payment-counted-electronic-liability-register-drc-03a-section-107-6"

P = {
    "apl": "gst-appeal-apl-01-section-107-time-limit-pre-deposit-format-appellate-authority-2026.html",
    "drc07": "gst-demand-order-drc-07-what-to-do-time-barred-unsigned-order-rectification-section-161-payment-drc-03a-appeal-2026.html",
    "refund": "gst-pre-deposit-refund-circular-259-05-2026-section-107-6-112-8-remand-refund-not-denied-for-department-appeal-interest-from-each-deposit.html",
    "nil": "gst-appeal-against-nil-demand-or-zero-demand-order-apl-01-gstn-advisory-7-september-2026-tax-paid-before-order-liability-disputed-no-rectification-needed.html",
}
def L(k, t):
    return f'<a href="{P[k]}">{t}</a>'

C = ("WhatsApp +91 78018 87130 or email info@bharatquantumprospera.com with your GSTIN, the demand order, the amount you dispute, any "
     "DRC-03 payments already made and the appeal deadline. Or book a call directly.")
PAGES = [dict(
    slug=SLUG,
    title="GST Appeal Pre-Deposit on the Portal (2026): Percentage Now Editable in APL-01, DRC-03 Payments Counted and How to Link Them With DRC-03A",
    em="part of the demand disputed or already paid? The portal no longer forces a flat figure.",
    kicker="/ Businesses appealing GST demand orders &middot; GST appeals &middot; Updated 2026-12-03",
    lead=("<strong>Section 107(6) of the CGST Act requires a pre-deposit of 10% of the disputed tax before a first appeal. Until April 2026 the GST portal fixed that figure in FORM GST APL-01, which caused trouble where only part of a demand was disputed or tax had already been paid. "
          "A system update from 6 April 2026 lets taxpayers edit the pre-deposit percentage while filing APL-01; a GSTN advisory of 10 April 2026 says the appellate authority will verify the amount and mode of payment while deciding the appeal. "
          "An earlier March 2026 advisory reportedly confirms that amounts paid through DRC-03 during investigation show in the electronic liability register and count towards the pre-deposit. Getting the figure right protects the appeal from being treated as defective.</strong>"),
    sections=[
        ("/ The changes at a glance", "What applies when you appeal.",
         table(["Point", "Position"], [
             ["Statutory pre-deposit", "10% of the disputed tax, section 107(6)"],
             ["Before April 2026", "Portal fixed the pre-deposit figure in APL-01"],
             ["From 6 April 2026", "Pre-deposit percentage editable while filing APL-01"],
             ["Verification", "Appellate authority checks amount and mode of payment while deciding the appeal (advisory of 10 April 2026)"],
             ["Earlier DRC-03 payments", "Shown in the electronic liability register and counted, as reported (March 2026 advisory)"],
             ["Linking payments", "Use DRC-03A to link a DRC-03 payment to the demand"],
             ["NIL-demand orders", "Appeal allowed without rectification since September 2026"]])
         + ul("<strong>Appeal basics:</strong> see " + L("apl", "GST appeal in APL-01") + ".",
              "<strong>Demand orders and DRC-03A:</strong> see " + L("drc07", "DRC-07 demand order") + ".",
              "<strong>Getting it back:</strong> see " + L("refund", "pre-deposit refund under Circular 259") + ".")),
        ("/ How to get the pre-deposit right", "Practical points.",
         ul("<strong>Work out the disputed tax:</strong> separate admitted amounts from disputed amounts in the order.",
            "<strong>Count earlier payments:</strong> check DRC-03 payments made during investigation and link them with DRC-03A.",
            "<strong>Edit with care:</strong> enter the correct percentage and keep a working - the appellate authority will check it.",
            "<strong>Pay the balance:</strong> pay any shortfall before filing so the appeal is not treated as defective.",
            "<strong>Watch the time limit:</strong> the appeal period runs from the order.",
            "<strong>Nil-demand orders:</strong> see " + L("nil", "appeal against a NIL demand order") + ".")
         + call_box("GST appeal pre-deposit", ["Disputed vs admitted tax working",
                                               "DRC-03A linking",
                                               "APL-01 filing",
                                               "Defect memo replies",
                                               "Hearing representation"],
                    "GSTIN, order, disputed amount, payments.")
         + sources("CGST Act section 107(6); GSTN advisories of March 2026 and 10 April 2026 on pre-deposit while filing appeals; Taxscan, KSandK, TaxGuru, Taxmann, CAclubindia.")),
    ],
    faqs=[("What is the pre-deposit for a GST first appeal?", "10% of the disputed tax under section 107(6) of the CGST Act."),
          ("Can I change the pre-deposit percentage in APL-01?", "Yes. From 6 April 2026 the pre-deposit percentage is editable while filing APL-01."),
          ("Who checks the pre-deposit I enter?", "The appellate authority verifies the amount and mode of payment while deciding the appeal."),
          ("Do DRC-03 payments made earlier count?", "Reportedly yes - they show in the electronic liability register and count towards pre-deposit; link them with DRC-03A."),
          ("What if I under-pay the pre-deposit?", "The appeal may be treated as defective; pay the balance and keep a working."),
          ("What should I send to start?", "WhatsApp +91 78018 87130 or email info@bharatquantumprospera.com with your GSTIN and the order. Or book a call directly.")],
    related=[(P["apl"], "GST appeal in APL-01"),
             (P["drc07"], "DRC-07 demand order and DRC-03A"),
             (P["refund"], "Pre-deposit refund"),
             (P["nil"], "Appeal against a NIL demand order")],
    cta_h="Filing a GST appeal and unsure of the pre-deposit?", cta_b=C,
    keywords="gst appeal pre-deposit editable, apl-01 pre-deposit percentage 2026, gstn advisory 10 april 2026 pre-deposit, drc-03 pre-deposit appeal, drc-03a link payment demand, section 107(6) pre-deposit 10 percent, gst appeal pre-deposit portal, pre-deposit electronic liability register, part disputed demand pre-deposit, gst appeal defective pre-deposit",
    desc="GST appeal pre-deposit on the portal: from 6 April 2026 the pre-deposit percentage is editable in APL-01, with the appellate authority verifying it (advisory of 10 April 2026); DRC-03 payments reportedly count; link them with DRC-03A; section 107(6) sets 10% of disputed tax.",
    howto={"name": "How to work out and pay the GST appeal pre-deposit", "description": "Separate, count, edit, pay.", "steps": [
        {"name": "Separate", "text": "Split admitted and disputed tax in the order."},
        {"name": "Count", "text": "Link earlier DRC-03 payments with DRC-03A."},
        {"name": "Edit", "text": "Enter the correct pre-deposit in APL-01."},
        {"name": "Pay", "text": "Pay any shortfall before filing."}]})]

for p in PAGES:
    html = page(slug=p["slug"], title=p["title"], description=p["desc"], keywords=p["keywords"], hero_kicker=p["kicker"],
                hero_title_html=f'{p["title"]}, <em>{p["em"]}</em>', hero_lead=p["lead"], sections=p["sections"], faqs=p["faqs"],
                related=[(h, "Related", t) for h, t in p["related"]], cta_headline=p["cta_h"], cta_body=p["cta_b"], howto=p["howto"])
    write_page(p["slug"], html)
print("Batch XH complete")
