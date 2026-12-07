# -*- coding: utf-8 -*-
"""Batch ZZO (7 Dec 2026): RBI guidelines for NRIs (2026) - one hub for accounts, KYC updation, property, home loans and returning to India - priority
sweep ac387 (7 Dec) found 'rbi guidelines for nri kyc (pdf)', 'rbi guidelines for nri accounts', 'rbi guidelines for nri returning to india',
'rbi guidelines for nri investment in real estate', 'rbi guidelines for nri loans' in all 7 markets (coverage 0.40-0.50); the topics sit on separate
site pages but there is no answer-first hub (user priority: NRI taxation / FEMA consultant).
Verified / sourced: KYC periodic updation - REs give at least three advance intimations (one by letter) and three reminders after the due date
(one by letter); updation at any branch; Aadhaar OTP e-KYC and V-CIP permitted for updation; for low-risk customers whose KYC is due, transactions
are allowed while KYC is updated within one year of the due date or up to 30 June 2026, whichever is later (RBI KYC (Amendment) Directions, 12 June
2025; RBI Master Direction on KYC); NRI / PIO certification conditions sit in the Master Direction - not restated; periodic cycle years NOT stated.
Home loans - repayment by remittance from abroad or debit to NRE / FCNR(B) / NRO account (RBI Master Direction - Borrowing and Lending in INR; ICICI;
HDFC). Accounts, property, NRO repatriation (USD 1 million per financial year), returning-NRI redesignation - per existing site pages, linked. No fees."""
import advisory_lib as A
from advisory_lib import ul, table, call_box, sources
from build_lib import page, write_page

A.UPDATED = "Last updated: 7 December 2026."
SLUG = "rbi-guidelines-for-nri-2026-kyc-updation-nre-nro-fcnr-accounts-property-home-loans-repatriation-returning-to-india-fema"

P = {
    "fema": "fema-rules-for-nri-2026-savings-account-nro-property-agricultural-land-investment-repatriation-penalty.html",
    "accts": "nre-nro-fcnr-account-tax-rules.html",
    "prop": "can-nri-buy-property-in-india-residential-commercial-fema-payment-home-loan-tds-2026.html",
    "repat": "nro-to-nre-transfer-limit-tax-form-145-146-15ca-15cb-documents-usd-1-million-2026.html",
    "return": "nri-nre-nro-conversion-returning-india-2026.html",
    "demat": "nri-oci-demat-trading-account-digital-kyc-from-abroad-sebi-3-december-2026.html",
    "status": "change-nri-status-mutual-funds-demat-resident-to-nri-nri-to-resident-kyc-2026.html",
    "oci": "can-oci-open-nre-nro-account-nri-bank-accounts-tax-repatriation-2026.html",
    "consult": "fema-consultant-india-fdi-odi-nri-rbi-filings-compounding-mumbai-delhi-bangalore-pune-hyderabad-chennai-2026.html",
    "guide": "nri-taxation-india-complete-guide.html",
}
def L(k, t):
    return f'<a href="{P[k]}">{t}</a>'

C = ("WhatsApp +91 78018 87130 or email info@bharatquantumprospera.com with your country of residence, the accounts you hold in India (NRE, NRO, "
     "FCNR, demat), any property or loan, and what you need to do - KYC, buy or sell, repatriate, or return to India. Or book a call directly.")
