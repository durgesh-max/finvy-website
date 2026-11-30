# -*- coding: utf-8 -*-
"""Batch QW (30 Nov 2026): Appeal effect order after winning a CIT(A) / ITAT appeal - when an appellate order (CIT(A), ITAT, High Court,
revision) has to be given effect, the Assessing Officer must pass the order giving effect within three months from the end of the month
in which the order is received (old section 153(5), inserted with effect from 1 June 2016); the demand is reduced / deleted and refund
issued with interest under old section 244A; where the effect order is delayed beyond the section 153(5) time limit, additional interest
of 3% per annum is payable for the delay period until the refund is granted (old section 244A(1A)) - applied by ITAT Kolkata (delay of
about four and a half years), Mumbai ITAT (West Coast Paper Mills), and the Karnataka High Court (DCIT v. Biesse India, 2025); the
revenue has contested scope in some cases; Delhi High Court writs have directed the department to pass effect orders within three months;
practical steps: track receipt of the appellate order, write to the AO with the order and computation, use the grievance route, check
refund adjustment against other demands (old section 245) and rectification (old section 154) for computational errors, and consider a
writ in long delays; department may file further appeal - effect is still due unless stayed; from 1 April 2026 these provisions continue
under new section numbers of the Income-tax Act, 2025.
Demand: sweep ac331 (30 Nov 2026), all 7 markets: 'appeal effect to cit a order' (0.50); site has CIT(A) appeal, refund delayed,
outstanding demand and rectification pages but none on appeal effect. Taxpayers who won appeals but have no refund need a CA.
User steer 26 Nov 2026.
Facts (verified by web search 30 Nov 2026 - ITAT orders (West Coast Paper Mills, Mumbai; 2026 order on 244A(1A); Union Bank of India),
Taxscan and Taxguru on ITAT Kolkata additional interest ruling, ITAT Online digest of DCIT v. Biesse India (Karnataka HC 2025), Delhi High
Court writ orders 2022, TaxTMI). No prices or fees; no portal menu paths; no CBDT circular asserted. advisory_lib.contact() is not used."""
import advisory_lib as A
from advisory_lib import ul, table, call_box, sources
from build_lib import page, write_page

A.UPDATED = "Last updated: 30 November 2026."
SLUG = "appeal-effect-order-income-tax-cit-a-itat-section-153-5-three-months-refund-additional-interest-3-percent-244a-1a-delay-what-to-do-2026"

C = ("WhatsApp +91 78018 87130 or email info@bharatquantumprospera.com with the appellate order (CIT(A), ITAT or court), the date it "
     "was received by the department if known, the original assessment order and demand, any refund adjustments, and your "
     "correspondence with the Assessing Officer. Or book a call directly.")
