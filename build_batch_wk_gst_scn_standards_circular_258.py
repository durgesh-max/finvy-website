# -*- coding: utf-8 -*-
"""Batch WK (2 Dec 2026): GST show cause notice and adjudication standards after CBIC Circular 258/04/2026-GST dated 26 October 2026.
Verified from 2+ sources: guidelines issued under section 168(1) of the CGST Act on demand, adjudication and appeal proceedings (circular
copies on caalley / a2ztaxcorp; Taxscan; A2Z Taxcorp; CalcGuru; worldtradescanner); show cause notices should identify the material facts,
evidence, legal grounds and the quantified demand (A2Z Taxcorp; CalcGuru; worldtradescanner); pre-notice intimation in FORM GST DRC-01A
encouraged wherever feasible (A2Z Taxcorp; commentary); the guidelines do not change the law, time limits or penalty rates (commentary -
TaxTMI / A2Z Taxcorp) - stated as reported; they are illustrative and are not to be cited by proper officers in notices, orders or appellate
orders (A2Z Taxcorp; commentary) - stated as reported; commentary notes notices pleading fraud or suppression in bare terms, without
quantification, or mixing grounds are open to challenge (AMLegals) - attributed. Personal-hearing specifics NOT stated (not retrieved).
No fees, no penalty rates."""
import advisory_lib as A
from advisory_lib import ul, table, call_box, sources
from build_lib import page, write_page

A.UPDATED = "Last updated: 2 December 2026."
SLUG = "gst-show-cause-notice-standards-circular-258-04-2026-what-a-valid-scn-must-contain-drc-01a-quantified-demand-evidence-how-to-reply"

P = {
    "nhub": "gst-notices-and-litigation-hub-india-2026-drc-01c-asmt-10-audit-summons-74a-drc-07-128a-appeal-apl-01-gstat-stage-by-stage-guide.html",
    "s74a": "gst-section-74a-show-cause-notice-fy-2024-25-onwards-42-months-order-12-months-penalty-10-percent-fraud-15-25-50-percent-pay-within-60-days.html",
    "drc07": "gst-demand-order-drc-07-what-to-do-time-barred-unsigned-order-rectification-section-161-payment-drc-03a-appeal-2026.html",
    "appeal": "gst-appeal-apl-01-section-107-time-limit-pre-deposit-format-appellate-authority-2026.html",
    "nov": "gst-changes-from-1-november-2026-57th-gst-council-cbic-circulars.html",
}
def L(k, t):
    return f'<a href="{P[k]}">{t}</a>'

C = ("WhatsApp +91 78018 87130 or email info@bharatquantumprospera.com with the show cause notice, any DRC-01A intimation received, "
     "the period involved and your reply deadline. Or book a call directly.")