PAGES = [dict(
    slug=SLUG,
    title="RBI Guidelines for NRIs (2026): KYC Updation, NRE / NRO / FCNR Accounts, Property, Home Loans, Repatriation and Returning to India - One FEMA Guide",
    em="the rules come from FEMA and RBI directions - this page maps each NRI question to the rule and the next step.",
    kicker="/ NRIs, OCI cardholders and families managing Indian accounts and property from abroad &middot; FEMA and RBI &middot; Updated 2026-12-07",
    lead=("<strong>RBI guidelines for NRIs come mainly from the Foreign Exchange Management Act and the RBI directions made under it, plus the RBI KYC Master Direction for banks. In short: NRIs bank through NRE (repatriable), NRO (for Indian income, with repatriation up to USD 1 million per financial year after tax) and FCNR(B) (foreign currency deposits) accounts; "
          "banks must send at least three advance notices before KYC updation falls due and three reminders after, and allow updation at any branch, through Aadhaar OTP e-KYC or video KYC (V-CIP); for low-risk customers, transactions continue while KYC is updated within one year of the due date or by 30 June 2026, whichever is later. "
          "NRIs and OCIs can buy residential and commercial property but not agricultural land, plantation or farmhouses; rupee home loans are repaid by remittance from abroad or from NRE, FCNR(B) or NRO accounts; and on return to India, NRI accounts are redesignated as resident accounts. "
          "CA Durgesh Chavda's team handles the FEMA, tax and banking steps together for NRIs and returning residents.</strong>"),
    sections=[
        ("/ The rules at a glance", "General position - check the current RBI text and your bank.",
         table(["Area", "Main rule", "Detailed guide"], [
             ["Accounts", "NRE repatriable; NRO for Indian income; FCNR(B) foreign currency deposits", L("accts", "NRE, NRO and FCNR rules")],
             ["KYC updation", "Advance notices and reminders; any branch; e-KYC and V-CIP allowed", L("demat", "NRI digital KYC")],
             ["Property", "Residential and commercial allowed; agricultural land, plantation, farmhouse not", L("prop", "can an NRI buy property")],
             ["Home loans", "Repay by remittance or from NRE, FCNR(B) or NRO", L("prop", "property and home loans")],
             ["Repatriation", "NRO balances up to USD 1 million per financial year after tax, with tax forms", L("repat", "NRO to NRE transfer")],
             ["Returning to India", "Redesignate NRI accounts as resident accounts", L("return", "NRE / NRO conversion on return")]])
         + ul("<strong>All FEMA rules for NRIs:</strong> see " + L("fema", "FEMA rules for NRI") + ".",
              "<strong>OCI cardholders:</strong> see " + L("oci", "can OCI open NRE / NRO accounts") + ".",
              "<strong>Tax side:</strong> see the " + L("guide", "NRI taxation complete guide") + ".")),
        ("/ KYC and status changes", "Where NRIs most often get stuck.",
         ul("<strong>Watch for bank notices:</strong> banks send advance intimations and reminders, including at least one letter - keep your overseas address and phone current.",
            "<strong>Digital routes:</strong> Aadhaar OTP e-KYC and video KYC are permitted for updation where your bank offers them.",
            "<strong>Low-risk accounts:</strong> transactions continue while KYC is updated within one year of the due date or by 30 June 2026, whichever is later.",
            "<strong>Change of residential status:</strong> update banks, depositories and fund houses - see " + L("status", "changing NRI status") + ".",
            "<strong>Past non-compliance:</strong> FEMA contraventions can often be regularised - see " + L("consult", "FEMA consultant") + ".")
         + call_box("NRI FEMA and banking", ["Account structure and KYC updation",
                                              "Property purchase, sale and home loan checks",
                                              "Repatriation with tax forms",
                                              "Status change and returning-NRI redesignation",
                                              "FEMA compounding where needed"],
                    "Country, accounts, property, what you need.")
         + sources("RBI - Know Your Customer (Amendment) Directions, 12 June 2025, and Master Direction on KYC; RBI - Master Direction on Borrowing and Lending in INR; FEM (Deposit) Regulations, 2016; ICICI Bank and HDFC Bank NRI home loan guides; site guides on FEMA rules for NRIs, accounts, property and repatriation.")),
    ],
    faqs=[("What are the main RBI guidelines for NRIs?", "NRIs use NRE, NRO and FCNR(B) accounts; can buy residential and commercial property but not agricultural land, plantation or farmhouses; repay rupee home loans from abroad or NRI accounts; and repatriate NRO balances up to USD 1 million per financial year after tax."),
          ("What are the RBI rules for NRI KYC updation?", "Banks give at least three advance notices and three reminders (each including a letter), allow updation at any branch, and permit Aadhaar OTP e-KYC and video KYC; low-risk customers can keep transacting while KYC is updated within one year of the due date or by 30 June 2026, whichever is later."),
          ("Can an NRI take a home loan in India?", "Yes. Rupee home loans for residential property are repaid by remittance from abroad or from NRE, FCNR(B) or NRO accounts."),
          ("Can an NRI buy agricultural land in India?", "No. NRIs and OCIs cannot buy agricultural land, plantation property or farmhouses; residential and commercial property is allowed."),
          ("What happens to NRI accounts on returning to India?", "NRE and NRO accounts are redesignated as resident accounts once you become resident; foreign currency can be held in an RFC account."),
          ("What should I send to start?", "WhatsApp +91 78018 87130 or email info@bharatquantumprospera.com with your accounts and what you need to do. Or book a call directly.")],
    related=[(P["fema"], "FEMA rules for NRI"),
             (P["accts"], "NRE, NRO and FCNR rules"),
             (P["prop"], "Can an NRI buy property in India"),
             (P["return"], "NRE / NRO conversion on return")],
    cta_h="Need help with RBI rules as an NRI?", cta_b=C,
    keywords="rbi guidelines for nri, rbi guidelines for nri kyc, rbi guidelines for nri accounts, rbi guidelines for nri returning to india, rbi guidelines for nri investment in real estate, rbi guidelines for nri loans, nri kyc updation rbi 2026, nri home loan repayment nre nro, fema rules nri property, nri re-kyc rules",
    desc="RBI guidelines for NRIs (2026): NRE, NRO and FCNR(B) accounts; KYC updation notices, e-KYC and V-CIP, and the 30 June 2026 low-risk window; property allowed and barred; home loan repayment from abroad or NRI accounts; NRO repatriation; returning to India.",
    howto={"name": "How an NRI stays compliant with RBI rules", "description": "Structure, update, transact, report.", "steps": [
        {"name": "Structure", "text": "Hold Indian income in NRO and foreign earnings in NRE or FCNR(B) accounts."},
        {"name": "Update", "text": "Keep KYC and residential status current with banks, depositories and fund houses."},
        {"name": "Transact", "text": "Buy only permitted property and repay loans through permitted channels."},
        {"name": "Repatriate", "text": "Repatriate NRO funds within the annual limit with the tax forms, and redesignate accounts on return."}]})]

for p in PAGES:
    html = page(slug=p["slug"], title=p["title"], description=p["desc"], keywords=p["keywords"], hero_kicker=p["kicker"],
                hero_title_html=f'{p["title"]}, <em>{p["em"]}</em>', hero_lead=p["lead"], sections=p["sections"], faqs=p["faqs"],
                related=[(h, "Related", t) for h, t in p["related"]], cta_headline=p["cta_h"], cta_body=p["cta_b"], howto=p["howto"])
    write_page(p["slug"], html)
print("Batch ZZO complete")
