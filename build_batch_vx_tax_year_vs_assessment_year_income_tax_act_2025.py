# -*- coding: utf-8 -*-
"""Batch VX (1 Dec 2026): Tax year vs previous year vs assessment year under the Income-tax Act, 2025. Verified from 2+ sources: the 2025 Act
in force from 1 April 2026 replaces 'previous year' and 'assessment year' with a single 'tax year' (Taxscan; Taxmann; TaxGuru; Business
Today; Free Press Journal; Income Tax Department salient features PDF); tax year is the 12 months from 1 April to 31 March (Taxmann;
Taxscan); income of FY 2025-26 is still assessed under the 1961 Act as assessment year 2026-27 and the 2025 Act governs income from tax
year 2026-27 (Taxscan; TaxGuru; Business Today); '2026-27' can mean AY 2026-27 under the old Act or tax year 2026-27 under the new Act -
deadlines differ (TaxGuru commentary); a newly set-up business or new source of income has a first tax year starting on the date it
begins and ending on 31 March, as reported by commentators (Taxmann; TaxGuru) - stated as reported. Site pages: 2025 Act hub, section
mapping, form map, interest 423-425, revised return window. No fees."""
import advisory_lib as A
from advisory_lib import ul, table, call_box, sources
from build_lib import page, write_page

A.UPDATED = "Last updated: 1 December 2026."
SLUG = "tax-year-vs-assessment-year-vs-previous-year-income-tax-act-2025-meaning-tax-year-2026-27-vs-ay-2026-27-which-act-applies-itr"

P = {
    "hub": "income-tax-act-2025-guides-hub-what-changed-old-vs-new-sections-tds-393-itr-u-263-faceless-273-appeals-356-357-362-interest-423-2026.html",
    "map": "income-tax-act-2025-section-mapping-old-vs-new-54-is-82-80c-is-123-nri.html",
    "forms": "old-vs-new-income-tax-form-numbers-2026-15ca-145-15cb-146-10f-41.html",
    "int": "interest-income-tax-act-2025-section-423-old-234a-section-424-old-234b-section-425-old-234c-late-return-advance-tax-2026.html",
    "rev": "revised-itr-section-139-5-deadline-31-december-2026-india.html",
    "ch26": "budget-2026-finance-act-2026-income-tax-rules-2026-what-changed-for-individuals-slabs-unchanged-new-act-buyback-dividend-perquisites-pan-hub.html",
    "itru": "updated-return-itr-u-income-tax-act-2025-section-263-6-replaces-139-8a-additional-tax-section-267-after-reassessment-notice-2026.html",
}
def L(k, t):
    return f'<a href="{P[k]}">{t}</a>'

C = ("WhatsApp +91 78018 87130 or email info@bharatquantumprospera.com with the notice, return or document that mentions a year, and your "
     "question about which year or Act applies. Or book a call directly.")
