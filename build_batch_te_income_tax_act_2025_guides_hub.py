# -*- coding: utf-8 -*-
"""Batch TE (1 Dec 2026): Income-tax Act 2025 guides hub - one page linking every site guide on the new Act, grouped by task. Facts repeated
only from site pages / slugs / titles (each built from 2+ sources): in force 1 April 2026; 54 = 82, 80C = 123, 115BAC = 202 (mapping page);
195 = 393(2) (NRI page); TDS sections 393 (rate chart), salary 392 = old 192 with Form 130 (salary page), Form 16A = Form 131; updated return
139(8A) = 263(6), additional tax 267 (builder tb); faceless assessment 144B = 273 (builder ta); rectification 154 = 287; penalty 270A = 439 / 440;
revision 263 / 264 = 377 / 378; first appeal 246 / 246A = 356 / 357 (builder tc); ITAT 253 = 362; interest 234A / B / C = 423 / 424 / 425
(builder td). No new facts; no fees; no amounts."""
import advisory_lib as A
from advisory_lib import ul, table, call_box, sources
from build_lib import page, write_page

A.UPDATED = "Last updated: 1 December 2026."
SLUG = "income-tax-act-2025-guides-hub-what-changed-old-vs-new-sections-tds-393-itr-u-263-faceless-273-appeals-356-357-362-interest-423-2026"

P = {
    "map": "income-tax-act-2025-section-mapping-old-vs-new-54-is-82-80c-is-123-nri.html",
    "nri": "income-tax-act-2025-section-195-now-393-what-changed-nri-foreign.html",
    "tds": "tds-rate-chart-fy-2026-27-section-393-income-tax-act-2025-old-sections-194c-194j-194i-thresholds.html",
    "sal": "tds-on-salary-section-392-old-192-rates-limit-calculation-form-130-2026-27.html",
    "f131": "form-16a-now-form-131-tds-certificate-2026-download-traces-due-dates-form-130-vs-131.html",
    "itru": "updated-return-itr-u-income-tax-act-2025-section-263-6-replaces-139-8a-additional-tax-section-267-after-reassessment-notice-2026.html",
    "int": "interest-income-tax-act-2025-section-423-old-234a-section-424-old-234b-section-425-old-234c-late-return-advance-tax-2026.html",
    "face": "faceless-assessment-income-tax-act-2025-section-273-replaces-144b-national-faceless-assessment-centre-hearing-reply-2026.html",
    "rect": "rectification-under-section-154-income-tax-now-section-287-time-limit-online-request-format-2026.html",
    "pen": "penalty-section-270a-under-reporting-50-misreporting-200-immunity-270aa-now-section-439-440-2026.html",
    "rev": "revision-notice-income-tax-section-377-old-263-section-378-old-264-erroneous-prejudicial-to-revenue-two-years-reply-itat-2026.html",
    "app": "first-appeal-income-tax-act-2025-joint-commissioner-appeals-section-356-commissioner-appeals-section-357-replaces-246-246a-form-99-2026.html",
    "itat": "itat-appeal-income-tax-act-2025-section-362-replaces-253-two-months-from-end-of-month-form-36-old-act-transition-2026.html",
    "hub": "income-tax-notices-and-disputes-hub-india-2026-scrutiny-reassessment-148a-search-survey-rectification-revision-penalty-appeal-itat.html",
}
def L(k, t):
    return f'<a href="{P[k]}">{t}</a>'

C = ("WhatsApp +91 78018 87130 or email info@bharatquantumprospera.com with the provision, notice or filing you are unsure about under the new "
     "Act, and the tax year it relates to. Or book a call directly.")
