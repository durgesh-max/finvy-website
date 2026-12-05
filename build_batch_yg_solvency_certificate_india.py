# -*- coding: utf-8 -*-
"""Batch YG (6 Dec 2026): solvency certificate in India - demand sweep ac349 (6 Dec) found 'solvency certificate' (+ meaning / kya hota hai)
in 6-7 markets alongside 'turnover certificate by chartered accountant', 'projected balance sheet for bank loan' and 'ca certificate for gst
refund'; site had net worth, turnover and CMA pages but no solvency certificate page.
Verified (2+ sources): solvency certificates are mostly used for government tenders and contracts; banks issue them based on account
transactions and / or a CA-attested report, in a short letter saying the customer can be treated as good up to a stated sum (ClearTax;
BankBazaar; housing.com; NIOT model format); property-based solvency is issued by the revenue department / Tehsildar in many states (Tata Capital;
housing.com) - state practice varies, attributed; tenders often specify the issuing bank type (nationalised / scheduled), minimum amount,
validity on bid opening date and attestation (SBI, MES, NTPC, GSIDC notices inviting tender); validity commonly up to about 12 months or as the
tender requires (BankBazaar; Tata Capital - six months to a year) - stated as 'commonly' / tender governs; bank processing about a week (BankBazaar)
not stated. Banks may charge a fee - amount NOT stated. No professional fees."""
import advisory_lib as A
from advisory_lib import ul, table, call_box, sources
from build_lib import page, write_page

A.UPDATED = "Last updated: 6 December 2026."
SLUG = "solvency-certificate-india-2026-bank-vs-tehsildar-for-tender-contractor-documents-validity-format-vs-net-worth-certificate-by-ca"

P = {
    "networth": "net-worth-certificate-by-ca-india-format-for-individual-visa-tender-bank-loan-udin-icai-guidance-note-valuation-basis-2026.html",
    "turnover": "turnover-certificate-by-ca-for-gem-tender-provisional-balance-sheet-signed-by-ca-udin-compilation-gst-reconciliation-india-2026.html",
    "cma": "cma-report-for-bank-loan-india-cma-data-format-mpbf-dscr-project-report-dpr-msme-loan-documents-list-ca-certified-2026.html",
    "stock": "stock-audit-for-bank-loan-india-drawing-power-calculation-stock-statement-cash-credit-ineligible-stock-debtors-ageing-npa-90-days-2026.html",
    "udin": "how-to-verify-ca-membership-number-udin-verification-icai-certificate-of-practice-india-2026.html",
}
def L(k, t):
    return f'<a href="{P[k]}">{t}</a>'

C = ("WhatsApp +91 78018 87130 or email info@bharatquantumprospera.com with the tender or purpose, the solvency amount asked for, whether a bank, "
     "revenue or CA certificate is specified, and the bid date. Or book a call directly.")
