"""Form 5472 transaction guide for the December 2026 revision."""
from build_lib import page, write_page
from build_batch_ks_form_5472_penalty_abatement import (
    DEADLINES, FILING, FILING_SOURCES, LINKS, LLC, NOTICE,
)

SLUG = LINKS["parts"][0][:-5]
TITLE = "Form 5472 Parts IV, V and VI | Owner loans and contributions"
SUMMARY = (
    "See where owner loans, capital contributions and formation costs fit on Form 5472. "
    "Includes a no-sales LLC example and December 2026 changes to Part VII."
)
TASK = "How to check the year’s owner transactions"
STEPS = [
    ("Identify the parties",
     "Confirm the US tax classification, ownership dates and each related party. Keep the formation records and any tax election with the ownership chart."),
    ("Trace the payments",
     "Match invoices to both the company and owner records. List the payer, recipient, date, purpose and any reimbursement. Include opening loan balances and noncash transfers."),
    ("Reconcile the amounts",
     "Separate capital, debt, interest and services. Reconcile each related party to the ledger in US dollars. Retain the exchange-rate workings and attach the schedule required by the instructions."),
]
FAQS = [
    ("Does an owner loan go in Part V?",
     "For a documented loan from a foreign related party to the reporting company, check Part IV line 17. A loan in the other direction goes on line 31. Keep principal and interest separate."),
    ("What goes in Form 5472 Part V?",
     "A foreign-owned US disregarded entity uses an attached statement for additional reportable transactions outside Part IV. These can include contributions, distributions, formation and dissolution transactions."),
    ("My LLC had no revenue or bank account. Is a filing still possible?",
     "Yes. Check who paid formation bills and whether the owner contributed money or property. The IRS exception for no reportable transactions depends on the transactions during the year."),
    ("What does the Part VI attachment describe?",
     "For a covered exchange with a foreign related party, describe what each side transferred or performed, any payment and a reasonable indication of value."),
]


