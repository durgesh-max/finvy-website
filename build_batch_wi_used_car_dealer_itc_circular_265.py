# -*- coding: utf-8 -*-
"""Batch WI (2 Dec 2026): Input tax credit for used-car dealers after CBIC Circular 265/11/2026-GST dated 28 October 2026 (57th GST
Council clarifications on goods). Verified from 2+ sources: dealers paying GST on the margin on second-hand vehicles may claim otherwise
eligible ITC on inputs other than the used vehicles themselves and on input services - e.g. repairs, spare parts, software, rent,
advertising - while the bar on credit for the second-hand vehicles bought for resale continues (caalley copy of the circular; CalcGuru;
CorpLawUpdates; CA Sahuja; SAG Infotech; A2Z Taxcorp); the circular does not expressly address capital goods, as one commentator notes -
attributed; the same circular covers toys under heading 9503, sublimation paper and seaweed bio-stimulants (CalcGuru; Taxscan) - not
detailed. GST rates on used vehicles NOT stated here (see existing used-car page). No fees."""
import advisory_lib as A
from advisory_lib import ul, table, call_box, sources
from build_lib import page, write_page

A.UPDATED = "Last updated: 2 December 2026."
SLUG = "used-car-dealer-gst-input-tax-credit-circular-265-11-2026-margin-scheme-itc-on-repairs-spares-rent-advertising-allowed-not-on-vehicles-57th-council"

P = {
    "used": "gst-on-sale-of-used-car-by-company-registered-person-margin-scheme-18-percent-depreciated-value-notification-8-2018-2026.html",
    "dealer": "car-and-bike-dealer-tax-india-2026-gst-18-40-percent-cess-removed-tcs-1-percent-vehicle-above-10-lakh-section-394-used-vehicle-margin-194q-income-tax.html",
    "nov": "gst-changes-from-1-november-2026-57th-gst-council-cbic-circulars.html",
    "itc": "what-is-input-tax-credit-and-how-to-claim-india-gst.html",
}
def L(k, t):
    return f'<a href="{P[k]}">{t}</a>'

C = ("WhatsApp +91 78018 87130 or email info@bharatquantumprospera.com with your GSTIN, how you value and pay GST on used vehicles, "
     "your main expense heads and any notice on credit claims. Or book a call directly.")
