# -*- coding: utf-8 -*-
"""Batch WJ (2 Dec 2026): ITC on demo vehicles for automobile dealers in the dealer-agency model - CBIC Circular 262/08/2026-GST dated
26 October 2026. Verified from 2+ sources: the circular, issued under section 168(1) of the CGST Act, withdraws paragraph 4.6 of Circular
231/25/2024-GST and clarifies that ITC on demo vehicles is not blocked under section 17(5)(a) for a dealer working in the dealer-agency
model, where the manufacturer bills the customer directly (circular copies on caalley / abcaus / a2ztaxcorp; Taxscan; CorpLawUpdates;
CalcGuru; worldtradescanner); reasoning - demo vehicles serve the same purpose in both models, so denial for one model was discriminatory
(Taxscan; worldtradescanner); buy-and-resell dealers were already allowed credit on demo vehicles under Circular 231 (CorpLawUpdates);
the circular does not create a general ITC entitlement for motor vehicles beyond demo vehicles, as one commentator notes - attributed;
use in pending audits / notices suggested by commentary - attributed. No fees."""
import advisory_lib as A
from advisory_lib import ul, table, call_box, sources
from build_lib import page, write_page

A.UPDATED = "Last updated: 2 December 2026."
SLUG = "itc-on-demo-vehicles-car-dealer-agency-model-circular-262-08-2026-gst-paragraph-4-6-circular-231-withdrawn-section-17-5-a-not-blocked"

P = {
    "dealer": "car-and-bike-dealer-tax-india-2026-gst-18-40-percent-cess-removed-tcs-1-percent-vehicle-above-10-lakh-section-394-used-vehicle-margin-194q-income-tax.html",
    "used": "used-car-dealer-gst-input-tax-credit-circular-265-11-2026-margin-scheme-itc-on-repairs-spares-rent-advertising-allowed-not-on-vehicles-57th-council.html",
    "block": "gst-blocked-credits-section-17-5-itc-on-car-food-insurance-construction-csr-gifts-exceptions-2026.html",
    "nov": "gst-changes-from-1-november-2026-57th-gst-council-cbic-circulars.html",
}
def L(k, t):
    return f'<a href="{P[k]}">{t}</a>'

C = ("WhatsApp +91 78018 87130 or email info@bharatquantumprospera.com with your GSTIN, your dealership model (agency or buy-and-resell), "
     "the demo vehicles involved and any notice or audit para on demo-vehicle credit. Or book a call directly.")
