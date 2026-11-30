# -*- coding: utf-8 -*-
"""Batch SW (1 Dec 2026): Appeal to the Income Tax Appellate Tribunal (ITAT) after the Income-tax Act, 2025 (in force 1 April 2026).
Section 362 of the 2025 Act, 'Appeals to Appellate Tribunal', replaces section 253 of the 1961 Act (incometaxindia.gov.in section pages,
TaxTMI, Bhatt & Joshi Associates, TaxGuru). Time limit: within two months from the end of the month in which the order is communicated -
reworded from the 1961 Act's sixty days (Bhatt & Joshi quoting the text; Department FAQ says the limitation period remains unchanged in
substance - noted). Transition: appeals for tax years beginning before 1 April 2026 continue under the repealed 1961 Act (commentary);
Department FAQ - appeals pending at ITAT decided applying the old Act; for 1961-Act appeals the procedure still uses Form 36 and the
Appellate Tribunal Rules, 1963 (commentary); form number for 2025-Act appeals not confirmed - not asserted. Section 536(2)(k): where the
time to appeal had already expired before commencement, the right is not revived (commentary). Who appeals: the taxpayer against a
Commissioner (Appeals) order and certain other orders; the Department may also appeal. Stay of demand and condonation exist but specific
periods / conditions not asserted. No fees; no penalty amounts."""
import advisory_lib as A
from advisory_lib import ul, table, call_box, sources
from build_lib import page, write_page

A.UPDATED = "Last updated: 1 December 2026."
SLUG = "itat-appeal-income-tax-act-2025-section-362-replaces-253-two-months-from-end-of-month-form-36-old-act-transition-2026"

C = ("WhatsApp +91 78018 87130 or email info@bharatquantumprospera.com with the order you want to appeal (Commissioner (Appeals) or other), "
     "the date it was communicated, the assessment year or tax year, the amounts in dispute, and any demand or recovery notice. Or book a call directly.")
