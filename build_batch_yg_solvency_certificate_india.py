"""Tender-specific solvency checks with dated government examples."""
from certificate_guides import SOLVENCY as SLUG, CMA, STOCK, NFC, guide


def build():
    guide(
        SLUG,
        description="Check solvency certificate validity, the reference date, issuing bank or Tahsildar and required amount. Compare two tender clauses and an extension example.",
        keywords="solvency certificate validity, bank solvency certificate, solvency certificate from Tahsildar, Tehsildar documents, tender",
        heading="Solvency certificate validity. <em>Which date counts?</em>",
        lead="Read the clause for both the maximum age of the certificate and the date used to measure it. A bid opening date, a submission deadline and an extended deadline can give different answers. Check the issuer and amount at the same time.",
        intro=("/ Bank certificates", "Is a solvency certificate valid for six months or a year?",
               '<p>Both periods appear in public tenders. An <a href="https://www.isro.gov.in/media_isro/pdf/Tenders/2026/0053CPP_04022026.pdf#page=12">ISRO tender, item 7</a>, required a scheduled bank certificate for at least ₹50 lakh, no more than six months old at the scheduled bid opening.</p>'
               f'<p>A <a href="{NFC}">Nuclear Fuel Complex tender, part B</a>, allowed a certificate up to a year old, measured from the receipt deadline or the extended due date. It also specified the bank, amount and Appendix VIII. Neither example sets a general expiry period.</p>'),
        task="How to check a solvency certificate against the tender",
        steps=[
            ("Read the latest documents", "Find the issuer, minimum sum, required wording, maximum age and reference date in the bid and its amendments. Check for any separate requirement to remain valid throughout the bid period."),
            ("Confirm the issuer", "Match the named bank category or revenue authority. Ask the issuer for its current document list and confirm whether the buyer’s annexure can be used."),
            ("Check before upload", "Compare the legal name, amount in words and figures, issue date and bank or official authentication. Recalculate the age if the buyer extends the deadline."),
        ],
        sections=[
            ("/ Worked example", "What happens if the buyer extends the deadline?",
             "<p>Suppose a certificate dated 10 January is acceptable up to six calendar months before the submission deadline. On 30 June it is under six months old. On 20 July it is over six months old. If the clause uses the extended submission date, the certificate now falls outside the limit.</p>"
             "<p>If the clause instead uses the bid opening date, find the revised opening date before doing the calculation.</p>"),
            ("/ Revenue authorities", "Can a Tahsildar issue a solvency certificate?",
             '<p>Check the state or district service and the amount involved. For example, <a href="https://www.satara.gov.in/en/service/solvency-certificate/">Satara district in Maharashtra</a> assigns different amounts to the Nayab Tahsildar, Tahsildar, Sub-Divisional Officer and Collector. Other districts may follow different procedures.</p>'
             "<p>If the tender specifies a scheduled bank, a revenue certificate or CA net worth statement alone does not meet that wording. Check for an expressly permitted alternative.</p>"),
            ("/ Records", "Which documents should I gather?",
             "<p>Start with the tender extract, required annexure and applicant details. Ask the issuer whether it needs account statements, credit facility and loan balances, title and valuation records, or evidence of existing charges. Prepare only the records it requests and use its designated submission channel.</p>"),
        ],
        faqs=[
            ("Does a printed expiry date settle tender validity?", "Check both the issuer’s expiry date and the buyer’s maximum age rule. A certificate can still be in force and yet be too old for a bid."),
            ("Can I use a net worth certificate instead?", "Only if the buyer allows it. A summary of assets and liabilities serves a different purpose from the specified issuer’s solvency statement."),
            ("Is the Tahsildar always the issuing authority?", "No. The state, district, purpose and amount can affect which authority handles the request."),
            ("Can I reuse a certificate for a second tender?", "Compare its addressee, purpose, wording, issuer, amount and age with the second tender before relying on it."),
        ],
        other=[CMA, STOCK],
    )


if __name__ == "__main__":
    build()
