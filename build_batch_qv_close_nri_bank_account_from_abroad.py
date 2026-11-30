# -*- coding: utf-8 -*-
"""Batch QV (30 Nov 2026): How to close an NRI bank account (NRE / NRO) from abroad - accounts can be closed by a written closure request /
bank closure form, or redesignated to a resident savings or Resident Foreign Currency (RFC) account on return; many banks accept requests
by mail or registered email with signed forms, ID and proof of overseas address, notarised or verified as the bank requires - some insist
on a branch visit (process varies by bank); deposits closed prematurely credit to the linked account of the same type (NRE deposit to NRE,
NRO deposit to NRO); NRE balances are freely repatriable; NRO balances can be repatriated after applicable tax, within the USD 1 million
per financial year limit, with Form 145 and CA certificate in Form 146 (old 15CA / 15CB) and bank forms (Form A2 / application cum
declaration); returning NRIs should redesignate NRE / NRO accounts to resident accounts on return (site returning NRI pages); before
closing - stop standing instructions, update linked investments (demat, mutual funds, PPF, insurance) and nominee details, clear TDS
issues, collect interest certificates for the ITR; interest up to closure: NRO interest taxable with TDS, NRE interest exempt while NRI
(under resident status rules check); keep closure confirmation for FATCA / foreign tax disclosure.
Demand: sweep ac329 (30 Nov 2026), all 7 markets: 'can i close my bank account from overseas' (0.50), 'how to close nri account', 'can i
close my nre account', 'nri bank account closing letter', 'nri savings account closure form'. Site covers joint accounts, NRO repatriation
and returning NRI, but no closing-from-abroad page. NRIs consolidating money abroad need a CA for Form 146 and tax clearance.
User steer 26 Nov 2026.
Facts (verified by web search 30 Nov 2026 - Chittorgarh FAQ on closing NRE / NRO accounts, Belong guides on closing NRI accounts and NRI
fixed deposits from abroad, Kotak and DBS / Axis notes on NRO repatriation and USD 1 million limit, HDFC Bank service channel options,
SBI NRI FAQs, Canara Bank closure form, Extravelmoney); Form 145 / 146 naming per site NRO-to-NRE page. No prices or fees; no bank-
specific turnaround times; no portal menu paths. advisory_lib.contact() is not used."""
import advisory_lib as A
from advisory_lib import ul, table, call_box, sources
from build_lib import page, write_page

A.UPDATED = "Last updated: 30 November 2026."
SLUG = "how-to-close-nri-bank-account-from-abroad-nre-nro-closure-letter-form-repatriate-balance-usd-1-million-form-145-146-returning-nri-2026"

C = ("WhatsApp +91 78018 87130 or email info@bharatquantumprospera.com with the list of your NRE, NRO and FCNR accounts and deposits, "
     "approximate NRO balance and its source, investments linked to these accounts, your country of residence and whether you are "
     "moving back to India. Or book a call directly.")
