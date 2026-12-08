# -*- coding: utf-8 -*-
"""Batch ZA5 (8 Dec 2026): IRS Streamlined Filing Compliance Procedures for US citizens and green card holders in India - SFOP vs SDOP,
eligibility (non-willful, valid TIN, not under exam), the 330-day non-residency test, 3 years of returns + 6 years of FBARs, Forms 14653 /
14654, the 5% miscellaneous offshore penalty for SDOP, Indian accounts that commonly trigger it (FBAR, Form 8938, PFIC Form 8621), and the
removal of the Delinquent FBAR Submission Procedures page from IRS.gov on 1 July 2026.
Priority sweep ac418 (8 Dec) found 'streamlined filing compliance procedures' plus fbar / penalty / faq / sfcp / domestic / section 965
variants in all 7 markets (coverage 0.33-0.50); site mentions Streamlined inside FBAR / FATCA pages but has no dedicated page
(user priority: US taxation, NRI tax).
Sourced: IRS 'Streamlined filing compliance procedures', 'U.S. taxpayers residing outside the United States' and 'U.S. taxpayers residing
in the United States' pages; taxesforexpats / Greenback / MyExpatTaxes 2026 guides (330 full days, no US abode, one of 3 most recent years);
5% of highest aggregate balance / value (IRS SDOP page); Form 14654 four certifications. Delinquent FBAR Submission Procedures page removed
1 July 2026 - Forbes (2 July 2026), Kaufman Rossin, Legal500, 1040abroad (status attributed: page removed, no public notice). Bittner v.
United States (2023): non-willful FBAR penalty per report, not per account. No fees; no FBAR penalty amounts restated."""
import advisory_lib as A
from advisory_lib import ul, table, call_box, sources
from build_lib import page, write_page

A.UPDATED = "Last updated: 8 December 2026."
SLUG = "streamlined-filing-compliance-procedures-2026-sfop-vs-sdop-us-citizens-green-card-holders-in-india-missed-fbar-form-14653-14654-330-days-delinquent-fbar-procedures-ended"

P = {
    "fbar": "what-is-fbar.html",
    "howfbar": "how-to-file-fbar.html",
    "fatca": "what-is-fatca.html",
    "pfic": "what-is-pfic.html",
    "uscit": "us-citizen-living-in-india-taxes-2026-file-in-both-countries-feie-132900-foreign-tax-credit-fbar-fatca-pfic-schedule-fa-rnor.html",
    "gc": "us-green-card-holder-india-tax-complete-2026.html",
    "dual": "ca-for-nri-us-citizen-dual-tax-india-us-coordinated.html",
    "founder": "file-fbar-from-india-indian-founder.html",
}
def L(k, t):
    return f'<a href="{P[k]}">{t}</a>'

C = ("WhatsApp +91 78018 87130 or email info@bharatquantumprospera.com with your citizenship or green card status, the years you lived in "
     "India and the US, which US returns and FBARs you filed, and a list of your Indian accounts, mutual funds and policies. Or book a call directly.")
