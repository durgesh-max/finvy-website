"""Evidence for tender turnover clauses."""
from certificate_guides import TURNOVER as SLUG, CMA, STOCK, NFC, UDIN, guide


def build():
    guide(
        SLUG,
        description="Check a GeM bid’s turnover clause, financial years, auditor, UDIN and supporting accounts. See how a three-year average differs from an annual minimum.",
        keywords="bidder turnover certificate in GeM format, statutory auditor certificate, provisional balance sheet, average annual turnover, CA UDIN",
        heading="Turnover certificate for GeM. <em>What does the bid require?</em>",
        lead="Start with the bid, its annexures and any corrigenda. Identify whose turnover counts, which years to use and who must sign. If the bid names the statutory auditor, confirm that requirement before arranging a general CA certificate.",
        intro=("/ Bidder turnover", "Which format should I use?",
               '<p>Use the buyer’s annexure when one is prescribed. Otherwise check for the bidder’s legal name, bid reference, financial years, units, turnover for each year, calculation, records used and signing requirements.</p>'
               '<p>For example, the <a href="https://master-dopt.digifootprint.gov.in/static/uploads/2026/10/4c0fb50c8b0e0d3af34291b5de7266e8.pdf#page=9">turnover row in this GeM procurement</a> asked for a CA certificate with UDIN, returns and balance sheets. '
               f'A <a href="{NFC}">Nuclear Fuel Complex tender</a> specified Appendix VII and five years of audited balance sheets. Use these as examples of different evidence requirements.</p>'),
        task="How to check the turnover figures before submitting a bid",
        steps=[
            ("Match the entity", "Check whether the clause concerns the bidder, the original equipment manufacturer or another named entity. Keep their figures separate."),
            ("Reconcile each year", "Match each amount to the financial statements and supporting ledger. Explain differences with GST returns or income tax records, including timing differences and credit notes."),
            ("Check the final set", "Confirm the period, unit, signing capacity and annexure. Compare the signed certificate with the upload and check the UDIN. Include every separate attachment the bid requires."),
        ],
        sections=[
            ("/ Example", "Does an average of ₹30 lakh meet a ₹30 lakh requirement?",
             "<p>With turnover of ₹18 lakh, ₹30 lakh and ₹42 lakh, the three-year total is ₹90 lakh. The average is ₹30 lakh. That meets a minimum average of ₹30 lakh on these figures alone. A clause requiring ₹30 lakh in <strong>each</strong> year would fail in the first year.</p>"
             "<p>Use the years specified by the buyer. Do not silently substitute a better year or a different group company.</p>"),
            ("/ Provisional accounts", "What if the latest balance sheet is unaudited?",
             "<p>Identify the last audited year and label later accounts by period and status. If the clause asks for audited figures, a signature on provisional accounts does not turn them into audited accounts. Seek written clarification through the permitted bid process if the documents are unclear.</p>"
             f'<p>See the <a href="{UDIN}#page=21">ICAI guidance on UDIN for certificates</a>. A valid reference cannot override the bid’s signer or evidence requirements.</p>'),
        ],
        faqs=[
            ("Can I use a generic turnover certificate for every GeM bid?", "Check each bid and its amendments. A prescribed annexure, period, signer or supporting document can change between buyers."),
            ("Can I use the manufacturer’s turnover for a reseller bid?", "Use the entity named in the clause. If both sets are required, prepare separate evidence for each."),
            ("Can GST returns replace audited accounts?", "Only rely on alternatives allowed by the buyer. GST data can help reconcile turnover, but an audit requirement still needs to be addressed."),
            ("What if the business is less than three years old?", "Look for an express rule on the available years or an applicable exemption. Do not change the denominator without a basis in the bid."),
        ],
        other=[CMA, STOCK, ("udyam-msme-registration-benefits-india-2026", "Udyam registration")],
    )


if __name__ == "__main__":
    build()
