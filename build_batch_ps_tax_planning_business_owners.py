# -*- coding: utf-8 -*-
"""Batch PS (30 Nov 2026): Tax planning for business owners and professionals in India (FY 2026-27) - a planning hub linking the
site's detailed pages. Levers: presumptive taxation for small businesses at 6% of digital receipts / 8% of cash receipts (old section
44AD; turnover up to 2 crore, or 3 crore where cash receipts do not exceed 5%) and for professionals at 50% (old section 44ADA; 50
lakh, or 75 lakh where cash receipts do not exceed 5%); new regime is the default - individuals with business income can opt for the
old regime (Form 10-IEA) and can switch back only once (old section 115BAC(6)); salary to family members only for real work at fair
value; depreciation on business assets; partnership / LLP route - firm taxed at 30%, partner remuneration and interest on capital
deductible within statutory limits (old section 40(b)), partner share of profit exempt; company route - concessional 22% base rate
(old section 115BAA) with no exemptions, dividends taxed again in shareholders' hands; advance tax to avoid interest; GST input credit
hygiene and vendor compliance; capital gains reinvestment reliefs on selling business assets or property; Income-tax Act, 2025 from 1
April 2026 - provisions continue under new section numbers (not quoted).
Demand: sweep ac319 (30 Nov 2026), all 7 markets: 'tax planning for business owners' (0.50), 'tax planning strategies for business
owners' / 'tax saving strategies for business owners' (0.40), 'how to save tax on professional income' (0.50), 'tax saving for self
employed' (0.50). Site has detailed pages (presumptive scheme, 115BAA, partnership tax, audit, books, year-end planning, high salary)
but no planning hub for business owners. User steer 26 Nov 2026.
Facts (verified by web search 30 Nov 2026 - Income Tax Department page on benefits for small businessmen, RSM India Budget 2026
nutshell, Finance Bill 2026 (rates for AY 2026-27 under 115BAA / 115BAC same as enacted), Taxguru on business income under the 2025
Act, TaxHeal presumptive schemes AY 2026-27, VisaVerge on partnership firms and LLPs at 30%, CAalley Budget 2026 memo). The 44AD
2 crore / 3 crore and 44ADA limits follow Finance Act 2023 (sources online conflict - statute figures used); 6% / 8% / 50% / 30% /
22% are statutory rates (kept under the user's 27 Nov rule). No prices or fees, no portal menu paths. advisory_lib.contact() is not used."""
import advisory_lib as A
from advisory_lib import ul, table, call_box, sources
from build_lib import page, write_page

A.UPDATED = "Last updated: 30 November 2026."
SLUG = "tax-planning-for-business-owners-india-fy-2026-27-presumptive-44ad-44ada-regime-switch-family-salary-partnership-llp-company-115baa"

C = ("WhatsApp +91 78018 87130 or email info@bharatquantumprospera.com with your business or profession, turnover and profit for the "
     "last two years, share of cash receipts, current structure (proprietorship, firm, LLP or company), family members working in "
     "the business, major assets and planned purchases or sales. Or book a call directly.")