PAGES = [dict(
    slug=SLUG,
    title="Solvency Certificate in India (2026): Bank vs Tehsildar, for Tenders and Contractors, Documents, Validity, Format, and How It Differs From a CA Net Worth Certificate",
    em="read the tender first - it decides who must issue the certificate, for how much and how recent.",
    kicker="/ Contractors, suppliers, startups bidding for tenders, individuals for court or official use &middot; Certificates &middot; Updated 2026-12-06",
    lead=("<strong>A solvency certificate confirms that a person or business can be treated as good for a stated sum. "
          "It is mostly used for government tenders and contracts. "
          "Banks issue it based on your account history and, often, a report attested by a chartered accountant; in many states a property-based solvency certificate comes from the revenue department or Tehsildar instead. "
          "Tenders usually fix the issuer (for example a nationalised or scheduled bank), the minimum amount, the format and how recent it must be on the bid date - commonly within about a year. "
          "It is not the same as a CA net worth certificate or a turnover certificate, though tenders often ask for all three.</strong>"),
    sections=[
        ("/ Which certificate is which", "Common positions - the tender or authority decides.",
         table(["Certificate", "Issued by", "Based on"], [
             ["Bank solvency certificate", "Your bank branch", "Account history, deposits, and often a CA-attested report"],
             ["Property-based solvency", "Revenue department / Tehsildar in many states", "Immovable property in your name"],
             ["Net worth certificate", "Chartered accountant (with UDIN)", "Assets minus liabilities on a date"],
             ["Turnover certificate", "Chartered accountant (with UDIN)", "Audited accounts, returns and GST data"],
             ["Validity", "As the tender says", "Commonly up to about a year; some ask for more recent"],
             ["Format", "Tender format if given", "Otherwise the issuer's standard letter"]])
         + ul("<strong>CA net worth certificate:</strong> see " + L("networth", "net worth certificate by a CA") + ".",
              "<strong>Turnover proof for tenders:</strong> see " + L("turnover", "turnover certificate by a CA for GeM and tenders") + ".",
              "<strong>Checking a CA certificate:</strong> see " + L("udin", "how to verify UDIN and CA membership") + ".")),
        ("/ How to get it right", "Practical steps.",
         ul("<strong>Read the notice inviting tender:</strong> issuer, amount, format, validity and attestation are usually specified.",
            "<strong>Apply early:</strong> banks and revenue offices need time to verify; do not leave it to the bid week.",
            "<strong>Keep documents ready:</strong> bank statements, deposit details, identity and address proof, property papers where needed.",
            "<strong>Get the CA report in order:</strong> banks often rely on a CA-attested statement of assets and liabilities.",
            "<strong>Loans need more:</strong> projected financials and CMA data - see " + L("cma", "CMA report and project report for bank loans") + ".",
            "<strong>Cash credit limits:</strong> stock statements and drawing power - see " + L("stock", "stock audit and drawing power") + ".")
         + call_box("tender and bank certificates", ["CA-attested statement of assets and liabilities",
                                                     "Net worth and turnover certificates with UDIN",
                                                     "Projected balance sheet and CMA data",
                                                     "Tender document review",
                                                     "Bank coordination for solvency"],
                    "Tender, amount, issuer required, bid date.")
         + sources("ClearTax and BankBazaar solvency certificate guides; housing.com; Tata Capital; model solvency format (NIOT); notices inviting tender from SBI, MES, NTPC and GSIDC; ICAI guidance on certificates and UDIN.")),
    ],
    faqs=[("What is a solvency certificate?", "A certificate stating that a person or business can be treated as good up to a stated sum, mostly asked for in government tenders and contracts."),
          ("Who issues a solvency certificate in India?", "Usually your bank, based on account history and often a CA-attested report; in many states a property-based one comes from the revenue department or Tehsildar. Follow the tender wording."),
          ("How long is a solvency certificate valid?", "As the tender requires - commonly up to about a year, and some tenders ask for one issued more recently."),
          ("Is a solvency certificate the same as a net worth certificate?", "No - a net worth certificate is issued by a chartered accountant from assets and liabilities; a solvency certificate comes from a bank or revenue authority."),
          ("What documents are needed?", "Typically bank statements, deposit and loan details, identity and address proof, a CA-attested statement and, for property-based solvency, property papers."),
          ("What should I send to start?", "WhatsApp +91 78018 87130 or email info@bharatquantumprospera.com with the tender and amount asked for. Or book a call directly.")],
    related=[(P["networth"], "Net worth certificate by a CA"),
             (P["turnover"], "Turnover certificate for tenders"),
             (P["cma"], "CMA report and projected financials for loans"),
             (P["stock"], "Stock audit and drawing power")],
    cta_h="Need a solvency or net worth certificate for a tender?", cta_b=C,
    keywords="solvency certificate, solvency certificate india, solvency certificate meaning, solvency certificate for tender, bank solvency certificate, solvency certificate tehsildar, solvency certificate validity, solvency certificate format, solvency vs net worth certificate, solvency certificate documents required",
    desc="Solvency certificate in India (2026): issued by banks (account history, often a CA-attested report) or, in many states, by the revenue department / Tehsildar for property-based solvency; used mainly for tenders; validity as the tender says, commonly up to about a year; differs from a CA net worth certificate.",
    howto={"name": "How to get a solvency certificate for a tender", "description": "Tender, issuer, documents, CA report, apply.", "steps": [
        {"name": "Tender", "text": "Read the tender for issuer, amount, format, validity and attestation."},
        {"name": "Issuer", "text": "Approach the bank or revenue office the tender specifies."},
        {"name": "Documents", "text": "Gather bank statements, identity and address proof and property papers."},
        {"name": "CA report", "text": "Get a CA-attested statement of assets and liabilities where the issuer asks for one."},
        {"name": "Apply", "text": "Apply well before the bid date and check the issue date meets the validity rule."}]})]

for p in PAGES:
    html = page(slug=p["slug"], title=p["title"], description=p["desc"], keywords=p["keywords"], hero_kicker=p["kicker"],
                hero_title_html=f'{p["title"]}, <em>{p["em"]}</em>', hero_lead=p["lead"], sections=p["sections"], faqs=p["faqs"],
                related=[(h, "Related", t) for h, t in p["related"]], cta_headline=p["cta_h"], cta_body=p["cta_b"], howto=p["howto"])
    write_page(p["slug"], html)
print("Batch YG complete")
