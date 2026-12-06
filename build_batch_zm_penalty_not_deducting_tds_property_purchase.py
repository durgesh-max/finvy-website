# -*- coding: utf-8 -*-
"""Batch ZM (6 Dec 2026): penalty for not deducting TDS on purchase of property - demand sweep ac371b (6 Dec, penalty seeds) found 'penalty for not
deducting tds on purchase of property', 'penalty for non deduction of tds on immovable property', 'penalty for non deduction of tds us 194ia' in
all 7 markets; site TDS-on-rent / property page covers how to deduct, not what to do when the buyer missed it.
Verified (2+ sources): from 1 April 2026 the old section 194-IA obligation sits in section 393 of the Income-tax Act 2025 and the challan-cum-
statement is Form 141 (old Form 26QB), certificate Form 132 (old Form 16B) (TaxGuru; Taxmann; site page); 1% of consideration or stamp duty value,
whichever is higher, for resident sellers where the threshold applies (Taxmann; Income Tax Department tutorial; site page); interest 1% per month
for not deducting and 1.5% per month for deducting but paying late, part month counted as full (Motilal Oswal; TaxGuru; Income Tax Department);
late fee Rs 200 per day for late statement, capped at the TDS amount (Income Tax Department page; TaxGuru); separate penalty provisions for
non-filing referred to by the Department - amount NOT stated; Mumbai ITAT 2026 reportedly declined to waive interest and late fee for bona fide
reasons - stated generally. New-Act section numbers for interest and late fee NOT stated. No fees."""
import advisory_lib as A
from advisory_lib import ul, table, call_box, sources
from build_lib import page, write_page

A.UPDATED = "Last updated: 6 December 2026."
SLUG = "penalty-for-not-deducting-tds-on-purchase-of-property-india-2026-interest-1-1-5-percent-late-fee-200-per-day-form-141-how-to-fix"

P = {
    "tds": "tds-on-rent-limit-fy-2026-27-section-393-194ib-194i-194ia-property-purchase-1-percent-nri-landlord.html",
    "nri": "buying-property-from-nri-no-tan-form-141-from-1-october-2026.html",
    "uc": "sale-of-under-construction-flat-capital-gains-india-2026-holding-period-from-allotment-letter-24-months-ltcg-section-54-before-possession.html",
    "notice": "income-tax-outstanding-demand-what-to-do-section-245-refund-adjustment-disagree-rectification-2026.html",
}
def L(k, t):
    return f'<a href="{P[k]}">{t}</a>'

C = ("WhatsApp +91 78018 87130 or email info@bharatquantumprospera.com with the sale deed or agreement, payment dates and amounts, the seller's "
     "residential status and PAN, any TDS already paid, and any notice received. Or book a call directly.")