PAGES = [dict(
    slug=SLUG,
    title="Appeal Effect Order in Income Tax (2026): Giving Effect to a CIT(A) or ITAT Order Within Three Months, Refund and 3% Additional Interest for Delay",
    em="winning the appeal is half the job - getting the refund is the other half.",
    kicker="/ Taxpayers who won an appeal, CFOs, tax teams &middot; Income tax appeals &middot; Updated 2026-11-30",
    lead=("<strong>Once the CIT(A), ITAT or a court decides in your favour, the Assessing Officer must pass an order giving effect - and refund the excess with interest. "
          "The law gives three months from the end of the month in which the department receives the appellate order. "
          "If the effect order comes late, tribunals and the Karnataka High Court have allowed additional interest of 3% a year for the delay, on top of normal refund interest.</strong>"),
    sections=[
        ("/ The rules", "Time limit, refund and interest.",
         table(["Point", "Position"], [
             ["Time limit to give effect", "Three months from the end of the month the order is received (old section 153(5))"],
             ["Outcome", "Demand reduced or deleted; refund issued"],
             ["Refund interest", "Normal interest on refund (old section 244A)"],
             ["Delay beyond time limit", "Additional 3% a year for the delay until refund (old section 244A(1A))"],
             ["Case law", "ITAT Kolkata and Mumbai, Karnataka High Court (Biesse India, 2025) allowed additional interest; Delhi High Court writs directed timely effect orders"],
             ["From 1 April 2026", "Continues under new section numbers of the Income-tax Act, 2025"]])
         + ul("<strong>Further appeal by the department:</strong> the effect order is still due unless the higher forum stays the appellate order.",
              "<strong>Disputed scope:</strong> the department has contested additional interest in some cases - keep the dates and correspondence ready.")),
        ("/ What to do if the effect order is pending", "Push it through.",
         ul("<strong>Track dates:</strong> note when the appellate order was pronounced and received by the department.",
            "<strong>Write to the AO:</strong> send the appellate order with your computation of revised income, demand and refund.",
            "<strong>Grievance route:</strong> escalate through the department's grievance channel when the time limit passes.",
            "<strong>Check adjustments:</strong> refunds may be set off against other demands - verify and object where wrong.",
            "<strong>Rectify errors:</strong> apply for rectification if the effect order miscomputes income, interest or refund.",
            "<strong>Long delays:</strong> a writ petition before the High Court has been used to force effect orders.")
         + call_box("Appeal effect help", ["Computation of appeal effect and refund",
                                           "Letters and grievance follow-up with the AO",
                                           "Additional interest claims",
                                           "Rectification of effect orders",
                                           "Coordination with counsel for writs"],
                    "Appellate order, assessment order, demand, adjustments, correspondence.")
         + sources("Income-tax Act, 1961 and Income-tax Act, 2025 (time limits for effect orders, refund interest, additional interest); ITAT orders including West Coast Paper Mills (Mumbai) and later rulings reported by Taxscan and Taxguru; Karnataka High Court in DCIT v. Biesse India (2025) per ITAT Online; Delhi High Court writ orders (2022); TaxTMI; site CIT(A) appeal, refund delayed, outstanding demand and rectification pages.")),
    ],
    faqs=[("What is an appeal effect order?", "The Assessing Officer's order giving effect to an appellate decision (CIT(A), ITAT or court), revising income, demand and refund in line with that decision."),
          ("What is the time limit for giving appeal effect?", "Three months from the end of the month in which the appellate order is received by the department (old section 153(5))."),
          ("Do I get interest if the appeal effect is delayed?", "Yes. Besides normal refund interest, tribunals and the Karnataka High Court have allowed additional interest of 3% a year for the delay beyond the time limit (old section 244A(1A))."),
          ("The department has appealed against my CIT(A) order - will I still get the refund?", "The effect order is still due unless the higher forum stays the appellate order."),
          ("What can I do if the AO does not give effect?", "Write to the AO with the order and computation, escalate through grievance, check refund adjustments, and in long delays consider a writ petition."),
          ("What should I send to start?", "WhatsApp +91 78018 87130 or email info@bharatquantumprospera.com with the appellate order, assessment order, demand, adjustments and correspondence. Or book a call directly.")],
    related=[("income-tax-appeal-cit-appeals-form-35-form-99-time-limit-30-days-fee-20-percent-pre-deposit-2026.html", "Income tax appeal to CIT(A)"),
             ("itr-refund-delayed-2026-why-and-what-to-do.html", "ITR refund delayed"),
             ("income-tax-outstanding-demand-what-to-do-section-245-refund-adjustment-disagree-rectification-2026.html", "Outstanding demand and refund adjustment"),
             ("rectification-under-section-154-income-tax-now-section-287-time-limit-online-request-format-2026.html", "Rectification under section 154")],
    cta_h="Won the appeal but no refund?", cta_b=C,
    keywords="appeal effect order, appeal effect to cit a order, giving effect to cit appeals order, section 153(5) appeal effect, appeal effect time limit, refund after cit a order, section 244a(1a) additional interest, delay in appeal effect, itat order giving effect, appeal effect grievance",
    desc="Appeal effect order: AO must give effect to a CIT(A) / ITAT / court order within three months from the end of the month of receipt (old 153(5)); refund with interest; delay attracts additional 3% a year (old 244A(1A)) as allowed by ITAT and Karnataka HC; steps when the effect order is pending.",
    howto={"name": "How to get an appeal effect order and refund", "description": "Track, write, escalate, rectify.", "steps": [
        {"name": "Track the dates", "text": "Note pronouncement and receipt of the appellate order."},
        {"name": "Write to the AO", "text": "Send the order and your computation of revised demand and refund."},
        {"name": "Escalate", "text": "Use the grievance route once the three-month limit passes."},
        {"name": "Check and rectify", "text": "Verify refund, interest and adjustments; seek rectification or writ if needed."}]})]

for p in PAGES:
    html = page(slug=p["slug"], title=p["title"], description=p["desc"], keywords=p["keywords"], hero_kicker=p["kicker"],
                hero_title_html=f'{p["title"]}, <em>{p["em"]}</em>', hero_lead=p["lead"], sections=p["sections"], faqs=p["faqs"],
                related=[(h, "Related", t) for h, t in p["related"]], cta_headline=p["cta_h"], cta_body=p["cta_b"], howto=p["howto"])
    write_page(p["slug"], html)
print("Batch QW complete")