PAGES = [dict(
    slug=SLUG,
    title="Used-Car Dealer GST Input Tax Credit After Circular 265/11/2026 (2026): Credit on Repairs, Spares, Rent and Advertising Allowed, Still No Credit on the Vehicles - What Dealers Should Do Now",
    em="the margin scheme no longer means giving up credit on your running costs.",
    kicker="/ Used-car and pre-owned vehicle dealers &middot; GST input tax credit &middot; Updated 2026-12-02",
    lead=("<strong>CBIC Circular 265/11/2026-GST of 28 October 2026, issued on the 57th GST Council's recommendations, clarifies that dealers who pay GST on the margin for second-hand vehicles can claim otherwise eligible input tax credit on inputs other than the used vehicles themselves and on input services. "
          "That covers business costs such as repairs, spare parts, software, rent and advertising. "
          "The restriction stays on the second-hand vehicles bought for resale. Commentators note the circular does not expressly deal with capital goods, so that needs separate review.</strong>"),
    sections=[
        ("/ The clarification at a glance", "What changed for used-car dealers.",
         table(["Point", "Position"], [
             ["Circular", "265/11/2026-GST, 28 October 2026 (57th GST Council)"],
             ["Who it helps", "Dealers paying GST on the margin on second-hand vehicles"],
             ["Credit allowed", "Otherwise eligible inputs other than the used vehicles, and input services"],
             ["Examples reported", "Repairs, spare parts, software, rent, advertising"],
             ["Credit still barred", "Tax on second-hand vehicles bought for resale"],
             ["Capital goods", "Not expressly addressed, as commentators note - review separately"],
             ["Same circular also covers", "Toys under heading 9503 and other classification issues"]])
         + ul("<strong>How margin tax works:</strong> see " + L("used", "GST on sale of used cars") + ".",
              "<strong>Dealers of new and used vehicles:</strong> see " + L("dealer", "car and bike dealer tax") + ".",
              "<strong>Other 57th Council changes:</strong> see " + L("nov", "GST changes from 1 November 2026") + ".")),
        ("/ What dealers should do now", "Practical points.",
         ul("<strong>Separate the costs:</strong> keep vehicle purchases apart from workshop, rent, software and marketing costs in the books.",
            "<strong>Check eligibility:</strong> each credit still has to meet the normal conditions - see " + L("itc", "input tax credit basics") + ".",
            "<strong>Past periods:</strong> take advice before revisiting credit not claimed earlier, including time limits.",
            "<strong>Pending notices:</strong> cite the circular where credit on repairs or services was denied.",
            "<strong>Capital goods:</strong> do not assume credit on showroom equipment without a separate review.",
            "<strong>Margin working:</strong> keep vehicle-wise purchase and sale records to support the margin.")
         + call_box("used-car dealer GST", ["Credit review after Circular 265",
                                           "Margin computation check",
                                           "Books and expense mapping",
                                           "Notice replies on denied credit",
                                           "Monthly return support"],
                    "GSTIN, margin method, expense heads, notices.")
         + sources("CBIC Circular 265/11/2026-GST dated 28 October 2026; 57th GST Council recommendations; CalcGuru, CorpLawUpdates, CA Sahuja, SAG Infotech, A2Z Taxcorp, Taxscan, TaxGuru.")),
    ],
    faqs=[("Can used-car dealers claim ITC under GST now?", "Yes, on otherwise eligible inputs other than the used vehicles and on input services, as clarified by Circular 265/11/2026-GST."),
          ("Can a dealer claim ITC on the used cars bought for resale?", "No. The bar on credit for second-hand vehicles procured for sale continues."),
          ("Which expenses qualify?", "Commentary lists repairs, spare parts, software, rent and advertising, subject to the normal credit conditions."),
          ("Does the circular cover capital goods?", "It does not expressly address capital goods, as commentators note - review separately."),
          ("When was Circular 265/11/2026 issued?", "On 28 October 2026, following the 57th GST Council."),
          ("What should I send to start?", "WhatsApp +91 78018 87130 or email info@bharatquantumprospera.com with your GSTIN and expense heads. Or book a call directly.")],
    related=[(P["used"], "GST on sale of used cars"),
             (P["dealer"], "Car and bike dealer tax"),
             (P["nov"], "GST changes from 1 November 2026"),
             (P["itc"], "Input tax credit basics")],
    cta_h="Running a used-car dealership?", cta_b=C,
    keywords="used car dealer itc gst, circular 265/11/2026, second hand car dealer input tax credit, margin scheme itc used vehicles, gst itc on repairs used car dealer, 57th gst council used car, pre-owned car dealer gst 2026, rule 32(5) margin itc, used car dealer gst clarification, itc on rent advertising used car dealer",
    desc="Used-car dealer GST ITC 2026: CBIC Circular 265/11/2026-GST (28 October 2026) lets dealers paying GST on the margin claim eligible credit on inputs other than the used vehicles and on input services such as repairs, spares, software, rent and advertising; credit on vehicles bought for resale stays barred; capital goods not expressly covered.",
    howto={"name": "How used-car dealers should apply Circular 265", "description": "Separate, check, claim, document.", "steps": [
        {"name": "Separate", "text": "Split vehicle purchases from other business costs."},
        {"name": "Check", "text": "Confirm each credit meets the normal conditions."},
        {"name": "Claim", "text": "Claim eligible credit in the monthly return."},
        {"name": "Document", "text": "Keep vehicle-wise margin and expense records."}]})]

for p in PAGES:
    html = page(slug=p["slug"], title=p["title"], description=p["desc"], keywords=p["keywords"], hero_kicker=p["kicker"],
                hero_title_html=f'{p["title"]}, <em>{p["em"]}</em>', hero_lead=p["lead"], sections=p["sections"], faqs=p["faqs"],
                related=[(h, "Related", t) for h, t in p["related"]], cta_headline=p["cta_h"], cta_body=p["cta_b"], howto=p["howto"])
    write_page(p["slug"], html)
print("Batch WI complete")
