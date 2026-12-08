# -*- coding: utf-8 -*-
"""Batch ZZZZT (8 Dec 2026): Purpose code for repatriation of funds from an NRO account - S0014 (Repatriation of Non-Resident Deposits)
vs S1301 (family maintenance and savings) vs S1402, documents, USD 1 million per financial year, Form 145 / Form 146 (replaced 15CA / 15CB
from 1 April 2026).
Priority sweep ac412 (8 Dec) found 'repatriation of funds from nro account purpose code' and 'application for repatriation of funds from nro
account idfc' in all 7 markets (coverage 0.50); site has purpose-code list pages and repatriation pages, but none names S0014 or answers the
NRO purpose-code question (user priority: NRI taxation, FEMA).
Sourced: RBI purpose code list - S0014 'Repatriation of Non-Resident Deposits'; IDFC FIRST Bank purpose-code documentation - S0014 for
remittance of current income from NRO, S1301 family maintenance and savings; HDFC Bank outward purpose-code list (S1301); Razorpay and
XFlow guides; banks differ on the code for NRO repatriation - attributed, follow the bank's form. ESAF and IDFC checklists - Form 15CA
(now Form 145) mandatory, 15CB (now Form 146) as applicable, NRO repatriation declaration for USD 1 million per financial year, proof of
source (e.g. sale deed); Application cum A2 form. Form 145 / 146 naming and USD 1 million already used on site. No bank charges; no fees."""
import advisory_lib as A
from advisory_lib import ul, table, call_box, sources
from build_lib import page, write_page

A.UPDATED = "Last updated: 8 December 2026."
SLUG = "purpose-code-for-repatriation-of-funds-from-nro-account-2026-s0014-vs-s1301-form-145-146-usd-1-million-documents-property-sale-rent-nri"

P = {
    "rep": "repatriate-money-from-india-to-abroad-nro-usd-1-million-15ca-15cb-2026.html",
    "usa": "how-to-repatriate-money-from-india-to-usa-nro-usd-1-million-form-145-146-property-sale-inheritance-tax-form-3520-2026.html",
    "out": "outward-remittance-purpose-code-list-india-2026-s1301-family-maintenance-s1302-gift-s0305-education-s1099-rbi-s-codes.html",
    "in": "inward-remittance-purpose-codes-list-india-2026-p0802-software-consultancy-p0803-p1005-p1006-p1007-p1301-for-freelancers-and-service-exporters.html",
    "fema": "fema-rules-for-nri-2026-savings-account-nro-property-agricultural-land-investment-repatriation-penalty.html",
    "close": "how-to-close-nri-bank-account-from-abroad-nre-nro-closure-letter-form-repatriate-balance-usd-1-million-form-145-146-returning-nri-2026.html",
    "oci": "can-oci-open-nre-nro-account-nri-bank-accounts-tax-repatriation-2026.html",
}
def L(k, t):
    return f'<a href="{P[k]}">{t}</a>'

C = ("WhatsApp +91 78018 87130 or email info@bharatquantumprospera.com with the amount, where the NRO money came from (property sale, rent, "
     "dividends, inheritance, pension), the bank, your country of residence and whether tax has been deducted. Or book a call directly.")
