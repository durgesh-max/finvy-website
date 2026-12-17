"""Evidence for visa applications. No individual assessment or document collection."""
from certificate_guides import INCOME as SLUG, UDIN, guide
from build_batch_qj_net_worth_certificate import GN, IRCC


def build():
    guide(
        SLUG,
        description="Check what a visa income certificate can show. Compare income tax returns, self-employment records, sponsorship evidence and accessible funds with two official examples.",
        keywords="income certificate by CA, visa income proof, ITR, self employed applicant, parent sponsor, UDIN",
        heading="Income certificate for a visa. <em>What evidence goes with it?</em>",
        lead="Check the current instructions for the visa category and country. A CA income certificate can summarise income for a period. You may also need records showing where the money came from, who will pay and which funds are available.",
        intro=("/ Applicants and sponsors", "Do I need a CA certificate if I have filed ITRs?",
               "<p>Look for the specific evidence the authority requests. An income tax return (ITR) describes a tax period. A bank statement shows transactions and balances. A certificate can help reconcile figures where the authority accepts it. Each document answers a different question.</p>"
               '<p>For example, <a href="https://www.gov.uk/government/publications/visitor-visa-guide-to-supporting-documents/guide-to-supporting-documents-visiting-the-uk">UK visitor guidance</a> gives business registration or recent invoices as examples for ongoing self-employment. It also discusses bank evidence showing where funds came from.</p>'),
        task="How to organise income evidence for a visa application",
        steps=[
            ("Identify the person and period", "Separate the applicant’s income from each sponsor’s. Note the requested years, currency, translation requirements and document dates."),
            ("Match the records", "For each requested year, compare the return and income computation with payslips or business accounts. Match recent income with invoices, receipts and bank credits where relevant."),
            ("Explain differences", "Document large deposits, transfers between your own accounts and differences between business receipts and personal income. Keep the original records available for any required checks."),
        ],
        sections=[
            ("/ Self-employment", "Why can bank credits exceed the income on an ITR?",
             "<p>Suppose a sole proprietor receives ₹12 lakh from customers and transfers ₹2 lakh from another personal account. The receiving account shows ₹14 lakh of credits. The ₹2 lakh transfer is already owned money. If the business has ₹5 lakh of expenses, the simplified profit is ₹7 lakh before tax adjustments.</p>"
             "<p>Label the period and basis of each figure. Neither the total bank credits nor the simplified profit determines taxable income or the amount available to fund a trip.</p>"),
            ("/ Parents and sponsors", "What should a parent paying for studies document?",
             f'<p>For example, <a href="{IRCC}">Canada’s study permit guidance</a> discusses the relationship, support amount, sponsor’s circumstances and evidence that support can be provided. It also lists education loans and scholarships. Follow the current checklist for the application.</p>'
             "<p>Separate income earned during the year from savings on hand. If tuition has already been paid, keep the receipt and identify what remains available for living and travel costs.</p>"),
            ("/ Certificate scope", "What should I check on a signed certificate?",
             f'<p>Check whose income it covers, the years, sources, currency, records examined and limitations. See the <a href="{GN}">ICAI Guidance Note on Reports or Certificates for Special Purposes</a>. '
             f'For a CA certificate, check the signing details and <a href="{UDIN}#page=21">Unique Document Identification Number (UDIN)</a>. Use the receiving authority’s designated channel for personal records.</p>'),
        ],
        faqs=[
            ("How many years of ITRs do I need?", "Use the period specified for the visa category and application location. Check whether the authority also asks for more recent income evidence."),
            ("What if a requested return is unavailable?", "Identify the missing period and check which explanations or alternative records the authority accepts. A certificate cannot establish that an unfiled return was filed."),
            ("Can a business owner show turnover as personal income?", "Turnover measures business sales. Reconcile expenses, the ownership structure and the amounts earned by the applicant before presenting personal income."),
            ("Is a parent’s property proof of available tuition money?", "A valuation can document an asset. Separately establish how and when the parent will provide funds to meet the costs."),
        ],
        other=[("belated-itr-31-december-2026-section-139-4-india", "Belated income tax returns"),
               ("what-happens-if-i-dont-file-itr-india-belated-itr-u-late-fee-notice-prosecution-2026", "Missing income tax returns")],
    )


if __name__ == "__main__":
    build()
