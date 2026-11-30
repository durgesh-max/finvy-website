# -*- coding: utf-8 -*-
"""Batch SY (1 Dec 2026): Income tax notices and disputes hub - stage-by-stage map linking the site's income-tax notice, assessment,
reassessment, search / survey, rectification, revision, penalty, appeal and demand pages. Facts repeated only from site pages / slugs:
Income-tax Act 2025 in force 1 April 2026; rectification old 154 now 287 (page slug); penalty old 270A now 439 / 440 (page slug);
revision old 263 / 264 now 377 / 378 (builder sx); ITAT appeal old 253 now 362, two months from end of month of communication (builder
sw). No new facts; no fees; no amounts."""
import advisory_lib as A
from advisory_lib import ul, table, call_box, sources
from build_lib import page, write_page

A.UPDATED = "Last updated: 1 December 2026."
SLUG = "income-tax-notices-and-disputes-hub-india-2026-scrutiny-reassessment-148a-search-survey-rectification-revision-penalty-appeal-itat"

P = {
    "gen": "how-to-respond-to-income-tax-notice-india.html",
    "fmt": "income-tax-notice-reply-letter-format-sample-how-to-submit-e-proceedings-2026.html",
    "cash": "income-tax-notice-for-cash-deposit-reply-sft-10-lakh-limit-ais-compliance-portal-section-69a-2026.html",
    "prop": "income-tax-notice-for-property-land-purchase-why-you-got-it-how-to-reply-source-of-funds-2026.html",
    "sal": "income-tax-notice-salaried-employees-bogus-deduction-hra-80g-80ggc-nudge-campaign-revised-return-2026.html",
    "nri": "nri-income-tax-notice-india-why-nris-get-notices-how-to-reply-from-abroad-dubai-us-uk-2026.html",
    "info": "income-tax-notice-section-133-6-information-request-summons-section-131-how-to-reply-2026.html",
    "scr": "section-143-2-scrutiny-notice-response-india.html",
    "148a": "how-to-respond-section-148a-show-cause-notice-india-step-by-step.html",
    "148": "section-148-148a-reassessment-notice-response-india.html",
    "search": "income-tax-search-seizure-section-132-raid-what-to-do-rights-statement-jewellery-block-assessment-2026.html",
    "survey": "income-tax-survey-section-133a-what-officers-can-do-statement-impounding-books-survey-vs-search-2026.html",
    "rect": "rectification-under-section-154-income-tax-now-section-287-time-limit-online-request-format-2026.html",
    "dem": "income-tax-outstanding-demand-what-to-do-section-245-refund-adjustment-disagree-rectification-2026.html",
    "pen": "penalty-section-270a-under-reporting-50-misreporting-200-immunity-270aa-now-section-439-440-2026.html",
    "rev": "revision-notice-income-tax-section-377-old-263-section-378-old-264-erroneous-prejudicial-to-revenue-two-years-reply-itat-2026.html",
    "cita": "income-tax-appeal-cit-appeals-form-35-form-99-time-limit-30-days-fee-20-percent-pre-deposit-2026.html",
    "itat": "itat-appeal-income-tax-act-2025-section-362-replaces-253-two-months-from-end-of-month-form-36-old-act-transition-2026.html",
    "eff": "appeal-effect-order-income-tax-cit-a-itat-section-153-5-three-months-refund-additional-interest-3-percent-244a-1a-delay-what-to-do-2026.html",
    "cond": "condonation-of-delay-income-tax-section-119-2-b-itr-refund-loss-application-2026.html",
    "map": "income-tax-act-2025-section-mapping-old-vs-new-54-is-82-80c-is-123-nri.html",
}
def L(k, t):
    return f'<a href="{P[k]}">{t}</a>'

C = ("WhatsApp +91 78018 87130 or email info@bharatquantumprospera.com with the notice or order, the assessment or tax year, your return "
     "and AIS / 26AS for that year, and any reply already filed. Or book a call directly.")
