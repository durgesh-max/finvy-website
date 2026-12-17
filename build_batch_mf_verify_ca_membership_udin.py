"""ICAI checks for recipients. Never collect membership or document details here."""
from certificate_guides import VERIFY as SLUG, CMA, UDIN, guide


def build():
    guide(
        SLUG,
        description="How to verify a CA in India: check the ICAI membership number and certificate of practice, a firm's FRN, and verify the 18-character UDIN on the ICAI portal. Red flags to watch for.",
        keywords="CA membership verification online, ICAI member search by membership number, Trace a Member, certificate of practice, FRN, verify UDIN",
        heading="CA membership verification. <em>Which ICAI check do you need?</em>",
        lead="Use ICAI’s Trace a Member service to check a person with their six-digit membership number. To check a signed certificate, use the document’s 18-character UDIN. If a firm is named, check its registration separately.",
        intro=("/ Official links", "Where to look up a CA, a firm or a document",
               '<ul><li><a href="https://traceamember.icai.org/"><strong>Trace a Member</strong></a> asks for the membership registration number (MRN) and the verifier’s details. Complete the email verification on ICAI’s site.</li>'
               '<li><a href="https://lof.icai.org/"><strong>ICAI List of Firms</strong></a> lets you compare the firm name and firm registration number (FRN). Check the list date. The 1 April 2026 edition is a snapshot.</li>'
               '<li><a href="https://udin.icai.org/"><strong>Verify UDIN</strong></a> checks the Unique Document Identification Number recorded for the signed work. Use the verification option for recipients.</li></ul>'
               '<p>Enter the requested information only on the official portal. Keep one-time codes private.</p>'),
        task="How to check a CA certificate online",
        steps=[
            ("Identify the signer", "Find the individual’s name and membership number in the signature block. Ask for the number if you have only a name, a firm logo or an FRN."),
            ("Compare the records", "Match the individual with Trace a Member and check the firm separately where relevant. Confirm the practice status required for the work on the signing date."),
            ("Check the signed version", "Use the UDIN printed on the final document. Compare the details ICAI returns with the signer and document in hand. Resolve any discrepancy before relying on it."),
        ],
        sections=[
            ("/ Certificate of Practice", "Does an ICAI membership match settle signing authority?",
             '<p>Membership alone cannot settle that question. Under <a href="https://www.icai.org/post/the-chartered-accountants-act-1949-no-38-of-1949-14-11-2007">section 6 of the Chartered Accountants Act, 1949</a>, practice requires a Certificate of Practice (CoP). '
             f'The <a href="{UDIN}#page=9">ICAI UDIN FAQs</a> explain the full-time CoP requirement for generating a UDIN.</p>'
             '<p>If a directory does not establish status on the date in question, ask for confirmation from the signer or ICAI. A dated listing can predate a change in the firm or membership.</p>'),
            ("/ Mismatches", "What if verification fails?",
             f'<p>Recheck the complete reference against the original. The <a href="{UDIN}#page=8">ICAI format in FAQ 4</a> contains both letters and numbers. A QR code can open the verification page. Check the destination before entering information.</p>'
             '<p>If the result still differs, is revoked or cannot be located, pause reliance and contact the issuer through an independently confirmed channel. Ask whether a replacement exists and check that copy afresh. A failed lookup alone does not establish misconduct.</p>'),
        ],
        faqs=[
            ("Can I verify a CA by name alone?", "Trace a Member asks for a six-digit membership number. Ask the signer for it before trying to distinguish people with similar names."),
            ("Can I use a firm registration number to check an individual?", "An FRN identifies the firm. Use the individual’s MRN for the member check and the document’s UDIN for the certificate check."),
            ("Does a valid UDIN prove all the figures are correct?", "No. Compare the signed document with the portal result, then check the period, scope, evidence and limitations relevant to your purpose."),
            ("What if I have only a draft?", "Ask for the final signed version before verifying it. A reference from an earlier document cannot establish the status of a later version."),
        ],
        other=[CMA, ("how-to-pick-indian-ca-firm-for-foreign-company-complete", "Questions for foreign companies"),
               ("which-ca-is-best-for-nri-tax-filing-india", "NRI tax filing considerations"),
               ("form-15ca-15cb-foreign-remittance-india", "Remittance documents"),
               ("form-3ca-3cb-3cd-tax-audit-india-2026-checklist", "Tax audit reports")],
    )


if __name__ == "__main__":
    build()