PAGES = [dict(
    slug=SLUG,
    title="Penalty for Not Deducting TDS on Purchase of Property (2026): Interest at 1% and 1.5% a Month, Late Fee of Rs 200 a Day, Form 141, and How to Fix It Now",
    em="the buyer, not the seller, carries the consequences - and the cost grows every month it is left.",
    kicker="/ Home buyers, investors and NRIs who bought property in India &middot; TDS &middot; Updated 2026-12-06",
    lead=("<strong>When you buy property in India from a resident seller and the TDS rules apply, you must deduct 1% of the consideration or stamp duty value (whichever is higher), pay it and file the challan-cum-statement - Form 141 under the Income-tax Rules 2026, previously Form 26QB - under section 393 of the Income-tax Act 2025 (old section 194-IA). "
          "If you missed it, the buyer pays the TDS anyway, plus interest at 1% a month for not deducting, or 1.5% a month if it was deducted but paid late - with part of a month counted as a full month - and a late fee of Rs 200 a day for the late statement, capped at the TDS amount. "
          "Tribunals have generally not waived interest or late fees for honest mistakes, so the practical answer is to regularise quickly: pay the TDS with interest, file Form 141, and issue the certificate (Form 132) to the seller.</strong>"),
    sections=[
        ("/ What it costs", "As commonly applied.",
         table(["Situation", "Consequence for the buyer"], [
             ["TDS not deducted at all", "Pay the TDS yourself plus interest at 1% a month from the payment date"],
             ["TDS deducted but paid late", "Interest at 1.5% a month from deduction to payment"],
             ["Part of a month", "Counted as a full month for interest"],
             ["Form 141 filed late", "Late fee of Rs 200 a day, capped at the TDS amount"],
             ["Statement never filed", "Separate penalty provisions can apply, in addition to the late fee"],
             ["Seller is an NRI", "Different TDS rules and rates - see the NRI seller guide"],
             ["Seller cannot see credit", "Seller may face a mismatch notice until you pay and file"]])
         + ul("<strong>How the TDS works:</strong> see " + L("tds", "TDS on property purchase and rent") + ".",
              "<strong>Buying from an NRI:</strong> see " + L("nri", "buying property from an NRI and Form 141") + ".",
              "<strong>Under-construction flats paid in instalments:</strong> see " + L("uc", "under-construction flat rules") + ".")),
        ("/ How to fix a missed deduction", "Steps to take now.",
         ul("<strong>Work out the TDS:</strong> 1% of the higher of consideration and stamp duty value, on each instalment where you paid in parts.",
            "<strong>Compute interest:</strong> month by month from each payment date, counting part months as full months.",
            "<strong>Pay and file Form 141:</strong> with the correct seller PAN, property details and payment dates.",
            "<strong>Late fee:</strong> pay it with the statement or as demanded; it is capped at the TDS amount.",
            "<strong>Issue Form 132:</strong> download the certificate and give it to the seller so the credit shows.",
            "<strong>Respond to notices:</strong> if a demand has already come, see " + L("notice", "how to deal with an outstanding demand") + ".")
         + call_box("property TDS defaults", ["TDS and interest computation",
                                              "Late Form 141 filing and corrections",
                                              "Form 132 certificate for the seller",
                                              "Replies to TDS default notices",
                                              "NRI seller and lower deduction cases"],
                    "Deed, payment dates, seller PAN, notices.")
         + sources("Income Tax Department tutorial and pages on TDS on purchase of immovable property and the late fee; Income-tax Act 2025 section 393 and Income-tax Rules 2026 Forms 141 and 132 (TaxGuru and Taxmann summaries); Motilal Oswal and Bajaj Finserv guides; ITAT Mumbai 2026 order on interest and late fee for property TDS; site guides on property TDS.")),
    ],
    faqs=[("What is the penalty for not deducting TDS on purchase of property?", "The buyer pays the TDS plus interest at 1% a month for not deducting (1.5% a month if deducted but paid late), and a late fee of Rs 200 a day for the late statement, capped at the TDS amount."),
          ("Which form is used for TDS on property purchase from 2026?", "Form 141 under the Income-tax Rules 2026, which replaced Form 26QB; the certificate to the seller is Form 132, which replaced Form 16B."),
          ("Can interest or late fee be waived for an honest mistake?", "Tribunals have generally not waived them for bona fide reasons, so it is better to regularise quickly."),
          ("I missed TDS on an instalment years ago - what now?", "Compute the TDS and interest for each instalment, pay it, file Form 141 with the correct dates and issue Form 132 to the seller."),
          ("Does the seller suffer if the buyer does not deduct TDS?", "The seller may see a mismatch in tax credit until the buyer pays and files; the primary liability is the buyer's."),
          ("What should I send to start?", "WhatsApp +91 78018 87130 or email info@bharatquantumprospera.com with the deed and payment dates. Or book a call directly.")],
    related=[(P["tds"], "TDS on property purchase and rent"),
             (P["nri"], "Buying property from an NRI"),
             (P["uc"], "Under-construction flat rules"),
             (P["notice"], "Outstanding income-tax demand")],
    cta_h="Missed TDS on a property purchase?", cta_b=C,
    keywords="penalty for not deducting tds on purchase of property, penalty for non deduction of tds on immovable property, penalty for non deduction of tds us 194ia, tds on property not deducted what to do, form 141 late filing fee, form 26qb late fee 200 per day, interest on late tds property 1.5 percent, section 393 tds property, form 132 tds certificate property, property tds default notice",
    desc="Penalty for not deducting TDS on property purchase (2026): buyer pays the TDS plus 1% a month interest (1.5% if deducted but paid late) and Rs 200 a day late fee capped at the TDS; fix by paying, filing Form 141 (old 26QB) and issuing Form 132.",
    howto={"name": "How to fix missed TDS on a property purchase", "description": "Compute, pay, file, certify.", "steps": [
        {"name": "Compute", "text": "Work out 1% TDS on each payment and interest month by month."},
        {"name": "Pay", "text": "Pay the TDS and interest through the challan-cum-statement."},
        {"name": "File", "text": "File Form 141 with the correct seller PAN and payment dates, paying any late fee."},
        {"name": "Certify", "text": "Download Form 132 and give it to the seller so the credit appears."}]})]

for p in PAGES:
    html = page(slug=p["slug"], title=p["title"], description=p["desc"], keywords=p["keywords"], hero_kicker=p["kicker"],
                hero_title_html=f'{p["title"]}, <em>{p["em"]}</em>', hero_lead=p["lead"], sections=p["sections"], faqs=p["faqs"],
                related=[(h, "Related", t) for h, t in p["related"]], cta_headline=p["cta_h"], cta_body=p["cta_b"], howto=p["howto"])
    write_page(p["slug"], html)
print("Batch ZM complete")
