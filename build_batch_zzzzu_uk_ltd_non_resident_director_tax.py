# -*- coding: utf-8 -*-
"""Batch ZZZZU (8 Dec 2026): UK limited company - non-resident director tax: how a director living in India (or elsewhere) is taxed on
fees or salary from a UK Ltd, PAYE, the section 690 direction for split duties, Article 17 of the India-UK treaty, dividends instead of
salary, and the India side.
Priority sweep ac413 (8 Dec) found 'uk limited company non resident director tax' in all 7 markets (coverage 0.57); site covers UK
dividends to Indian residents and UK Ltd compliance but has no non-resident director pay page (user priority: UK incorporation).
Sourced: BDO and Forvis Mazars on non-UK-resident directors - a director of a UK company is an office holder; fees for UK board duties are
within UK tax and the company has a PAYE obligation; where duties are split between the UK and overseas, an ITEPA 2003 s690 direction can
limit PAYE to the UK share; HMRC can spot non-resident directors from Companies House records (BDO; FTI Consulting). India-UK DTAA 1993
(amended 2013) - Article 17 Directors' fees; Article 16 is subject to Article 17; HMRC INTM153180 - a director resident in one country of a
company resident in the other may be taxed in that other country, and UK domestic law limits the effect for the UK. UK dividends to Indian
residents - no UK withholding tax (site page). No NIC figures, personal allowance claims or rates quoted - facts-dependent; flagged for advice."""
import advisory_lib as A
from advisory_lib import ul, table, call_box, sources
from build_lib import page, write_page

A.UPDATED = "Last updated: 8 December 2026."
SLUG = "uk-limited-company-non-resident-director-tax-2026-director-living-in-india-fees-salary-paye-section-690-direction-india-uk-dtaa-article-17-dividends"

P = {
    "div": "uk-dividends-to-indian-resident-shareholders-2026-no-uk-withholding-tax-non-resident-tax-credit-change-taxed-in-india-schedule-fa-odi-repatriation.html",
    "inc": "uk-incorporation-indian-founder.html",
    "ltd": "uk-ltd-annual-accounts-corporation-tax-companies-house-compliance-for-indian-founders-2026-ct600-deadlines-19-25-percent-late-filing-penalties.html",
    "bank": "uk-business-bank-account-for-non-residents-2026-indian-director-of-uk-ltd-high-street-bank-vs-e-money-account-documents-fscs-120000-vs-safeguarding-odi.html",
    "addr": "uk-director-service-address-meaning-vs-residential-address-registered-office-director-living-in-india-remove-home-address-sr01-2026.html",
    "remote": "uk-companies-hiring-remote-workers-in-india-2026-employee-vs-contractor-vs-eor-vs-subsidiary-permanent-establishment-paye-uk-india-double-contributions-convention.html",
    "vat": "who-has-to-register-for-vat-in-uk-2026-90000-threshold-rolling-12-months-30-day-rule-non-established-taxable-person-no-threshold-indian-owned-uk-ltd-voluntary-registration.html",
    "ind": "non-resident-director-remuneration-sitting-fees-india-tds-dtaa-directors-fees-article-form-41-gst-reverse-charge-circular-140-2026.html",
}
def L(k, t):
    return f'<a href="{P[k]}">{t}</a>'

C = ("WhatsApp +91 78018 87130 or email info@bharatquantumprospera.com with where you live and pay tax, how many days you work in the UK, "
     "whether you are paid fees, salary or dividends, and whether the UK company runs payroll. Or book a call directly.")
