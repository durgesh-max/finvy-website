# -*- coding: utf-8 -*-
"""Batch MR (29 Nov 2026): Place of Effective Management (POEM) in India - when a foreign company becomes tax-resident in India
because it is effectively managed from India, the CBDT guidelines (active business outside India test, board meetings
presumption, decision-maker analysis), the INR 50 crore turnover carve-out, and what Indian founders of Dubai, Singapore, US and
other companies should do.
Demand: sweep ac283 (29 Nov 2026), all 7 markets: 'place of effective management meaning' (coverage 0.25), 'place of effective
management india' (0.33), 'place of effective management income tax india' (0.40). No dedicated page (mentioned on the Dubai
setup and DTAA pages). Indian-resident founders of foreign companies need structuring advice. User steer 19 Nov / 26 Nov 2026.
Facts (verified by web search 29 Nov 2026 - Nishith Desai Associates, RSM India newsflashes, BCAJ, SS Rana, TaxGuru, Bar & Bench
summaries of CBDT Circulars 6/2017 and 8/2017): a company incorporated outside India is resident in India for a year if its place
of effective management in that year is in India (section 6(3) of the Income-tax Act, 1961, from AY 2017-18); POEM means the place
where key management and commercial decisions necessary for the conduct of the business as a whole are, in substance, made;
Circular 6/2017 (24 January 2017): a company is engaged in active business outside India (ABOI) if passive income is not more than
50% of total income and less than 50% of its total assets, employees (situated in or resident in India) and payroll expenditure
are in India, averaged over the year and two prior years; for an ABOI company POEM is presumed outside India if the majority of
board meetings are held outside India; for others the persons who actually make the key decisions and where they make them are
examined; Circular 8/2017 (23 February 2017): the POEM provisions do not apply to companies with turnover or gross receipts of
INR 50 crore or less in a financial year. Consequence: a company resident in India is taxed in India on its global income. The
concept continues in the Income-tax Act, 2025. No tax rates, no fees, no portal menu paths. advisory_lib.contact() is not used."""
import advisory_lib as A
from advisory_lib import ul, table, call_box, sources
from build_lib import page, write_page

A.UPDATED = "Last updated: 29 November 2026."
SLUG = "place-of-effective-management-poem-india-foreign-company-tax-residency-aboi-test-50-crore-indian-founder-2026"

C = ("WhatsApp +91 78018 87130 or email info@bharatquantumprospera.com with the foreign company's country, turnover, where "
     "its directors live and where board meetings are held, where its employees and assets are, its income mix, and who "
     "makes the key decisions day to day. Or book a call directly.")