PAGES = [dict(
    slug=SLUG,
    title="GST Show Cause Notice Standards After Circular 258/04/2026 (2026): What a Valid SCN Should Contain, DRC-01A Pre-Notice Intimation, Quantified Demands and How to Use It in Your Reply",
    em="a notice that does not set out facts, evidence, grounds and figures is easier to answer - and to challenge.",
    kicker="/ Businesses with GST notices, finance heads and accountants &middot; GST adjudication &middot; Updated 2026-12-02",
    lead=("<strong>CBIC Circular 258/04/2026-GST of 26 October 2026 sets common standards, under section 168(1) of the CGST Act, for demand, adjudication and appeal proceedings. "
          "A show cause notice should set out the material facts, the evidence relied on, the legal grounds and a quantified demand, and pre-notice intimation in FORM GST DRC-01A is encouraged wherever feasible. "
          "As reported, the guidelines do not change the law, time limits or penalty rates, and officers are not to cite them in notices or orders - but a business replying to a notice can measure the notice against them.</strong>"),
    sections=[
        ("/ The standards at a glance", "What the circular expects.",
         table(["Point", "Position"], [
             ["Circular", "258/04/2026-GST, 26 October 2026, under section 168(1)"],
             ["Covers", "Demand, adjudication and appeal proceedings"],
             ["SCN content", "Material facts, evidence, legal grounds and a quantified demand"],
             ["Before the SCN", "Pre-notice intimation in DRC-01A wherever feasible"],
             ["Law and time limits", "Unchanged, as reported"],
             ["Officers citing it", "Not to be cited in notices, orders or appellate orders, as reported"],
             ["Bare allegations", "Commentary says vague fraud or suppression pleas without figures are open to challenge"]])
         + ul("<strong>Stage-by-stage notices:</strong> see the " + L("nhub", "GST notices hub") + ".",
              "<strong>Notices from FY 2024-25:</strong> see " + L("s74a", "section 74A show cause notices") + ".",
              "<strong>Other October circulars:</strong> see " + L("nov", "GST changes from 1 November 2026") + ".")),
        ("/ Using it in your reply", "Practical points.",
         ul("<strong>Check the four basics:</strong> facts, evidence, legal grounds and figures - note what is missing.",
            "<strong>Ask for documents:</strong> request copies of evidence relied on that were not supplied.",
            "<strong>DRC-01A stage:</strong> a detailed reply at intimation stage can narrow or stop the notice.",
            "<strong>Reply in time:</strong> the circular does not extend any time limit.",
            "<strong>After the order:</strong> see " + L("drc07", "DRC-07 demand orders") + " and " + L("appeal", "GST appeals") + ".",
            "<strong>Keep it issue-wise:</strong> answer each ground and figure separately.")
         + call_box("GST show cause notices", ["Notice review against Circular 258",
                                              "DRC-01A replies",
                                              "Show cause notice replies",
                                              "Personal hearing support",
                                              "Appeals after the order"],
                    "Notice, intimation, period, reply deadline.")
         + sources("CBIC Circular 258/04/2026-GST dated 26 October 2026; CGST Act section 168(1); Taxscan, A2Z Taxcorp, CalcGuru, TaxTMI, TaxGuru, AMLegals, worldtradescanner.")),
    ],
    faqs=[("What is Circular 258/04/2026-GST?", "A CBIC circular of 26 October 2026 setting common standards for demand, adjudication and appeal proceedings under the CGST Act."),
          ("What should a GST show cause notice contain?", "The material facts, evidence relied on, legal grounds and a quantified demand."),
          ("Is DRC-01A intimation mandatory before an SCN?", "The circular encourages pre-notice intimation in DRC-01A wherever feasible."),
          ("Does Circular 258 extend reply time limits?", "No. As reported, it does not change the law, time limits or penalty rates."),
          ("Can I challenge a vague show cause notice?", "Commentary says notices with bare fraud or suppression allegations, no figures or mixed grounds are open to challenge - take advice on your facts."),
          ("What should I send to start?", "WhatsApp +91 78018 87130 or email info@bharatquantumprospera.com with the notice and reply deadline. Or book a call directly.")],
    related=[(P["nhub"], "GST notices hub"),
             (P["s74a"], "Section 74A show cause notices"),
             (P["drc07"], "DRC-07 demand orders"),
             (P["appeal"], "GST appeals")],
    cta_h="Got a GST show cause notice?", cta_b=C,
    keywords="circular 258/04/2026 gst, gst show cause notice standards, what should gst scn contain, drc-01a pre notice intimation, gst adjudication guidelines 2026, quantified demand scn gst, how to reply gst show cause notice, vague gst notice challenge, cbic adjudication circular october 2026, gst demand adjudication appeal guidelines",
    desc="GST show cause notice standards after CBIC Circular 258/04/2026-GST (26 October 2026): SCN should set out material facts, evidence, legal grounds and a quantified demand; DRC-01A intimation encouraged; law, time limits and penalties unchanged as reported; how to use it when replying.",
    howto={"name": "How to reply to a GST show cause notice using Circular 258", "description": "Check, request, reply, follow up.", "steps": [
        {"name": "Check", "text": "Test the notice for facts, evidence, grounds and figures."},
        {"name": "Request", "text": "Ask for any evidence relied on but not supplied."},
        {"name": "Reply", "text": "Answer each ground and figure before the deadline."},
        {"name": "Follow up", "text": "Attend the hearing and plan an appeal if needed."}]})]

for p in PAGES:
    html = page(slug=p["slug"], title=p["title"], description=p["desc"], keywords=p["keywords"], hero_kicker=p["kicker"],
                hero_title_html=f'{p["title"]}, <em>{p["em"]}</em>', hero_lead=p["lead"], sections=p["sections"], faqs=p["faqs"],
                related=[(h, "Related", t) for h, t in p["related"]], cta_headline=p["cta_h"], cta_body=p["cta_b"], howto=p["howto"])
    write_page(p["slug"], html)
print("Batch WK complete")
