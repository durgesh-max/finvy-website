# -*- coding: utf-8 -*-
"""Batch PM (30 Nov 2026): Books of accounts for a sole proprietorship and professionals in India (old section 44AA) - non-specified
business or profession by an individual or HUF keeps books where income exceeded 2.5 lakh or turnover / gross receipts exceeded 25
lakh in any of the three preceding years (lower limits apply to firms and others); also where presumptive income is declared below
the presumptive rate and total income exceeds the exemption limit; specified professions (legal, medical, engineering, architecture,
accountancy, technical consultancy, interior decoration, film artists, company secretaries, IT and other notified professions) keep
books, with the prescribed books under Rule 6F where gross receipts exceed 1.5 lakh (sources differ on the 'each year / any year'
test - check the rule text), including a daily case register and drug inventory for the medical profession; books retained for six
years from the end of the relevant assessment year (Rule 6F); penalty up to 25,000 for failure to keep or retain books (old section
271A, statutory penalty - allowed under the user's 27 Nov rule); tax audit is a separate test. Income-tax Act, 2025 from 1 April 2026 -
rules continue under new section numbers (not quoted).
Demand: sweep ac315 (30 Nov 2026), all 7 markets: 'books of accounts for sole proprietorship' (coverage 0.50). No dedicated books of
accounts page on the site (44AA mentioned only in passing on presumptive, advance tax and regime pages). Proprietors and
professionals hire CAs for bookkeeping. User steer 26 Nov 2026.
Facts (verified by web search 30 Nov 2026 - Income Tax Department page on maintenance of books of accounts, Angel One, 5paisa,
BankBazaar, ClearTax on books and audit for freelancers, Taxguru on compulsory maintenance, CAclubindia on 44AA under presumptive
taxation, ICMAI presentation, Scripbox). The 2.5 lakh / 25 lakh / 1.5 lakh limits and the 25,000 penalty are statutory thresholds and
penalties, not prices or fees. No portal menu paths. advisory_lib.contact() is not used."""
import advisory_lib as A
from advisory_lib import ul, table, call_box, sources
from build_lib import page, write_page

A.UPDATED = "Last updated: 30 November 2026."
SLUG = "books-of-accounts-for-sole-proprietorship-india-section-44aa-limits-2-5-lakh-25-lakh-specified-profession-rule-6f-retention-penalty-271a-2026"

C = ("WhatsApp +91 78018 87130 or email info@bharatquantumprospera.com with your business or profession, turnover or gross "
     "receipts and income for the last three years, whether you use the presumptive scheme, how you keep records today, and "
     "your GST registration if any. Or book a call directly.")
