# -*- coding: utf-8 -*-
"""Batch QJ (30 Nov 2026): Net worth certificate by a CA in India - issued by a practising chartered accountant holding a full-time
certificate of practice, with a UDIN generated on the ICAI UDIN portal (UDIN covers certificates and reports issued in lieu of
certificates under the ICAI Guidance Note on Reports or Certificates for Special Purposes (Revised 2016)); no separate ICAI guidance only
for net worth certificates - the special-purpose Guidance Note and the ICAI handbook on certificates (which includes an illustrative
format for net worth where no books are maintained, for visa applications) apply; common purposes: visa and student visa financial
proof, tenders and GeM, bank loans and guarantees, franchise and dealership, court or tribunal filings; contents: assets and liabilities
as on a stated date, the valuation basis for each class (immovable property at registered valuer's estimate or state guidance / circle
value, named with its date; investments at market or statement value; bank balances from statements; jewellery, vehicles only where
supported by a valuer's certificate or other record), all liabilities and charges disclosed, and the exchange rate and date if shown in
foreign currency; company net worth follows the Companies Act definition (paid-up capital plus reserves from profits and securities
premium, less accumulated losses and unwritten-off deferred and miscellaneous expenditure, excluding revaluation reserves); the CA
certifies what is supported by evidence and states limitations - no 'guaranteed' outcome; recipients (embassies, tender bodies, banks)
set their own recency and format requirements.
Demand: sweep ac325 (30 Nov 2026), all 7 markets: 'net worth certificate format' (0.50), 'net worth certificate format for individual'
(0.40), 'net worth certificate format for individual as per icai' (0.29), 'networth certificate for visa' (0.33). Site mentions net
worth certificates only on the NBFC licence and UDIN verification pages. Direct CA service. User steer 26 Nov 2026.
Facts (verified by web search 30 Nov 2026 - ICAI UDIN FAQ (udin.icai.org), Taxmann practitioner playbook on the ICAI Guidance Note and
Handbook, A2Z Taxcorp on the ICAI handbook on certificates, Patron Accounting guides on net worth certificates and formats, EzyLegal on
ICAI guidelines, CAalley ICAI document). Companies Act section 2(57) definition summarised from the statute; no recency periods quoted;
no prices or fees; no portal menu paths. advisory_lib.contact() is not used."""
import advisory_lib as A
from advisory_lib import ul, table, call_box, sources
from build_lib import page, write_page

A.UPDATED = "Last updated: 30 November 2026."
SLUG = "net-worth-certificate-by-ca-india-format-for-individual-visa-tender-bank-loan-udin-icai-guidance-note-valuation-basis-2026"

C = ("WhatsApp +91 78018 87130 or email info@bharatquantumprospera.com with the purpose (which embassy, tender or bank), the required "
     "format if any, the date the net worth should be stated on, a list of assets and liabilities with statements, property papers "
     "and any valuation reports, and the currency needed. Or book a call directly.")
