# -*- coding: utf-8 -*-
"""Batch NJ (29 Nov 2026): The Multilateral Instrument (MLI) and the principal purpose test (PPT) in India's tax treaties -
what the MLI changed, when it applies, how the PPT works, CBDT Circular 01/2025 (21 January 2025) guidance (prospective
application from the date the MLI provision takes effect, grandfathering clauses outside the PPT), and what foreign investors,
holding companies and Indian payers should document - with links to GAAR / Tiger Global, PE, FTS and TRC pages.
Demand: sweep ac296 (29 Nov 2026), all 7 markets: 'principal purpose test mli article' (coverage 0.20), 'mli principal purpose
test' (0.25). No MLI or PPT page on the site. Foreign investors and groups using treaty benefits after the Tiger Global ruling need
treaty-eligibility reviews. User steer 19 Nov / 26 Nov 2026.
Facts (verified by web search 29 Nov 2026 - EY, AZB Partners, Taxmann, BDO, KPMG, PwC Mauritius, Alvarez & Marsal and Nishith
Desai notes on CBDT Circular No. 01/2025): CBDT Circular 01/2025 was issued on 21 January 2025; where the PPT is added through
the MLI it applies from the date of entry into effect of the relevant MLI provision for that treaty (prospective); grandfathering
clauses in India's treaties - such as for Mauritius shares acquired before 1 April 2017, and the corresponding Singapore and
Cyprus provisions - are outside the PPT; the MLI entered into force for India on 1 October 2019, while the date it has effect for
each treaty depends on the partner's ratification and is checked through the OECD MLI database; the 2024 India-Mauritius protocol
was not yet notified when the circular was issued. The PPT itself (article 7 of the MLI) denies a treaty benefit where obtaining it
was one of the principal purposes of an arrangement, unless granting it is in line with the object and purpose of the treaty
provision - stated generally. No case names beyond the GAAR page link, no fees, no portal menu paths. advisory_lib.contact() is
not used."""
import advisory_lib as A
from advisory_lib import ul, table, call_box, sources
from build_lib import page, write_page

A.UPDATED = "Last updated: 29 November 2026."
SLUG = "mli-principal-purpose-test-india-tax-treaty-ppt-cbdt-circular-1-2025-grandfathering-mauritius-singapore-treaty-benefits-2026"

C = ("WhatsApp +91 78018 87130 or email info@bharatquantumprospera.com with the structure chart, the treaty you rely on and the "
     "income involved (dividends, interest, royalty, fees for technical services or capital gains), when each investment was "
     "made, the substance in the treaty country (people, office, decisions), and the tax residency certificate and Form 10F "
     "position. Or book a call directly.")