PAGES = [dict(
    slug=SLUG,
    title="Income-tax Act 2025 Guides Hub: What Changed, Old vs New Sections for TDS, Returns, ITR-U, Faceless Assessment, Penalty, Appeals and Interest",
    em="every new-Act guide in one place, grouped by what you need to do.",
    kicker="/ Individuals, NRIs, employers, businesses and companies &middot; Income-tax Act 2025 &middot; Updated 2026-12-01",
    lead=("<strong>The Income-tax Act, 2025 has been in force since 1 April 2026, and most familiar section numbers changed - 80C is now 123, 195 is now 393(2), 139(8A) is now 263(6) and 234A is now 423. "
          "Years before the change often stay under the 1961 Act. "
          "This hub groups every Bharat Quantum Prospera guide on the new Act by task, with the old and new section side by side.</strong>"),
    sections=[
        ("/ Old vs new, by task", "Find your provision.",
         table(["Task", "Old (1961 Act)", "New (2025 Act)", "Guide"], [
             ["Full section mapping", "54, 80C, 115BAC", "82, 123, 202", L("map", "Section mapping")],
             ["Payments to NRIs and foreign parties", "195", "393(2)", L("nri", "Section 195 now 393")],
             ["TDS rates and thresholds", "194C, 194J, 194I and others", "393", L("tds", "TDS rate chart")],
             ["TDS on salary", "192", "392, Form 130", L("sal", "TDS on salary")],
             ["Non-salary TDS certificate", "Form 16A", "Form 131", L("f131", "Form 131")],
             ["Updated return", "139(8A)", "263(6), tax under 267", L("itru", "ITR-U under the 2025 Act")],
             ["Interest", "234A, 234B, 234C", "423, 424, 425", L("int", "Interest guide")],
             ["Faceless assessment", "144B", "273", L("face", "Faceless assessment")],
             ["Rectification", "154", "287", L("rect", "Rectification")],
             ["Penalty for under-reporting", "270A", "439, 440", L("pen", "Penalty guide")],
             ["Revision", "263, 264", "377, 378", L("rev", "Revision notices")],
             ["First appeal", "246, 246A", "356, 357", L("app", "First appeal")],
             ["Tribunal appeal", "253", "362", L("itat", "ITAT appeal")]])
         + ul("<strong>Facing a notice?</strong> Use the " + L("hub", "income tax notices and disputes hub") + " for the stage-by-stage view.",
              "<strong>Which Act applies?</strong> Check the tax year - earlier years often continue under the 1961 Act.")),
        ("/ Using the new Act safely", "Habits that avoid errors.",
         ul("<strong>Quote the right Act:</strong> replies and forms should cite the Act that governs that year.",
            "<strong>Update templates:</strong> invoices, TDS workings and contracts that cite old sections.",
            "<strong>Check forms:</strong> several form numbers changed with the sections.",
            "<strong>Employers and deductors:</strong> TDS sections and certificates moved to 392 / 393 and Forms 130 / 131.",
            "<strong>NRIs:</strong> payments from India now cite section 393(2) rather than 195.",
            "<strong>When unsure:</strong> map the old section first, then read the new provision.")
         + call_box("the Income-tax Act 2025 transition", ["Old to new section mapping",
                                                          "TDS and payroll updates",
                                                          "Returns and ITR-U",
                                                          "Notices and appeals",
                                                          "NRI and foreign payments"],
                    "Provision, notice or filing, tax year.")
         + sources("Income-tax Act, 1961 and Income-tax Act, 2025 as summarised on the linked Bharat Quantum Prospera guides (each built from statute text, Department material or two or more sources).")),
    ],
    faqs=[("When did the Income-tax Act 2025 come into force?", "On 1 April 2026."),
          ("What is the new section for 80C?", "Section 123 of the Income-tax Act, 2025."),
          ("What replaced section 195?", "Section 393(2)."),
          ("What is the new section for the updated return?", "Section 263(6), with additional tax under section 267."),
          ("Do old section numbers still matter?", "Yes - earlier years often continue under the 1961 Act, so match the section to the tax year."),
          ("What should I send to start?", "WhatsApp +91 78018 87130 or email info@bharatquantumprospera.com with the provision or notice and tax year. Or book a call directly.")],
    related=[(P["map"], "Income-tax Act 2025 section mapping"),
             (P["hub"], "Income tax notices and disputes hub"),
             (P["tds"], "TDS rate chart under section 393"),
             (P["itru"], "ITR-U under the 2025 Act")],
    cta_h="Unsure how the new Act affects you?", cta_b=C,
    keywords="income tax act 2025 guide, new income tax act changes, old vs new sections income tax act 2025, income tax act 2025 hub, section 393 tds, section 263(6) itr-u, section 273 faceless, section 356 357 appeal, section 423 interest, income tax act 2025 what changed",
    desc="Income-tax Act 2025 guides hub: old vs new sections by task - 80C to 123, 195 to 393(2), TDS 393, salary 392 / Form 130, Form 131, ITR-U 263(6) / 267, interest 423-425, faceless 273, rectification 287, penalty 439 / 440, revision 377 / 378, appeals 356 / 357 / 362.",
    howto={"name": "How to work with the Income-tax Act 2025", "description": "Year, map, read, apply.", "steps": [
        {"name": "Check the year", "text": "Decide which Act governs the tax year."},
        {"name": "Map the section", "text": "Find the new section for the old one."},
        {"name": "Read the guide", "text": "Open the linked guide for that provision."},
        {"name": "Update documents", "text": "Templates, TDS workings and replies."}]})]

for p in PAGES:
    html = page(slug=p["slug"], title=p["title"], description=p["desc"], keywords=p["keywords"], hero_kicker=p["kicker"],
                hero_title_html=f'{p["title"]}, <em>{p["em"]}</em>', hero_lead=p["lead"], sections=p["sections"], faqs=p["faqs"],
                related=[(h, "Related", t) for h, t in p["related"]], cta_headline=p["cta_h"], cta_body=p["cta_b"], howto=p["howto"])
    write_page(p["slug"], html)
print("Batch TE complete")