PAGES = [dict(
    slug=SLUG,
    title="Books of Accounts for a Sole Proprietorship in India (2026): Section 44AA Limits, Specified Professions, Rule 6F Books, Six-Year Retention and Penalty",
    em="who must keep books, which books, and for how long.",
    kicker="/ Sole proprietors, freelancers and professionals &middot; Books of accounts &middot; Updated 2026-11-30",
    lead=("<strong>An individual or HUF running a business must keep books of accounts where income exceeded 2.5 lakh or turnover exceeded 25 lakh in any of the three preceding years, or where income lower than the presumptive rate is declared above the exemption limit. "
          "Specified professionals - doctors, lawyers, engineers, architects, accountants and others - must keep books, with prescribed books under Rule 6F above the receipts limit. "
          "Books are kept for six years, and failure can attract a penalty of up to 25,000.</strong>"),
    sections=[
        ("/ Who must keep books", "Business, profession and presumptive cases.",
         table(["Situation", "Books required?"], [
             ["Individual / HUF business or non-specified profession - income above 2.5 lakh or turnover above 25 lakh in any of the three preceding years", "Yes"],
             ["Firms, LLPs, companies and others", "Yes, at lower limits"],
             ["Presumptive scheme used, income declared at or above the presumptive rate", "No detailed books needed"],
             ["Income declared below the presumptive rate and total income above the exemption limit", "Yes - and usually tax audit"],
             ["Specified profession (medical, legal, engineering, architecture, accountancy, technical consultancy, interior decoration, film, company secretary, IT and notified)", "Yes; prescribed books under Rule 6F above the 1.5 lakh receipts limit"],
             ["New business or profession", "Yes, where income or receipts are expected to exceed the limits"]])
         + ul("<strong>Prescribed books for professionals:</strong> cash book, journal (on mercantile system), ledger, carbon or copies of bills issued and original bills of expenses; doctors also keep a daily case register and an inventory of drugs.",
              "<strong>Law in force:</strong> FY 2025-26 is under the Income-tax Act, 1961; from 1 April 2026 the same rules continue under new section numbers of the Income-tax Act, 2025.")),
        ("/ Practical points", "Keeping books that hold up.",
         ul("<strong>Retention:</strong> keep books and documents for six years from the end of the relevant assessment year - longer if an assessment or appeal is pending.",
            "<strong>Place:</strong> books are kept at the principal place of business; electronic books are accepted if they can be produced.",
            "<strong>Penalty:</strong> failure to keep or retain books can attract a penalty of up to 25,000, unless reasonable cause is shown.",
            "<strong>Tax audit is separate:</strong> books are a record-keeping test; audit depends on turnover, receipts and presumptive declarations - see the tax audit page.",
            "<strong>GST records:</strong> GST-registered businesses keep separate statutory records of supplies, stock and credit - reconcile them with the books.",
            "<strong>Cash discipline:</strong> cash receipt and payment limits apply, and cash-heavy records invite notices - keep bank trails.")
         + call_box("Bookkeeping and compliance", ["Check whether books are required",
                                                   "Set up books and Rule 6F records",
                                                   "Monthly bookkeeping and reconciliation",
                                                   "GST and income tax record matching",
                                                   "Audit and return filing"],
                    "Business or profession, three-year figures, presumptive use, GST.")
         + sources("Income-tax Act, 1961 and Income-tax Act, 2025; Income-tax Rules, Rule 6F; Income Tax Department page on maintenance of books of accounts; Angel One, 5paisa, BankBazaar, ClearTax, Taxguru, CAclubindia, ICMAI and Scripbox notes; site presumptive scheme, tax audit, income tax for doctors and bookkeeping services pages.")),
    ],
    faqs=[("Is it compulsory for a sole proprietor to maintain books of accounts?", "Yes, where income exceeded 2.5 lakh or turnover exceeded 25 lakh in any of the three preceding years, or where income lower than the presumptive rate is declared and total income is above the exemption limit."),
          ("Which professionals must keep books of accounts?", "Specified professionals - medical, legal, engineering, architecture, accountancy, technical consultancy, interior decoration, film artists, company secretaries, IT and other notified professions. Prescribed books under Rule 6F apply above the receipts limit."),
          ("Do I need books if I use the presumptive scheme?", "No detailed books are needed if you declare income at or above the presumptive rate within the limits. Declaring lower income with total income above the exemption limit brings back books and usually audit."),
          ("How long should books of accounts be kept?", "Six years from the end of the relevant assessment year, and longer if an assessment or appeal is pending."),
          ("What is the penalty for not maintaining books of accounts?", "A penalty of up to 25,000 can be levied for failure to keep or retain books, unless reasonable cause is shown."),
          ("What should I send to start?", "WhatsApp +91 78018 87130 or email info@bharatquantumprospera.com with your business or profession, three-year figures, presumptive use and GST details. Or book a call directly.")],
    related=[("best-ca-section-44ad-44ada-presumptive-scheme-india.html", "Presumptive scheme 44AD / 44ADA"),
             ("form-3ca-3cb-3cd-tax-audit-india-2026-checklist.html", "Tax audit checklist"),
             ("accounting-bookkeeping-services-online-india-small-business-gst-tds-reconciliation-mis-year-end-near-me-2026.html", "Accounting and bookkeeping services"),
             ("income-tax-for-doctors-india-2026-section-44ada-presumptive-50-percent-75-lakh-tax-audit-books-44aa-consultant-tds-salaried-doctor-itr.html", "Income tax for doctors")],
    cta_h="Not sure if you need books?", cta_b=C,
    keywords="books of accounts for sole proprietorship, section 44aa, books of accounts limit 2.5 lakh 25 lakh, specified profession books, rule 6f books of accounts, books of accounts retention 6 years, penalty 271a, maintenance of books of accounts india, books for freelancers, 44aa presumptive",
    desc="Books of accounts for a sole proprietorship in India: required where income exceeded 2.5 lakh or turnover 25 lakh in any of three preceding years, or presumptive income is declared lower; specified professions and Rule 6F; six-year retention; penalty up to 25,000.",
    howto={"name": "How to work out your books of accounts obligation", "description": "Test, set up, keep, retain.", "steps": [
        {"name": "Check the limits", "text": "Income above 2.5 lakh or turnover above 25 lakh in any of the last three years, or lower presumptive income."},
        {"name": "Check your profession", "text": "Specified professions keep books; prescribed Rule 6F books above the receipts limit."},
        {"name": "Set up the books", "text": "Cash book, journal, ledger, bill copies; case register and drug inventory for doctors."},
        {"name": "Retain six years", "text": "Keep books at the principal place of business for six years from the end of the assessment year."}]})]

for p in PAGES:
    html = page(slug=p["slug"], title=p["title"], description=p["desc"], keywords=p["keywords"], hero_kicker=p["kicker"],
                hero_title_html=f'{p["title"]}, <em>{p["em"]}</em>', hero_lead=p["lead"], sections=p["sections"], faqs=p["faqs"],
                related=[(h, "Related", t) for h, t in p["related"]], cta_headline=p["cta_h"], cta_body=p["cta_b"], howto=p["howto"])
    write_page(p["slug"], html)
print("Batch PM complete")