PAGES = [dict(
    slug=SLUG,
    title="ITAT Appeal after the Income-tax Act 2025: Section 362 Replaces 253, Two Months from End of Month, Form 36 for Old-Act Years, Transition Rules",
    em="new section, reworded deadline - and which Act applies depends on the year.",
    kicker="/ Taxpayers, NRIs and companies with Commissioner (Appeals) orders &middot; Income tax litigation &middot; Updated 2026-12-01",
    lead=("<strong>Under the Income-tax Act, 2025, in force from 1 April 2026, appeals to the Income Tax Appellate Tribunal sit in section 362, which replaces section 253 of the 1961 Act. "
          "The appeal is due within two months from the end of the month in which the order is communicated - a rewording of the old sixty days. "
          "For years before the new Act, commentary and the Department's FAQs indicate the 1961 Act still governs, and Form 36 remains the form for those appeals.</strong>"),
    sections=[
        ("/ Rules at a glance", "ITAT appeals in the transition.",
         table(["Point", "Position (as reported)"], [
             ["New provision", "Section 362, Income-tax Act 2025 - Appeals to Appellate Tribunal"],
             ["Old provision", "Section 253, Income-tax Act 1961"],
             ["Time limit (2025 Act)", "Two months from the end of the month the order is communicated"],
             ["Older years", "Appeals for tax years before 1 April 2026 continue under the 1961 Act"],
             ["Form for old-Act appeals", "Form 36 under the Appellate Tribunal Rules, 1963"],
             ["Expired deadlines", "Not revived by the new Act (section 536(2)(k))"]])
         + ul("<strong>Form under the 2025 Act:</strong> not confirmed in the sources reviewed - check the e-filing portal before filing.",
              "<strong>Deadline wording:</strong> sources differ on emphasis - some stress the new month-end wording, the Department FAQ says the limitation period is unchanged in substance.",
              "<strong>Pending appeals:</strong> appeals already at the Tribunal are decided applying the old Act, per the Department FAQ.")),
        ("/ Appeal checklist", "Preparing an ITAT appeal.",
         ul("<strong>Fix the year and the Act:</strong> decide whether the 1961 Act or the 2025 Act governs your appeal.",
            "<strong>Date of communication:</strong> count the deadline from the correct date - and note the month-end rule under the new Act.",
            "<strong>Grounds:</strong> frame grounds of fact and law clearly; add additional grounds only with care.",
            "<strong>Demand and recovery:</strong> consider a stay application if recovery is pressed while the appeal is pending.",
            "<strong>Late?</strong> Condonation of delay needs sound reasons and evidence.",
            "<strong>NRIs and companies:</strong> align with treaty claims, transfer pricing and parallel proceedings.")
         + call_box("an ITAT appeal", ["Act and limitation check",
                                       "Grounds and paper book",
                                       "Stay of demand strategy",
                                       "Condonation applications",
                                       "Hearing support"],
                    "Order, date of communication, year, amounts, demand notices.")
         + sources("Income-tax Act, 2025 sections 362 and 536; Income-tax Act, 1961 section 253; Income-tax (Appellate Tribunal) Rules, 1963 (Form 36); Income Tax Department section pages and FAQs on the transition; TaxTMI, Bhatt &amp; Joshi Associates, TaxGuru; site CIT(A) appeal, section mapping and appeal effect pages.")),
    ],
    faqs=[("Which section covers ITAT appeals under the Income-tax Act 2025?", "Section 362, titled Appeals to Appellate Tribunal, replacing section 253 of the 1961 Act."),
          ("What is the time limit for an ITAT appeal under the new Act?", "Within two months from the end of the month in which the order is communicated."),
          ("Which Act applies to my ITAT appeal?", "For tax years beginning before 1 April 2026, commentary says the 1961 Act continues to govern; check your year and order."),
          ("Is Form 36 still used for ITAT appeals?", "Yes for appeals under the 1961 Act; the form for appeals under the 2025 Act was not confirmed in the sources reviewed."),
          ("Can an appeal be filed if the old deadline already expired?", "No. The 2025 Act does not revive a right whose time limit expired before it came into force."),
          ("What should I send to start?", "WhatsApp +91 78018 87130 or email info@bharatquantumprospera.com with the order, date of communication, year and amounts. Or book a call directly.")],
    related=[("income-tax-appeal-cit-appeals-form-35-form-99-time-limit-30-days-fee-20-percent-pre-deposit-2026.html", "Income tax appeal to CIT(A)"),
             ("appeal-effect-order-income-tax-cit-a-itat-section-153-5-three-months-refund-additional-interest-3-percent-244a-1a-delay-what-to-do-2026.html", "Appeal effect orders"),
             ("income-tax-act-2025-section-mapping-old-vs-new-54-is-82-80c-is-123-nri.html", "Income-tax Act 2025 section mapping"),
             ("income-tax-search-seizure-section-132-raid-what-to-do-rights-statement-jewellery-block-assessment-2026.html", "Income tax search - what to do")],
    cta_h="Appealing an income tax order?", cta_b=C,
    keywords="itat appeal 2026, section 362 income tax act 2025, itat appeal time limit two months, section 253 replaced, form 36 itat, income tax appellate tribunal appeal new act, itat appeal transition 1961 act, section 536 savings income tax act 2025, appeal against cit appeals order, itat stay of demand",
    desc="ITAT appeal after the Income-tax Act 2025: section 362 replaces section 253; appeal within two months from the end of the month the order is communicated; older tax years continue under the 1961 Act with Form 36; expired deadlines not revived (section 536); checklist.",
    howto={"name": "How to file an ITAT appeal in the transition", "description": "Identify, count, draft, file.", "steps": [
        {"name": "Identify the Act", "text": "1961 Act for earlier years; 2025 Act section 362 for later years."},
        {"name": "Count the deadline", "text": "Two months from the end of the month of communication (new Act)."},
        {"name": "Draft", "text": "Grounds, statement of facts and paper book."},
        {"name": "File and follow up", "text": "File on the portal; manage stay of demand and hearings."}]})]

for p in PAGES:
    html = page(slug=p["slug"], title=p["title"], description=p["desc"], keywords=p["keywords"], hero_kicker=p["kicker"],
                hero_title_html=f'{p["title"]}, <em>{p["em"]}</em>', hero_lead=p["lead"], sections=p["sections"], faqs=p["faqs"],
                related=[(h, "Related", t) for h, t in p["related"]], cta_headline=p["cta_h"], cta_body=p["cta_b"], howto=p["howto"])
    write_page(p["slug"], html)
print("Batch SW complete")
