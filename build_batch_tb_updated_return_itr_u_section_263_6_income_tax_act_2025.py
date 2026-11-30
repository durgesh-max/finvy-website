# -*- coding: utf-8 -*-
"""Batch TB (1 Dec 2026): Updated return (ITR-U) under the Income-tax Act, 2025. Verified from 2+ sources: updated return provision old
section 139(8A) now section 263(6) of the 2025 Act (ClearTax, ebizfiling, Patron Accounting, Income Tax Department rule 165 page); additional
income-tax on updated return in section 267 (Income Tax Department section index, TaxTMI, aaptaxlaw, eztax); additional tax 25% / 50% / 60% /
70% of aggregate tax and interest by filing within 12 / 24 / 36 / 48 months from end of the relevant year, 48-month window from Finance Act
2025 (Income Tax Department pages, Taxmann, CAclubindia, Tribune, Business Today); Finance Bill / Act 2026 lets an updated return be filed after
a reassessment notice within the time in the notice, with a further 10% of aggregate tax and interest (Taxmann, AngelOne, TaxTMI, aaptaxlaw) -
stated as reported, effective-date reports differ (1 March vs 1 April 2026) - attributed. Loss-reduction change reported but scope conflicts -
not asserted. Notice section number for reassessment not stated (single source). No fees; no penalty amounts."""
import advisory_lib as A
from advisory_lib import ul, table, call_box, sources
from build_lib import page, write_page

A.UPDATED = "Last updated: 1 December 2026."
SLUG = "updated-return-itr-u-income-tax-act-2025-section-263-6-replaces-139-8a-additional-tax-section-267-after-reassessment-notice-2026"

C = ("WhatsApp +91 78018 87130 or email info@bharatquantumprospera.com with the year you want to update, the original return (if any), "
     "AIS / 26AS and any notice received. Or book a call directly.")
