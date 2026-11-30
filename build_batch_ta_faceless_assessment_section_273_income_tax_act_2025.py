# -*- coding: utf-8 -*-
"""Batch TA (1 Dec 2026): Faceless assessment under the Income-tax Act, 2025 - section 273 is the statutory basis for faceless
assessment, replacing section 144B of the 1961 Act (Income Tax Department section pages, CAclubindia, TaxTMI, Taxsutra, eztax, aaptaxlaw).
Covers assessments, reassessments and recomputations; the Board specifies territories, persons, incomes or classes of cases; the Board may
set up a National Faceless Assessment Centre and assessment, verification, technical and review units; communication with the taxpayer is
electronic through the Centre; the assessment unit passes a written order after considering material and giving the taxpayer an
opportunity of being heard (statute text as quoted). Detailed procedure in rule 176 of the Income-tax Rules, 2026 (single secondary
source - attributed). Video-conference hearing and draft-order mechanics under the new rules not confirmed - page says the 1961 scheme
allowed personal hearings by video conference on request and readers should check current rules. Years under the 1961 Act continue under
section 144B. No fees; no penalty amounts."""
import advisory_lib as A
from advisory_lib import ul, table, call_box, sources
from build_lib import page, write_page

A.UPDATED = "Last updated: 1 December 2026."
SLUG = "faceless-assessment-income-tax-act-2025-section-273-replaces-144b-national-faceless-assessment-centre-hearing-reply-2026"

C = ("WhatsApp +91 78018 87130 or email info@bharatquantumprospera.com with the faceless notice, the tax year, your return, AIS / 26AS and "
     "any replies already filed on the e-proceedings portal. Or book a call directly.")