PAGES = [dict(
    slug=SLUG,
    title="MLI and the Principal Purpose Test (PPT) in India (2026): How the Multilateral Instrument Changed Tax Treaties, CBDT Circular 01/2025 Guidance, Grandfathering for Mauritius and Singapore, and Treaty Benefit Reviews",
    em="a treaty benefit needs a real business reason.",
    kicker="/ Foreign investors, holding companies and Indian payers relying on tax treaties &middot; Treaty anti-abuse rules &middot; Updated 2026-11-29",
    lead=("<strong>The OECD Multilateral Instrument (MLI) added anti-abuse rules to many of India's tax treaties, the most important being the principal purpose test (PPT): a treaty benefit can be denied if obtaining it was one of the principal purposes of an arrangement, unless granting it fits the object and purpose of the treaty provision. "
          "The MLI entered into force for India on 1 October 2019, with effect for each treaty depending on the partner's ratification. "
          "CBDT Circular 01/2025 (21 January 2025) says the PPT applies prospectively from the date the MLI provision takes effect, and that grandfathering clauses - such as for Mauritius shares acquired before 1 April 2017 - are outside it.</strong>"),
    sections=[
        ("/ What the MLI and PPT mean for treaty benefits", "MLI article 7 and CBDT Circular 01/2025.",
         table(["Point", "Position"], [
             ["What the MLI does", "Modifies existing tax treaties without renegotiating each one; India adopted the PPT as a minimum standard"],
             ["Principal purpose test", "Benefit denied if obtaining it was one of the principal purposes of an arrangement, unless consistent with the object and purpose of the provision"],
             ["Entry into force for India", "1 October 2019; effect for each treaty depends on the partner's ratification (check the OECD MLI database)"],
             ["CBDT Circular 01/2025", "Issued 21 January 2025; PPT applies prospectively from the date the relevant MLI provision takes effect"],
             ["Grandfathering", "Grandfathering clauses (for example Mauritius shares acquired before 1 April 2017, and corresponding Singapore and Cyprus provisions) are outside the PPT"],
             ["Mauritius 2024 protocol", "Not yet notified when the circular was issued - check current status"]])
         + ul("<strong>Other MLI changes:</strong> depending on the treaty, the MLI also changed rules on permanent establishments (including dependent agents and specific activity exemptions) and dual-resident entities.",
              "<strong>Works with GAAR:</strong> the PPT sits alongside India's domestic GAAR and the substance-over-form approach seen in the Supreme Court's Tiger Global ruling.")),
        ("/ Preparing a defensible treaty claim", "Substance, documents and payer checks.",
         ul("<strong>Commercial reasons:</strong> document why each entity exists in the treaty country - operations, management, financing or regional role - beyond the tax benefit.",
            "<strong>Substance:</strong> people, premises, board decisions and bank accounts in the treaty country support the claim; a tax residency certificate alone may not be enough.",
            "<strong>Timing:</strong> identify when each investment was made and when the MLI took effect for that treaty, since grandfathering and prospective application depend on dates.",
            "<strong>Indian payers:</strong> before applying a treaty rate on payments to non-residents, collect the TRC, Form 10F and a no-PE declaration where relevant, and consider whether the PPT could apply.",
            "<strong>Fees and royalties:</strong> treaties with a 'make available' clause can narrow fees for technical services - but the PPT can still apply to arrangements set up mainly to access such clauses.",
            "<strong>Review existing structures:</strong> holding companies in Mauritius, Singapore, the Netherlands or the UAE should be reviewed for PPT, GAAR and substance before an exit or large payment.")
         + call_box("treaty eligibility and PPT reviews", ["MLI coverage check for your treaty",
                                                           "PPT and substance review of holding structures",
                                                           "Grandfathering and timing analysis",
                                                           "TRC, Form 10F and no-PE documentation",
                                                           "Withholding positions for Indian payers"],
                    "Structure, treaty and income type, investment dates, substance, TRC and Form 10F position.")
         + sources("OECD Multilateral Convention to Implement Tax Treaty Related Measures (MLI), article 7; CBDT Circular No. 01/2025 dated 21 January 2025 as summarised by EY, AZB Partners, Taxmann, BDO, KPMG and PwC; Income-tax Act provisions on treaty relief and GAAR, and the corresponding provisions of the Income-tax Act, 2025; site GAAR / Tiger Global, permanent establishment, FTS and TRC pages.")),
    ],
    faqs=[("What is the principal purpose test in tax treaties?", "An anti-abuse rule, added to many treaties through the MLI, that denies a treaty benefit if obtaining it was one of the principal purposes of an arrangement or transaction, unless granting the benefit is in line with the object and purpose of the relevant treaty provision."),
          ("When did the MLI start applying in India?", "The MLI entered into force for India on 1 October 2019. The date from which it has effect for a particular treaty depends on when the treaty partner ratified it and on the type of tax, so each treaty must be checked."),
          ("What did CBDT Circular 01/2025 say about the PPT?", "Issued on 21 January 2025, it says the PPT added through the MLI applies prospectively from the date the relevant MLI provision takes effect for that treaty, and that grandfathering clauses - such as for Mauritius shares acquired before 1 April 2017 - are outside the PPT."),
          ("Does the PPT apply to the India-Mauritius treaty?", "Grandfathered investments, such as shares acquired before 1 April 2017, are outside the PPT under the circular. The 2024 protocol adding the PPT to the Mauritius treaty had not been notified when the circular was issued, so check its current status for later arrangements."),
          ("Is a tax residency certificate enough to claim treaty benefits?", "Not on its own. A TRC and Form 10F are required, but the PPT, GAAR and substance-over-form analysis look at whether the arrangement has genuine commercial reasons and substance in the treaty country."),
          ("What should I send to start?", "WhatsApp +91 78018 87130 or email info@bharatquantumprospera.com with the structure chart, the treaty and income type, investment dates, substance in the treaty country and the TRC / Form 10F position. Or book a call directly.")],
    related=[("gaar-india-rules-impermissible-avoidance-arrangement-3-crore-threshold-approving-panel-tiger-global-supreme-court-2026.html", "GAAR in India and the Tiger Global ruling"),
             ("permanent-establishment-india-meaning-types-risk-tax-foreign-company-2026.html", "Permanent establishment in India"),
             ("fees-for-technical-services-fts-taxability-india-make-available-treaty-withholding-2026.html", "Fees for technical services and make available"),
             ("no-pe-declaration-india-format-sample-foreign-vendor-trc-form-41-10f-what-indian-customers-ask-for-2026.html", "No-PE declaration, TRC and Form 10F")],
    cta_h="Relying on a tax treaty for India income?", cta_b=C,
    keywords="mli principal purpose test, principal purpose test mli article 7, ppt tax treaty india, multilateral instrument india, cbdt circular 1 2025 ppt, principal purpose test grandfathering mauritius, mli india effective date, treaty benefit denial india, trc not enough treaty benefit, tiger global treaty",
    desc="MLI and the principal purpose test (PPT) in India: treaty benefit denied where obtaining it is a principal purpose; MLI in force for India from 1 October 2019; CBDT Circular 01/2025 - prospective application and grandfathering (Mauritius pre-April 2017) outside PPT; substance and documentation.",
    howto={"name": "How to test a treaty claim under the PPT", "description": "Coverage, dates, purpose, substance.", "steps": [
        {"name": "Check MLI coverage", "text": "Is the treaty covered, and from when does the MLI have effect for it?"},
        {"name": "Check dates and grandfathering", "text": "When was the investment made, and is it grandfathered?"},
        {"name": "Test the purpose", "text": "Document the commercial reasons for the arrangement beyond the tax benefit."},
        {"name": "Show substance", "text": "People, premises, decisions, TRC, Form 10F and no-PE declarations."}]})]

for p in PAGES:
    html = page(slug=p["slug"], title=p["title"], description=p["desc"], keywords=p["keywords"], hero_kicker=p["kicker"],
                hero_title_html=f'{p["title"]}, <em>{p["em"]}</em>', hero_lead=p["lead"], sections=p["sections"], faqs=p["faqs"],
                related=[(h, "Related", t) for h, t in p["related"]], cta_headline=p["cta_h"], cta_body=p["cta_b"], howto=p["howto"])
    write_page(p["slug"], html)
print("Batch NJ complete")
