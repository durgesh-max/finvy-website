# -*- coding: utf-8 -*-
"""Batch TC (1 Dec 2026): First appeal under the Income-tax Act, 2025 - Joint Commissioner (Appeals) and Commissioner (Appeals).
Verified: section 356 lists orders appealable to the Joint Commissioner (Appeals) - orders of Assessing Officers below Joint Commissioner rank;
no JC(A) appeal where the order is passed by or with approval of an authority above Deputy Commissioner (Income Tax Department section text;
eztax; taxguru mapping 356 = old 246); section 357 lists orders appealable to the Commissioner (Appeals), replacing old 246A (Income Tax
Department section text; TaxTMI); transfers between JC(A) and CIT(A) old 246(2) / (3) now 356(3)(a) / (b); procedure and limitation period
unchanged; appeals pending before CIT(A) on 1 April 2026 continue under the 1961 Act; Form 99 is the electronic appeal form (Income Tax
Department Form 99 FAQs; draft Form 99). Faceless-appeal mechanics under the 2025 Act not confirmed - not asserted. No fees; no amounts."""
import advisory_lib as A
from advisory_lib import ul, table, call_box, sources
from build_lib import page, write_page

A.UPDATED = "Last updated: 1 December 2026."
SLUG = "first-appeal-income-tax-act-2025-joint-commissioner-appeals-section-356-commissioner-appeals-section-357-replaces-246-246a-form-99-2026"

C = ("WhatsApp +91 78018 87130 or email info@bharatquantumprospera.com with the order, the notice of demand, the date you received them, "
     "the tax year and your replies during assessment. Or book a call directly.")
