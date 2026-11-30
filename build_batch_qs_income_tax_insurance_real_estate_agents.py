# -*- coding: utf-8 -*-
"""Batch QS (30 Nov 2026): Income tax for insurance agents and commission / real estate agents in India - commission is business income;
the presumptive scheme of section 44AD is not available to a person earning income in the nature of commission or brokerage (Income Tax
Department guidance), so agents compute profit under normal provisions, claim actual expenses (travel, office, phone, staff, sub-agent
payouts) supported by records, and generally file ITR-3 (form choice follows from business income not on presumptive basis - stated as
'generally'); a long-standing CBDT instruction allows life insurance agents with small commission an ad hoc expense deduction instead of
actual expenses (limits not quoted - check); TDS on insurance commission (old section 194D) cut from 5% to 2% for non-company payees with
threshold raised from 15,000 to 20,000 from 1 April 2025; TDS on other commission / brokerage (old section 194H) 2% with threshold 20,000;
claim TDS credit from Form 26AS / AIS; advance tax if liability crosses the threshold; tax audit if turnover (gross commission) crosses
the old section 44AB limit; books under old section 44AA; GST: insurance agent services taxed under reverse charge by the insurer, real
estate brokerage under forward charge with registration above the threshold (see GST pages); from Tax Year 2026-27 these rules continue
under new section numbers of the Income-tax Act, 2025 (rates per sources unchanged).
Demand: sweep ac328 (30 Nov 2026), all 7 markets: 'income tax for insurance agent', 'tax deductions for insurance agents', 'tax for real
estate agents' (0.40-0.50). Site has GST pages on commission agents and brokerage but no income tax page for agents. LIC / insurance
agents, mutual fund distributors and property brokers need a CA. User steer 26 Nov 2026.
Facts (verified by web search 30 Nov 2026 - Income Tax Department pages on presumptive taxation and businesses not eligible for 44AD,
ClearTax on ITR for insurance agents and 194D, CAclubindia on taxation of insurance agents' commission and TDS on commission FY 2025-26,
Deloitte Budget table, Taxmann on Finance Bill 2025 TDS changes, Bajaj Finserv on 194D / 194H, Taxguru on 194H amendment). No prices or
fees; ad hoc deduction limits not quoted; no portal menu paths. advisory_lib.contact() is not used."""
import advisory_lib as A
from advisory_lib import ul, table, call_box, sources
from build_lib import page, write_page

A.UPDATED = "Last updated: 30 November 2026."
SLUG = "income-tax-for-insurance-agents-and-real-estate-agents-india-commission-income-44ad-not-allowed-194d-2-percent-194h-tds-expenses-itr-3-2026"

C = ("WhatsApp +91 78018 87130 or email info@bharatquantumprospera.com with your commission statements from insurers, AMCs or "
     "developers, Form 26AS / AIS, your expenses (travel, office, phone, staff, sub-agent payouts), last year's ITR and whether you "
     "are registered under GST. Or book a call directly.")
