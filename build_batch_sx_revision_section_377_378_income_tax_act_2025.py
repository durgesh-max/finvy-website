# -*- coding: utf-8 -*-
"""Batch SX (1 Dec 2026): Revision of income-tax orders under the Income-tax Act, 2025 - section 377 (revision of orders erroneous and
prejudicial to the revenue) corresponds to section 263 of the 1961 Act, and section 378 (revision of other orders) corresponds to section
264 (TaxTMI notes, Taxmann opinion 9 March 2026, CAclubindia, Income Tax Department section pages, aaptaxlaw, aubsp, eztax). Core test
under section 377 unchanged - order must be both erroneous and prejudicial to revenue; specified senior authorities may revise orders of
the Assessing Officer or Transfer Pricing Officer after hearing the taxpayer (sources). Time limit reported as two years from the end of
the financial year in which the order sought to be revised was passed, with certain periods excluded and an exception for orders giving
effect to Tribunal / High Court / Supreme Court directions (aaptaxlaw / aubsp; mirrors the old section 263 and the 1961 sub-section added
after a 1960 Bombay HC ruling per Taxmann) - sub-section numbers differ across sources - not asserted. Section 378 time limits not
confirmed - not asserted. Tax years under the 1961 Act continue under sections 263 / 264. Remedies: reply to the show cause notice; appeal
against a revision order to the Appellate Tribunal (site ITAT page). No fees; no penalty amounts."""
import advisory_lib as A
from advisory_lib import ul, table, call_box, sources
from build_lib import page, write_page

A.UPDATED = "Last updated: 1 December 2026."
SLUG = "revision-notice-income-tax-section-377-old-263-section-378-old-264-erroneous-prejudicial-to-revenue-two-years-reply-itat-2026"

C = ("WhatsApp +91 78018 87130 or email info@bharatquantumprospera.com with the revision show cause notice, the original assessment order, "
     "your replies and documents filed during assessment, and the year concerned. Or book a call directly.")
