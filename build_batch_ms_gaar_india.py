# -*- coding: utf-8 -*-
"""Batch MS (29 Nov 2026): GAAR in India - Chapter X-A, impermissible avoidance arrangements, the INR 3 crore threshold,
approving panel, grandfathering of pre-April 2017 investments, consequences, and the Supreme Court's Tiger Global ruling
(15 January 2026) on treaty benefits for holding structures.
Demand: sweep ac283 (29 Nov 2026), all 7 markets: 'india gaar rules', 'gaar india tax', 'gaar panel india', 'gaar company india'
(coverage 0.50), 'india gaar tiger global' (0.33). Only a Singapore-holding page touched GAAR; no Tiger Global coverage. Foreign
investors, funds and Indian founders with offshore holding structures need review. User steer 19 Nov / 26 Nov 2026.
Facts: GAAR is in Chapter X-A (sections 95 to 102) of the Income-tax Act, 1961, effective from AY 2018-19 (1 April 2017); an
arrangement is an impermissible avoidance arrangement if its main purpose is a tax benefit and it creates rights or obligations not
normally created at arm's length, misuses or abuses the Act, lacks commercial substance, or is carried out in a manner not normally
used for bona fide purposes (section 96); consequences include disregarding or recharacterising the arrangement and denying treaty
benefits (section 98); rule 10U: GAAR does not apply where the tax benefit to all parties in the relevant year does not exceed
INR 3 crore, and does not apply to income from transfer of investments made before 1 April 2017; GAAR is invoked through a reference
to an Approving Panel chaired by a sitting or retired High Court judge (section 144BA). Tiger Global (verified by web search 29 Nov
2026 - Bloomberg Tax, DLA Piper, EY Global Tax News, SC Observer, ThePrint, Business Today): on 15 January 2026 a Supreme Court
bench of Justices J B Pardiwala and R Mahadevan held that Tiger Global's capital gains on its 2018 sale of Flipkart (a Singapore
company deriving substantial value from India) were taxable in India, set aside the Delhi High Court's August 2024 judgment, upheld
the rejection of the Mauritius entities' advance ruling application and treated them as conduits, applying substance over form; the
Delhi ITAT applied it in Hareon Solar Singapore (30 January 2026). The page does not claim GAAR was the basis of the ruling. The
GAAR concept continues in the Income-tax Act, 2025. No fees, no tax rates, no portal menu paths. advisory_lib.contact() is not used."""
import advisory_lib as A
from advisory_lib import ul, table, call_box, sources
from build_lib import page, write_page

A.UPDATED = "Last updated: 29 November 2026."
SLUG = "gaar-india-rules-impermissible-avoidance-arrangement-3-crore-threshold-approving-panel-tiger-global-supreme-court-2026"

C = ("WhatsApp +91 78018 87130 or email info@bharatquantumprospera.com with the structure chart, where each entity is "
     "resident, when the Indian investment was made, the commercial reasons for each holding layer, the substance in each "
     "country (people, premises, decisions), and the exit or income you expect. Or book a call directly.")
