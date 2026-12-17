"""Build the LLC guide for 2026 payments."""
from us_information_returns import LLC as SLUG, guide


def build():
    guide(
        SLUG,
        description="Check a US LLC’s Form W-9, tax classification and payment method before applying the 2026 $2,000 Form 1099-NEC threshold. Includes legal fees and examples.",
        keywords="do LLCs get a 1099, LLC partnership, W-9 line 3a, 2026 1099-NEC",
        heading="Do LLCs get a <em>1099?</em>",
        lead="Sometimes. A US business paying a US LLC taxed as a partnership generally reports qualifying nonemployee service payments of $2,000 or more in 2026. For a disregarded LLC, check its owner. Corporations usually qualify for an exemption, with exceptions such as legal fees.",
        intro=("/ Form W-9", "Which name and classification matter?",
               """<p>Start with the signed W-9 and the work performed. For a disregarded entity with a US owner, look for the owner on line 1, the LLC name on line 2 and the owner’s classification on line 3a. Check the taxpayer identification number against the instructions for that owner.</p>
               <p>For an LLC taxed in its own right, line 3a can show P for partnership, C for C corporation or S for S corporation. If the owner is foreign or the paperwork conflicts with the invoice, resolve the documentation before relying on an exemption.</p>"""),
        task="How to check a 2026 contractor ledger",
        steps=[
            ("Identify the payment", "Start with business payments for services by nonemployees. Separate personal spending, wages and purchases of goods from contractor fees."),
            ("Check how each fee was paid", "Separate payment card and qualifying third-party network transactions covered by section 6050W. Those follow the Form 1099-K rules for settlement entities. Check how an app settled the payment before excluding it."),
            ("Total by payee", "Add qualifying direct payments across all invoices for each reportable payee. For 2026, the usual Form 1099-NEC threshold is $2,000 or more. Report backup withholding even below that amount."),
        ],
        sections=[
            ("/ Worked example", "Two invoices for the same US partnership",
             """<p>A business pays a design LLC taxed as a partnership $1,200 in June and $800 in November by direct bank transfer. Both payments are for qualifying services. The total reaches $2,000, so the business generally reports the full $2,000 in Form 1099-NEC box 1a.</p>
             <p>Suppose the second invoice was instead settled by credit card. Only $1,200 remains in the direct payment total. Assuming no other qualifying payments or backup withholding, the usual threshold is not reached. The contractor still accounts for its income.</p>"""),
            ("/ Exceptions", "What if the LLC is a law firm or medical practice?",
             """<p>Corporate status generally does not exempt legal service fees. For 2026, qualifying attorney fees of at least $2,000 belong in Form 1099-NEC box 1a. Gross proceeds paid to an attorney in a settlement can fall under separate Form 1099-MISC box 10 rules. Qualifying medical and health care payments can fall under box 6 of Form 1099-MISC. Check the specific exceptions and thresholds for each box.</p>"""),
            ("/ IRS references", "Which instructions apply?",
             """<p>Read <a href="https://www.irs.gov/pub/irs-pdf/fw9.pdf">Form W-9 and its instructions</a>, the <a href="https://www.irs.gov/instructions/i1099mec">2026 Form 1099-NEC and 1099-MISC instructions</a> and the <a href="https://www.irs.gov/publications/p1099">federal reporting calendar and thresholds</a>.</p>"""),
        ],
        faqs=[
            ("Does an LLC marked P get a 1099?", "P indicates partnership taxation. Check the service, payment channel and annual total. Qualifying payments to a US partnership are generally reportable."),
            ("Does a single-member LLC always get a 1099?", "No. Check any corporate election. For a disregarded entity, the owner’s tax status determines how the payee is treated."),
            ("Does $2,000 exactly count in 2026?", "Yes, assuming the payments otherwise qualify for Form 1099-NEC. The threshold is inclusive and applies to the total for that payee."),
            ("When is the 2026 Form 1099-NEC due?", "The normal deadline to file with the IRS and furnish the recipient copy is Monday 1 February 2027 because 31 January falls on Sunday."),
        ],
    )


if __name__ == "__main__":
    build()