PAGES = [dict(
    slug=SLUG,
    title="UK Limited Company Non-Resident Director Tax (2026): Fees, Salary, PAYE and Dividends for a Director Living in India",
    em="where the board work happens decides much of the UK tax - and the treaty decides who taxes the rest.",
    kicker="/ Indian founders and directors of UK Ltds &middot; UK incorporation and tax &middot; Updated 2026-12-08",
    lead=("<strong>A director of a UK limited company is an office holder, so a director living in India is not outside UK tax just because they are non-resident. Fees or salary for directorship duties performed in the UK - such as attending board meetings in the UK - fall within UK tax, and the UK company has to run PAYE on them. Where the director works partly in the UK and partly abroad, the company can ask HMRC for a section 690 direction so that PAYE applies only to the estimated UK share. "
          "The India-UK tax treaty has a separate directors' fees article (Article 17) that lets the country where the company is resident tax a non-resident director's fees, though HMRC notes UK domestic law limits how far the UK uses that right. Dividends work differently: the UK charges no withholding tax on dividends paid to Indian residents, and they are taxed in India. An Indian-resident director reports UK pay and dividends in the Indian return and claims credit for UK tax paid. "
          "CA Durgesh Chavda's team plans pay for Indian directors of UK companies - fees, salary or dividends - and handles PAYE set-up, treaty claims and the Indian return.</strong>"),
    sections=[
        ("/ How each type of payment is taxed", "UK side and India side for a director resident in India.",
         table(["Payment", "UK position", "India position (resident director)"], [
             ["Director fees or salary for UK duties", "Within UK tax; company operates PAYE", "Taxable in India; credit for UK tax paid"],
             ["Pay for duties performed in India", "Section 690 direction can limit PAYE to the UK share", "Taxable in India"],
             ["Directors' fees under the treaty", "Article 17 lets the company's country tax the fees", "Relief through foreign tax credit"],
             ["Dividends", "No UK withholding tax", "Taxable in India; report the holding as a foreign asset"],
             ["Expenses reimbursed", "Depends on the expense and records", "Depends on the facts"]])
         + ul("<strong>Dividends in detail:</strong> see " + L("div", "UK dividends to Indian-resident shareholders") + ".",
              "<strong>Mirror case:</strong> a foreign director paid by an Indian company - see " + L("ind", "non-resident director remuneration in India") + ".",
              "<strong>Hiring staff in India for the UK company?</strong> see " + L("remote", "UK companies hiring remote workers in India") + ".")),
        ("/ What the UK company and the director should do", "Practical steps before the first payment.",
         ul("<strong>Record where duties happen:</strong> board meetings, UK visits and work done from India decide the UK share.",
            "<strong>PAYE set-up:</strong> register the company as an employer if pay falls within UK PAYE; ask about a section 690 direction for split duties.",
            "<strong>Salary or dividends:</strong> compare UK and Indian tax on each before deciding; dividends need distributable profits.",
            "<strong>Company filings stay the same:</strong> see " + L("ltd", "UK Ltd annual compliance") + ", " + L("vat", "who has to register for UK VAT") + " and " + L("addr", "director service address") + ".",
            "<strong>Setting up:</strong> see " + L("inc", "UK incorporation for Indian founders") + " and " + L("bank", "UK business bank account for non-residents") + ".",
            "<strong>India side:</strong> report UK income and the shareholding in the Indian return, claim foreign tax credit, and keep the overseas investment filings up to date.")
         + call_box("Non-resident director pay help", ["Fees vs salary vs dividends plan",
                                                      "PAYE and section 690 direction",
                                                      "Article 17 treaty position",
                                                      "Foreign tax credit in India",
                                                      "UK Ltd and ODI compliance"],
                    "Residence, UK days, how you are paid.")
         + sources("BDO and Forvis Mazars - non-UK-resident directors of UK companies (office holder, PAYE, ITEPA 2003 section 690 direction); FTI Consulting on employment tax for non-resident directors; India-UK Double Taxation Convention 1993 as amended in 2013 (Article 17, Directors' fees); HMRC International Manual INTM153180; site guide on UK dividends to Indian residents.")),
    ],
    faqs=[("How is a non-resident director of a UK limited company taxed?", "Fees or salary for directorship duties performed in the UK are within UK tax and the company operates PAYE. Where duties are split, a section 690 direction can limit PAYE to the UK share. An Indian-resident director is also taxed in India and claims credit for UK tax."),
          ("Does a UK company need to run PAYE for a director living in India?", "If the director is paid for duties performed in the UK, generally yes. If all duties are performed outside the UK, the position depends on the facts - take advice before paying."),
          ("What does the India-UK treaty say about directors' fees?", "Article 17 lets the country where the company is resident tax directors' fees paid to a resident of the other country. HMRC notes UK domestic law limits how far the UK uses that right."),
          ("Is it better to take dividends instead of salary?", "It depends. Dividends to Indian residents carry no UK withholding tax and are taxed in India, while salary may be taxed in both countries with credit. Compare both and check distributable profits."),
          ("Do I report UK director income in my Indian return?", "Yes, an Indian-resident director reports UK pay and dividends, claims foreign tax credit for UK tax, and reports the shareholding as a foreign asset."),
          ("What should I send to start?", "WhatsApp +91 78018 87130 or email info@bharatquantumprospera.com with your residence, UK days and how you are paid. Or book a call directly.")],
    related=[(P["div"], "UK dividends to Indian residents"),
             (P["inc"], "UK incorporation for Indian founders"),
             (P["ltd"], "UK Ltd annual compliance"),
             (P["remote"], "UK companies hiring in India")],
    cta_h="Director of a UK company, living in India?", cta_b=C,
    keywords="uk limited company non resident director tax, non resident director uk company tax, uk director living in india tax, non resident director paye, section 690 direction, india uk dtaa directors fees article 17, uk director salary or dividends non resident, indian director of uk company tax, uk ltd director fees india, non uk resident director income tax",
    desc="UK limited company non-resident director tax (2026): fees or salary for UK duties under PAYE, section 690 direction for split duties, Article 17 of the India-UK treaty, dividends with no UK withholding, and the Indian return for a director living in India.",
    howto={"name": "How to plan pay for a non-resident director of a UK company", "description": "Map, choose, set up, report.", "steps": [
        {"name": "Map", "text": "Record where directorship duties are performed - UK board meetings and visits versus work in India."},
        {"name": "Choose", "text": "Compare fees or salary with dividends on UK and Indian tax."},
        {"name": "Set up", "text": "Register for PAYE if needed and apply for a section 690 direction for split duties."},
        {"name": "Report", "text": "File the Indian return with UK income, foreign tax credit and the foreign asset disclosure."}]})]

for p in PAGES:
    html = page(slug=p["slug"], title=p["title"], description=p["desc"], keywords=p["keywords"], hero_kicker=p["kicker"],
                hero_title_html=f'{p["title"]}, <em>{p["em"]}</em>', hero_lead=p["lead"], sections=p["sections"], faqs=p["faqs"],
                related=[(h, "Related", t) for h, t in p["related"]], cta_headline=p["cta_h"], cta_body=p["cta_b"], howto=p["howto"])
    write_page(p["slug"], html)
print("Batch ZZZZU complete")