PAGES = [dict(
    slug=SLUG,
    title="Streamlined Filing Compliance Procedures (2026): SFOP vs SDOP for US Citizens and Green Card Holders in India",
    em="non-willful missed returns and FBARs can still be fixed - but the window depends on facts, not intent alone.",
    kicker="/ US citizens, green card holders and US-connected NRIs &middot; US taxation &middot; Updated 2026-12-08",
    lead=("<strong>The IRS Streamlined Filing Compliance Procedures let an individual whose failure to file US returns, report foreign income or file FBARs was non-willful catch up with reduced or no penalties. "
          "There are two tracks. The Streamlined Foreign Offshore Procedures (SFOP) are for people who meet a non-residency test - for a US citizen or green card holder, no US abode and at least 330 full days outside the US in one or more of the three most recent tax years: file three years of delinquent or amended returns and six years of FBARs, pay the tax and interest, and certify non-wilfulness on Form 14653, with no miscellaneous offshore penalty. "
          "The Streamlined Domestic Offshore Procedures (SDOP) are for US residents who filed original returns: amend three years, file six years of FBARs, certify on Form 14654 and pay a 5% penalty on the highest aggregate balance of the foreign assets covered. "
          "You need a valid SSN or ITIN and cannot be under IRS examination. Practitioners report that the IRS removed its separate Delinquent FBAR Submission Procedures page on 1 July 2026, which makes Streamlined the main published route for missed FBARs with unreported income. "
          "CA Durgesh Chavda's team prepares Streamlined submissions for US persons living in India, including Indian bank accounts, mutual funds (PFIC), EPF and PPF, alongside the Indian return.</strong>"),
    sections=[
        ("/ SFOP vs SDOP at a glance", "Pick the track by where you lived, not by preference.",
         table(["Point", "Streamlined Foreign Offshore (SFOP)", "Streamlined Domestic Offshore (SDOP)"], [
             ["Who", "Individuals meeting the non-residency test", "US residents who fail the non-residency test"],
             ["Non-residency (citizens / green card)", "No US abode and 330+ full days outside the US in at least one of the 3 most recent years", "Not met"],
             ["Returns", "3 most recent years - delinquent originals or amended (1040 / 1040-X)", "3 most recent years - amended only; originals must already have been filed"],
             ["FBARs", "6 most recent years", "6 most recent years"],
             ["Certification", "Form 14653", "Form 14654"],
             ["Penalty", "No miscellaneous offshore penalty", "5% of the highest aggregate balance / value of covered foreign assets"],
             ["Tax and interest", "Pay with the submission", "Pay with the submission, plus the 5% penalty"]])
         + ul("<strong>Non-willful</strong> means negligence, inadvertence, mistake or a good-faith misunderstanding of the law. If the facts point to wilful concealment, the route is the IRS Criminal Investigation Voluntary Disclosure Practice, not Streamlined.",
              "<strong>Common to both:</strong> a valid taxpayer identification number (SSN, or ITIN for those not eligible for an SSN), no open IRS civil examination for any year, and no criminal investigation. Once you file under Streamlined you cannot later use the Voluntary Disclosure Practice for the same years.",
              "<strong>Non-citizens without a green card</strong> meet the SFOP non-residency test if they did not meet the substantial presence test in one of the three years.",
              "<strong>Information returns</strong> that were missed - Form 8938, Form 8621 for PFICs, Form 3520, Form 5471 - go in with the returns. Basics: " + L("fbar", "what is FBAR") + ", " + L("fatca", "what is FATCA") + " and " + L("pfic", "what is a PFIC") + ".")),
        ("/ The Indian assets that usually trigger it, and the 2026 change", "What to gather before you file.",
         ul("<strong>FBAR:</strong> required when the combined maximum value of foreign accounts exceeds USD 10,000 at any time in the year - Indian savings, NRO / NRE and FD accounts, demat accounts and accounts where you only have signing authority count. Filing steps: " + L("howfbar", "how to file FBAR") + ".",
            "<strong>Indian mutual funds and ETFs</strong> are generally PFICs and need Form 8621; the default excess distribution rules can be costly, so the PFIC computation is often the largest part of a Streamlined file.",
            "<strong>EPF, PPF, NPS and insurance policies</strong> need case-by-case treatment for FBAR, Form 8938 and income reporting.",
            "<strong>Delinquent FBAR Submission Procedures:</strong> Forbes, Kaufman Rossin and Legal500 report that the IRS took this page off IRS.gov on 1 July 2026 without a public notice; late FBARs can still be filed, but there is no published no-penalty promise. Since Bittner v. United States (2023), the non-willful FBAR penalty applies per report, not per account.",
            "<strong>Living in India now:</strong> coordinate Streamlined with the Indian return, foreign tax credit and residential status - see " + L("uscit", "US citizen living in India taxes") + " and " + L("gc", "green card holder India tax") + ".",
            "<strong>Founders</strong> with US company accounts and Indian accounts: see " + L("founder", "filing FBAR from India as a founder") + ".")
         + call_box("Streamlined filing for missed US returns and FBARs", ["SFOP or SDOP eligibility and the 330-day test", "Three years of returns with PFIC, Form 8938 and other missed forms", "Six years of FBARs", "Form 14653 or 14654 non-wilfulness narrative", "Coordination with your Indian return"], "US returns and FBARs filed so far, travel days, Indian account and fund statements, any IRS notices.")
         + sources("IRS pages on the Streamlined filing compliance procedures, U.S. taxpayers residing outside the United States (SFOP, Form 14653, 330-day non-residency) and residing in the United States (SDOP, Form 14654, 5% miscellaneous offshore penalty); 2026 practitioner guides from Greenback, MyExpatTaxes and TaxesForExpats; Forbes (2 July 2026), Kaufman Rossin and Legal500 on the removal of the Delinquent FBAR Submission Procedures page on 1 July 2026; Bittner v. United States (US Supreme Court, 2023) on per-report non-willful FBAR penalties.")),
    ],
    faqs=[
        ("What are the Streamlined Filing Compliance Procedures?", "An IRS programme for individuals whose failure to file US returns, report foreign income or file FBARs was non-willful. You file three years of returns and six years of FBARs, pay tax and interest and certify non-wilfulness. The foreign track (SFOP) carries no miscellaneous offshore penalty; the domestic track (SDOP) carries a 5% penalty."),
        ("Do I qualify for SFOP if I live in India?", "A US citizen or green card holder qualifies on residence if, in at least one of the three most recent tax years, they had no US abode and were outside the US for at least 330 full days. They must also be non-willful, hold a valid SSN or ITIN and not be under IRS examination."),
        ("Which forms are used?", "Form 14653 is the SFOP certification and Form 14654 the SDOP certification. They go with the three years of returns (Form 1040 or 1040-X with missed information returns such as Form 8938 and Form 8621) and six years of FBARs filed electronically with FinCEN."),
        ("Are the Delinquent FBAR Submission Procedures still available?", "Practitioners report that the IRS removed the page on 1 July 2026 without public notice. Late FBARs can still be filed, but there is no published no-penalty route. If income was also unreported, Streamlined is the main published route for non-willful cases."),
        ("What if my failure was wilful?", "Streamlined requires a truthful non-wilfulness certification. Where the facts suggest wilful conduct, the IRS Criminal Investigation Voluntary Disclosure Practice is the route, and specialist US tax counsel should be involved."),
        ("How do I start?", C),
    ],
    related=[(P["fbar"], "What is FBAR"), (P["uscit"], "US citizen living in India taxes"), (P["pfic"], "What is a PFIC"), (P["dual"], "CA for US citizen NRIs")],
    cta_h="Catch up on missed US filings from India",
    cta_b="CA Durgesh Chavda's team checks Streamlined eligibility, builds the PFIC, FBAR and return package and keeps the Indian return consistent.",
    keywords="streamlined filing compliance procedures, streamlined foreign offshore procedures, sfop, sdop, form 14653, form 14654, missed fbar, delinquent fbar submission procedures, 330 days non residency, us citizen in india back taxes, ca durgesh chavda",
    desc="Streamlined Filing Compliance Procedures 2026: SFOP vs SDOP, 330-day non-residency test, 3 years of returns and 6 FBARs, Forms 14653 and 14654, the 5% penalty, and the July 2026 removal of the delinquent FBAR procedures.",
    howto={"name": "How to use the Streamlined procedures", "description": "Check, choose, build, certify.", "steps": [
        {"name": "Check eligibility", "text": "Confirm the failure was non-willful, you hold an SSN or ITIN and no IRS examination is open."},
        {"name": "Choose the track", "text": "Use the 330-day non-residency test for citizens and green card holders to decide between SFOP and SDOP."},
        {"name": "Build the package", "text": "Prepare three years of returns with Form 8938, Form 8621 and other missed forms, and six years of FBARs."},
        {"name": "Certify and submit", "text": "Sign Form 14653 or 14654 with a factual narrative, pay tax and interest (and the 5% penalty for SDOP) and file as the IRS instructions direct."}]},
)]

for p in PAGES:
    html = page(slug=p["slug"], title=p["title"], description=p["desc"], keywords=p["keywords"],
                hero_kicker=p["kicker"], hero_title_html=f'{p["title"]}, <em>{p["em"]}</em>', hero_lead=p["lead"],
                sections=p["sections"], faqs=p["faqs"], related=[(h, "Related", t) for h, t in p["related"]],
                cta_headline=p["cta_h"], cta_body=p["cta_b"], howto=p["howto"])
    write_page(p["slug"], html)
    print("wrote", p["slug"])
