# -*- coding: utf-8 -*-
"""Batch ZP (6 Dec 2026): GST on free samples - demand sweep ac372 (6 Dec, GST transaction seeds) found 'gst on free samples', 'gst on free samples
of medicines', 'gst on free samples circular', 'gst implications on free samples' in all 7 markets; site blocked-credits page lists free samples in
one line only; 57th Council page does not mention the free-sample ITC recommendation.
Verified (2+ sources): Circular 92/11/2019-GST (7 March 2019) - goods given as free samples without consideration are not a supply under section 7
(except where Schedule I applies, such as related or distinct persons), and ITC on goods disposed of as free samples is not available under
section 17(5)(h), with drug samples to doctors as the example (circular text; GST Council pharma FAQ - physician samples: ITC to be reversed, no tax
as value is zero; SCC Online; TaxGuru); an advance ruling distinguished demo goods from free samples (advance rulings bind only the applicant) and
some practitioners argue inputs used to make samples are outside 17(5)(h) - attributed; 57th GST Council (8 October 2026) recommended amending
section 17(5) to remove the ITC restriction relating to free samples, not operative as of late October 2026 and pending enactment (TaxGuru; Khaitan
ERGO; Business Today) - stated as recommendation only, scope caveat noted. No fees."""
import advisory_lib as A
from advisory_lib import ul, table, call_box, sources
from build_lib import page, write_page

A.UPDATED = "Last updated: 6 December 2026."
SLUG = "gst-on-free-samples-india-2026-not-a-supply-circular-92-itc-blocked-section-17-5-h-physician-samples-57th-gst-council-recommendation"

P = {
    "blocked": "gst-blocked-credits-section-17-5-itc-on-car-food-insurance-construction-csr-gifts-exceptions-2026.html",
    "c57": "gst-changes-from-1-november-2026-57th-gst-council-cbic-circulars.html",
    "pharma": "gst-on-pharma-products-india-medicines-5-percent-life-saving-drugs-nil-api-18-percent-inverted-duty-refund-pharmacy-hospital-2026.html",
    "gifts": "gst-on-notice-period-recovery-canteen-charges-gifts-to-employees-50000-perquisites-director-remuneration-reverse-charge-circular-178-172-140-2026.html",
}
def L(k, t):
    return f'<a href="{P[k]}">{t}</a>'

C = ("WhatsApp +91 78018 87130 or email info@bharatquantumprospera.com with what you give away (samples, demo goods, gifts), to whom (doctors, "
     "dealers, customers, related entities), how ITC was claimed and the period. Or book a call directly.")
