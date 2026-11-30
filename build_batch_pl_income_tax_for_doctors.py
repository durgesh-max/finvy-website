# -*- coding: utf-8 -*-
"""Batch PL (30 Nov 2026): Income tax for doctors in India - private practice is income from profession; medical profession is a
specified profession under the old section 44AA, so regular books are needed above the prescribed receipts; presumptive taxation
under the old section 44ADA at 50% of gross receipts where receipts are within 50 lakh, or within 75 lakh if cash receipts do not
exceed 5% of the total; outside the scheme, tax audit when professional receipts exceed 50 lakh (or when income is declared below
the presumptive rate and above the exemption limit after opting out); doctors employed by hospitals are taxed as salary with TDS by
the employer, while consultants and visiting doctors on fees get TDS on professional fees (old section 194J, see the site's TDS
page); healthcare services by clinical establishments and doctors are generally exempt from GST (site GST healthcare page); expenses
such as clinic rent, equipment depreciation, staff, medical indemnity insurance and CME are deductible only outside presumptive
taxation; ITR-4 under the presumptive scheme, ITR-3 otherwise; from Tax Year 2026-27 the presumptive scheme continues under new
section numbers of the Income-tax Act, 2025 with the same limits and 50% rate (reported; numbers not quoted).
Demand: sweep ac315 (30 Nov 2026), all 7 markets: 'income tax for doctors' family (coverage 0.50; foreign variants also appear -
Indian intent targeted), 'gst for doctors consultation fees' (0.50). No income tax page for doctors on the site (only GST healthcare
and generic 44AD / 44ADA pages). Doctors, dentists and clinic owners hire CAs. User steer 26 Nov 2026.
Facts (verified by web search 30 Nov 2026 - ClearTax on section 44ADA and taxable income for doctors, Income Tax Department page on
44ADA, Business Standard explainer (September 2025) on 44AD vs 44ADA, CAclubindia on 44ADA rules for AY 2026-27, CAalley on the 50%
rule under the new Act, Taxguru, Patron Accounting on 44ADA for doctors). The 50 lakh / 75 lakh limits, 5% cash condition and 50%
rate are statutory thresholds (kept under the user's 27 Nov rule), not prices or fees. No portal menu paths. advisory_lib.contact()
is not used."""
import advisory_lib as A
from advisory_lib import ul, table, call_box, sources
from build_lib import page, write_page

A.UPDATED = "Last updated: 30 November 2026."
SLUG = "income-tax-for-doctors-india-2026-section-44ada-presumptive-50-percent-75-lakh-tax-audit-books-44aa-consultant-tds-salaried-doctor-itr"

C = ("WhatsApp +91 78018 87130 or email info@bharatquantumprospera.com with how you practise (own clinic, hospital salary, "
     "consultant or visiting fees, or a mix), your gross receipts and the share received in cash, main expenses, TDS shown in AIS, "
     "and whether you have a clinic GST question too. Or book a call directly.")
