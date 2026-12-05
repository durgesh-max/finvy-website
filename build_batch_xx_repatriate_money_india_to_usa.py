# -*- coding: utf-8 -*-
"""Batch XX (6 Dec 2026): how to repatriate money from India to the USA - demand sweep ac341 (6 Dec) found 'repatriate funds from india to
usa' and 'how to get inheritance money from india to usa' in all 7 markets with no dedicated page. Verified from 2+ sources: Form 145 replaces
Form 15CA and Form 146 (accountant's certificate) replaces Form 15CB from 1 April 2026; Form 146 needed for Part C when a taxable remittance
exceeds INR 5 lakh in the tax year (Income Tax Department Form 145 / 146 FAQs; ClearTax; BDO; TaxGuru); NRIs / PIOs may remit up to USD 1
million per financial year from NRO balances including sale proceeds of assets, after taxes (RBI Master Direction on remittance of assets;
Kotak; ICICI; Business Today); NRE / FCNR balances freely repatriable (bank guides; site pages); property bought with foreign exchange / NRE
funds may have a separate route and some sources describe a two-residential-property limit - sources conflict - attributed, NOT stated as rule;
US side: gifts or bequests from foreign persons above USD 100,000 reported on Form 3520 (informational, site inherit page; IRS) and Indian
accounts on FBAR / Form 8938 (site pages). No fees."""
import advisory_lib as A
from advisory_lib import ul, table, call_box, sources
from build_lib import page, write_page

A.UPDATED = "Last updated: 6 December 2026."
SLUG = "how-to-repatriate-money-from-india-to-usa-nro-usd-1-million-form-145-146-property-sale-inheritance-tax-form-3520-2026"

P = {
    "close": "how-to-close-nri-bank-account-from-abroad-nre-nro-closure-letter-form-repatriate-balance-usd-1-million-form-145-146-returning-nri-2026.html",
    "inherit": "inherit-money-property-from-india-living-in-uk-usa-canada-australia-2026.html",
    "uscit": "us-citizen-buy-own-property-india-oci-fema-tax-fbar-2026.html",
    "ldc": "nri-india-property-ldc-lower-deduction-certificate.html",
    "gen": "repatriate-money-from-india-to-abroad-nro-usd-1-million-15ca-15cb-2026.html",
}
def L(k, t):
    return f'<a href="{P[k]}">{t}</a>'

C = ("WhatsApp +91 78018 87130 or email info@bharatquantumprospera.com with the source of the money (property sale, inheritance, deposits, "
     "investments), the accounts it sits in, the amount band and your US tax status. Or book a call directly.")
