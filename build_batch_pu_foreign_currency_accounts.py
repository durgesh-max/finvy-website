# -*- coding: utf-8 -*-
"""Batch PU (30 Nov 2026): Types of foreign currency accounts a resident can hold in India - EEFC (Exchange Earners' Foreign Currency)
account for exporters, freelancers and other foreign exchange earners, opened with an authorised dealer bank under Schedule I to FEMA
10(R)/2015-RB (Foreign Currency Accounts by a person resident in India Regulations, 2015, amended up to 15 January 2025); credit from
eligible foreign exchange earnings; maintained as a non-interest bearing current account; balances usable for permissible current and
capital account transactions; exporters can repay packing credit from EEFC balances to the extent exports have taken place; no
fund-based or non-fund-based credit against EEFC balances; rupee claim settlements from ECGC / insurers are not eligible credits; RFC
(Resident Foreign Currency) account for returning NRIs - NRE and FCNR(B) balances can move into it, and balances can be used freely
outside India; RFC(D) account for foreign currency notes / travellers cheques brought from abroad; foreign currency accounts outside
India for exporters and individuals within the regulations / LRS; deciding when to convert to rupees; tax on export income unchanged
by where it is parked; GST export of services needs realisation in convertible foreign exchange.
Demand: sweep ac320 (30 Nov 2026), all 7 markets: 'types of foreign currency accounts in india' (coverage 0.50), 'foreign currency
account in india'. Site covers receiving payment from foreign clients, FIRC / purpose codes, Wise / PayPal balances and NRI accounts,
but no page on resident foreign currency accounts (EEFC / RFC). Exporters, freelancers and returning NRIs need advice. User steer 26
Nov 2026.
Facts (verified by web search 30 Nov 2026 - RBI Master Direction on Deposits and Accounts (updated 9 October 2025), FEMA 10(R) as
amended up to 15 January 2025, RBI FAQ on foreign currency accounts (16 January 2025), RBI Master Direction on Export of Goods and
Services). Exact percentages of credit, interest rates and overseas account repatriation timelines are not quoted beyond the
non-interest current account rule; no prices or fees, no portal menu paths. advisory_lib.contact() is not used."""
import advisory_lib as A
from advisory_lib import ul, table, call_box, sources
from build_lib import page, write_page

A.UPDATED = "Last updated: 30 November 2026."
SLUG = "types-of-foreign-currency-accounts-in-india-eefc-account-rules-exporters-freelancers-rfc-account-returning-nri-fema-10r-2026"

C = ("WhatsApp +91 78018 87130 or email info@bharatquantumprospera.com with what foreign currency you receive (export of goods or "
     "services, freelance fees, salary, pension, investments), how you receive it today, whether you have returned to India from "
     "abroad, and your bank. Or book a call directly.")