PAGES = [dict(
    slug=SLUG,
    title="Faceless Assessment under the Income-tax Act 2025: Section 273 Replaces 144B, National Faceless Assessment Centre, Hearing and How to Reply",
    em="no officer to meet - so your written replies carry the case.",
    kicker="/ Individuals, NRIs, businesses and companies under scrutiny &middot; Income tax litigation &middot; Updated 2026-12-01",
    lead=("<strong>Under the Income-tax Act, 2025, faceless assessment runs under section 273, which replaces section 144B of the 1961 Act. "
          "Assessments, reassessments and recomputations in the classes of cases the Board specifies go through a National Faceless Assessment Centre, with communication only electronic, and the assessment unit must give you an opportunity of being heard before passing a written order. "
          "Because there is no face-to-face meeting, the quality of your online replies and documents decides most cases.</strong>"),
    sections=[
        ("/ Faceless assessment at a glance", "Old and new.",
         table(["Point", "Position (as reported)"], [
             ["New provision", "Section 273, Income-tax Act 2025"],
             ["Old provision", "Section 144B, Income-tax Act 1961"],
             ["Covers", "Assessments, reassessments and recomputations, in cases the Board specifies"],
             ["Structure", "National Faceless Assessment Centre; assessment, verification, technical and review units"],
             ["Communication", "Electronic only, through the Centre"],
             ["Hearing", "Opportunity of being heard before the written order"],
             ["Procedure", "Rule 176 of the Income-tax Rules, 2026 (reported)"]])
         + ul("<strong>Video hearings:</strong> under section 144B, personal hearings could be sought by video conference - check the current rules for how this works under section 273.",
              "<strong>Older years:</strong> assessments for years under the 1961 Act continue under section 144B.",
              "<strong>Not covered here:</strong> draft-order steps under the new rules were not confirmed in the sources reviewed.")),
        ("/ How to reply", "Winning a case on paper.",
         ul("<strong>Read every question:</strong> answer each point in the notice, in order, with documents.",
            "<strong>Reconcile first:</strong> match your return with AIS, 26AS and books before replying.",
            "<strong>Submit on time:</strong> replies go on the e-proceedings portal - seek more time before the deadline if needed.",
            "<strong>Ask for a hearing:</strong> where the case turns on explanation, request the opportunity of being heard.",
            "<strong>Show-cause stage:</strong> treat any proposed addition seriously - it is your last chance before the order.",
            "<strong>After the order:</strong> rectification, revision risk or appeal - see the linked guides.")
         + call_box("a faceless assessment", ["Notice review and reconciliation",
                                              "Written submissions",
                                              "Hearing preparation",
                                              "Show-cause replies",
                                              "Appeal planning"],
                    "Notice, year, return, AIS / 26AS, replies filed.")
         + sources("Income-tax Act, 2025 section 273; Income-tax Act, 1961 section 144B; Income-tax Rules, 2026 (rule 176, as reported); Income Tax Department section pages; CAclubindia, TaxTMI, Taxsutra, eztax, aaptaxlaw; site scrutiny, notice-reply and appeal pages.")),
    ],
    faqs=[("Which section covers faceless assessment under the Income-tax Act 2025?", "Section 273, which replaces section 144B of the 1961 Act."),
          ("What does faceless assessment cover?", "Assessments, reassessments and recomputations in the classes of cases the Board specifies."),
          ("Do I get a hearing in faceless assessment?", "Yes. The assessment unit must give you an opportunity of being heard before passing a written order."),
          ("How do I communicate in a faceless assessment?", "Electronically, through the National Faceless Assessment Centre on the e-proceedings portal."),
          ("Does section 144B still apply?", "For assessments of years under the 1961 Act, section 144B continues to apply."),
          ("What should I send to start?", "WhatsApp +91 78018 87130 or email info@bharatquantumprospera.com with the notice, year, return and AIS. Or book a call directly.")],
    related=[("section-143-2-scrutiny-notice-response-india.html", "Scrutiny notice response"),
             ("income-tax-notice-reply-letter-format-sample-how-to-submit-e-proceedings-2026.html", "Notice reply letter format"),
             ("income-tax-notices-and-disputes-hub-india-2026-scrutiny-reassessment-148a-search-survey-rectification-revision-penalty-appeal-itat.html", "Income tax notices and disputes hub"),
             ("income-tax-appeal-cit-appeals-form-35-form-99-time-limit-30-days-fee-20-percent-pre-deposit-2026.html", "Income tax appeal to CIT(A)")],
    cta_h="Under faceless assessment?", cta_b=C,
    keywords="faceless assessment 2026, section 273 income tax act 2025, section 144b replaced, national faceless assessment centre, faceless assessment hearing, faceless assessment reply, rule 176 income tax rules 2026, e-proceedings reply, faceless reassessment, income tax scrutiny online",
    desc="Faceless assessment under the Income-tax Act 2025: section 273 replaces section 144B; assessments, reassessments and recomputations through the National Faceless Assessment Centre; electronic communication; opportunity of being heard; rule 176 procedure (reported); how to reply.",
    howto={"name": "How to handle a faceless assessment", "description": "Read, reconcile, reply, follow up.", "steps": [
        {"name": "Read the notice", "text": "List every question and deadline."},
        {"name": "Reconcile", "text": "Return, AIS, 26AS and books."},
        {"name": "Reply online", "text": "Point-by-point with documents on e-proceedings."},
        {"name": "Follow up", "text": "Seek a hearing; respond to any show-cause; plan appeal."}]})]

for p in PAGES:
    html = page(slug=p["slug"], title=p["title"], description=p["desc"], keywords=p["keywords"], hero_kicker=p["kicker"],
                hero_title_html=f'{p["title"]}, <em>{p["em"]}</em>', hero_lead=p["lead"], sections=p["sections"], faqs=p["faqs"],
                related=[(h, "Related", t) for h, t in p["related"]], cta_headline=p["cta_h"], cta_body=p["cta_b"], howto=p["howto"])
    write_page(p["slug"], html)
print("Batch TA complete")
