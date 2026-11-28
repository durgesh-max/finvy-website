# -*- coding: utf-8 -*-
"""Batch NA (29 Nov 2026): Optionally convertible debentures (OCDs) in India - what they are (section 71 of the Companies Act,
2013), how they differ from compulsorily convertible debentures (CCDs) and non-convertible debentures, FEMA treatment for foreign
investors (only fully and mandatorily convertible instruments count as equity / FDI; optionally or partly convertible instruments
are debt under the ECB framework), and income tax: interest, TDS, conversion not a transfer (section 47(x)), cost of shares
(section 49(2A)), holding period, and redemption or transfer of unlisted debentures (section 50AA).
Demand: sweep ac293 (29 Nov 2026), all 7 markets: 'what is optionally convertible debentures' (coverage 0.33), 'taxation of
optionally convertible debentures', 'taxability of optionally convertible debentures' (0.25). The site's convertible instruments
page covers CCDs and CCPS only. Founders raising structured debt, family offices and investors need structuring and tax advice.
User steer 26 Nov 2026: more call bookings.
Facts (verified by web search 29 Nov 2026 - TaxTMI and Indian Kanoon material on section 47(x) and 49(2A), Taxmann note on
FCCB conversions; Companies Act, 2013 and FEM (Non-debt Instruments) Rules, 2019): section 71 allows a company to issue debentures
with an option to convert them into shares wholly or partly at redemption, with approval by special resolution; conversion of
debentures into shares of the same company is not a transfer for capital gains (section 47(x)); the cost of the shares is the
relevant part of the cost of the debentures (section 49(2A)) and the holding period has been held to relate back to the debenture
acquisition; interest is taxable and TDS on interest on securities applies (section 193 for residents, section 195 for
non-residents); from 23 July 2024 gains on transfer or redemption of unlisted debentures are treated as short-term capital gains
under section 50AA; under FEMA, equity instruments are equity shares, CCDs, CCPS and share warrants - optionally or partly
convertible instruments issued to non-residents are treated as debt and must follow the ECB framework. The same concepts continue
in the Income-tax Act, 2025 under new section numbers. No court-case claims, no fees, no interest rate figures, no portal menu
paths. advisory_lib.contact() is not used."""
import advisory_lib as A
from advisory_lib import ul, table, call_box, sources
from build_lib import page, write_page

A.UPDATED = "Last updated: 29 November 2026."
SLUG = "optionally-convertible-debentures-ocd-india-meaning-taxation-section-47-x-49-2a-50aa-fema-ecb-vs-ccd-2026"

C = ("WhatsApp +91 78018 87130 or email info@bharatquantumprospera.com with who is investing (resident or non-resident), the "
     "amount and term you are considering, the conversion terms (ratio, trigger, option holder), the interest terms, whether "
     "the debentures will be listed, and whether CCDs, CCPS or a loan are also being considered. Or book a call directly.")