PAGES = [dict(
    slug=SLUG,
    title="Income Tax for Doctors in India (2026): Presumptive Tax at 50% Under Section 44ADA, the 75 Lakh Limit, Books, Tax Audit, Consultant TDS and Salaried Doctors",
    em="pick the right route - presumptive, books or salary - and the tax follows.",
    kicker="/ Doctors, dentists, consultants and clinic owners &middot; Tax for medical professionals &middot; Updated 2026-11-30",
    lead=("<strong>A doctor in private practice can declare 50% of gross receipts as income under the presumptive scheme, without detailed books or audit, if receipts are within 50 lakh - or within 75 lakh where cash receipts are not more than 5% of the total. "
          "Above those limits, or if lower income is declared, regular books under the specified-profession rules and a tax audit usually follow. "
          "Doctors employed by hospitals are taxed as salary, while consultants on fees face TDS on professional fees.</strong>"),
    sections=[
        ("/ Which route applies", "How you practise decides the tax.",
         table(["Situation", "Tax position"], [
             ["Private practice, receipts within 50 lakh", "Presumptive income at 50% of gross receipts available - no detailed books or audit"],
             ["Private practice, receipts within 75 lakh with cash receipts up to 5%", "Presumptive scheme still available"],
             ["Receipts above the limit, or lower income declared", "Regular books (medical is a specified profession) and tax audit when professional receipts exceed 50 lakh"],
             ["Employed by a hospital", "Salary - employer deducts TDS; standard deduction applies"],
             ["Consultant or visiting doctor on fees", "Professional income; the hospital deducts TDS on professional fees"],
             ["GST on medical services", "Healthcare services by doctors and clinical establishments are generally exempt"]])
         + ul("<strong>Return form:</strong> ITR-4 under the presumptive scheme; ITR-3 where books are kept or there is salary plus professional income beyond the simple cases.",
              "<strong>Law in force:</strong> FY 2025-26 is under the Income-tax Act, 1961; from Tax Year 2026-27 the presumptive scheme continues under new section numbers of the Income-tax Act, 2025, with the same limits and 50% rate reported.")),
        ("/ Practical points", "For doctors and clinic owners.",
         ul("<strong>Compare routes:</strong> if actual expenses - clinic rent, staff, equipment depreciation, consumables, indemnity insurance, CME - exceed half of receipts, books may give lower tax than the presumptive scheme.",
            "<strong>Watch the cash share:</strong> the 75 lakh limit is conditional on cash receipts staying within 5%; encourage digital payments and keep records.",
            "<strong>Opting out:</strong> leaving the presumptive scheme can lock you out of it for later years - plan before switching.",
            "<strong>Salary plus practice:</strong> a hospital salary and a private clinic are taxed under different heads in one return; declare both so TDS is enough.",
            "<strong>TDS and AIS:</strong> match hospital and lab TDS in Form 26AS and AIS, and pay advance tax on practice income.",
            "<strong>Clinic GST:</strong> pharmacy sales, cosmetic procedures and non-healthcare services can be taxable - see the GST healthcare page.")
         + call_box("Tax for doctors", ["Presumptive vs books comparison",
                                        "Books, audit and ITR filing",
                                        "Salary plus practice returns",
                                        "TDS, advance tax and AIS matching",
                                        "Clinic GST review"],
                    "Practice type, receipts and cash share, expenses, TDS.")
         + sources("Income-tax Act, 1961 and Income-tax Act, 2025; Income Tax Department page on presumptive taxation for professionals; ClearTax, Business Standard (September 2025), CAclubindia, CAalley, Taxguru and Patron Accounting notes; site presumptive scheme, TDS on professional fees, tax audit and GST on healthcare pages.")),
    ],
    faqs=[("How are doctors taxed in India?", "Private practice is professional income. A doctor can use the presumptive scheme and declare 50% of gross receipts as income if receipts are within 50 lakh, or within 75 lakh where cash receipts are not more than 5% of the total. Otherwise regular books apply."),
          ("Is tax audit mandatory for doctors?", "Outside the presumptive scheme, a tax audit is required when professional receipts exceed 50 lakh. It can also apply where income lower than the presumptive rate is declared and total income is above the exemption limit."),
          ("Can a doctor with a hospital salary also use the presumptive scheme?", "Yes for the private practice income. The salary is taxed separately under salaries with TDS by the employer; both go in one return."),
          ("Is TDS deducted on fees paid to consultant doctors?", "Yes. Hospitals deduct TDS on professional fees paid to consultants and visiting doctors. Claim credit for it in the return."),
          ("Do doctors have to pay GST?", "Healthcare services by doctors and clinical establishments are generally exempt. Pharmacy sales, cosmetic procedures and other non-healthcare services may be taxable."),
          ("What should I send to start?", "WhatsApp +91 78018 87130 or email info@bharatquantumprospera.com with your practice type, receipts and cash share, expenses and TDS. Or book a call directly.")],
    related=[("best-ca-section-44ad-44ada-presumptive-scheme-india.html", "Presumptive scheme 44AD / 44ADA"),
             ("tds-on-professional-fees-india-194j-section-393-limit-50000-fy-2025-26-10-percent-technical-2-percent-director-fees-gst-2026.html", "TDS on professional fees"),
             ("form-3ca-3cb-3cd-tax-audit-india-2026-checklist.html", "Tax audit checklist"),
             ("gst-on-healthcare-services-india-doctors-clinics-hospitals-dentists-entry-74-exemption-cosmetic-surgery-room-rent-2026.html", "GST on healthcare services")],
    cta_h="Doctor or clinic owner?", cta_b=C,
    keywords="income tax for doctors, income tax for doctors in india, section 44ada for doctors, presumptive tax doctors 50 percent, doctor tax audit limit, books of accounts for doctors 44aa, consultant doctor tds 194j, salaried doctor tax, itr for doctors, gst for doctors consultation fees",
    desc="Income tax for doctors in India: presumptive income at 50% of receipts within 50 lakh (75 lakh if cash receipts up to 5%); books and tax audit above the limits; hospital salary vs consultant fees with TDS; GST exemption for healthcare; ITR-4 or ITR-3.",
    howto={"name": "How doctors should plan their tax", "description": "Route, records, TDS, file.", "steps": [
        {"name": "Identify income types", "text": "Clinic practice, hospital salary, consultant fees."},
        {"name": "Choose the route", "text": "Presumptive 50% within the limits, or books if expenses are higher."},
        {"name": "Track cash and TDS", "text": "Keep cash within 5% for the higher limit; match TDS in AIS; pay advance tax."},
        {"name": "File the right ITR", "text": "ITR-4 under the presumptive scheme, ITR-3 otherwise; audit if required."}]})]

for p in PAGES:
    html = page(slug=p["slug"], title=p["title"], description=p["desc"], keywords=p["keywords"], hero_kicker=p["kicker"],
                hero_title_html=f'{p["title"]}, <em>{p["em"]}</em>', hero_lead=p["lead"], sections=p["sections"], faqs=p["faqs"],
                related=[(h, "Related", t) for h, t in p["related"]], cta_headline=p["cta_h"], cta_body=p["cta_b"], howto=p["howto"])
    write_page(p["slug"], html)
print("Batch PL complete")
