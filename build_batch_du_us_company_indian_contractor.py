"""Build the CONTRACTOR guide for 2026 payments."""
from us_information_returns import CONTRACTOR as SLUG, guide


def build():
    guide(
        SLUG,
        description="Does a US company issue a 1099 to a contractor in India? Check W-8BEN, W-8BEN-E or W-9, where the work happened and which records to keep.",
        keywords="paying international contractors 1099, Indian contractor W-8BEN, W-9, 1042-S",
        heading="Does a US company issue a <em>1099 to a contractor in India?</em>",
        lead="Generally no Form 1099-NEC is due for an ordinary service fee paid to a properly documented foreign independent contractor who performs all the work in India. A US person living in India or a contractor who works partly in the US needs a different analysis.",
        intro=("/ Documentation", "Which form does the payer request?",
               """<ul><li><strong>US person, including a US citizen living in India.</strong> Generally request Form W-9. Check the normal US reporting rules for the payee and payment.</li>
               <li><strong>Foreign individual who owns the income.</strong> Form W-8BEN generally documents foreign status for services performed outside the US.</li>
               <li><strong>Foreign corporation that owns the income.</strong> Form W-8BEN-E is generally appropriate. Confirm the entity’s US classification. Partnerships, intermediaries and disregarded entities can require different documentation.</li></ul>
               <p>The payee gives the appropriate certificate to the requester through a secure channel. The payer keeps it privately. A W-8 form alone does not establish where services took place or confer a treaty exemption.</p>"""),
        task="How to document a cross-border service payment",
        steps=[
            ("Check the parties", "Match the contract, signed tax certificate, invoices and actual recipient. Resolve inconsistent names, expired forms or a change in status before relying on the paperwork."),
            ("Record where work happened", "Keep project dates, working locations and US workdays. Separate service fees from licences, royalties and other charges. Flag possible employment for review."),
            ("Reconcile the payment", "Match the invoice to the gross fee, charges and bank credit. Retain the payment confirmation, remittance advice and the basis for the reporting decision."),
        ],
        sections=[
            ("/ Examples", "What changes if the contractor travels?",
             """<p><strong>All work in Pune.</strong> A documented foreign individual develops software entirely in Pune for a US client. The fee covers services only. Payment in dollars from a US bank does not change where the work occurred. The fee is generally foreign-source, with no US chapter 3 withholding or Form 1042-S solely for that fee.</p>
             <p><strong>Part of the work in Boston.</strong> If the same person also performs project work in Boston, identify the US portion. Workdays often provide the allocation basis. Check US withholding, reporting and possible treaty documentation before payment. A trip with no work requires a different factual record.</p>"""),
            ("/ India", "What should the contractor keep for Indian reporting?",
             """<p>Retain invoices, the agreement, receipt evidence, exchange-rate workings and applicable GST records. US reporting does not determine Indian income tax. For export of services under section 2(6) of the IGST Act, check the supplier in India, recipient and place of supply outside India, receipt in convertible foreign exchange or RBI-permitted rupees, and the distinct-establishment condition.</p>
             <p>Check zero-rating under section 16 and whether a Letter of Undertaking applies. If someone in India can bind the US business or works under employee-like control, review permanent establishment and payroll issues separately.</p>"""),
            ("/ Primary sources", "Where can I verify the rules?",
             """<p>See the IRS guidance on <a href="https://www.irs.gov/individuals/international-taxpayers/source-of-income-personal-service-income">where services are performed</a> and <a href="https://www.irs.gov/individuals/international-taxpayers/foreign-source-income-form-1042-s-reporting-not-required">foreign-source income and Form 1042-S</a>.</p>
             <p>Check the instructions for <a href="https://www.irs.gov/instructions/iw8ben">W-8BEN</a>, <a href="https://www.irs.gov/instructions/iw8bene">W-8BEN-E</a>, <a href="https://www.irs.gov/pub/irs-pdf/fw9.pdf">W-9</a> and <a href="https://www.irs.gov/instructions/i1099mec">1099-NEC</a>. For India, see the <a href="https://www.indiacode.nic.in/bitstream/123456789/2251/4/a2017-13.pdf">IGST Act, sections 2(6) and 16</a>.</p>"""),
        ],
        faqs=[
            ("Does paying more than $2,000 trigger a 1099 for every overseas contractor?", "No. First establish the payee’s status and the source and type of income. The 2026 threshold applies to qualifying payments."),
            ("Can a US citizen living in India give W-8BEN?", "A US citizen generally supplies Form W-9. A residential address in India does not establish foreign status for this purpose."),
            ("Does a W-8BEN replace Form 1099-NEC?", "No. W-8BEN documents foreign status in appropriate cases. The payer determines any reporting obligation separately."),
            ("What if a single invoice includes a software licence?", "Separate the licence terms and price from the service fee. The sourcing and withholding rules for royalties can differ from the rules for services."),
        ],
    )


if __name__ == "__main__":
    build()