PAGES = [dict(
    slug=SLUG,
    title="Income Tax Notices and Disputes in India (2026): A Stage-by-Stage Hub - Scrutiny, 148A Reassessment, Search, Survey, Rectification, Revision, Penalty, Appeals",
    em="find your notice, then the right next step - under the old or new Act.",
    kicker="/ Individuals, NRIs, businesses and companies facing income tax notices &middot; Income tax litigation &middot; Updated 2026-12-01",
    lead=("<strong>Income tax disputes follow a pattern: an information request or nudge, a scrutiny or reassessment notice, sometimes a search or survey, then an order that may be rectified, revised, penalised or appealed - first to the Commissioner (Appeals), then to the Tribunal. "
          "With the Income-tax Act, 2025 in force from 1 April 2026, many section numbers changed, while earlier years often stay under the 1961 Act. "
          "This hub maps each stage to a detailed guide so you can respond on time.</strong>"),
    sections=[
        ("/ Stage map", "Which notice or order do you have?",
         table(["Stage", "What you received", "Guide"], [
             ["1. Information or nudge", "Information request, summons, cash deposit, property or deduction nudges", L("info", "Information requests") + " &middot; " + L("cash", "Cash deposits") + " &middot; " + L("prop", "Property") + " &middot; " + L("sal", "Salaried nudges")],
             ["1a. NRIs", "Notice while living abroad", L("nri", "NRI notices")],
             ["2. Scrutiny", "Scrutiny assessment notice", L("scr", "Scrutiny notice response")],
             ["3. Reassessment", "Show cause before reopening; reassessment notice", L("148a", "148A show cause") + " &middot; " + L("148", "Reassessment")],
             ["4. Search or survey", "Search and seizure; survey", L("search", "Search") + " &middot; " + L("survey", "Survey")],
             ["5. Mistake in an order", "Rectification (old 154, now 287)", L("rect", "Rectification")],
             ["5a. Demand", "Outstanding demand or refund adjustment", L("dem", "Outstanding demand")],
             ["6. Penalty", "Under-reporting penalty (old 270A, now 439 / 440)", L("pen", "Penalty for under-reporting")],
             ["7. Revision", "Revision notice (old 263 / 264, now 377 / 378)", L("rev", "Revision notices")],
             ["8. First appeal", "Appeal to the Commissioner (Appeals)", L("cita", "CIT(A) appeal")],
             ["9. Tribunal", "Appeal to the ITAT (old 253, now 362)", L("itat", "ITAT appeal")],
             ["10. After appeal", "Giving effect to appellate orders", L("eff", "Appeal effect orders")]])
         + ul("<strong>Replying:</strong> start with the " + L("gen", "general response guide") + " and the " + L("fmt", "reply letter format") + ".",
              "<strong>Missed a deadline?</strong> See " + L("cond", "condonation of delay") + ".",
              "<strong>Old or new Act:</strong> use the " + L("map", "section mapping guide") + " to match old and new section numbers.")),
        ("/ Ground rules", "Habits that protect your position.",
         ul("<strong>Identify the year and the Act:</strong> earlier years may run under the 1961 Act even after 1 April 2026.",
            "<strong>Read the deadline on the notice:</strong> reply or seek time before it passes.",
            "<strong>Match with AIS and 26AS:</strong> most notices start from a mismatch.",
            "<strong>Reply with documents:</strong> on the e-proceedings portal, with clear reconciliations.",
            "<strong>Appeal in time:</strong> first appeal, then the Tribunal - and manage demand recovery meanwhile.",
            "<strong>Get help early:</strong> disputes are easier to close at the notice stage than in appeal.")
         + call_box("an income tax notice or dispute", ["Notice assessment",
                                                        "Reply drafting and filing",
                                                        "Hearing representation",
                                                        "Appeal and Tribunal filing",
                                                        "Demand and refund management"],
                    "Notice or order, year, return, AIS / 26AS, earlier replies.")
         + sources("Income-tax Act, 1961 and Income-tax Act, 2025 as summarised on the linked Bharat Quantum Prospera guides (each built from statute text, Department material or two or more sources); site income tax notice, assessment and appeal pages.")),
    ],
    faqs=[("What should I do first when I get an income tax notice?", "Identify the notice type, year and deadline, compare with your AIS and 26AS, and reply on the e-proceedings portal on time."),
          ("Do old section numbers still apply after 1 April 2026?", "For earlier years, many proceedings continue under the 1961 Act; later years use the Income-tax Act, 2025."),
          ("What is the new section for rectification?", "Rectification under old section 154 is now section 287 of the 2025 Act."),
          ("Where do I appeal an income tax order?", "First to the Commissioner (Appeals), then to the Income Tax Appellate Tribunal."),
          ("What is a revision notice?", "A notice from a senior authority proposing to revise an order as erroneous and prejudicial to revenue - now section 377 (old 263)."),
          ("What should I send to start?", "WhatsApp +91 78018 87130 or email info@bharatquantumprospera.com with the notice, year, return and AIS. Or book a call directly.")],
    related=[(P["gen"], "How to respond to an income tax notice"),
             (P["148"], "Reassessment notice response"),
             (P["itat"], "ITAT appeal after the 2025 Act"),
             (P["map"], "Income-tax Act 2025 section mapping")],
    cta_h="Facing an income tax notice?", cta_b=C,
    keywords="income tax notice help, income tax disputes india 2026, income tax notice types, 148a show cause, scrutiny notice reply, income tax search survey, rectification 287, revision 377, penalty 439, itat appeal 362",
    desc="Income tax notices and disputes in India (2026): stage-by-stage hub - information requests, scrutiny, 148A and reassessment, search and survey, rectification (now 287), demand, penalty (now 439 / 440), revision (now 377 / 378), CIT(A) and ITAT appeals (now 362), appeal effect.",
    howto={"name": "How to handle an income tax dispute stage by stage", "description": "Identify, reconcile, reply, appeal.", "steps": [
        {"name": "Identify", "text": "Notice type, year and governing Act."},
        {"name": "Reconcile", "text": "Return, AIS and 26AS."},
        {"name": "Reply", "text": "On the e-proceedings portal with documents."},
        {"name": "Appeal on time", "text": "CIT(A), then ITAT."}]})]

for p in PAGES:
    html = page(slug=p["slug"], title=p["title"], description=p["desc"], keywords=p["keywords"], hero_kicker=p["kicker"],
                hero_title_html=f'{p["title"]}, <em>{p["em"]}</em>', hero_lead=p["lead"], sections=p["sections"], faqs=p["faqs"],
                related=[(h, "Related", t) for h, t in p["related"]], cta_headline=p["cta_h"], cta_body=p["cta_b"], howto=p["howto"])
    write_page(p["slug"], html)
print("Batch SY complete")