PAGES = [dict(
    slug=SLUG,
    title="GAAR in India (2026): General Anti-Avoidance Rules, Impermissible Avoidance Arrangements, the INR 3 Crore Threshold, Approving Panel and the Tiger Global Supreme Court Ruling",
    em="substance over form for holding structures.",
    kicker="/ Foreign investors, funds and Indian founders with offshore holding structures &middot; Anti-avoidance and treaty benefits &middot; Updated 2026-11-29",
    lead=("<strong>India's General Anti-Avoidance Rules (GAAR) let the tax department disregard or recharacterise an arrangement whose main purpose is a tax benefit and which lacks commercial substance or is not at arm's length - including denying tax treaty benefits. "
          "GAAR applies only where the tax benefit exceeds INR 3 crore in a year, does not apply to gains on investments made before 1 April 2017, and is invoked through an Approving Panel. "
          "Separately, the Supreme Court's Tiger Global ruling of 15 January 2026 denied treaty relief to Mauritius entities treated as conduits, looking at substance over form.</strong>"),
    sections=[
        ("/ How GAAR works", "Chapter X-A of the Income-tax Act, 1961.",
         table(["Point", "Position"], [
             ["In force", "From AY 2018-19 (1 April 2017)"],
             ["Impermissible avoidance arrangement", "Main purpose a tax benefit, plus one of: not at arm's length, misuse or abuse of the Act, lacks commercial substance, or not done in a bona fide manner"],
             ["Consequences", "Arrangement disregarded or recharacterised; treaty benefits can be denied"],
             ["Threshold", "Not applicable where the tax benefit to all parties in the year is INR 3 crore or less"],
             ["Grandfathering", "Not applicable to income from transfer of investments made before 1 April 2017"],
             ["Process", "Reference to an Approving Panel chaired by a sitting or retired High Court judge"]])
         + ul("<strong>Treaty rules too:</strong> treaty-based anti-abuse rules, including the principal purpose test introduced through the MLI, can deny treaty benefits alongside GAAR.",
              "<strong>New Act:</strong> GAAR continues in the Income-tax Act, 2025.")),
        ("/ The Tiger Global ruling and what it means", "Supreme Court, 15 January 2026.",
         ul("<strong>Outcome:</strong> a bench of Justices J B Pardiwala and R Mahadevan held that Tiger Global's gains on its 2018 sale of Flipkart, a Singapore company deriving substantial value from India, were taxable in India, setting aside the Delhi High Court's August 2024 judgment.",
            "<strong>Reasoning:</strong> the Court upheld the rejection of the Mauritius entities' advance ruling application and treated them as conduits, applying substance over form rather than relying on documents alone.",
            "<strong>Already applied:</strong> the Delhi ITAT cited it in Hareon Solar Singapore on 30 January 2026.",
            "<strong>For investors and founders:</strong> a tax residency certificate is not the end of the analysis; decision-making, people, premises and commercial reasons for each holding layer matter.",
            "<strong>Review now:</strong> holding companies in Mauritius, Singapore, the UAE or the Netherlands should be tested for substance, the GAAR threshold and grandfathering before an exit.")
         + call_box("GAAR and treaty-benefit reviews", ["Holding structure substance review",
                                                         "GAAR threshold and grandfathering analysis",
                                                         "Treaty eligibility after Tiger Global",
                                                         "Exit planning and advance rulings",
                                                         "POEM and PE review alongside GAAR"],
                    "Structure chart, residence, investment dates, commercial reasons, substance, expected exit.")
         + sources("Income-tax Act, 1961 (Chapter X-A, sections 95 to 102 and 144BA) and Income-tax Rules (rule 10U), and the corresponding provisions of the Income-tax Act, 2025; Supreme Court judgment of 15 January 2026 in the Tiger Global matter as reported by Bloomberg Tax, DLA Piper, EY Global Tax News and SC Observer; site Singapore holding, POEM and India-UAE DTAA pages.")),
    ],
    faqs=[("What is GAAR in India?", "The General Anti-Avoidance Rules in Chapter X-A of the Income-tax Act, 1961. They let the tax department disregard or recharacterise an impermissible avoidance arrangement - one whose main purpose is a tax benefit and which lacks commercial substance, is not at arm's length, misuses the Act or is not carried out in a bona fide manner - including by denying treaty benefits."),
          ("When does GAAR apply?", "From AY 2018-19, where the tax benefit to all parties to the arrangement exceeds INR 3 crore in the year. It does not apply to income from the transfer of investments made before 1 April 2017."),
          ("What is the GAAR Approving Panel?", "GAAR is invoked through a reference to an Approving Panel chaired by a sitting or retired High Court judge, which decides whether an arrangement is an impermissible avoidance arrangement."),
          ("What did the Supreme Court decide in Tiger Global?", "On 15 January 2026 the Supreme Court held that Tiger Global's capital gains on its 2018 Flipkart stake sale were taxable in India. It set aside the Delhi High Court's August 2024 judgment, upheld the rejection of the Mauritius entities' advance ruling application and treated them as conduits, applying substance over form."),
          ("Is a tax residency certificate enough to claim treaty benefits?", "Not on its own after Tiger Global. Substance - where decisions are made, people, premises and genuine commercial reasons for each holding layer - is examined, alongside GAAR and treaty anti-abuse rules."),
          ("What should I send to start?", "WhatsApp +91 78018 87130 or email info@bharatquantumprospera.com with the structure chart, residence of each entity, investment dates, commercial reasons, substance and expected exit. Or book a call directly.")],
    related=[("singapore-holding-indian-stepdown-gaar-substance-test-ca.html", "Singapore holding and Indian step-down"),
             ("place-of-effective-management-poem-india-foreign-company-tax-residency-aboi-test-50-crore-indian-founder-2026.html", "Place of effective management (POEM)"),
             ("india-uae-tax-treaty-dtaa.html", "India-UAE tax treaty"),
             ("set-up-company-in-dubai-uae-from-india-odi-lrs-poem-corporate-tax-2026.html", "Setting up a Dubai company from India")],
    cta_h="Holding India investments through another country?", cta_b=C,
    keywords="gaar india, india gaar rules, gaar india tax, gaar panel india, gaar company india, impermissible avoidance arrangement, rule 10u 3 crore, gaar grandfathering 2017, tiger global supreme court, india gaar tiger global, treaty benefit substance over form",
    desc="GAAR in India: impermissible avoidance arrangements under Chapter X-A, INR 3 crore tax-benefit threshold, grandfathering of pre-April 2017 investments, Approving Panel, treaty denial, and the Supreme Court's 15 January 2026 Tiger Global ruling on Mauritius conduits and substance over form.",
    howto={"name": "How to test a holding structure for GAAR and treaty risk", "description": "Dates, threshold, substance, documents.", "steps": [
        {"name": "Check dates", "text": "Investments made before 1 April 2017 are grandfathered from GAAR."},
        {"name": "Check the threshold", "text": "Tax benefit to all parties above INR 3 crore in the year?"},
        {"name": "Test substance", "text": "Decision-making, people, premises and commercial reasons per layer."},
        {"name": "Plan the exit", "text": "Treaty eligibility after Tiger Global, advance rulings, POEM and PE."}]})]

for p in PAGES:
    html = page(slug=p["slug"], title=p["title"], description=p["desc"], keywords=p["keywords"], hero_kicker=p["kicker"],
                hero_title_html=f'{p["title"]}, <em>{p["em"]}</em>', hero_lead=p["lead"], sections=p["sections"], faqs=p["faqs"],
                related=[(h, "Related", t) for h, t in p["related"]], cta_headline=p["cta_h"], cta_body=p["cta_b"], howto=p["howto"])
    write_page(p["slug"], html)
print("Batch MS complete")