def build():
    checklist = "<ol>" + "".join(f"<li><strong>{name}.</strong> {text}</li>" for name, text in STEPS) + "</ol>"
    sections = [
        ("/ Owner funding", "The same $5,000 can have two different treatments",
         "<p>Assume a foreign individual owns a US single-member LLC treated as a disregarded entity (DE) for federal income tax. The LLC had no sales in 2026.</p>"
         "<p><strong>Capital contribution.</strong> The owner put in $5,000 as equity. If the contribution is reportable and outside Part IV, check Part V and describe the transfer on an attached statement.</p>"
         "<p><strong>Loan to the LLC.</strong> Instead, assume the records support a $5,000 loan from the owner. The opening balance was zero and the LLC repaid $1,500 of principal. "
         "Under the outstanding balance method, line 17a starts at $0 and line 17b ends at $3,500. With the monthly average method, leave 17a blank and use the monthly average on 17b.</p>"
         "<p>A transfer description alone may not establish whether the funding was a loan. Review the agreement, repayment terms, approvals and actual entries before classifying it.</p>"),
        ("/ Parts I to III", "Whose transactions are being reported?",
         "<p>Part I identifies the reporting corporation. Part II covers the relevant 25% foreign shareholders, including the foreign owner of a foreign-owned US DE. Part III identifies the related party for this form.</p>"
         "<p>Generally prepare a separate Form 5472 for each related party with a reportable transaction. Check US related parties too. The instructions do not require their transactions to be individually identified in Parts IV, V and VI.</p>"),
        ("/ Part IV", "Which way did the loan go?",
         "<ul><li><strong>The reporting company borrowed.</strong> Review line 17 for the balances and line 32 for interest paid or accrued, reporting only the deductible amount where section 163(j) limits the deduction.</li>"
         "<li><strong>The reporting company lent.</strong> Review line 31 for the balances and line 18 for interest received or accrued.</li></ul>"
         "<p>Include relevant loans already outstanding at the start of the year. Check the other monetary categories for sales, services, rent and royalties. Part IV applies when the foreign person box is checked in Part III.</p>"),
        ("/ Part V", "What if the owner paid the formation bill personally?",
         "<p>Suppose the owner paid a $300 invoice directly to a formation agent. The LLC’s bank statement shows no payment. Keep the invoice, proof of payment, formation date and any later reimbursement.</p>"
         "<p>Identify the arrangement between the owner and the LLC separately from the agent’s invoice. Did the owner contribute funds, expect repayment or settle an amount already owed? "
         "A foreign-owned US DE must check Part V for other reportable transactions outside Part IV, including formation, acquisition, disposal or dissolution activity. Describe the relevant transactions on a separate sheet. Avoid counting the same payment twice.</p>"),
        ("/ Part VI", "What changed hands besides cash?",
         "<p>Check noncash exchanges and transactions for less than full consideration with a foreign related party. For example, an owner might provide equipment without a cash payment. "
         "For a reportable exchange, check Part VI and attach a separate sheet. Describe the property, rights, obligations or services exchanged in both directions. Include the consideration and an estimate of fair market value where possible, or another reasonable indicator of value. Check whether Part V also needs a description.</p>"),
        ("/ Parts VII to IX", "What changed in December 2026?",
         "<p>All reporting corporations complete Part VII. On the December 2026 revision, lines 38a–38c address related-party imports under section 1059A. "
         "If line 37 is yes, complete all three. For each yes on 38a or 38b, attach a statement explaining the difference, amount and reason under a separate heading. Line 38c asks whether supporting documents existed and were available in the US at filing.</p>"
         "<p>Line 41a uses the updated section 250 term <em>foreign-derived deduction eligible income</em>. Check whether the reporting corporation claims the deduction for transactions with this party.</p>"
         "<p>Complete a separate Part VIII for each cost sharing arrangement in which the reporting corporation was a controlled participant. Reconcile the number to Part I, line 1k.</p><p>Part IX separates base erosion payments (line 50), the associated tax benefits (line 51) and qualified derivative payments (line 52). Check the section 59A definitions and exceptions before using any ledger totals.</p>"),
        ("/ Records", TASK, checklist),
        ("/ Filing", "When does the 2026 form go to the IRS?",
         "<p>When filing is required, a foreign-owned US DE attaches Form 5472 to a pro forma Form 1120. Follow the dedicated IRS fax or mailing instructions, including for a Form 7004 extension request. "
         "A corporation filing its own income tax return generally attaches Form 5472 to that return.</p>" + DEADLINES),
        ("/ Official sources", "Check the form for the tax year",
         '<p>Compare the <a href="https://www.irs.gov/pub/irs-pdf/f5472.pdf">current IRS form</a> with the '
         '<a href="https://www.irs.gov/pub/irs-prior/i5472--2026.pdf">December 2026 instructions</a>. '
         'For other periods, check the <a href="https://www.irs.gov/forms-pubs/about-form-5472">IRS revision history</a>.</p>' + FILING_SOURCES),
    ]
    related = [LINKS[k] for k in (FILING, LLC, NOTICE, "extension", "books", "definition", "calculator")]
    related.append(("irs-form-8832-entity-classification-election-for-indian-owned-us-llc-2026-llc-taxed-as-c-corp-75-days-60-months-late-relief-why-no-s-corp-form-2553.html",
                    "Classification", "Form 8832 and LLC tax classification"))
    html = page(
        slug=SLUG, title=TITLE, description=SUMMARY,
        keywords="Form 5472 Part V, Part IV line 17, Part VI, owner paid LLC expenses, foreign-owned US disregarded entity",
        hero_kicker="/ US reporting &middot; Updated 17 December 2026",
        hero_title_html="Form 5472 <em>Was it a loan or a contribution?</em>",
        hero_lead="An LLC borrowing from its foreign owner checks Part IV, line 17. A foreign-owned US disregarded entity checks Part V for additional transactions such as capital contributions. A year without sales can still involve both.",
        sections=sections, faqs=FAQS, related=related, educational=True, cta_headline="", cta_body="",
        howto={"name": TASK, "description": SUMMARY, "steps": [{"name": k, "text": v} for k, v in STEPS]},
    )
    html = html.replace('href="insights.html" class="back"', 'href="all-guides.html" class="back"')
    html = html.replace("Prepared with AI assistance for general information.",
                        "Prepared with AI assistance in research and drafting. General information only.")
    write_page(SLUG, html, newline="\n")


if __name__ == "__main__":
    build()