PAGES = [dict(
    slug=SLUG,
    title="Net Worth Certificate by a CA in India (2026): Format for Individuals, Visa, Tender and Bank Uses, UDIN and the ICAI Guidance on Valuation Basis",
    em="every figure backed by evidence, every basis stated.",
    kicker="/ Visa applicants, students, bidders, borrowers and franchisees &middot; CA certificates &middot; Updated 2026-11-30",
    lead=("<strong>A net worth certificate is issued by a practising chartered accountant and carries a UDIN generated on the ICAI portal. "
          "It states assets and liabilities as on a date, with the valuation basis for each - property at a registered valuer's figure or the state guidance value, investments and balances from statements - and discloses all liabilities and charges. "
          "Embassies, tender bodies and banks set their own format and recency rules, so the certificate should be prepared for the specific purpose.</strong>"),
    sections=[
        ("/ What a net worth certificate contains", "Assets, liabilities and the basis.",
         table(["Element", "How it is shown"], [
             ["Date", "Net worth as on a stated date"],
             ["Immovable property", "Registered valuer's estimate or state guidance / circle value - basis and date named"],
             ["Investments and deposits", "Market value or statement value as on the date"],
             ["Bank balances", "From bank statements"],
             ["Jewellery, vehicles, other assets", "Only where supported by a valuer's certificate or other record"],
             ["Liabilities", "All loans and charges disclosed, not netted silently"],
             ["Foreign currency", "Exchange rate and its date stated if converted"]])
         + ul("<strong>Company net worth:</strong> follows the Companies Act definition - paid-up capital plus reserves from profits and securities premium, less accumulated losses and unwritten-off deferred and miscellaneous expenditure, excluding revaluation reserves.",
              "<strong>Professional standards:</strong> the ICAI Guidance Note on Reports or Certificates for Special Purposes and the ICAI handbook on certificates guide format and wording.")),
        ("/ Uses and practical points", "Getting a certificate the recipient accepts.",
         ul("<strong>Visa and student visa:</strong> embassies may ask for net worth or financial capacity of the applicant or sponsor - follow their checklist and supporting documents.",
            "<strong>Tenders and GeM:</strong> tender documents often prescribe a format and a cut-off date - use them exactly.",
            "<strong>Banks and guarantors:</strong> banks may need net worth of promoters or guarantors with property and liability details.",
            "<strong>UDIN check:</strong> recipients can verify the UDIN - certificates without one may be rejected.",
            "<strong>Evidence first:</strong> the CA certifies what records support and states limitations; estimates without basis are not certified.",
            "<strong>Recency:</strong> recipients set their own validity expectations - get the certificate close to the submission date.")
         + call_box("Net worth certificate help", ["Purpose-specific format",
                                                   "Asset and liability review",
                                                   "Valuation basis and disclosures",
                                                   "UDIN-backed certificate",
                                                   "Supporting document checklist"],
                    "Purpose, format, date, assets and liabilities, valuations, currency.")
         + sources("ICAI Guidance Note on Reports or Certificates for Special Purposes (Revised 2016); ICAI handbook on certificates; ICAI UDIN FAQs; Companies Act, 2013, section 2(57); Taxmann, A2Z Taxcorp, Patron Accounting and EzyLegal notes; site UDIN verification, CMA report and NBFC licence pages.")),
    ],
    faqs=[("Who can issue a net worth certificate in India?", "A practising chartered accountant holding a full-time certificate of practice, with a UDIN generated on the ICAI UDIN portal."),
          ("What is included in a net worth certificate for an individual?", "Assets and liabilities as on a stated date with the valuation basis for each - property at a registered valuer's figure or the state guidance value, investments and bank balances from statements - and all liabilities and charges."),
          ("Is UDIN mandatory on a net worth certificate?", "Yes. CA certificates, including reports issued in lieu of certificates, carry a UDIN that recipients can verify."),
          ("Is a net worth certificate needed for a visa?", "Some embassies ask for proof of financial capacity, which can include a CA net worth certificate for the applicant or sponsor. Follow the embassy's checklist."),
          ("How is a company's net worth calculated?", "Paid-up capital plus reserves from profits and securities premium, less accumulated losses and unwritten-off deferred and miscellaneous expenditure, excluding revaluation reserves."),
          ("What should I send to start?", "WhatsApp +91 78018 87130 or email info@bharatquantumprospera.com with the purpose, format, date, assets and liabilities, valuations and currency. Or book a call directly.")],
    related=[("how-to-verify-ca-membership-number-udin-verification-icai-certificate-of-practice-india-2026.html", "UDIN and CA certificate verification"),
             ("cma-report-for-bank-loan-india-cma-data-format-mpbf-dscr-project-report-dpr-msme-loan-documents-list-ca-certified-2026.html", "CMA report for bank loan"),
             ("how-to-apply-nbfc-icc-licence-rbi-step-by-step-india.html", "NBFC licence application"),
             ("parents-send-money-child-studying-abroad-uk-usa-canada-australia-lrs-tcs-2026.html", "Sending money to a child studying abroad")],
    cta_h="Need a net worth certificate?", cta_b=C,
    keywords="net worth certificate, net worth certificate format, net worth certificate format for individual, networth certificate for visa, net worth certificate by ca, net worth certificate udin, net worth certificate for tender, net worth certificate for bank loan, icai net worth certificate format, company net worth section 2(57)",
    desc="Net worth certificate by a CA in India: issued by a practising CA with UDIN; assets and liabilities as on a date with valuation basis (valuer or guidance value for property, statements for investments); uses for visa, tenders, banks; ICAI Guidance Note; company net worth definition.",
    howto={"name": "How to get a net worth certificate", "description": "Purpose, evidence, value, certify.", "steps": [
        {"name": "Confirm the purpose and format", "text": "Embassy, tender or bank format and the date to certify on."},
        {"name": "Collect evidence", "text": "Statements, property papers, valuation reports and loan details."},
        {"name": "Value with a stated basis", "text": "Valuer or guidance value for property; statement values for investments."},
        {"name": "Issue with UDIN", "text": "The CA signs, generates the UDIN and states the basis and limitations."}]})]

for p in PAGES:
    html = page(slug=p["slug"], title=p["title"], description=p["desc"], keywords=p["keywords"], hero_kicker=p["kicker"],
                hero_title_html=f'{p["title"]}, <em>{p["em"]}</em>', hero_lead=p["lead"], sections=p["sections"], faqs=p["faqs"],
                related=[(h, "Related", t) for h, t in p["related"]], cta_headline=p["cta_h"], cta_body=p["cta_b"], howto=p["howto"])
    write_page(p["slug"], html)
print("Batch QJ complete")
