"""Individual net worth guide. The downloadable checklist contains no user data."""
from build_lib import page, write_page

SLUG = "net-worth-certificate-by-ca-india-format-for-individual-visa-tender-bank-loan-udin-icai-guidance-note-valuation-basis-2026"
TITLE = "Net Worth Certificate Format for Individuals | ICAI and UDIN"
SHEET = "individual-net-worth-worksheet.txt"
UDIN = "https://icai-call-sahayata.icai.org/assets/pdf/UDIN%20FAQ.pdf"
GN = "https://publication.icai.org/publication/419"
IRCC = "https://www.canada.ca/en/immigration-refugees-citizenship/services/study-canada/study-permit/get-documents/financial-support.html"

STEPS = [
    ("Read the request", "Identify the recipient, purpose, person covered, reporting date, currency and any prescribed format. Check whether the request is for net worth, income, available funds or a bank solvency certificate."),
    ("Document each asset", "Match bank and investment balances to dated statements. For property, note the title, ownership share, valuation date and basis the recipient accepts. Record any pledge or withdrawal restriction."),
    ("Reconcile debts", "Collect loan statements showing the balance on the same date. Record joint debts and guarantees separately for review. Check that the same debt has not already been deducted from an asset value."),
    ("Check the totals", "Add the supported assets, subtract the included liabilities once and list available funds separately. If converting currency, note the exchange rate, date and source. Flag missing evidence for the signing professional."),
]


def build():
    instructions = "".join(f"<li><strong>{name}.</strong> {text}</li>" for name, text in STEPS)
    html = page(
        slug=SLUG, title=TITLE,
        description="See an individual net worth example with a jointly owned home, loan and bank balance. Download a blank worksheet and check ICAI guidance, UDIN and visa evidence.",
        keywords="net worth certificate format for individual, ICAI guidance, CA certificate, UDIN, visa proof of funds, joint property",
        hero_kicker="/ Personal finance &middot; Updated 17 December 2026",
        hero_title_html="Net worth certificate for an individual. <em>What goes in it?</em>",
        hero_lead="Start with the format requested by the bank, visa authority or tender issuer. List the person’s assets and liabilities on the same date, show how each amount was established and subtract liabilities from assets. Show accessible funds separately.",
        sections=[
            ("/ Format and evidence", "Is there one ICAI format for every application?",
             f'<p>Do not assume one template works everywhere. The <a href="{GN}">ICAI Guidance Note on Reports or Certificates for Special Purposes</a> includes illustrative formats, as the <a href="{UDIN}#page=19">ICAI UDIN FAQs</a> explain. The recipient’s instructions determine what it will accept. If no template is supplied, confirm the required date, permitted valuation basis and whose assets to include.</p>'
             f'<p><a href="{SHEET}" download><strong>Download the blank net worth worksheet (TXT)</strong></a> and complete it offline. This is a preparation aid only. It has no official ICAI status and cannot serve as a signed certificate.</p>'),
            ("/ Worked example", "A jointly owned home and an outstanding loan",
             "<p>Suppose the recipient accepts the documented property value below. The applicant owns half the home and is solely responsible for a separate personal loan. All figures are for the same date.</p>"
             "<ul><li><strong>Home share of ₹30 lakh.</strong> The ownership deed shows a 50% interest in a home valued at ₹60 lakh.</li>"
             "<li><strong>Bank balance of ₹5 lakh.</strong> The statement shows the full balance is available.</li>"
             "<li><strong>Personal loan of ₹8 lakh.</strong> The lender confirms the amount still owed.</li></ul>"
             "<p><strong>Net worth is ₹27 lakh</strong> (₹30 lakh + ₹5 lakh − ₹8 lakh). The bank balance is still ₹5 lakh. The applicant cannot treat the ₹27 lakh total as cash available for tuition.</p>"
             "<p>If a loan is joint, look at the loan agreement and the lender’s records. A 50% share in the home alone does not establish a 50% liability.</p>"),
            ("/ Documents", "How to prepare an individual net worth statement", f"<ol>{instructions}</ol>"),
            ("/ Applicants and sponsors", "Do visa applicants still need supporting documents?",
             "<p>Follow the checklist for the application. The evidence a CA needs to check a figure and the documents a visa authority asks an applicant to submit can differ.</p>"
             f'<p>For example, <a href="{IRCC}">Canada’s study permit guidance</a> lists evidence such as bank statements with the source of funds, an education loan or scholarship records. If a parent is paying, distinguish the parent’s assets from the student’s and document the relationship, the amount promised and the resources available to provide it.</p>'
             "<p>A property valuation can help explain wealth. It does not show when money will be available to pay tuition or living costs.</p>"),
            ("/ Signing and verification", "Who can issue the certificate with a UDIN?",
             f'<p>For an Indian CA certificate, the signing chartered accountant must hold a full-time Certificate of Practice to generate the Unique Document Identification Number (UDIN). The <a href="{UDIN}#page=9">ICAI UDIN FAQs</a> explain who can generate one. The <a href="{UDIN}#page=21">certificate list, entries 29–32</a>, covers bank finance, guarantees, student loans and visa applications.</p>'
             '<p>Use the <a href="https://udin.icai.org/">ICAI UDIN portal</a> to verify the reference on the signed document. Check the date, purpose, valuation assumptions and limitations separately. Verification cannot guarantee acceptance by a bank or visa authority.</p>'),
        ],
        faqs=[
            ("Can I submit the blank worksheet as a CA certificate?", "No. It helps organise records for review. If the recipient requires a CA certificate, obtain the signed document with its UDIN from an eligible practising chartered accountant."),
            ("Can I include the full value of a jointly owned property?", "For an individual statement, identify the documented ownership share and the valuation basis. Use the full household value only where the requested scope supports it, with each owner identified."),
            ("Is there a fixed validity period for a net worth certificate?", "Check the recipient’s cut-off date and recency requirements before arranging valuations. The date the figures relate to and the date of signing can differ."),
            ("Is net worth the same as income or proof of funds?", "Net worth measures assets less liabilities on a date. Income covers a period. Proof of funds concerns resources available for a particular expense and may require separate supporting documents."),
        ],
        related=[
            ("how-to-verify-ca-membership-number-udin-verification-icai-certificate-of-practice-india-2026.html", "Verification", "ICAI membership and UDIN checks"),
            ("income-certificate-by-ca-for-visa-india-format-itr-based-income-proof-self-employed-sponsor-parents-student-visa-udin-icai-2026.html", "Sponsors", "Income evidence for a visa"),
            ("parents-send-money-child-studying-abroad-uk-usa-canada-australia-lrs-tcs-2026.html", "Study abroad", "Sending money for overseas education"),
            ("solvency-certificate-india-2026-bank-vs-tehsildar-for-tender-contractor-documents-validity-format-vs-net-worth-certificate-by-ca.html", "Tenders", "Solvency and net worth certificates"),
            ("turnover-certificate-by-ca-for-gem-tender-provisional-balance-sheet-signed-by-ca-udin-compilation-gst-reconciliation-india-2026.html", "Tenders", "Turnover records for a tender"),
        ],
        cta_headline="", cta_body="", educational=True,
        howto={"name": "How to prepare an individual net worth statement",
               "description": "Organise supporting records for review before requesting a certificate.",
               "steps": [{"name": name, "text": text} for name, text in STEPS]},
    )
    html = html.replace('href="insights.html" class="back"', 'href="all-guides.html" class="back"')
    html = html.replace("Prepared with AI assistance for general information.", "Prepared with AI assistance in research and drafting. General information only.")
    write_page(SLUG, html, newline="\n")


if __name__ == "__main__":
    build()