PAGES = [dict(
    slug=SLUG,
    title="GST on Free Samples in India (2026): Not a Supply under Circular 92, ITC Blocked under Section 17(5)(h), Physician Samples, and the 57th GST Council Proposal to Remove the Block",
    em="no GST on the sample - but, for now, no credit on what went into it either.",
    kicker="/ Pharma companies, FMCG and consumer brands, distributors and marketing teams &middot; GST &middot; Updated 2026-12-06",
    lead=("<strong>Goods given away as free samples, without consideration, are generally not a supply under GST, so no tax is charged on them - CBIC Circular 92/11/2019-GST says so, using drug samples given to doctors as the example. "
          "The catch is input tax credit: section 17(5)(h) blocks ITC on goods disposed of as free samples, so credit taken on them has to be reversed (the GST Council pharma FAQ says the same for physician samples). "
          "Samples to related or distinct persons can still be a supply under Schedule I. "
          "The 57th GST Council (8 October 2026) recommended amending section 17(5) to remove the ITC restriction on free samples, but this needs a law change and was not in force as of late October 2026 - until it is notified, the block applies.</strong>"),
    sections=[
        ("/ How free samples are treated", "As commonly applied.",
         table(["Situation", "GST position"], [
             ["Free samples to unrelated customers, dealers or doctors", "Not a supply - no output GST (Circular 92/11/2019)"],
             ["ITC on goods given as free samples", "Blocked under section 17(5)(h) - reverse the credit"],
             ["Physician samples in pharma", "No tax (value nil); ITC on the samples reversed (GST Council pharma FAQ)"],
             ["Samples to related or distinct persons", "Can be a supply under Schedule I even without consideration"],
             ["Demo goods kept and used for demonstration", "Distinguished from free samples in an advance ruling (binding only on the applicant)"],
             ["57th GST Council recommendation", "Remove the free-sample ITC block - pending law change, not yet in force"]])
         + ul("<strong>All blocked credits:</strong> see " + L("blocked", "section 17(5) blocked credits") + ".",
              "<strong>Other 57th Council changes:</strong> see " + L("c57", "GST changes from 1 November 2026") + ".",
              "<strong>Pharma rates and refunds:</strong> see " + L("pharma", "GST on pharma products") + ".")),
        ("/ Practical steps until the law changes", "Keeping ITC clean.",
         ul("<strong>Track samples separately:</strong> mark sample stock in inventory and invoices so the reversal is accurate.",
            "<strong>Reverse ITC:</strong> reverse credit on goods given as free samples in the period they are given away.",
            "<strong>Related entities:</strong> value samples sent to group or distinct entities under the valuation rules.",
            "<strong>Inputs vs finished samples:</strong> some practitioners argue inputs used in samples fall outside the block - take advice before relying on it.",
            "<strong>Employee gifts:</strong> gifts up to the limit to employees are a separate rule - see " + L("gifts", "gifts to employees and perquisites") + ".",
            "<strong>Watch for the amendment:</strong> when the section 17(5) change is notified, check its exact wording and start date before reclaiming credit.")
         + call_box("GST on samples and promotions", ["Sample and promotion scheme review",
                                                      "ITC reversal computation",
                                                      "Related-party valuation",
                                                      "Readiness for the section 17(5) amendment",
                                                      "Replies to audit points and notices"],
                    "What, to whom, ITC claimed, period.")
         + sources("CBIC Circular 92/11/2019-GST dated 7 March 2019 on sales promotion schemes; CGST Act section 17(5)(h) and Schedule I; GST Council FAQ on drugs and pharmaceuticals; 57th GST Council meeting summaries (Khaitan ERGO, TaxGuru, Business Today, October 2026); SCC Online and practitioner commentary; site guides on blocked credits and 57th Council changes.")),
    ],
    faqs=[("Is GST payable on free samples?", "Generally no - free samples given without consideration are not a supply under Circular 92/11/2019, except where Schedule I applies, such as samples to related or distinct persons."),
          ("Can I claim ITC on free samples?", "Not under current law - section 17(5)(h) blocks ITC on goods disposed of as free samples, so the credit must be reversed."),
          ("What about physician samples of medicines?", "No tax is payable as the value is nil, but ITC on the samples has to be reversed, as the GST Council pharma FAQ explains."),
          ("Has the 57th GST Council removed the free-sample ITC block?", "It recommended removing it on 8 October 2026, but the change needs an amendment to section 17(5) and was not in force as of late October 2026."),
          ("Are demo goods treated like free samples?", "Not necessarily - an advance ruling distinguished demo goods from free samples, though advance rulings bind only the applicant."),
          ("What should I send to start?", "WhatsApp +91 78018 87130 or email info@bharatquantumprospera.com with what you give away and how ITC was claimed. Or book a call directly.")],
    related=[(P["blocked"], "Section 17(5) blocked credits"),
             (P["c57"], "GST changes from 1 November 2026"),
             (P["pharma"], "GST on pharma products"),
             (P["gifts"], "Gifts to employees and GST")],
    cta_h="Giving away samples or promotional goods?", cta_b=C,
    keywords="gst on free samples, gst on free samples of medicines, gst on free samples circular 92/11/2019, itc on free samples section 17(5)(h), physician samples gst, gst implications on free samples, free samples related party gst, 57th gst council free samples itc, gst on promotional samples, demo goods gst itc",
    desc="GST on free samples (2026): not a supply under Circular 92/11/2019 (except related or distinct persons); ITC blocked under section 17(5)(h) and reversed, including physician samples; the 57th GST Council recommended removing the block, not yet in force.",
    howto={"name": "How to handle GST on free samples", "description": "Identify, reverse, value, monitor.", "steps": [
        {"name": "Identify", "text": "Separate free samples from sales, demo goods and gifts in inventory."},
        {"name": "Reverse", "text": "Reverse ITC on goods given away as free samples in that period."},
        {"name": "Value", "text": "For related or distinct persons, value and tax the samples under Schedule I."},
        {"name": "Monitor", "text": "Track the notification of the section 17(5) amendment before reclaiming credit."}]})]

for p in PAGES:
    html = page(slug=p["slug"], title=p["title"], description=p["desc"], keywords=p["keywords"], hero_kicker=p["kicker"],
                hero_title_html=f'{p["title"]}, <em>{p["em"]}</em>', hero_lead=p["lead"], sections=p["sections"], faqs=p["faqs"],
                related=[(h, "Related", t) for h, t in p["related"]], cta_headline=p["cta_h"], cta_body=p["cta_b"], howto=p["howto"])
    write_page(p["slug"], html)
print("Batch ZP complete")