PAGES = [dict(
    slug=SLUG,
    title="Types of Foreign Currency Accounts in India (2026): EEFC Account for Exporters and Freelancers, RFC Account for Returning NRIs, and FEMA Rules",
    em="keep foreign earnings in foreign currency - within FEMA's rules.",
    kicker="/ Exporters, freelancers, consultants and returning NRIs &middot; FEMA accounts &middot; Updated 2026-11-30",
    lead=("<strong>Residents can hold foreign currency in India through specific accounts under FEMA 10(R): an EEFC account for exporters, freelancers and other foreign exchange earners, and an RFC account for returning NRIs, among others. "
          "An EEFC account is a non-interest bearing current account; balances can be used for permitted payments, but no loans can be taken against them. "
          "Returning NRIs can move NRE and FCNR(B) balances into an RFC account and use those balances freely outside India.</strong>"),
    sections=[
        ("/ The main accounts", "Who can open what.",
         table(["Account", "Who and what"], [
             ["EEFC (Exchange Earners' Foreign Currency)", "Residents earning foreign exchange - exporters of goods or services, freelancers, consultants; non-interest current account with an authorised dealer bank"],
             ["RFC (Resident Foreign Currency)", "Returning NRIs - NRE and FCNR(B) balances and foreign assets can be held; usable freely outside India"],
             ["RFC(D)", "Residents holding foreign currency notes or travellers cheques brought from abroad"],
             ["Foreign currency accounts outside India", "Permitted for exporters and individuals within FEMA regulations and LRS, with conditions"],
             ["Not allowed against EEFC", "Fund-based or non-fund-based credit facilities against EEFC balances"]])
         + ul("<strong>Legal basis:</strong> FEMA 10(R)/2015-RB on foreign currency accounts by residents, amended up to 15 January 2025, and the RBI Master Direction on Deposits and Accounts.",
              "<strong>Tax does not change:</strong> export and freelance income is taxed the same whether it sits in an EEFC account or is converted to rupees.")),
        ("/ Practical points", "Using the accounts well.",
         ul("<strong>Why EEFC:</strong> avoid double conversion when you pay foreign vendors, subscriptions or travel from foreign earnings, and choose when to convert to rupees.",
            "<strong>Exporters:</strong> packing credit can be repaid from EEFC balances to the extent exports have taken place; insurance or ECGC rupee settlements are not eligible credits.",
            "<strong>Freelancers:</strong> keep FIRA / bank advice for each receipt - it supports export of services for GST and the purpose code reported.",
            "<strong>Returning NRIs:</strong> review NRE and FCNR(B) deposits on change of residency - convert to resident accounts or move to RFC as allowed.",
            "<strong>Platform balances:</strong> balances in Wise, Payoneer or PayPal are not EEFC accounts - check foreign asset reporting in the return.",
            "<strong>Bank processes differ:</strong> documentation and credit rules vary by bank - check with your authorised dealer bank.")
         + call_box("Foreign currency account help", ["Choosing EEFC, RFC or conversion",
                                                     "Export and freelance receipt documentation",
                                                     "Returning NRI account changes",
                                                     "GST export of services and LUT",
                                                     "Foreign asset reporting in the return"],
                    "Foreign income type, current receipt route, residency, bank.")
         + sources("FEMA 10(R)/2015-RB as amended up to 15 January 2025; RBI Master Direction - Deposits and Accounts (updated 9 October 2025); RBI FAQ on foreign currency accounts (January 2025); RBI Master Direction - Export of Goods and Services; site foreign client payments, FIRC and purpose code, platform balances and returning NRI pages.")),
    ],
    faqs=[("What types of foreign currency accounts can a resident open in India?", "Mainly an EEFC account for foreign exchange earners, an RFC account for returning NRIs, and an RFC(D) account for foreign currency notes brought from abroad, plus accounts outside India in permitted cases."),
          ("Who can open an EEFC account?", "Residents earning foreign exchange - exporters of goods or services, freelancers, consultants and similar earners - with an authorised dealer bank under Schedule I to FEMA 10(R)."),
          ("Does an EEFC account earn interest?", "No. An EEFC account is maintained as a non-interest bearing current account."),
          ("Can I take a loan against my EEFC balance?", "No. Fund-based or non-fund-based credit facilities cannot be granted against EEFC balances, though exporters can repay packing credit from them to the extent exports have taken place."),
          ("What is an RFC account?", "A Resident Foreign Currency account for returning NRIs. NRE and FCNR(B) balances can be moved into it, and balances can be used freely outside India."),
          ("What should I send to start?", "WhatsApp +91 78018 87130 or email info@bharatquantumprospera.com with your foreign income type, how you receive it, residency status and bank. Or book a call directly.")],
    related=[("how-to-receive-payment-from-foreign-clients-in-india-purpose-code-fira-firc-gst-2026.html", "Receive payment from foreign clients"),
             ("wise-payoneer-paypal-revolut-balance-schedule-fa-freelancer-fast-ds.html", "Wise, Payoneer and PayPal balances"),
             ("gst-on-export-of-services-lut-without-lut-invoice-format-refund-freelancer-startup-2026.html", "GST on export of services"),
             ("fema-services-export-edf-relief-freelancers-10-lakh-rbi-amendment-2-november-2026.html", "FEMA services export relief")],
    cta_h="Earning in foreign currency?", cta_b=C,
    keywords="types of foreign currency accounts in india, eefc account, eefc account rules, eefc account for freelancers, rfc account returning nri, resident foreign currency account, fema 10r foreign currency accounts, foreign currency account in india, eefc interest, eefc packing credit",
    desc="Types of foreign currency accounts in India: EEFC account for exporters and freelancers (non-interest current account, no loans against balance), RFC account for returning NRIs (NRE / FCNR balances, usable abroad), RFC(D); FEMA 10(R) amended to January 2025.",
    howto={"name": "How to choose a foreign currency account in India", "description": "Identify, open, document, report.", "steps": [
        {"name": "Identify your inflow", "text": "Export or freelance earnings, returning NRI funds, or currency notes."},
        {"name": "Open the right account", "text": "EEFC for earners, RFC for returning NRIs, RFC(D) for notes - with an authorised dealer bank."},
        {"name": "Document each receipt", "text": "Keep FIRA / bank advice and purpose codes for GST and FEMA."},
        {"name": "Report correctly", "text": "Tax is unchanged; report foreign assets and platform balances where required."}]})]

for p in PAGES:
    html = page(slug=p["slug"], title=p["title"], description=p["desc"], keywords=p["keywords"], hero_kicker=p["kicker"],
                hero_title_html=f'{p["title"]}, <em>{p["em"]}</em>', hero_lead=p["lead"], sections=p["sections"], faqs=p["faqs"],
                related=[(h, "Related", t) for h, t in p["related"]], cta_headline=p["cta_h"], cta_body=p["cta_b"], howto=p["howto"])
    write_page(p["slug"], html)
print("Batch PU complete")