PAGES = [dict(
    slug=SLUG,
    title="Income Tax for Insurance Agents and Real Estate Agents in India (2026): Commission Income, Why 44AD Is Not Allowed, 2% TDS Under 194D / 194H, Expenses and ITR-3",
    em="commission is business income - and the easy presumptive route is closed.",
    kicker="/ LIC and insurance agents, mutual fund distributors, property brokers, commission agents &middot; Income tax &middot; Updated 2026-11-30",
    lead=("<strong>Commission earned by insurance agents, distributors and property brokers is business income, and the presumptive scheme under section 44AD is not available to anyone earning commission or brokerage. "
          "So agents work out actual profit - commission less genuine expenses backed by records - and generally file ITR-3. "
          "TDS on insurance commission and on other commission or brokerage is 2% from 1 April 2025, with a 20,000 threshold, and the credit is claimed in the return.</strong>"),
    sections=[
        ("/ How agents are taxed", "Key rules.",
         table(["Point", "Position"], [
             ["Nature of income", "Business income (commission / brokerage)"],
             ["Presumptive 44AD", "Not available for commission or brokerage income"],
             ["Expenses", "Actual expenses with records - travel, office, phone, staff, sub-agent payouts"],
             ["TDS on insurance commission (old 194D)", "2% for non-company payees from 1 April 2025; threshold 20,000"],
             ["TDS on other commission / brokerage (old 194H)", "2%; threshold 20,000"],
             ["Return form", "Generally ITR-3 (business income on normal basis)"],
             ["From Tax Year 2026-27", "Continues under new section numbers of the Income-tax Act, 2025"]])
         + ul("<strong>Small life insurance agents:</strong> a long-standing CBDT instruction allows an ad hoc expense deduction for agents with small commission instead of proving actual expenses - check whether it fits your case.",
              "<strong>Tax audit and books:</strong> books of account and tax audit apply when commission and income cross the statutory limits - see the books of accounts page.")),
        ("/ Practical points", "Pay tax on profit, not on gross commission.",
         ul("<strong>Keep records:</strong> bills for travel, fuel, phone, office rent and staff, and proof of sub-agent payouts - they reduce taxable profit.",
            "<strong>Match TDS:</strong> reconcile commission and TDS with Form 26AS / AIS before filing.",
            "<strong>Advance tax:</strong> pay instalments if the year's tax crosses the threshold - commission agents often miss the December and March dates.",
            "<strong>Regime choice:</strong> compare new and old regimes; business income earners have limits on switching back and forth.",
            "<strong>GST:</strong> insurers pay GST on agent commission under reverse charge; property brokers register and charge GST above the threshold - see the GST pages.",
            "<strong>Salaried and agent:</strong> part-time agents with a job still report commission as business income in ITR-3.")
         + call_box("Agent tax help", ["Profit computation with expenses",
                                       "TDS and AIS reconciliation",
                                       "ITR-3 filing",
                                       "Advance tax planning",
                                       "GST registration and returns for brokers"],
                    "Commission statements, 26AS / AIS, expenses, last ITR, GST status.")
         + sources("Income-tax Act, 1961 and Income-tax Act, 2025; Income Tax Department guidance on presumptive taxation and businesses not eligible for section 44AD; Finance Act 2025 TDS changes (Deloitte, Taxmann, Taxguru analyses); ClearTax and CAclubindia notes on taxation of insurance agents and TDS on commission; site GST on commission agents, GST on real estate brokerage and books of accounts pages.")),
    ],
    faqs=[("Can an insurance agent use section 44AD?", "No. The presumptive scheme under section 44AD is not available to a person earning income in the nature of commission or brokerage, so insurance agents compute actual profit."),
          ("What is the TDS rate on insurance commission?", "2% for payees other than companies from 1 April 2025, when commission in the year exceeds 20,000 (old section 194D)."),
          ("Which ITR should an insurance agent file?", "Generally ITR-3, since commission is business income computed on the normal basis rather than presumptively."),
          ("What expenses can a commission agent claim?", "Genuine business expenses with records - travel, fuel, phone, office rent, staff salaries and sub-agent payouts, among others."),
          ("Do real estate agents pay GST?", "Property brokers providing services charge GST under forward charge once registration is required. Insurance agent commission is taxed under reverse charge by the insurer."),
          ("What should I send to start?", "WhatsApp +91 78018 87130 or email info@bharatquantumprospera.com with commission statements, 26AS / AIS, expenses, last ITR and GST status. Or book a call directly.")],
    related=[("gst-on-commission-agents-india-insurance-agent-lic-rcm-mutual-fund-distributor-18-percent-agriculture-commission-section-24-2026.html", "GST on commission agents"),
             ("gst-on-real-estate-brokerage-india-18-percent-commission-sale-rental-property-broker-itc-rera-agent-registration-tds-2026.html", "GST on real estate brokerage"),
             ("books-of-accounts-for-sole-proprietorship-india-section-44aa-limits-2-5-lakh-25-lakh-specified-profession-rule-6f-retention-penalty-271a-2026.html", "Books of accounts for proprietors"),
             ("advance-tax-q3-december-15-2026-india.html", "Advance tax by 15 December")],
    cta_h="Earning commission income?", cta_b=C,
    keywords="income tax for insurance agent, insurance agent tax india, lic agent income tax, tax for real estate agents india, commission income tax, 44ad for commission agent, 194d tds rate 2 percent, 194h tds commission, itr for insurance agent, tax deductions for insurance agents",
    desc="Income tax for insurance and real estate agents: commission is business income; section 44AD not available for commission or brokerage; actual expenses with records; TDS 2% under 194D / 194H from 1 April 2025 with 20,000 threshold; generally ITR-3; advance tax, books, audit and GST points.",
    howto={"name": "How agents should file income tax", "description": "Collect, compute, reconcile, file.", "steps": [
        {"name": "Collect statements", "text": "Commission statements and Form 26AS / AIS for the year."},
        {"name": "Compute profit", "text": "Commission less genuine expenses with records."},
        {"name": "Reconcile TDS", "text": "Match TDS deducted at 2% with 26AS / AIS."},
        {"name": "File ITR-3", "text": "Report business income and claim TDS credit; pay advance tax next year."}]})]

for p in PAGES:
    html = page(slug=p["slug"], title=p["title"], description=p["desc"], keywords=p["keywords"], hero_kicker=p["kicker"],
                hero_title_html=f'{p["title"]}, <em>{p["em"]}</em>', hero_lead=p["lead"], sections=p["sections"], faqs=p["faqs"],
                related=[(h, "Related", t) for h, t in p["related"]], cta_headline=p["cta_h"], cta_body=p["cta_b"], howto=p["howto"])
    write_page(p["slug"], html)
print("Batch QS complete")