PAGES = [dict(
    slug=SLUG,
    title="ITC on Demo Vehicles for Car Dealers in the Agency Model (2026): Circular 262/08/2026-GST Withdraws Paragraph 4.6 of Circular 231 - Credit Not Blocked Under Section 17(5)(a)",
    em="agency-model dealers can now claim credit on demo cars, just like buy-and-resell dealers.",
    kicker="/ Automobile dealers, agency-model showrooms and finance teams &middot; GST input tax credit &middot; Updated 2026-12-02",
    lead=("<strong>CBIC Circular 262/08/2026-GST of 26 October 2026 withdraws paragraph 4.6 of Circular 231/25/2024-GST and clarifies that input tax credit on demo vehicles is not blocked under section 17(5)(a) for a dealer working in the dealer-agency model, where the manufacturer bills the customer directly. "
          "CBIC reasoned that demo vehicles serve the same sales-promotion purpose in both models, so denying credit in one model only was discriminatory. "
          "Buy-and-resell dealers were already allowed this credit; the circular does not open a general credit on other motor vehicles.</strong>"),
    sections=[
        ("/ The clarification at a glance", "Before and after.",
         table(["Point", "Position"], [
             ["Circular", "262/08/2026-GST, 26 October 2026, under section 168(1)"],
             ["What it withdraws", "Paragraph 4.6 of Circular 231/25/2024-GST"],
             ["Agency-model dealer", "Credit on demo vehicles not blocked under section 17(5)(a)"],
             ["Buy-and-resell dealer", "Already allowed under Circular 231 - unchanged"],
             ["Why", "Demo vehicles serve the same purpose in both models"],
             ["Limit", "No general credit on other motor vehicles, as commentators note"]])
         + ul("<strong>Dealer tax overview:</strong> see " + L("dealer", "car and bike dealer tax") + ".",
              "<strong>Blocked credits generally:</strong> see " + L("block", "section 17(5) blocked credits") + ".",
              "<strong>Used-car dealers:</strong> see " + L("used", "ITC after Circular 265") + ".")),
        ("/ What dealers should do", "Practical points.",
         ul("<strong>Tag demo vehicles:</strong> keep a register showing each vehicle's demo use and period.",
            "<strong>Capitalise correctly:</strong> record demo vehicles as capital goods where that is how they are used.",
            "<strong>Pending notices:</strong> cite the circular in audits or notices that relied on paragraph 4.6.",
            "<strong>Later sale:</strong> plan the GST treatment when a demo vehicle is eventually sold.",
            "<strong>Other vehicles:</strong> staff or office cars remain subject to the normal section 17(5) rules.",
            "<strong>Other October circulars:</strong> see " + L("nov", "GST changes from 1 November 2026") + ".")
         + call_box("dealer GST credit", ["Demo-vehicle credit review",
                                         "Capital goods register",
                                         "Notice and audit replies",
                                         "Sale of demo vehicles",
                                         "Monthly return support"],
                    "GSTIN, dealership model, vehicle list, notices.")
         + sources("CBIC Circular 262/08/2026-GST dated 26 October 2026; Circular 231/25/2024-GST; CGST Act sections 17(5)(a) and 168(1); Taxscan, CorpLawUpdates, CalcGuru, A2Z Taxcorp, TaxGuru, Zee Business.")),
    ],
    faqs=[("Can an agency-model car dealer claim ITC on demo vehicles?", "Yes. Circular 262/08/2026-GST clarifies that the credit is not blocked under section 17(5)(a) for dealers in the dealer-agency model."),
          ("What did Circular 262/08/2026 withdraw?", "Paragraph 4.6 of Circular 231/25/2024-GST, which had denied the credit to agency-model dealers."),
          ("Does this apply to buy-and-resell dealers?", "They were already allowed credit on demo vehicles; their position is unchanged."),
          ("Does it allow ITC on all motor vehicles?", "No. It addresses demo vehicles; other vehicles stay under the normal section 17(5) rules."),
          ("Can I use the circular in a pending notice?", "Commentators suggest citing it where a demand relied on paragraph 4.6 - take advice on your facts."),
          ("What should I send to start?", "WhatsApp +91 78018 87130 or email info@bharatquantumprospera.com with your dealership model and vehicle list. Or book a call directly.")],
    related=[(P["dealer"], "Car and bike dealer tax"),
             (P["used"], "Used-car dealer ITC"),
             (P["block"], "Section 17(5) blocked credits"),
             (P["nov"], "GST changes from 1 November 2026")],
    cta_h="Claiming credit on demo vehicles?", cta_b=C,
    keywords="itc on demo vehicles, circular 262/08/2026, demo car itc dealer agency model, paragraph 4.6 circular 231 withdrawn, section 17(5)(a) demo vehicle, automobile dealer gst itc 2026, agency model car dealer gst, demo vehicle input tax credit, cbic circular demo vehicles, car showroom itc",
    desc="ITC on demo vehicles 2026: CBIC Circular 262/08/2026-GST (26 October 2026) withdraws paragraph 4.6 of Circular 231/25/2024 - credit on demo vehicles is not blocked under section 17(5)(a) for dealer-agency model dealers; buy-and-resell dealers already allowed; no general credit on other vehicles.",
    howto={"name": "How dealers should apply Circular 262", "description": "Tag, capitalise, claim, defend.", "steps": [
        {"name": "Tag", "text": "Record each demo vehicle and its use."},
        {"name": "Capitalise", "text": "Treat demo vehicles correctly in the books."},
        {"name": "Claim", "text": "Claim eligible credit in the return."},
        {"name": "Defend", "text": "Cite the circular in pending notices."}]})]

for p in PAGES:
    html = page(slug=p["slug"], title=p["title"], description=p["desc"], keywords=p["keywords"], hero_kicker=p["kicker"],
                hero_title_html=f'{p["title"]}, <em>{p["em"]}</em>', hero_lead=p["lead"], sections=p["sections"], faqs=p["faqs"],
                related=[(h, "Related", t) for h, t in p["related"]], cta_headline=p["cta_h"], cta_body=p["cta_b"], howto=p["howto"])
    write_page(p["slug"], html)
print("Batch WJ complete")