PAGES = [dict(
    slug=SLUG,
    title="Place of Effective Management (POEM) in India (2026): When a Foreign Company Becomes Tax-Resident in India, the ABOI Test, Board Meetings and the INR 50 Crore Threshold",
    em="where the decisions are made, the tax follows.",
    kicker="/ Indian-resident founders and directors of Dubai, Singapore, US and other foreign companies &middot; Corporate tax residency &middot; Updated 2026-11-29",
    lead=("<strong>A company incorporated abroad becomes tax-resident in India for a year if its place of effective management (POEM) is in India - the place where its key management and commercial decisions are, in substance, made. "
          "If that happens, India taxes the company on its global income. "
          "The CBDT guidelines treat companies with an active business outside India differently, and the POEM rules do not apply to companies with turnover of INR 50 crore or less in the year.</strong>"),
    sections=[
        ("/ How POEM is decided", "CBDT Circulars 6/2017 and 8/2017.",
         table(["Point", "Position"], [
             ["Rule", "Foreign company is resident in India if its POEM in the year is in India (from AY 2017-18)"],
             ["POEM", "Where key management and commercial decisions for the business as a whole are, in substance, made"],
             ["Small companies", "Not applicable where turnover or gross receipts are INR 50 crore or less in the financial year"],
             ["Active business outside India (ABOI)", "Passive income not more than 50% of total income, and less than 50% of assets, employees and payroll in India (three-year average)"],
             ["ABOI company", "POEM presumed outside India if the majority of board meetings are held outside India"],
             ["Other companies", "Who actually makes the key decisions, and where, is examined"]])
         + ul("<strong>Consequence:</strong> a foreign company resident in India is taxed in India on its global income, with treaty relief and foreign tax credits to be worked out.",
              "<strong>New Act:</strong> the concept continues in the Income-tax Act, 2025.")),
        ("/ What Indian founders should check", "Substance, not just paperwork.",
         ul("<strong>Turnover:</strong> below the INR 50 crore threshold the POEM rules do not apply, but other risks - permanent establishment, GAAR and FEMA - still do.",
            "<strong>Board and decisions:</strong> hold board meetings outside India with directors who genuinely decide; emails and approvals from India can count as decisions made in India.",
            "<strong>Substance abroad:</strong> real management, staff and premises in the company's country support the position.",
            "<strong>Founder's own tax:</strong> salary, dividends and the ODI reporting for the founder's investment are separate questions.",
            "<strong>Treaty tie-breakers:</strong> where both countries treat the company as resident, the tax treaty and the MLI decide which country gets taxing rights.")
         + call_box("POEM and foreign company structuring", ["POEM risk review for your foreign company",
                                                             "Board governance and decision mapping",
                                                             "ODI, LRS and FEMA for the founder",
                                                             "Treaty residence and foreign tax credit",
                                                             "PE and GAAR review alongside POEM"],
                    "Country, turnover, directors and meetings, employees and assets, income mix, decision-makers.")
         + sources("Income-tax Act, 1961 (section 6(3)) and the corresponding provisions of the Income-tax Act, 2025; CBDT Circulars 6/2017 (24 January 2017) and 8/2017 (23 February 2017); site Dubai company setup, Singapore holding and GAAR, and India-UAE DTAA pages.")),
    ],
    faqs=[("What is place of effective management (POEM)?", "The place where the key management and commercial decisions necessary for running a company's business as a whole are, in substance, made. If a foreign company's POEM in a year is in India, it is tax-resident in India for that year."),
          ("When does a foreign company become tax-resident in India?", "When its place of effective management in the year is in India. The rules apply from AY 2017-18, but not to companies with turnover or gross receipts of INR 50 crore or less in the financial year."),
          ("What is the active business outside India (ABOI) test?", "A company passes it if its passive income is not more than 50% of total income and less than 50% of its assets, employees and payroll are in India, averaged over three years. For such a company, POEM is presumed outside India if most board meetings are held outside India."),
          ("I live in India and own a Dubai company. Is it taxed in India?", "If its turnover is above INR 50 crore and its key decisions are in substance made in India, it can be treated as resident in India under POEM and taxed on its global income. Below that threshold POEM does not apply, but permanent establishment, GAAR and FEMA still need checking."),
          ("What happens if a foreign company is resident in India?", "India taxes it on its global income, and treaty relief and foreign tax credits have to be worked out. Where both countries treat it as resident, the tax treaty decides."),
          ("What should I send to start?", "WhatsApp +91 78018 87130 or email info@bharatquantumprospera.com with the company's country, turnover, directors and meetings, employees and assets, income mix and decision-makers. Or book a call directly.")],
    related=[("set-up-company-in-dubai-uae-from-india-odi-lrs-poem-corporate-tax-2026.html", "Setting up a Dubai company from India"),
             ("singapore-holding-indian-stepdown-gaar-substance-test-ca.html", "Singapore holding, GAAR and substance"),
             ("india-uae-tax-treaty-dtaa.html", "India-UAE tax treaty"),
             ("foreign-company-remote-employee-india-pe-risk-eor-contractor-subsidiary-2026.html", "PE risk from employees in India")],
    cta_h="Running a foreign company from India?", cta_b=C,
    keywords="place of effective management, poem india, place of effective management meaning, place of effective management income tax india, foreign company tax residency india, aboi test, poem 50 crore, poem guidelines circular 6/2017, dubai company indian founder tax",
    desc="Place of effective management (POEM) in India: a foreign company is tax-resident in India if key decisions are in substance made in India; ABOI test and board meetings presumption (Circular 6/2017), not applicable at turnover of INR 50 crore or less (Circular 8/2017), and what Indian founders should check.",
    howto={"name": "How to check POEM risk for a foreign company", "description": "Threshold, test, decisions, substance.", "steps": [
        {"name": "Check turnover", "text": "INR 50 crore or less in the year - POEM does not apply."},
        {"name": "Run the ABOI test", "text": "Passive income, assets, employees and payroll in India (three-year average)."},
        {"name": "Map decisions", "text": "Who decides, where board meetings are held, where approvals come from."},
        {"name": "Fix substance", "text": "Board, management and staff abroad; review PE, GAAR and FEMA too."}]})]

for p in PAGES:
    html = page(slug=p["slug"], title=p["title"], description=p["desc"], keywords=p["keywords"], hero_kicker=p["kicker"],
                hero_title_html=f'{p["title"]}, <em>{p["em"]}</em>', hero_lead=p["lead"], sections=p["sections"], faqs=p["faqs"],
                related=[(h, "Related", t) for h, t in p["related"]], cta_headline=p["cta_h"], cta_body=p["cta_b"], howto=p["howto"])
    write_page(p["slug"], html)
print("Batch MR complete")