PAGES = [dict(
    slug=SLUG,
    title="Updated Return (ITR-U) under the Income-tax Act 2025: Section 263(6) Replaces 139(8A), Additional Tax under Section 267, and Filing After a Reassessment Notice",
    em="same 48-month window, new section numbers - and a new option after a notice.",
    kicker="/ Individuals, NRIs, businesses and companies correcting past returns &middot; Income tax &middot; Updated 2026-12-01",
    lead=("<strong>Under the Income-tax Act, 2025, the updated return moves from section 139(8A) of the 1961 Act to section 263(6), and the additional income-tax is charged under section 267. "
          "The structure carries over: an updated return can only add income or tax, it can be filed within 48 months from the end of the relevant year, and the additional tax is 25%, 50%, 60% or 70% of the tax and interest depending on when you file. "
          "As reported, the 2026 Finance law also allows an updated return after a reassessment notice, at a further 10%.</strong>"),
    sections=[
        ("/ ITR-U at a glance", "Old and new.",
         table(["Point", "Position (as reported)"], [
             ["New provision", "Section 263(6), Income-tax Act 2025"],
             ["Old provision", "Section 139(8A), Income-tax Act 1961"],
             ["Additional tax", "Section 267, Income-tax Act 2025"],
             ["Window", "48 months from the end of the relevant year"],
             ["Within 12 months", "25% of tax and interest"],
             ["12 to 24 months", "50%"],
             ["24 to 36 months", "60%"],
             ["36 to 48 months", "70%"],
             ["After a reassessment notice", "Further 10%, filed within the time in the notice (reported)"]])
         + ul("<strong>Upward only:</strong> an updated return is for disclosing more income or paying more tax - not for a larger refund or lower tax.",
              "<strong>Effective date:</strong> reports differ on whether the post-notice option applies from 1 March or 1 April 2026 - check before relying on it.",
              "<strong>Losses:</strong> a 2026 change on reducing carried-forward losses is reported, but its scope differs between sources - take advice for loss cases.",
              "<strong>Older years:</strong> confirm whether the year falls under the 1961 Act or the 2025 Act before filing.")),
        ("/ When ITR-U makes sense", "Fix it before the Department does.",
         ul("<strong>AIS mismatch:</strong> income in AIS missed in the return - interest, dividends, capital gains, rent.",
            "<strong>Foreign income or assets:</strong> missed foreign income - also check Schedule FA and black-money exposure.",
            "<strong>Nudge emails:</strong> a campaign email often signals that the year is flagged.",
            "<strong>Cost comparison:</strong> the additional tax rises each year - early correction costs less.",
            "<strong>After a notice:</strong> the reported post-notice route carries the extra 10% - get the notice reviewed first.",
            "<strong>Pay first:</strong> tax, interest and additional tax are paid before the updated return is filed.")
         + call_box("an updated return (ITR-U)", ["Eligibility check by year",
                                                  "Additional tax computation",
                                                  "AIS / 26AS reconciliation",
                                                  "Filing the updated return",
                                                  "Notice-stage advice"],
                    "Year, original return, AIS / 26AS, notices.")
         + sources("Income-tax Act, 2025 sections 263(6) and 267; Income-tax Act, 1961 section 139(8A); Finance Act 2025 (48-month window); Finance Bill / Act 2026 (post-reassessment updated return, as reported); Income Tax Department pages; ClearTax, Taxmann, TaxTMI, aaptaxlaw, eztax, CAclubindia, AngelOne, Patron Accounting, ebizfiling.")),
    ],
    faqs=[("Which section covers the updated return under the Income-tax Act 2025?", "Section 263(6), which replaces section 139(8A) of the 1961 Act; the additional tax is under section 267."),
          ("How long do I have to file an updated return?", "48 months from the end of the relevant year."),
          ("How much additional tax is payable on ITR-U?", "25%, 50%, 60% or 70% of the tax and interest, depending on whether you file within 12, 24, 36 or 48 months."),
          ("Can I file ITR-U after a reassessment notice?", "As reported, the 2026 Finance law allows it within the time in the notice, with a further 10% of tax and interest."),
          ("Can ITR-U reduce my tax or increase my refund?", "No. An updated return can only add income or tax."),
          ("What should I send to start?", "WhatsApp +91 78018 87130 or email info@bharatquantumprospera.com with the year, original return, AIS and any notice. Or book a call directly.")],
    related=[("itr-u-updated-return-48-months-section-139-8a-india.html", "ITR-U under section 139(8A)"),
             ("fast-ds-vs-revised-return-vs-updated-return-itr-u.html", "Revised vs updated return"),
             ("section-148-148a-reassessment-notice-response-india.html", "Reassessment notice response"),
             ("income-tax-notices-and-disputes-hub-india-2026-scrutiny-reassessment-148a-search-survey-rectification-revision-penalty-appeal-itat.html", "Income tax notices and disputes hub")],
    cta_h="Need to update a past return?", cta_b=C,
    keywords="updated return income tax act 2025, itr-u section 263(6), section 139(8a) new section, section 267 additional tax, itr-u 48 months, itr-u after reassessment notice, updated return additional 10 percent, itr-u 25 50 60 70 percent, itr u 2026, updated return new income tax act",
    desc="Updated return (ITR-U) under the Income-tax Act 2025: section 263(6) replaces 139(8A); additional tax under section 267 at 25% / 50% / 60% / 70% within 12 / 24 / 36 / 48 months; reported option after a reassessment notice at a further 10%; when to file.",
    howto={"name": "How to file an updated return under the 2025 Act", "description": "Check, compute, pay, file.", "steps": [
        {"name": "Check eligibility", "text": "Year, Act and any notice or proceedings."},
        {"name": "Compute", "text": "Tax, interest and additional tax by filing period."},
        {"name": "Pay", "text": "Pay all amounts before filing."},
        {"name": "File", "text": "Furnish the updated return with payment details."}]})]

for p in PAGES:
    html = page(slug=p["slug"], title=p["title"], description=p["desc"], keywords=p["keywords"], hero_kicker=p["kicker"],
                hero_title_html=f'{p["title"]}, <em>{p["em"]}</em>', hero_lead=p["lead"], sections=p["sections"], faqs=p["faqs"],
                related=[(h, "Related", t) for h, t in p["related"]], cta_headline=p["cta_h"], cta_body=p["cta_b"], howto=p["howto"])
    write_page(p["slug"], html)
print("Batch TB complete")