PAGES = [dict(
    slug=SLUG,
    title="Optionally Convertible Debentures (OCDs) in India (2026): Meaning, OCD vs CCD vs NCD, Taxation of Interest and Conversion (Sections 47(x), 49(2A), 50AA) and FEMA Treatment as Debt",
    em="debt today, equity only if someone chooses.",
    kicker="/ Founders raising structured funding, investors, family offices and foreign lenders &middot; Debentures, conversion and FEMA &middot; Updated 2026-11-29",
    lead=("<strong>Optionally convertible debentures (OCDs) are debentures that the holder or company may convert into equity shares on agreed terms - and that are otherwise redeemed like debt. "
          "They are issued under section 71 of the Companies Act, 2013 with a special resolution. "
          "For tax, interest is income and subject to TDS, conversion into shares is not a transfer (section 47(x)) and the debenture cost carries into the shares (section 49(2A)), while redemption or sale of unlisted debentures from 23 July 2024 is taxed as short-term capital gains. "
          "For foreign investors, OCDs are debt under the ECB rules, not FDI - only compulsorily convertible instruments count as equity.</strong>"),
    sections=[
        ("/ OCD vs CCD vs NCD", "Which instrument fits the deal.",
         table(["Point", "OCD", "CCD", "NCD"], [
             ["Conversion", "Optional, on agreed terms", "Mandatory", "None"],
             ["Company law", "Section 71, special resolution", "Section 71 / 62, special resolution", "Section 71"],
             ["FEMA for non-residents", "Debt - ECB framework", "Equity instrument - FDI", "Debt - ECB framework"],
             ["Interest", "Taxable; TDS applies", "Taxable; TDS applies", "Taxable; TDS applies"],
             ["On conversion", "Not a transfer (section 47(x))", "Not a transfer (section 47(x))", "Not applicable"],
             ["If redeemed or sold (unlisted)", "Short-term capital gains under section 50AA", "Usually converts instead", "Short-term capital gains under section 50AA"]])
         + ul("<strong>Domestic use:</strong> OCDs suit investors who want debt protection with an equity upside, and promoters who want to delay dilution.",
              "<strong>New Act:</strong> the same tax concepts continue in the Income-tax Act, 2025 under new section numbers.")),
        ("/ Taxation and compliance in practice", "For the company and the investor.",
         ul("<strong>Interest:</strong> taxable for the holder; the company deducts TDS on interest on securities (section 193 for residents, section 195 for non-residents) and generally deducts the interest as a business expense, subject to the interest limitation and transfer pricing rules where they apply.",
            "<strong>Conversion:</strong> no capital gains on converting into shares of the same company; the cost of the debentures (or the part converted) becomes the cost of the shares, and the holding period has been held to relate back to the debenture acquisition.",
            "<strong>Redemption or sale:</strong> from 23 July 2024, gains on transfer or redemption of unlisted debentures are deemed short-term capital gains under section 50AA, whatever the holding period.",
            "<strong>Valuation at conversion:</strong> where shares are issued on conversion, check the valuation and pricing rules, including FEMA pricing for non-residents.",
            "<strong>Foreign investors:</strong> because OCDs are debt under FEMA, they must meet ECB conditions on eligible lenders, end-use, cost and reporting; if equity treatment is wanted, use CCDs or CCPS instead.",
            "<strong>Filings:</strong> board and special resolutions, offer letter for private placement, return of allotment, and charge filing if the debentures are secured.")
         + call_box("OCD and convertible instrument structuring", ["OCD vs CCD vs CCPS choice",
                                                                  "Tax on interest, conversion and redemption",
                                                                  "FEMA and ECB compliance for foreign holders",
                                                                  "Private placement and allotment filings",
                                                                  "Conversion valuation and pricing"],
                    "Investor residence, amount and term, conversion and interest terms, listing, alternatives.")
         + sources("Companies Act, 2013 (sections 42, 62 and 71) and rules; Income-tax Act, 1961 (sections 47(x), 49(2A), 50AA, 193 and 195) and the corresponding provisions of the Income-tax Act, 2025; FEM (Non-debt Instruments) Rules, 2019 and the ECB framework; TaxTMI and Indian Kanoon material on sections 47(x) and 49(2A); site CCD / CCPS, loan-to-equity and ECB pages.")),
    ],
    faqs=[("What are optionally convertible debentures?", "Debentures that may be converted into equity shares on agreed terms at the option of the holder or the company, and are otherwise redeemed like debt. They are issued under section 71 of the Companies Act, 2013 with a special resolution."),
          ("How are optionally convertible debentures taxed?", "Interest is taxable for the holder with TDS deducted by the company. Converting OCDs into shares of the same company is not a transfer under section 47(x), and the debenture cost becomes the share cost under section 49(2A). If unlisted OCDs are redeemed or sold instead, the gain is treated as short-term capital gains under section 50AA for transfers from 23 July 2024."),
          ("What is the difference between OCD and CCD?", "A CCD must convert into equity, while an OCD converts only if the option is exercised. Under FEMA, CCDs issued to non-residents are equity instruments (FDI), but OCDs are debt and must follow the external commercial borrowing rules."),
          ("Can a foreign investor subscribe to OCDs of an Indian company?", "Yes, but only as debt under the ECB framework, with its rules on eligible lenders, end-use, cost and reporting. If the investment is meant to count as FDI, compulsorily convertible debentures or preference shares are used instead."),
          ("Is TDS deducted on interest on OCDs?", "Yes. Interest on debentures is interest on securities, so TDS generally applies under section 193 for residents and section 195 for non-residents, subject to any exemption or lower deduction certificate."),
          ("What should I send to start?", "WhatsApp +91 78018 87130 or email info@bharatquantumprospera.com with the investor's residence, amount and term, conversion and interest terms, listing plans and alternatives being considered. Or book a call directly.")],
    related=[("convertible-instruments-india-ccd-ccps.html", "CCD vs CCPS vs equity shares"),
             ("convert-loan-into-equity-shares-section-62-3-director-loan-foreign-parent-ecb-conversion-pas-3-2026.html", "Convert a loan into equity shares"),
             ("loan-from-nri-director-shareholder-to-indian-company-ecb-2026-rules.html", "Loans from NRI directors and ECB rules"),
             ("safe-vs-convertible-note-india-founder.html", "SAFE vs convertible note for Indian founders")],
    cta_h="Structuring funding with convertible debentures?", cta_b=C,
    keywords="optionally convertible debentures, what is optionally convertible debentures, ocd india, taxation of optionally convertible debentures, taxability of optionally convertible debentures, ocd vs ccd, section 47(x) conversion of debentures, section 49(2a), section 50aa unlisted debentures, ocd fema ecb, section 71 companies act",
    desc="Optionally convertible debentures (OCDs) in India: section 71 issue, OCD vs CCD vs NCD, interest taxable with TDS, conversion not a transfer (47(x)) with cost carry-over (49(2A)), unlisted redemption as short-term gains (50AA), and FEMA treatment as ECB debt rather than FDI.",
    howto={"name": "How to issue optionally convertible debentures", "description": "Choose, approve, issue, comply.", "steps": [
        {"name": "Choose the instrument", "text": "OCD, CCD, CCPS or loan - based on investor residence and equity intent."},
        {"name": "Approve", "text": "Board and special resolution under section 71 and the terms of conversion."},
        {"name": "Issue", "text": "Private placement offer, allotment and return of allotment; charge filing if secured."},
        {"name": "Comply", "text": "TDS on interest, ECB reporting for foreign holders, and tax on conversion or redemption."}]})]

for p in PAGES:
    html = page(slug=p["slug"], title=p["title"], description=p["desc"], keywords=p["keywords"], hero_kicker=p["kicker"],
                hero_title_html=f'{p["title"]}, <em>{p["em"]}</em>', hero_lead=p["lead"], sections=p["sections"], faqs=p["faqs"],
                related=[(h, "Related", t) for h, t in p["related"]], cta_headline=p["cta_h"], cta_body=p["cta_b"], howto=p["howto"])
    write_page(p["slug"], html)
print("Batch NA complete")
