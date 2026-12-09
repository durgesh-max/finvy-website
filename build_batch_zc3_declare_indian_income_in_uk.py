# -*- coding: utf-8 -*-
"""Batch ZC3 (9 Dec 2026): do I need to declare Indian income in the UK - UK residents are normally taxed on worldwide income (GOV.UK Tax
on foreign income); the remittance basis stopped applying from 6 April 2025 (HMRC INTM603665) and was replaced by the 4-year foreign income
and gains (FIG) regime for people who become UK resident after 10 consecutive tax years of non-residence, claimed year by year, with loss
of the personal allowance and CGT annual exempt amount in years claimed (ICAEW); residence under the Statutory Residence Test; report on the
Self Assessment SA106 foreign pages, reporting needed even if money stays in India; tell HMRC by 5 October after the tax year if not
already in Self Assessment; foreign tax credit relief is the lower of the foreign tax and the UK tax on that income (HS263); Indian rental
income declared with credit for Indian tax (HMRC forum reply; PIM4702); UK tax year 6 April - 5 April vs Indian year 1 April - 31 March;
Worldwide Disclosure Facility for past undeclared foreign income. Non-residents are not taxed in the UK on foreign income.
Priority sweep ac424 (9 Dec): 'do i need to declare indian income in uk' (0.50) in all 7 markets; Clarity (9 Dec) shows the Indian CA for
clients in UK page converting. No fees quoted; no UK penalty amounts stated (not verified this round).
Sourced: GOV.UK Tax on foreign income (overview, reporting your foreign income, taxed twice / relief); HMRC HS263 Relief for foreign tax
paid 2026; HMRC INTM603665 (remittance basis ended 6 April 2025, arising basis or FIG regime); ICAEW Taxline 'New regime for taxing foreign
income and gains' and Mishcon de Reya 'What is the FIG regime' (10-year test, 4 years, claim by year, allowances lost); HMRC PIM4702 (rent from
property outside the UK); HMRC SA106 notes."""
import advisory_lib as A
from advisory_lib import ul, table, call_box, sources
from build_lib import page, write_page

A.UPDATED = "Last updated: 9 December 2026."
SLUG = "do-i-need-to-declare-indian-income-in-the-uk-2026-uk-resident-rent-interest-capital-gains-sa106-fig-regime-remittance-basis-ended-foreign-tax-credit-india-uk-dtaa"

P = {
    "ukca": "indian-ca-for-clients-in-uk.html",
    "nre": "is-nre-fd-interest-taxable-in-uk-usa-canada-australia-singapore-uae-2026.html",
    "prop": "uk-resident-british-citizen-selling-property-in-india-tds-tax-repatriation-uk-cgt-2026.html",
    "mf": "indian-mutual-funds-uk-resident-non-reporting-offshore-fund-hmrc-letter-2026-us-pfic-canada-australia.html",
    "dir": "uk-limited-company-non-resident-director-tax-2026-director-living-in-india-fees-salary-paye-section-690-direction-india-uk-dtaa-article-17-dividends.html",
}
def L(k, t):
    return f'<a href="{P[k]}">{t}</a>'

C = ("WhatsApp +91 78018 87130 or email info@bharatquantumprospera.com with the year you became UK resident, the Indian income you have "
     "(rent, interest, dividends, capital gains, salary), the Indian tax deducted, and whether you already file Self Assessment. Or book a call directly.")