PAGES = [dict(
    slug=SLUG,
    title="First Appeal under the Income-tax Act 2025: Joint Commissioner (Appeals) under Section 356, Commissioner (Appeals) under Section 357, and Form 99",
    em="new section numbers, same deadline - pick the right forum.",
    kicker="/ Individuals, NRIs, businesses and companies appealing tax orders &middot; Income tax litigation &middot; Updated 2026-12-01",
    lead=("<strong>Under the Income-tax Act, 2025, first appeals against tax orders go to the Joint Commissioner (Appeals) under section 356 or the Commissioner (Appeals) under section 357 - replacing sections 246 and 246A of the 1961 Act. "
          "According to the Income Tax Department, the procedure and the limitation period are unchanged, appeals are filed electronically in Form 99, and appeals already pending before the Commissioner (Appeals) on 1 April 2026 continue under the 1961 Act.</strong>"),
    sections=[
        ("/ First appeal at a glance", "Old and new.",
         table(["Point", "Position (as reported)"], [
             ["Joint Commissioner (Appeals)", "Section 356, Income-tax Act 2025 (old 246)"],
             ["Commissioner (Appeals)", "Section 357, Income-tax Act 2025 (old 246A)"],
             ["JC(A) covers", "Certain orders of Assessing Officers below Joint Commissioner rank"],
             ["JC(A) excluded", "Orders passed by, or with approval of, an authority above Deputy Commissioner"],
             ["Transfers between forums", "Section 356(3)(a) and (b) (old 246(2) and (3))"],
             ["Appeal form", "Form 99, filed electronically"],
             ["Limitation and procedure", "Unchanged from the 1961 Act"],
             ["Pending on 1 April 2026", "Continue under the 1961 Act"]])
         + ul("<strong>Time limit:</strong> the limitation period is unchanged - see the " + '<a href="income-tax-appeal-cit-appeals-form-35-form-99-time-limit-30-days-fee-20-percent-pre-deposit-2026.html">CIT(A) appeal guide</a>' + " for how it runs.",
              "<strong>Faceless procedure:</strong> check the current rules for how hearings run - not confirmed in the sources reviewed.",
              "<strong>Next level:</strong> orders of the first appellate authority go to the Tribunal - see the " + '<a href="itat-appeal-income-tax-act-2025-section-362-replaces-253-two-months-from-end-of-month-form-36-old-act-transition-2026.html">ITAT appeal guide</a>' + ".")),
        ("/ How to appeal well", "Grounds win appeals.",
         ul("<strong>Identify the forum:</strong> which authority passed or approved the order decides JC(A) or CIT(A).",
            "<strong>Count the days:</strong> from the date the order or demand was served.",
            "<strong>Draft precise grounds:</strong> one issue per ground, with the statutory basis.",
            "<strong>Statement of facts:</strong> clear, documented and consistent with assessment replies.",
            "<strong>Manage the demand:</strong> seek a stay of recovery while the appeal is pending.",
            "<strong>Late appeal:</strong> file with a condonation request explaining the delay.")
         + call_box("a first income tax appeal", ["Order and forum review",
                                                  "Grounds and statement of facts",
                                                  "Form 99 filing",
                                                  "Stay of demand",
                                                  "Hearing representation"],
                    "Order, demand notice, service date, year, assessment replies.")
         + sources("Income-tax Act, 2025 sections 356 and 357; Income-tax Act, 1961 sections 246 and 246A; Income Tax Department section pages and Form 99 FAQs; draft Form 99; TaxTMI, taxguru, eztax; site CIT(A) and ITAT appeal pages.")),
    ],
    faqs=[("Which section covers appeals to the Commissioner (Appeals) under the Income-tax Act 2025?", "Section 357, which replaces section 246A of the 1961 Act."),
          ("Which section covers appeals to the Joint Commissioner (Appeals)?", "Section 356, which corresponds to section 246 of the 1961 Act."),
          ("Has the time limit for a first appeal changed?", "No. The Income Tax Department says the limitation period is unchanged."),
          ("Which form is used for a first appeal under the 2025 Act?", "Form 99, filed electronically."),
          ("What happens to appeals pending on 1 April 2026?", "Appeals pending before the Commissioner (Appeals) on that date continue under the 1961 Act."),
          ("What should I send to start?", "WhatsApp +91 78018 87130 or email info@bharatquantumprospera.com with the order, demand notice and service date. Or book a call directly.")],
    related=[("income-tax-appeal-cit-appeals-form-35-form-99-time-limit-30-days-fee-20-percent-pre-deposit-2026.html", "Income tax appeal to CIT(A)"),
             ("itat-appeal-income-tax-act-2025-section-362-replaces-253-two-months-from-end-of-month-form-36-old-act-transition-2026.html", "ITAT appeal after the 2025 Act"),
             ("income-tax-notices-and-disputes-hub-india-2026-scrutiny-reassessment-148a-search-survey-rectification-revision-penalty-appeal-itat.html", "Income tax notices and disputes hub"),
             ("condonation-of-delay-income-tax-section-119-2-b-itr-refund-loss-application-2026.html", "Condonation of delay")],
    cta_h="Received an order you disagree with?", cta_b=C,
    keywords="first appeal income tax act 2025, section 357 income tax act 2025, section 356 joint commissioner appeals, section 246a replaced, cit appeals new section, form 99 appeal, jcit appeals, income tax appeal 2026, appeal pending 1 april 2026, commissioner appeals 2025 act",
    desc="First appeal under the Income-tax Act 2025: Joint Commissioner (Appeals) under section 356 (old 246) and Commissioner (Appeals) under section 357 (old 246A); Form 99; limitation and procedure unchanged; appeals pending on 1 April 2026 continue under the 1961 Act.",
    howto={"name": "How to file a first income tax appeal under the 2025 Act", "description": "Forum, deadline, grounds, filing.", "steps": [
        {"name": "Pick the forum", "text": "JC(A) under section 356 or CIT(A) under section 357."},
        {"name": "Check the deadline", "text": "Count from the date the order was served."},
        {"name": "Draft grounds", "text": "Grounds and statement of facts with documents."},
        {"name": "File Form 99", "text": "File electronically and seek a stay of demand."}]})]

for p in PAGES:
    html = page(slug=p["slug"], title=p["title"], description=p["desc"], keywords=p["keywords"], hero_kicker=p["kicker"],
                hero_title_html=f'{p["title"]}, <em>{p["em"]}</em>', hero_lead=p["lead"], sections=p["sections"], faqs=p["faqs"],
                related=[(h, "Related", t) for h, t in p["related"]], cta_headline=p["cta_h"], cta_body=p["cta_b"], howto=p["howto"])
    write_page(p["slug"], html)
print("Batch TC complete")
