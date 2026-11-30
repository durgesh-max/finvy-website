# -*- coding: utf-8 -*-
"""Batch OS (30 Nov 2026): GST on fertilisers, pesticides and agro chemicals in India after 22 September 2025 - chemical
fertilisers at 5%; fertiliser feedstocks ammonia, sulphuric acid and nitric acid cut from 18% to 5% to correct the inverted duty
structure; twelve bio-pesticides and micronutrients listed under the Fertiliser Control Order, 1985 cut from 12% to 5%;
gibberellic acid to 5%; conventional pesticides, insecticides, fungicides and herbicides (HSN 3808) remain at 18%; government
fertiliser subsidy excluded from the taxable value (section 15(2)(e)); inverted duty refunds; dealers' transition and credit.
Demand: sweep ac305 (29 Nov 2026), all 7 markets: 'gst on fertilizer and pesticides', 'gst on fertilizer and pesticides in
india', 'gst on agro chemicals', 'gst on fertilizer subsidy' (coverage 0.33). No fertiliser or pesticide page on the site.
Fertiliser and agro-chemical makers, dealers, FPOs and cooperatives need advice. User steer 26 Nov 2026.
Facts (verified by web search 30 Nov 2026 - PIB factsheet on GST reforms (September 2025), Lakshmikumaran and Sridharan on
fertiliser industry reforms, Indian Chemical News on biopesticides and feedstock, Taxscan on the 56th GST Council meeting, Krishi
Jagran): ammonia, sulphuric acid, nitric acid 18% -> 5% (inverted duty correction); 12 bio-pesticides and FCO micronutrients
12% -> 5%; gibberellic acid 12% -> 5%; conventional pesticides HSN 3808 remain 18%. Chemical fertilisers at 5% (long-standing) and
section 15(2)(e) exclusion of government subsidies are stated generally. No prices or fees, no portal menu paths.
advisory_lib.contact() is not used."""
import advisory_lib as A
from advisory_lib import ul, table, call_box, sources
from build_lib import page, write_page

A.UPDATED = "Last updated: 30 November 2026."
SLUG = "gst-on-fertilisers-pesticides-agro-chemicals-india-5-percent-ammonia-sulphuric-acid-bio-pesticides-pesticides-18-percent-subsidy-2026"

C = ("WhatsApp +91 78018 87130 or email info@bharatquantumprospera.com with whether you manufacture, distribute or retail "
     "fertilisers or agro chemicals, the products and HSN codes, your main inputs, any subsidy received, accumulated input tax "
     "credit, and your GST registration. Or book a call directly.")