PAGES = [dict(
    slug=SLUG,
    title="Purpose Code for Repatriation of Funds from an NRO Account (2026): S0014 vs S1301, Form 145 / 146 and Documents",
    em="the code tells the bank why the money is leaving - pick the wrong one and the remittance stalls.",
    kicker="/ NRIs and OCIs sending NRO money abroad &middot; NRI tax and FEMA &middot; Updated 2026-12-08",
    lead=("<strong>For moving money from an NRO account to your account abroad, the RBI purpose code most banks use is S0014 - Repatriation of Non-Resident Deposits. Some banks instead ask for S1301 (remittance for family maintenance and savings) or a code tied to the income, such as S1402 for interest on non-resident deposits, so always use the code on your own bank's form. "
          "The code is only one part of the request. NRO repatriation is capped at USD 1 million per financial year (April to March) and the bank will want a repatriation application with a USD 1 million declaration, proof of where the money came from (for a property sale, the sale deed), and the tax forms: Form 145 online (which replaced Form 15CA from 1 April 2026) and, where needed, a chartered accountant's certificate in Form 146 (which replaced Form 15CB). "
          "CA Durgesh Chavda's team prepares the CA certificate, checks the tax on the funds and works with your bank so the NRO repatriation goes through first time.</strong>"),
    sections=[
        ("/ Which purpose code to use", "Common NRO remittances and the codes banks ask for.",
         table(["What you are sending", "Code banks commonly use", "Note"], [
             ["NRO balance to your own account abroad", "S0014 - Repatriation of Non-Resident Deposits", "Some banks use another code - follow the bank form"],
             ["Current income (rent, dividend, pension) from NRO", "S0014 at some banks", "IDFC FIRST lists S0014 for current income from NRO"],
             ["Money for family maintenance abroad", "S1301 - family maintenance and savings", "Documents differ from S0014"],
             ["Interest on non-resident deposits", "S1402", "Used by some banks for interest remittances"],
             ["Property sale proceeds", "Usually S0014 with sale documents", "Counts towards the USD 1 million limit"]])
         + ul("<strong>Full lists:</strong> see " + L("out", "outward remittance purpose codes") + " and, for money coming in, " + L("in", "inward remittance purpose codes") + ".",
              "<strong>NRE and FCNR balances</strong> are freely repatriable; the USD 1 million limit and source checks are about NRO money.")),
        ("/ Documents, limits and tax", "What the bank checks before it releases NRO money.",
         ul("<strong>USD 1 million per financial year:</strong> covers NRO balances, including property sale proceeds - see " + L("rep", "repatriating money from India") + " and " + L("usa", "repatriating to the USA") + ".",
            "<strong>Form 145 and Form 146:</strong> Form 145 is filed online for the remittance; a CA certificate in Form 146 is needed where the taxable remittance exceeds INR 5 lakh in the tax year.",
            "<strong>Source of funds:</strong> sale deed, rent agreements, dividend statements, succession papers or pension records, matched to bank credits.",
            "<strong>Tax first:</strong> the bank expects tax on the income or capital gain to be paid or deducted before the money leaves.",
            "<strong>Bank forms:</strong> banks use an application cum A2 form or their own NRO repatriation request; requirements vary by bank.",
            "<strong>Related:</strong> " + L("fema", "FEMA rules for NRIs") + ", " + L("close", "closing an NRI account from abroad") + " and " + L("oci", "NRE and NRO accounts for OCIs") + ".")
         + call_box("NRO repatriation help", ["Purpose code and bank form check",
                                             "Form 146 CA certificate",
                                             "Form 145 filing",
                                             "Tax on property sale or income",
                                             "USD 1 million limit planning"],
                    "Amount, source, bank, country.")
         + sources("RBI - purpose codes for reporting forex transactions (S0014 Repatriation of Non-Resident Deposits); IDFC FIRST Bank - purpose-code-wise documentation; HDFC Bank - list of outward remittance purpose codes; ESAF Small Finance Bank - purpose-code-wise checklist; Razorpay and XFlow guides on S0014; site guides on repatriation and Forms 145 and 146.")),
    ],
    faqs=[("What is the purpose code for repatriation of funds from an NRO account?", "Most banks use S0014, Repatriation of Non-Resident Deposits. Some use S1301 or an income-specific code, so use the code on your bank's form."),
          ("What is the difference between S0014 and S1301?", "S0014 is for repatriating non-resident deposit balances to your account abroad; S1301 is remittance for family maintenance and savings. Banks ask for different documents for each."),
          ("How much can I repatriate from an NRO account?", "Up to USD 1 million per financial year (April to March), including property sale proceeds, after tax is paid or deducted."),
          ("Do I need Form 15CA and 15CB for NRO repatriation?", "From 1 April 2026 these are Form 145 and Form 146. Form 145 is filed for the remittance, and a CA certificate in Form 146 is needed where the taxable remittance exceeds INR 5 lakh in the tax year."),
          ("What documents does the bank need?", "The bank's repatriation application with the USD 1 million declaration, proof of source such as a sale deed, Form 145, Form 146 where needed, and KYC."),
          ("What should I send to start?", "WhatsApp +91 78018 87130 or email info@bharatquantumprospera.com with the amount, source of funds and bank. Or book a call directly.")],
    related=[(P["rep"], "Repatriate money from India to abroad"),
             (P["usa"], "Repatriate money from India to the USA"),
             (P["out"], "Outward remittance purpose codes"),
             (P["fema"], "FEMA rules for NRIs")],
    cta_h="Moving NRO money abroad?", cta_b=C,
    keywords="purpose code for repatriation of funds from nro account, nro repatriation purpose code, s0014 purpose code, s0014 vs s1301, repatriation of non resident deposits, application for repatriation of funds from nro account, nro to abroad transfer purpose code, nro repatriation documents, form 145 146 nro, usd 1 million nro repatriation",
    desc="Purpose code for repatriation of funds from an NRO account (2026): S0014 Repatriation of Non-Resident Deposits vs S1301, USD 1 million per financial year, Form 145 and CA certificate Form 146 (formerly 15CA / 15CB) and the documents banks ask for.",
    howto={"name": "How to repatriate funds from an NRO account", "description": "Tax, code, forms, submit.", "steps": [
        {"name": "Tax", "text": "Confirm tax on the income or capital gain has been paid or deducted."},
        {"name": "Code", "text": "Pick the purpose code your bank asks for - usually S0014 for NRO repatriation."},
        {"name": "Forms", "text": "Get the CA certificate in Form 146 where needed and file Form 145 online."},
        {"name": "Submit", "text": "Give the bank its repatriation application, the USD 1 million declaration and source documents."}]})]

for p in PAGES:
    html = page(slug=p["slug"], title=p["title"], description=p["desc"], keywords=p["keywords"], hero_kicker=p["kicker"],
                hero_title_html=f'{p["title"]}, <em>{p["em"]}</em>', hero_lead=p["lead"], sections=p["sections"], faqs=p["faqs"],
                related=[(h, "Related", t) for h, t in p["related"]], cta_headline=p["cta_h"], cta_body=p["cta_b"], howto=p["howto"])
    write_page(p["slug"], html)
print("Batch ZZZZT complete")
