# -*- coding: utf-8 -*-
"""Batch TD (1 Dec 2026): Interest under the Income-tax Act, 2025 for late return, advance tax default and deferment. Verified: section 423
= old 234A, simple interest at 1% a month on unpaid tax from the due date of the return to the date of filing (or completion of assessment
where no return is filed) (Income Tax Department section 423 page and FAQs on interest under sections 423-426, which state 234A corresponds
to 423; CAclubindia act text; aaptaxlaw; eztax). Section 424 = old 234B (1% a month from 1 April where advance tax paid is below 90% of assessed
tax) and section 425 = old 234C (deferment, 1% a month on shortfalls) - as already stated on the site's advance tax pages built from 2+ sources,
and in the Department FAQ title covering sections 423-426. Late-filing fee placed in section 428 per one source - attributed as reported,
amount not stated. Section 426 not described (not verified). Act in force from 1 April 2026. No fees; no new section numbers."""
import advisory_lib as A
from advisory_lib import ul, table, call_box, sources
from build_lib import page, write_page

A.UPDATED = "Last updated: 1 December 2026."
SLUG = "interest-income-tax-act-2025-section-423-old-234a-section-424-old-234b-section-425-old-234c-late-return-advance-tax-2026"

P = {
    "q3": "advance-tax-q3-december-15-shortfall-234c-interest-urgent-india.html",
    "calc": "advance-tax-calculator-fy-2026-27-15-december-instalment.html",
    "bel": "belated-itr-late-fee-interest-calculator-234f-234a-2026.html",
    "map": "income-tax-act-2025-section-mapping-old-vs-new-54-is-82-80c-is-123-nri.html",
}
def L(k, t):
    return f'<a href="{P[k]}">{t}</a>'

C = ("WhatsApp +91 78018 87130 or email info@bharatquantumprospera.com with the tax year, your income estimate, advance tax paid with dates, "
     "and the return filing date or any demand. Or book a call directly.")
PAGES = [dict(
    slug=SLUG,
    title="Interest under the Income-tax Act 2025: Section 423 (old 234A) for Late Returns, Section 424 (old 234B) and Section 425 (old 234C) for Advance Tax",
    em="three interest charges, new numbers - the same 1% a month.",
    kicker="/ Individuals, NRIs, businesses and companies paying tax late &middot; Income tax &middot; Updated 2026-12-01",
    lead=("<strong>From 1 April 2026, the familiar interest charges carry new section numbers under the Income-tax Act, 2025: section 423 replaces 234A (late return), section 424 replaces 234B (advance tax default) and section 425 replaces 234C (deferment of instalments). "
          "Section 423 charges simple interest at 1% a month on unpaid tax from the due date of the return until it is filed. "
          "Interest is mandatory and adds up quickly - paying tax early is the only way to stop it.</strong>"),
    sections=[
        ("/ Interest at a glance", "Old and new.",
         table(["Charge", "2025 Act", "Old Act", "How it works (as reported)"], [
             ["Late return", "Section 423", "234A", "1% a month on unpaid tax, from the return due date to filing (or assessment if no return)"],
             ["Advance tax default", "Section 424", "234B", "1% a month from 1 April where advance tax paid is below 90% of assessed tax - see " + L("q3", "shortfall guide")],
             ["Deferment of instalments", "Section 425", "234C", "1% a month on instalment shortfalls - see " + L("calc", "advance tax calculator")]])
         + ul("<strong>Late-filing fee:</strong> separate from interest - reported to sit in section 428 of the 2025 Act; see the " + L("bel", "late fee and interest calculator") + " for the current position.",
              "<strong>Older years:</strong> interest for years under the 1961 Act continues to be charged under sections 234A, 234B and 234C.",
              "<strong>Section mapping:</strong> use the " + L("map", "old vs new section guide") + " for other provisions.")),
        ("/ Cutting interest", "What actually helps.",
         ul("<strong>Pay before filing:</strong> section 423 interest runs only on tax still unpaid - pay self-assessment tax early.",
            "<strong>Keep instalments on time:</strong> missed instalments trigger section 425 interest.",
            "<strong>Reach 90% by 31 March:</strong> otherwise section 424 interest runs from 1 April.",
            "<strong>Check the computation:</strong> intimations sometimes over-charge - verify against your challans.",
            "<strong>Capital gains and windfalls:</strong> advance tax relief for unforeseen income applies only if you pay in the next instalment.",
            "<strong>Disagree with a demand?</strong> Seek rectification or appeal.")
         + call_box("income tax interest", ["Interest computation check",
                                            "Advance tax planning",
                                            "Self-assessment tax",
                                            "Rectification of excess interest",
                                            "Demand management"],
                    "Year, income estimate, challans, filing date, demand.")
         + sources("Income-tax Act, 2025 sections 423, 424 and 425; Income-tax Act, 1961 sections 234A, 234B and 234C; Income Tax Department section pages and FAQs on interest under sections 423 to 426; CAclubindia, aaptaxlaw, eztax; site advance tax and late fee pages.")),
    ],
    faqs=[("What is the new section for 234A interest?", "Section 423 of the Income-tax Act, 2025."),
          ("How is section 423 interest calculated?", "Simple interest at 1% a month on unpaid tax, from the due date of the return until it is filed."),
          ("Which section replaces 234B?", "Section 424 - interest where advance tax paid is below 90% of assessed tax."),
          ("Which section replaces 234C?", "Section 425 - interest for deferment of advance tax instalments."),
          ("Is the late-filing fee the same as interest?", "No. The fee is separate; it is reported to sit in section 428 of the 2025 Act."),
          ("What should I send to start?", "WhatsApp +91 78018 87130 or email info@bharatquantumprospera.com with the year, challans and filing date. Or book a call directly.")],
    related=[(P["bel"], "Late fee and interest calculator"),
             (P["q3"], "Advance tax shortfall interest"),
             (P["calc"], "Advance tax calculator"),
             (P["map"], "Income-tax Act 2025 section mapping")],
    cta_h="Worried about interest on your tax?", cta_b=C,
    keywords="section 423 income tax act 2025, 234a new section, section 424 234b, section 425 234c, interest late itr 2025 act, interest advance tax default new act, 1 percent per month interest income tax, section 428 late fee, interest under income tax act 2025, 234a 234b 234c new sections",
    desc="Interest under the Income-tax Act 2025: section 423 (old 234A) - 1% a month on unpaid tax for late returns; section 424 (old 234B) - advance tax below 90%; section 425 (old 234C) - deferment of instalments; late-filing fee separate (reported section 428).",
    howto={"name": "How to reduce income tax interest under the 2025 Act", "description": "Pay early, check, correct.", "steps": [
        {"name": "Pay instalments", "text": "On time to avoid section 425 interest."},
        {"name": "Reach 90%", "text": "By 31 March to avoid section 424 interest."},
        {"name": "Pay before filing", "text": "Self-assessment tax stops section 423 interest."},
        {"name": "Check intimations", "text": "Rectify any excess interest charged."}]})]

for p in PAGES:
    html = page(slug=p["slug"], title=p["title"], description=p["desc"], keywords=p["keywords"], hero_kicker=p["kicker"],
                hero_title_html=f'{p["title"]}, <em>{p["em"]}</em>', hero_lead=p["lead"], sections=p["sections"], faqs=p["faqs"],
                related=[(h, "Related", t) for h, t in p["related"]], cta_headline=p["cta_h"], cta_body=p["cta_b"], howto=p["howto"])
    write_page(p["slug"], html)
print("Batch TD complete")