PAGES = [dict(
    slug=SLUG,
    title="Revision Notice under Section 377 (Old 263) and Section 378 (Old 264) of the Income-tax Act 2025: Erroneous and Prejudicial Test, Time Limit, Reply and Appeal",
    em="a closed assessment can be reopened from above - here is how to answer.",
    kicker="/ Taxpayers, companies and NRIs with completed assessments &middot; Income tax litigation &middot; Updated 2026-12-01",
    lead=("<strong>Under the Income-tax Act, 2025, the Principal Commissioner's power to revise an assessment that is erroneous and prejudicial to the revenue sits in section 377 - the successor to section 263 of the 1961 Act - while section 378 replaces section 264 for revising other orders. "
          "The core test is unchanged: the order must be both erroneous and prejudicial to revenue, and the taxpayer must be heard. "
          "Commentary reports the familiar time limit of two years from the end of the financial year in which the order was passed, with an exception for orders giving effect to appellate directions.</strong>"),
    sections=[
        ("/ Revision at a glance", "Old and new provisions.",
         table(["Point", "Position (as reported)"], [
             ["Revision against the taxpayer", "Section 377, 2025 Act (old section 263)"],
             ["Revision of other orders", "Section 378, 2025 Act (old section 264)"],
             ["Core test (377)", "Order both erroneous and prejudicial to revenue"],
             ["Orders covered (377)", "Orders of the Assessing Officer or Transfer Pricing Officer"],
             ["Time limit (377)", "Two years from end of the financial year of the order (commentary)"],
             ["Exception", "Orders giving effect to Tribunal or court directions"],
             ["Older years", "Sections 263 / 264 of the 1961 Act continue"]])
         + ul("<strong>Not confirmed here:</strong> section 378 time limits and the exact sub-section numbering of section 377 differ across sources - read the enacted text.",
              "<strong>Both limbs needed:</strong> an order that is only erroneous, or only prejudicial, does not meet the test.",
              "<strong>Hearing:</strong> a revision order without giving you a hearing is open to challenge.")),
        ("/ Replying to a revision notice", "Protect the original assessment.",
         ul("<strong>Check limitation:</strong> count from the end of the financial year in which the original order was passed.",
            "<strong>Show the enquiry:</strong> file the queries raised and your replies during assessment - a plausible view after enquiry is hard to revise.",
            "<strong>Two views:</strong> where the officer took one possible view, argue that revision cannot substitute another.",
            "<strong>Merged orders:</strong> check whether the point was already decided in appeal.",
            "<strong>Beneficial revision:</strong> section 378 can help taxpayers where an order went against them and no appeal is pending.",
            "<strong>Appeal:</strong> a revision order can be taken to the Appellate Tribunal - see the linked guide.")
         + call_box("a revision notice", ["Limitation check",
                                          "Assessment record review",
                                          "Reply drafting and hearing",
                                          "Section 378 applications",
                                          "ITAT appeal against revision"],
                    "Revision notice, assessment order, replies filed, year.")
         + sources("Income-tax Act, 2025 sections 377 and 378; Income-tax Act, 1961 sections 263 and 264; Income Tax Department section pages; Taxmann opinion (9 March 2026), TaxTMI notes, CAclubindia, aaptaxlaw, aubsp, eztax; site ITAT appeal, rectification and scrutiny pages.")),
    ],
    faqs=[("Which section replaces section 263 under the Income-tax Act 2025?", "Section 377 - revision of orders that are erroneous and prejudicial to the revenue."),
          ("Which section replaces section 264?", "Section 378 - revision of other orders."),
          ("What is the time limit for revision under section 377?", "Commentary reports two years from the end of the financial year in which the order was passed, with exceptions for orders giving effect to appellate directions."),
          ("When can the Commissioner revise an assessment?", "Only where the order is both erroneous and prejudicial to the revenue, after hearing the taxpayer."),
          ("Can I appeal a revision order?", "Yes, to the Income Tax Appellate Tribunal."),
          ("What should I send to start?", "WhatsApp +91 78018 87130 or email info@bharatquantumprospera.com with the notice, assessment order and replies filed. Or book a call directly.")],
    related=[("itat-appeal-income-tax-act-2025-section-362-replaces-253-two-months-from-end-of-month-form-36-old-act-transition-2026.html", "ITAT appeal after the 2025 Act"),
             ("rectification-under-section-154-income-tax-now-section-287-time-limit-online-request-format-2026.html", "Rectification (old 154, now 287)"),
             ("section-143-2-scrutiny-notice-response-india.html", "Scrutiny notice response"),
             ("income-tax-act-2025-section-mapping-old-vs-new-54-is-82-80c-is-123-nri.html", "Income-tax Act 2025 section mapping")],
    cta_h="Received a revision notice?", cta_b=C,
    keywords="section 377 income tax act 2025, section 263 revision notice, section 378 revision, section 264 replaced, revision erroneous prejudicial to revenue, principal commissioner revision notice reply, revision time limit two years, itat appeal against revision order, income tax revision 2026, 263 notice reply",
    desc="Revision notice under section 377 (old 263) and section 378 (old 264) of the Income-tax Act 2025: erroneous-and-prejudicial test, orders of AO / TPO, two-year time limit per commentary, exception for appellate directions, how to reply, and ITAT appeal.",
    howto={"name": "How to respond to a revision notice", "description": "Check, gather, argue, appeal.", "steps": [
        {"name": "Check limitation", "text": "Two years from end of the financial year of the order (commentary)."},
        {"name": "Gather the record", "text": "Assessment queries, replies and evidence."},
        {"name": "Argue both limbs", "text": "Not erroneous, or not prejudicial; plausible view taken."},
        {"name": "Appeal if needed", "text": "Take the revision order to the Tribunal."}]})]

for p in PAGES:
    html = page(slug=p["slug"], title=p["title"], description=p["desc"], keywords=p["keywords"], hero_kicker=p["kicker"],
                hero_title_html=f'{p["title"]}, <em>{p["em"]}</em>', hero_lead=p["lead"], sections=p["sections"], faqs=p["faqs"],
                related=[(h, "Related", t) for h, t in p["related"]], cta_headline=p["cta_h"], cta_body=p["cta_b"], howto=p["howto"])
    write_page(p["slug"], html)
print("Batch SX complete")