PAGES = [dict(
    slug=SLUG,
    title="Do I Need to Declare Indian Income in the UK? (2026) Rent, Interest and Gains for UK Residents",
    em="yes, if you are UK resident - usually with credit for the tax already paid in India.",
    kicker="/ Indians and British Indians living in the UK &middot; NRI taxation &middot; Updated 2026-12-09",
    lead=("<strong>Yes, if you are UK resident. UK residents are normally taxed on their worldwide income, so Indian rent, bank and NRO interest, dividends, capital gains and salary go on the Self Assessment foreign pages (SA106) - even if the money never leaves India. "
          "The remittance basis ended on 6 April 2025; the only relief now is the four-year foreign income and gains (FIG) regime for people who arrive after ten consecutive tax years of non-UK residence, claimed year by year and at the cost of the personal allowance. "
          "Indian tax already paid is credited against the UK tax on the same income, up to the UK tax due, under the India-UK tax treaty. If you are not UK resident, the UK does not tax your Indian income. "
          "CA Durgesh Chavda's team handles the Indian side - ITR, TDS, lower deduction certificates and Form 67-style credit records - and works out the figures UK residents need for SA106.</strong>"),
    sections=[
        ("/ What to declare and how", "Each type of Indian income for a UK resident.",
         table(["Indian income", "UK treatment for a UK resident", "Indian side"], [
             ["Rent from Indian property", "Declare on SA106; claim foreign tax credit relief for Indian tax", "Taxed in India; tenant TDS for non-resident landlords"],
             ["NRO interest", "Declare; credit for Indian TDS up to the UK tax", "Taxed in India with TDS"],
             ["NRE / FCNR interest", "Generally declared for UK tax - see " + L("nre", "NRE interest abroad"), "Exempt in India for non-residents"],
             ["Indian mutual funds and shares", "Dividends and gains declared; offshore fund rules may apply - see " + L("mf", "Indian mutual funds for UK residents"), "Capital gains tax and TDS in India"],
             ["Sale of Indian property", "UK capital gains tax with credit for Indian tax - see " + L("prop", "selling Indian property from the UK"), "Capital gains tax and buyer TDS in India"],
             ["Director fees or salary from India", "Depends on residence and treaty articles - see " + L("dir", "director fees and the India-UK treaty"), "TDS in India"]])
         + ul("<strong>Tax years differ:</strong> the UK year runs 6 April to 5 April and the Indian year 1 April to 31 March - split Indian income and TDS into the right UK year.",
              "<strong>Relief cap:</strong> foreign tax credit relief is the lower of the Indian tax and the UK tax on that income (HMRC HS263).",
              "<strong>New arrivals:</strong> if you became UK resident after ten tax years abroad, check whether claiming the FIG regime for a year is worth losing the personal allowance.")),
        ("/ Deadlines and catching up", "Registering, filing and past years.",
         ul("<strong>Not yet in Self Assessment?</strong> Tell HMRC by 5 October after the end of the tax year in which you had the income.",
            "<strong>Residence:</strong> decided each year under the Statutory Residence Test - mainly days in the UK and UK ties.",
            "<strong>Past years not declared:</strong> HMRC's Worldwide Disclosure Facility is the route to correct undeclared foreign income; get the Indian figures (AIS, Form 26AS, TDS certificates) ready first.",
            "<strong>Documents from India:</strong> TDS certificates, bank interest statements, rent agreements and capital gains statements support the credit claim.",
            "<strong>More help:</strong> see " + L("ukca", "Indian CA for clients in the UK") + ".")
         + call_box("Indian income for a UK resident", ["Which Indian income is taxable in the UK", "Foreign tax credit and the India-UK treaty", "FIG regime eligibility for recent arrivals", "Indian ITR, TDS and lower deduction certificate", "Catching up on past years"],
                    "UK arrival date, Indian bank and rent statements, Form 26AS / AIS, TDS certificates, last UK tax return.")
         + sources("GOV.UK - Tax on foreign income (UK residents normally pay tax on foreign income; non-residents do not; tell HMRC by 5 October; foreign tax credit relief); HMRC HS263 - Relief for foreign tax paid 2026 (credit is the lower of foreign and UK tax); HMRC INTM603665 - remittance basis no longer applies from 6 April 2025; ICAEW Taxline - New regime for taxing foreign income and gains, and Mishcon de Reya - What is the FIG regime (10 tax years of non-residence, first 4 years, claimed year by year, personal allowance and CGT exempt amount lost); HMRC PIM4702 - rent from property outside the UK; HMRC SA106 notes; HMRC Worldwide Disclosure Facility.")),
    ],
    faqs=[
        ("Do I need to declare Indian income in the UK?", "Yes, if you are UK resident: Indian rent, interest, dividends, gains and salary go on the Self Assessment foreign pages (SA106), even if the money stays in India."),
        ("Is the remittance basis still available?", "No. It stopped applying from 6 April 2025. New UK residents who were non-resident for the previous ten tax years may claim the four-year FIG regime instead."),
        ("Will I pay tax twice on Indian income?", "Usually not in full: Indian tax paid is credited against the UK tax on the same income, up to the amount of UK tax due."),
        ("Do I declare NRE interest in the UK?", "NRE interest is exempt in India for non-residents but is generally taxable for a UK resident, so it is usually declared."),
        ("What if I have not declared Indian income before?", "HMRC's Worldwide Disclosure Facility is used to correct past undeclared foreign income; gather Indian statements and TDS certificates first."),
        ("How do I start?", C),
    ],
    related=[(P["ukca"], "Indian CA for clients in the UK"), (P["nre"], "Is NRE interest taxable abroad"), (P["prop"], "Selling Indian property from the UK"), (P["mf"], "Indian mutual funds for UK residents")],
    cta_h="Get the India side ready for your UK return",
    cta_b="CA Durgesh Chavda's team prepares Indian ITR, TDS and credit records for UK residents with income in India.",
    keywords="do i need to declare indian income in uk, declare indian income uk self assessment, indian rental income uk tax, nro interest uk tax, nre interest uk tax, remittance basis abolished, fig regime uk, sa106 foreign income india, india uk dtaa foreign tax credit, ca durgesh chavda",
    desc="Do you need to declare Indian income in the UK? Yes if UK resident - rent, interest, dividends and gains go on SA106 even if kept in India. Remittance basis ended 6 April 2025; FIG regime; foreign tax credit under the India-UK treaty (2026).",
    howto={"name": "How a UK resident declares Indian income", "description": "Residence, figures, credit, filing.", "steps": [
        {"name": "Confirm residence", "text": "Check UK residence for the year under the Statutory Residence Test and whether the FIG regime applies."},
        {"name": "Collect Indian figures", "text": "Gather rent, interest, dividends, gains and the Indian tax deducted, split into the UK tax year."},
        {"name": "Register if needed", "text": "Tell HMRC by 5 October after the tax year if you are not already in Self Assessment."},
        {"name": "File SA106 and claim credit", "text": "Report the income on the foreign pages and claim credit for Indian tax, up to the UK tax due."}]},
)]

for p in PAGES:
    html = page(slug=p["slug"], title=p["title"], description=p["desc"], keywords=p["keywords"], hero_kicker=p["kicker"],
                hero_title_html=f'{p["title"]}, <em>{p["em"]}</em>', hero_lead=p["lead"], sections=p["sections"], faqs=p["faqs"],
                related=[(h, "Related", t) for h, t in p["related"]], cta_headline=p["cta_h"], cta_body=p["cta_b"], howto=p["howto"])
    write_page(p["slug"], html)
print("Batch ZC3 complete")