PAGES = [dict(
    slug=SLUG,
    title="How to Repatriate Money From India to the USA (2026): NRO USD 1 Million Limit, Forms 145 and 146, Property Sale and Inheritance, and US Reporting",
    em="move property, inheritance and deposit money to the US cleanly - taxes first, paperwork right.",
    kicker="/ NRIs and Indian-origin families in the US, US citizens with Indian assets &middot; Repatriation &middot; Updated 2026-12-06",
    lead=("<strong>Money in an NRE or FCNR account can be sent to the US freely. Money in an NRO account - rent, pension, property sale proceeds, inheritance, maturity of local investments - can be repatriated after Indian tax, within USD 1 million per financial year under RBI rules. "
          "From 1 April 2026 the bank needs Form 145 (which replaced Form 15CA) and, for taxable remittances above INR 5 lakh in a tax year, a chartered accountant's certificate in Form 146 (which replaced Form 15CB). "
          "On the US side, receiving an inheritance or gift from a foreign person is generally not taxed, but amounts above USD 100,000 are reported on Form 3520, and Indian accounts may need FBAR and Form 8938 reporting. "
          "Planning the order - tax, certificate, transfer, US filing - avoids blocked remittances and penalties.</strong>"),
    sections=[
        ("/ The rules at a glance", "What applies when you move money to the US.",
         table(["Point", "Position"], [
             ["NRE / FCNR balances", "Freely repatriable"],
             ["NRO balances", "Up to USD 1 million per financial year, after Indian tax"],
             ["Includes", "Property sale proceeds, inheritance, local investment maturities, as RBI rules describe"],
             ["Indian forms", "Form 145 (old 15CA); CA certificate in Form 146 (old 15CB) above INR 5 lakh taxable"],
             ["From", "1 April 2026 for the new form numbers"],
             ["Property bought with foreign funds", "A separate route may apply - check how it was paid for"],
             ["US side", "Form 3520 for foreign gifts / inheritance above USD 100,000; FBAR / Form 8938 for Indian accounts"]])
         + ul("<strong>Any country, not just the US:</strong> see the " + L("gen", "general guide to repatriating money from India") + ".",
              "<strong>Closing accounts from abroad:</strong> see " + L("close", "how to close an NRI bank account") + ".",
              "<strong>Inherited assets:</strong> see " + L("inherit", "inheriting from India while living abroad") + ".",
              "<strong>Lower TDS on a sale:</strong> see " + L("ldc", "lower deduction certificate for NRI property") + ".")),
        ("/ Step by step", "How a clean repatriation runs.",
         ul("<strong>1. Settle Indian tax:</strong> capital gains or income tax on the amount, using a lower TDS certificate where possible.",
            "<strong>2. Gather documents:</strong> sale deed or succession papers, bank statements, tax payment proof.",
            "<strong>3. Get the CA certificate:</strong> Form 146 confirms tax treatment; Form 145 is then filed online.",
            "<strong>4. Instruct the bank:</strong> remit from NRO to your US account within the yearly limit.",
            "<strong>5. Report in the US:</strong> Form 3520 where a foreign gift or inheritance exceeds USD 100,000; FBAR / 8938 for Indian accounts.",
            "<strong>US citizens with Indian property:</strong> see " + L("uscit", "US citizens owning property in India") + ".")
         + call_box("repatriation to the US", ["Indian tax computation and lower TDS",
                                               "Form 146 CA certificate and Form 145 filing",
                                               "Bank documentation and NRO-to-US transfer",
                                               "Inheritance and succession paperwork",
                                               "Coordination with your US tax preparer"],
                    "Source of funds, accounts, amount band, US status.")
         + sources("FEMA and RBI Master Direction on remittance of assets; Income-tax Act 2025 and Income-tax Rules 2026 (Forms 145 and 146); Income Tax Department Form 145 / 146 FAQs; ClearTax, BDO, Kotak, ICICI, Business Today; US IRS Form 3520 and FinCEN FBAR guidance.")),
    ],
    faqs=[("How much money can an NRI send from India to the US each year?", "NRE and FCNR balances move freely; from NRO balances, up to USD 1 million per financial year after Indian tax, under RBI rules."),
          ("Which forms do I need in 2026?", "Form 145 (which replaced Form 15CA) and, where the taxable remittance exceeds INR 5 lakh in the tax year, a CA certificate in Form 146 (which replaced Form 15CB)."),
          ("Can I send property sale proceeds to the US?", "Yes, after paying Indian tax, within the USD 1 million yearly NRO limit; property bought with foreign funds may follow a separate route."),
          ("Is inheritance from India taxed in the US?", "Generally not, but inheritances or gifts from foreign persons above USD 100,000 are reported on Form 3520."),
          ("Do I need to report Indian bank accounts in the US?", "Usually yes - FBAR and possibly Form 8938, depending on balances and your filing status."),
          ("What should I send to start?", "WhatsApp +91 78018 87130 or email info@bharatquantumprospera.com with the source of funds and amount band. Or book a call directly.")],
    related=[(P["close"], "Close an NRI bank account from abroad"),
             (P["inherit"], "Inheriting from India while abroad"),
             (P["uscit"], "US citizens owning property in India"),
             (P["gen"], "Repatriate money from India to any country")],
    cta_h="Moving money from India to the US?", cta_b=C,
    keywords="repatriate funds from india to usa, how to transfer money from india to usa nri, nro repatriation usd 1 million, form 145 146 repatriation, form 15ca 15cb replaced, inheritance money from india to usa, property sale proceeds repatriation usa, form 3520 inheritance india, nri money transfer to us tax, repatriation from nro account 2026",
    desc="How to repatriate money from India to the USA in 2026: NRE / FCNR freely repatriable; NRO balances (property sale, inheritance, deposits) up to USD 1 million per financial year after tax; Form 145 and CA certificate Form 146 (replaced 15CA / 15CB from 1 April 2026); US Form 3520 above USD 100,000.",
    howto={"name": "How to repatriate money from India to the US", "description": "Tax, documents, certificate, transfer, report.", "steps": [
        {"name": "Tax", "text": "Pay Indian tax on the amount being sent."},
        {"name": "Documents", "text": "Collect sale deed or succession papers and bank statements."},
        {"name": "Certificate", "text": "Get the CA certificate in Form 146 and file Form 145."},
        {"name": "Transfer", "text": "Ask the bank to remit within the USD 1 million yearly limit."},
        {"name": "Report", "text": "File Form 3520 and FBAR in the US where required."}]})]

for p in PAGES:
    html = page(slug=p["slug"], title=p["title"], description=p["desc"], keywords=p["keywords"], hero_kicker=p["kicker"],
                hero_title_html=f'{p["title"]}, <em>{p["em"]}</em>', hero_lead=p["lead"], sections=p["sections"], faqs=p["faqs"],
                related=[(h, "Related", t) for h, t in p["related"]], cta_headline=p["cta_h"], cta_body=p["cta_b"], howto=p["howto"])
    write_page(p["slug"], html)
print("Batch XX complete")