PAGES = [dict(
    slug=SLUG,
    title="Tax Year vs Assessment Year vs Previous Year (2026): What Tax Year Means Under the Income-tax Act 2025, Why '2026-27' Can Mean Two Different Years, and Which Act Applies to Your Return",
    em="'2026-27' now has two meanings - check which Act a document is talking about.",
    kicker="/ Taxpayers, finance teams, NRIs and foreign companies &middot; Income-tax Act 2025 &middot; Updated 2026-12-01",
    lead=("<strong>From 1 April 2026 the Income-tax Act, 2025 replaced 'previous year' and 'assessment year' with a single 'tax year' - the 12 months from 1 April to 31 March in which income is earned. "
          "Income of financial year 2025-26 is still taxed under the 1961 Act and returned as assessment year 2026-27, while income earned from 1 April 2026 falls in tax year 2026-27 under the new Act. "
          "So '2026-27' on a notice, return or engagement letter can mean two different years with different deadlines; commentators also note that a business set up mid-year has a first tax year running from its start date to 31 March.</strong>"),
    sections=[
        ("/ The terms at a glance", "Old and new vocabulary.",
         table(["Term", "Meaning"], [
             ["Previous year (1961 Act)", "Year in which income was earned"],
             ["Assessment year (1961 Act)", "The following year, in which that income was assessed"],
             ["Tax year (2025 Act)", "Single 12-month period, 1 April to 31 March, replacing both"],
             ["FY 2025-26 income", "1961 Act - assessment year 2026-27"],
             ["Income from 1 April 2026", "2025 Act - tax year 2026-27"],
             ["New business or new income source", "First tax year from the start date to 31 March, as reported"],
             ["Financial year", "Term continues to be used"]])
         + ul("<strong>New section numbers:</strong> see the " + L("map", "old vs new section map") + " and the " + L("hub", "2025 Act guides hub") + ".",
              "<strong>New form numbers:</strong> see the " + L("forms", "form number map") + ".",
              "<strong>Everything else that changed:</strong> see " + L("ch26", "what changed in 2026") + ".")),
        ("/ How to read a year correctly", "Practical points.",
         ul("<strong>Check the Act:</strong> a 2026 notice about income of 2025-26 is under the 1961 Act, even if issued after 1 April 2026.",
            "<strong>Check the label:</strong> 'AY 2026-27' means income of 2025-26; 'tax year 2026-27' means income of 2026-27.",
            "<strong>Deadlines differ:</strong> revisions, belated returns and interest follow the Act for that year - see " + L("rev", "revised return window") + " and " + L("int", "interest sections") + ".",
            "<strong>Updated returns:</strong> the window counts from the end of the relevant year - see " + L("itru", "ITR-U under the 2025 Act") + ".",
            "<strong>Engagement letters and agreements:</strong> write both the financial year and the Act to avoid confusion.",
            "<strong>Foreign companies and NRIs:</strong> align treaty forms and TRCs to the correct Indian year.")
         + call_box("tax year questions", ["Which Act and year applies",
                                           "Return filing for 2025-26 and 2026-27",
                                           "Notice review",
                                           "Transition planning",
                                           "Documentation and engagement letters"],
                    "The notice or document, return details, your question.")
         + sources("Income-tax Act, 2025 (tax year); Income-tax Act, 1961; Income Tax Department salient features of the new Act; Taxscan, Taxmann, TaxGuru, Business Today, Free Press Journal.")),
    ],
    faqs=[("What is tax year under the Income-tax Act 2025?", "The 12-month period from 1 April to 31 March in which income is earned; it replaces previous year and assessment year from 1 April 2026."),
          ("Is assessment year 2026-27 the same as tax year 2026-27?", "No. AY 2026-27 is for income of 2025-26 under the 1961 Act; tax year 2026-27 is for income of 2026-27 under the 2025 Act."),
          ("Which Act applies to my return for FY 2025-26?", "The Income-tax Act, 1961 - it is filed as assessment year 2026-27."),
          ("When does the new Act apply to my income?", "From income earned on or after 1 April 2026, in tax year 2026-27."),
          ("What is the first tax year of a new business?", "Commentators note it runs from the date the business is set up to 31 March."),
          ("What should I send to start?", "WhatsApp +91 78018 87130 or email info@bharatquantumprospera.com with the notice or document that mentions the year. Or book a call directly.")],
    related=[(P["hub"], "Income-tax Act 2025 guides hub"),
             (P["map"], "Old vs new section map"),
             (P["forms"], "Old vs new form numbers"),
             (P["ch26"], "What changed in 2026")],
    cta_h="Not sure which year or Act a notice is about?", cta_b=C,
    keywords="tax year meaning income tax act 2025, tax year vs assessment year, previous year assessment year replaced, tax year 2026-27 vs ay 2026-27, which act applies fy 2025-26 return, new income tax act tax year, first tax year new business, assessment year abolished, tax year definition india, income tax act 2025 terminology",
    desc="Tax year vs assessment year vs previous year: the Income-tax Act 2025 replaced both with a single tax year (1 April to 31 March) from 1 April 2026; FY 2025-26 income stays under the 1961 Act as AY 2026-27; income from 1 April 2026 is tax year 2026-27 under the 2025 Act; '2026-27' can mean two years.",
    howto={"name": "How to tell which year and Act apply", "description": "Read, match, check, file.", "steps": [
        {"name": "Read", "text": "Look for AY or tax year on the document."},
        {"name": "Match", "text": "Map it to the year the income was earned."},
        {"name": "Check", "text": "Identify the Act and its deadlines for that year."},
        {"name": "File", "text": "Use the right form and section numbers for that Act."}]})]

for p in PAGES:
    html = page(slug=p["slug"], title=p["title"], description=p["desc"], keywords=p["keywords"], hero_kicker=p["kicker"],
                hero_title_html=f'{p["title"]}, <em>{p["em"]}</em>', hero_lead=p["lead"], sections=p["sections"], faqs=p["faqs"],
                related=[(h, "Related", t) for h, t in p["related"]], cta_headline=p["cta_h"], cta_body=p["cta_b"], howto=p["howto"])
    write_page(p["slug"], html)
print("Batch VX complete")