PAGES = [dict(
    slug=SLUG,
    title="Tax Planning for Business Owners and Professionals in India (FY 2026-27): Presumptive Schemes, Regime Switch, Family Salary, Firm or Company Route",
    em="the structure you choose decides most of the tax.",
    kicker="/ Proprietors, professionals, partners and founders &middot; Business tax planning &middot; Updated 2026-11-30",
    lead=("<strong>For business owners the biggest tax levers are structural: presumptive taxation (6% of digital and 8% of cash turnover for small businesses, 50% of receipts for professionals, within the limits), the choice between the new and old regime - where business owners can switch back to the new regime only once - and the choice of proprietorship, firm, LLP or company. "
          "Day-to-day levers - family salaries at fair value, depreciation, advance tax and GST credit hygiene - add to it. Every lever must rest on real transactions and records.</strong>"),
    sections=[
        ("/ Structural levers", "Where most of the saving comes from.",
         table(["Lever", "How it works"], [
             ["Presumptive scheme - business", "6% of digital receipts, 8% of cash receipts as income; turnover up to 2 crore, or 3 crore where cash receipts are within 5%"],
             ["Presumptive scheme - profession", "50% of receipts as income; up to 50 lakh, or 75 lakh where cash receipts are within 5%"],
             ["Regime choice", "New regime is default; business owners can opt for the old regime but can switch back only once"],
             ["Partnership firm or LLP", "Taxed at 30%; partner remuneration and interest on capital deductible within limits; profit share exempt for partners"],
             ["Company", "Concessional 22% base rate with no exemptions; dividends taxed again for shareholders"],
             ["Capital gains reliefs", "Reinvestment reliefs on selling property or business assets, within conditions"]])
         + ul("<strong>Compare before switching structure:</strong> conversion has its own tax and GST steps - model total tax including dividends and remuneration.",
              "<strong>Law in force:</strong> from 1 April 2026 the Income-tax Act, 2025 applies; these provisions continue under new section numbers.")),
        ("/ Day-to-day levers", "Year-round habits that cut tax and risk.",
         ul("<strong>Family members:</strong> salary or remuneration only for real work, at a fair value, paid through the bank.",
            "<strong>Depreciation:</strong> time asset purchases and keep invoices; assets used for less than half the year get half depreciation.",
            "<strong>Advance tax:</strong> pay instalments on time to avoid interest; presumptive taxpayers pay in one instalment by 15 March.",
            "<strong>GST credit hygiene:</strong> buy from compliant vendors and match purchases with the credit statement - lost credit is a direct cost.",
            "<strong>Cash discipline:</strong> cash payment limits disallow expenses, and digital receipts get the lower presumptive rate.",
            "<strong>Records:</strong> books and audit thresholds apply when you leave the presumptive scheme - see the books and audit pages.")
         + call_box("Business tax planning", ["Presumptive vs books comparison",
                                              "Regime choice and switch planning",
                                              "Proprietorship, firm, LLP or company modelling",
                                              "Advance tax and GST credit review",
                                              "Asset sale and reinvestment planning"],
                    "Business, two-year figures, cash share, structure, family, assets.")
         + sources("Income-tax Act, 2025; Finance Acts 2023-2026 and Finance Bill 2026; Income Tax Department page on benefits for small businessmen; RSM India, Taxguru, TaxHeal, VisaVerge and CAalley notes; site presumptive scheme, corporate tax regime, partnership tax, books, audit, high salary and year-end planning pages.")),
    ],
    faqs=[("How can a business owner save tax legally in India?", "Choose the right structure and scheme - presumptive taxation within the limits, the right regime, and a proprietorship, firm, LLP or company - then use family salaries at fair value, depreciation, advance tax and GST credit hygiene, all backed by records."),
          ("What is the presumptive tax rate for small businesses?", "6% of turnover received digitally and 8% of cash turnover, for turnover up to 2 crore, or 3 crore where cash receipts are within 5%."),
          ("How can professionals save tax on professional income?", "Declare 50% of receipts under the presumptive scheme within the limits, or keep books if real expenses are higher; compare regimes and consider employer-style structures only where genuine."),
          ("Can business owners switch between old and new regime every year?", "No. Individuals with business income can opt for the old regime but can switch back to the new regime only once."),
          ("Is a company better than a partnership for tax?", "Not always. A company pays a concessional 22% base rate but dividends are taxed again; a firm or LLP pays 30% with deductible partner remuneration and interest. Model both."),
          ("What should I send to start?", "WhatsApp +91 78018 87130 or email info@bharatquantumprospera.com with your business, two-year figures, cash share, structure, family involvement and assets. Or book a call directly.")],
    related=[("best-ca-section-44ad-44ada-presumptive-scheme-india.html", "Presumptive scheme 44AD / 44ADA"),
             ("section-115baa-115bab-corporate-tax-regime-india.html", "Corporate tax regime 115BAA"),
             ("partnership-firm-tax-rate-india-2026-30-percent-40b-remuneration-audit-limit-itr-5-due-date.html", "Partnership firm tax"),
             ("how-to-save-tax-on-high-salary-india-fy-2026-27-above-15-20-30-50-lakh-1-crore-new-regime-employer-nps-14-percent-surcharge-old-regime.html", "Save tax on a high salary")],
    cta_h="Running a business or practice?", cta_b=C,
    keywords="tax planning for business owners, tax saving strategies for business owners, how to save tax on professional income, tax saving for self employed, 44ad 6 percent digital, 44ada 50 percent, business income regime switch once, partnership vs company tax, family salary tax planning, fy 2026-27 business tax planning",
    desc="Tax planning for business owners in India (FY 2026-27): presumptive 6% / 8% for businesses and 50% for professionals within limits; regime switch back only once for business income; family salary at fair value; firm, LLP or company route; advance tax and GST credit hygiene.",
    howto={"name": "How business owners can plan tax", "description": "Scheme, regime, structure, habits.", "steps": [
        {"name": "Check the presumptive scheme", "text": "Compare presumptive income with actual profit and records."},
        {"name": "Choose the regime carefully", "text": "Business owners can switch back to the new regime only once."},
        {"name": "Model the structure", "text": "Proprietorship, firm, LLP or company - including dividends and remuneration."},
        {"name": "Run the habits", "text": "Family salary at fair value, depreciation, advance tax, GST credit matching."}]})]

for p in PAGES:
    html = page(slug=p["slug"], title=p["title"], description=p["desc"], keywords=p["keywords"], hero_kicker=p["kicker"],
                hero_title_html=f'{p["title"]}, <em>{p["em"]}</em>', hero_lead=p["lead"], sections=p["sections"], faqs=p["faqs"],
                related=[(h, "Related", t) for h, t in p["related"]], cta_headline=p["cta_h"], cta_body=p["cta_b"], howto=p["howto"])
    write_page(p["slug"], html)
print("Batch PS complete")