PAGES = [dict(
    slug=SLUG,
    title="How to Close an NRI Bank Account From Abroad (2026): NRE / NRO Closure Letter, Moving the Balance Overseas, the USD 1 Million NRO Limit and Forms 145 / 146",
    em="close it cleanly - and get the NRO money out legally.",
    kicker="/ NRIs, OCIs, returning NRIs &middot; NRI banking &middot; Updated 2026-11-30",
    lead=("<strong>You can usually close an NRE or NRO account from abroad with a signed closure request or bank form, ID and overseas address proof sent as your bank requires - some banks still ask for a branch visit. "
          "NRE balances move abroad freely; NRO balances can be repatriated after tax within USD 1 million a financial year, with Form 145 and a CA certificate in Form 146 (old 15CA / 15CB). "
          "If you are moving back to India, redesignate the accounts to resident or RFC accounts instead.</strong>"),
    sections=[
        ("/ Closing each account", "What happens to the money.",
         table(["Account / situation", "What to expect"], [
             ["NRE account", "Close by request; balance freely repatriable abroad"],
             ["NRO account", "Close by request; repatriate after tax within USD 1 million a year with Forms 145 / 146"],
             ["NRE / NRO fixed deposits", "Premature closure credits the linked account of the same type"],
             ["Request from abroad", "Signed form or letter, ID, overseas address proof - mailed, emailed or via branch as the bank allows"],
             ["Returning to India", "Redesignate to resident savings or RFC account rather than close"]])
         + ul("<strong>Bank rules vary:</strong> documents, verification (notarisation, embassy or bank attestation) and channels differ - check your bank's NRI service options.",
              "<strong>Tax on NRO money:</strong> the CA certificate confirms tax on the funds has been paid or deducted before they leave India.")),
        ("/ Before you close", "A clean exit checklist.",
         ul("<strong>Linked investments:</strong> move or update demat, mutual funds, PPF, insurance and loans linked to the account first.",
            "<strong>Standing instructions:</strong> stop ECS / auto-debits and update nominees.",
            "<strong>Interest certificates:</strong> collect them for your ITR - NRO interest is taxable with TDS; NRE interest is exempt while you are an NRI.",
            "<strong>Refunds and TDS:</strong> file a return to recover excess TDS before or after closure.",
            "<strong>Foreign tax:</strong> keep closure confirmations for disclosures in your country of residence.",
            "<strong>Large NRO balances:</strong> plan transfers across financial years if needed and document the source of funds.")
         + call_box("NRI account exit help", ["Form 146 (old 15CB) CA certificate",
                                              "NRO repatriation planning",
                                              "ITR and TDS refund before exit",
                                              "Returning NRI redesignation",
                                              "Investments linked to the account"],
                    "Accounts, NRO balance and source, investments, residence, plans.")
         + sources("FEMA and RBI directions on NRE / NRO accounts and repatriation; Income-tax rules on Forms 145 / 146 (old 15CA / 15CB); bank NRI FAQs and closure forms (SBI, HDFC Bank, Canara Bank); Kotak, DBS and Axis notes on NRO repatriation; Chittorgarh, Belong and Extravelmoney guides; site NRO to NRE transfer, repatriation and returning NRI pages.")),
    ],
    faqs=[("Can I close my NRI bank account from abroad?", "Usually yes. Most banks accept a signed closure request or form with ID and overseas address proof by mail, email or through a branch abroad; some require a branch visit. Check your bank's process."),
          ("How do I get my NRO balance abroad when closing?", "Repatriate it after applicable tax, within USD 1 million a financial year, using Form 145 and a CA certificate in Form 146 (old 15CA / 15CB) along with the bank's forms."),
          ("Can I close my NRE account?", "Yes. NRE balances are freely repatriable, so the bank can transfer the balance to your foreign account on closure."),
          ("What happens to NRE or NRO fixed deposits on closure?", "Premature closure credits the proceeds to the linked account of the same type - NRE deposits to NRE, NRO deposits to NRO."),
          ("Should a returning NRI close NRE and NRO accounts?", "Generally redesignate them to resident savings or Resident Foreign Currency accounts on return instead of closing."),
          ("What should I send to start?", "WhatsApp +91 78018 87130 or email info@bharatquantumprospera.com with your accounts, NRO balance and source, investments, residence and plans. Or book a call directly.")],
    related=[("nro-to-nre-transfer-limit-tax-form-145-146-15ca-15cb-documents-usd-1-million-2026.html", "NRO to NRE transfer"),
             ("repatriate-money-from-india-to-abroad-nro-usd-1-million-15ca-15cb-2026.html", "Repatriate money from India"),
             ("nri-joint-bank-account-with-resident-parent-nre-nro-former-or-survivor-power-of-attorney-tax-2026.html", "NRI joint bank accounts"),
             ("best-ca-nri-returning-india-rnor-planning.html", "Returning NRI planning")],
    cta_h="Closing your Indian accounts?", cta_b=C,
    keywords="how to close nri account, close nre account from abroad, can i close my bank account from overseas, nri bank account closing letter, nri savings account closure form, close nro account repatriate, nro repatriation usd 1 million, form 145 146 nro, returning nri account redesignation, close nri fixed deposit from abroad",
    desc="How to close an NRI bank account from abroad: signed closure request with ID and overseas address proof per bank rules; NRE balance freely repatriable; NRO balance repatriated after tax within USD 1 million a year with Forms 145 / 146; deposits credit linked accounts; returning NRIs redesignate; pre-closure checklist.",
    howto={"name": "How to close an NRI account from abroad", "description": "Prepare, request, repatriate, confirm.", "steps": [
        {"name": "Prepare", "text": "Delink investments, stop auto-debits, collect interest certificates."},
        {"name": "Request closure", "text": "Send the signed form or letter with ID and overseas address proof as the bank requires."},
        {"name": "Repatriate", "text": "NRE freely; NRO after tax with Forms 145 / 146 within USD 1 million."},
        {"name": "Confirm and file", "text": "Keep closure proof; file the ITR and claim TDS refunds."}]})]

for p in PAGES:
    html = page(slug=p["slug"], title=p["title"], description=p["desc"], keywords=p["keywords"], hero_kicker=p["kicker"],
                hero_title_html=f'{p["title"]}, <em>{p["em"]}</em>', hero_lead=p["lead"], sections=p["sections"], faqs=p["faqs"],
                related=[(h, "Related", t) for h, t in p["related"]], cta_headline=p["cta_h"], cta_body=p["cta_b"], howto=p["howto"])
    write_page(p["slug"], html)
print("Batch QV complete")