PAGES = [dict(
    slug=SLUG,
    title="GST on Fertilisers, Pesticides and Agro Chemicals in India (2026): Fertilisers at 5%, Ammonia and Sulphuric Acid Cut to 5%, Bio-Pesticides at 5%, Pesticides at 18%, and Subsidy",
    em="feedstocks and bio-inputs came down; conventional pesticides did not.",
    kicker="/ Fertiliser and agro-chemical makers, dealers, FPOs and cooperatives &middot; GST on farm inputs &middot; Updated 2026-11-30",
    lead=("<strong>Chemical fertilisers are taxed at 5% GST. From 22 September 2025, the fertiliser feedstocks ammonia, sulphuric acid and nitric acid moved from 18% to 5% to correct the inverted duty structure, and twelve bio-pesticides and micronutrients listed under the Fertiliser Control Order, 1985 moved from 12% to 5%. "
          "Conventional pesticides, insecticides, fungicides and herbicides remain at 18%. "
          "Government fertiliser subsidy is excluded from the taxable value.</strong>"),
    sections=[
        ("/ Rates after 22 September 2025", "Fertilisers, feedstocks and agro chemicals.",
         table(["Product", "GST position"], [
             ["Chemical fertilisers", "5%"],
             ["Ammonia, sulphuric acid, nitric acid (fertiliser feedstocks)", "5% (earlier 18%)"],
             ["Twelve notified bio-pesticides", "5% (earlier 12%)"],
             ["Micronutrients listed under the Fertiliser Control Order, 1985", "5% (earlier 12%)"],
             ["Gibberellic acid", "5% (earlier 12%)"],
             ["Conventional pesticides, insecticides, fungicides, herbicides (HSN 3808)", "18% - unchanged"]])
         + ul("<strong>Check the list:</strong> only the notified bio-pesticides and FCO-listed micronutrients get 5%; other formulations follow their own entries.",
              "<strong>Industrial use of acids:</strong> ammonia and acids are classified by product, not use; check how your supplier classifies and invoices them.")),
        ("/ Subsidy, credit and practical points", "For makers, dealers and cooperatives.",
         ul("<strong>Subsidy:</strong> subsidies provided by the Central or State Government are excluded from the value of supply under section 15(2)(e), so GST is charged on the price excluding government fertiliser subsidy.",
            "<strong>Inverted duty:</strong> the feedstock cut reduces credit accumulation for fertiliser makers; accumulated credit from earlier periods can be claimed under the inverted duty refund rules, subject to conditions.",
            "<strong>Pesticide makers:</strong> with outputs at 18%, credit generally flows without inversion; bio-pesticide makers now at 5% may see inputs taxed higher and should review refunds.",
            "<strong>Dealers and FPOs:</strong> update rates in billing from 22 September 2025, keep separate stock records for 5% and 18% items, and check credit on stock bought before the change.",
            "<strong>Registration:</strong> dealers selling only exempt items may not need registration, but fertilisers and agro chemicals are taxable, so the goods threshold applies.",
            "<strong>Transport and storage:</strong> GTA transport and warehousing of fertilisers follow their own entries - the agricultural produce exemptions do not cover fertilisers.")
         + call_box("GST for agri-input businesses", ["Product-wise rate mapping",
                                                      "Subsidy and taxable value",
                                                      "Inverted duty refund claims",
                                                      "Dealer transition and credit",
                                                      "Bio-pesticide classification"],
                    "Role, products and HSN, inputs, subsidy, credit, registration.")
         + sources("Rate notifications effective 22 September 2025; PIB factsheet on GST reforms (September 2025); CGST Act, 2017 (section 15(2)(e)); Lakshmikumaran and Sridharan, Indian Chemical News, Taxscan and Krishi Jagran notes; site agricultural produce GST, GST 2.0 rates and inverted duty refund pages.")),
    ],
    faqs=[("What is the GST rate on fertilisers?", "Chemical fertilisers are taxed at 5%. From 22 September 2025, fertiliser feedstocks such as ammonia, sulphuric acid and nitric acid were also cut from 18% to 5%."),
          ("What is the GST rate on pesticides?", "Conventional pesticides, insecticides, fungicides and herbicides (HSN 3808) remain at 18%. Twelve notified bio-pesticides moved from 12% to 5% from 22 September 2025."),
          ("Is GST charged on fertiliser subsidy?", "No. Subsidies provided by the Central or State Government are excluded from the taxable value under section 15(2)(e), so GST is charged on the price excluding the subsidy."),
          ("What is the GST on micronutrients?", "Micronutrients listed under the Fertiliser Control Order, 1985 moved from 12% to 5% from 22 September 2025."),
          ("Can fertiliser makers get a refund of accumulated GST credit?", "Accumulated input credit can be claimed under the inverted duty refund rules, subject to conditions. The feedstock rate cut reduces future accumulation."),
          ("What should I send to start?", "WhatsApp +91 78018 87130 or email info@bharatquantumprospera.com with your role, products and HSN codes, inputs, subsidy, accumulated credit and GST registration. Or book a call directly.")],
    related=[("gst-on-agricultural-produce-india-farm-produce-exemption-warehousing-storage-transport-gta-definition-processing-agriculturist-2026.html", "GST on agricultural produce"),
             ("gst-2-0-new-gst-rates-22-september-2025-5-18-40-percent-cars-cement-medicines-insurance-gym-what-changed-for-businesses-2026.html", "GST 2.0 new rates"),
             ("gst-inverted-duty-structure-refund-rule-89-5-formula-inputs-only-2-years-rfd-01-90-percent-provisional-2026.html", "Inverted duty structure refund"),
             ("agriculture.html", "Agriculture sector support")],
    cta_h="Making or selling fertilisers or agro chemicals?", cta_b=C,
    keywords="gst on fertilizer and pesticides, gst on fertilizer and pesticides in india, gst on agro chemicals, gst on fertilizer subsidy, gst on fertilisers 5 percent, gst on pesticides 18 percent, bio pesticides gst 5 percent, sulphuric acid ammonia gst 5 percent, micronutrients gst, fertiliser inverted duty refund",
    desc="GST on fertilisers, pesticides and agro chemicals in India: fertilisers 5%; ammonia, sulphuric and nitric acid cut from 18% to 5%; 12 bio-pesticides and FCO micronutrients 12% to 5%; conventional pesticides 18%; government subsidy excluded from taxable value; inverted duty refunds.",
    howto={"name": "How to apply GST on farm inputs", "description": "Classify, rate, subsidy, credit.", "steps": [
        {"name": "Classify each product", "text": "Fertiliser, feedstock, bio-pesticide, micronutrient or conventional pesticide."},
        {"name": "Apply the rate", "text": "5% for fertilisers, feedstocks and notified bio-inputs; 18% for HSN 3808 pesticides."},
        {"name": "Exclude subsidy", "text": "Charge GST on the price excluding government subsidy."},
        {"name": "Review credit", "text": "Check accumulated credit and inverted duty refunds."}]})]

for p in PAGES:
    html = page(slug=p["slug"], title=p["title"], description=p["desc"], keywords=p["keywords"], hero_kicker=p["kicker"],
                hero_title_html=f'{p["title"]}, <em>{p["em"]}</em>', hero_lead=p["lead"], sections=p["sections"], faqs=p["faqs"],
                related=[(h, "Related", t) for h, t in p["related"]], cta_headline=p["cta_h"], cta_body=p["cta_b"], howto=p["howto"])
    write_page(p["slug"], html)
print("Batch OS complete")
