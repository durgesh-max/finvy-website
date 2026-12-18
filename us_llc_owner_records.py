"""Keep the established URL for the foreign-owned LLC guide."""
from build_lib import page, write_page

SLUG = "best-ca-form-5472-foreign-owned-us-llc"
TITLE = "Form 5472 for a foreign-owned US LLC with no sales"
DESC = "Check owner contributions, formation costs and transfers for a foreign-owned US LLC. See when a pro forma Form 1120 applies and what to keep for an IRS notice."
IRS = "https://www.irs.gov/instructions/i5472"
LLC = "https://www.irs.gov/businesses/small-businesses-self-employed/limited-liability-company-llc"
TASK = "How to prepare a record of owner transactions"
STEPS = [
    ("Confirm ownership", "Collect the formation documents, employer identification number, ownership history, tax elections and prior returns. Identify each related party and the dates of any ownership changes."),
    ("Trace the payments", "List each date, payer, recipient, currency, amount and purpose. Include costs paid with a personal card. Match each entry to an invoice, bank statement or receipt."),
    ("Reconcile the balance", "Separate contributions, distributions, loans and repayments. Match the closing balance to the books and flag any missing evidence or differences for review."),
]
FAQS = [
    ("Does zero revenue mean my US LLC can skip Form 5472?",
     "No. A foreign-owned US disregarded entity may have reportable owner transactions even before its first sale. Check formation payments and transfers in both directions."),
    ("Does an Indian passport make the owner a foreign person?",
     "A passport alone cannot settle US tax status. Check whether the owner is a US person for the relevant year, including US tax residence and any applicable exceptions."),
    ("Can a foreign-owned US disregarded entity e-file Form 5472?",
     "The IRS directs these entities to fax or mail the form with a pro forma Form 1120 using the dedicated instructions. Keep the transmission report or mailing evidence."),
    ("What should I keep if the IRS sends a penalty notice?",
     "Keep every page of the notice, the response deadline, copies of the return and attachments, any extension request, proof of filing and a dated account of events."),
]
RELATED = [
    ("how-to-file-form-5472", "Form 5472 filing overview"),
    ("form-5472-penalty-abatement-reasonable-cause-form-843-foreign-owned-us-llc-2026", "Reading a Form 5472 penalty notice"),
    ("how-to-register-llc-company-in-usa-from-india-odi-ein-form-5472-tax-2026", "US LLC formation from India"),
    ("us-bookkeeping-accounting-tax-compliance-for-indian-founders-2026-us-llc-c-corp-form-1120-5472-delaware-franchise-tax-quickbooks-month-end", "US company bookkeeping"),
    ("for-foreign-clients", "Foreign companies and India"),
    ("durgesh", "CA Durgesh Chavda and Bharat Quantum Prospera"),
]


def build():
    checklist = "".join(f"<li><strong>{name}.</strong> {text}</li>" for name, text in STEPS)
    sections = [
        ("/ Classification", "Which LLCs use the pro forma return?",
         f'<p>Start with the <a href="{LLC}">IRS rules for LLC classification</a>. A US LLC with one owner is generally disregarded for federal income tax unless it elects corporate treatment. If a foreign person wholly owns it, check the separate information reporting rules under section 6038A.</p>'
         '<p>A domestic LLC with two or more members generally starts as a partnership. A company taxed as a corporation follows the corporate return rules. A US corporation with at least 25% foreign ownership may itself have a Form 5472 obligation. Check ownership by vote or value, indirect ownership, related parties and applicable exceptions.</p>'),
        ("/ Example", "What if I paid the formation fee myself?",
         '<p>Suppose an owner paid a $300 formation invoice with a personal card and later transferred $2,000 to the LLC bank account. The company had no sales. The bank statement shows only the $2,000. The invoice and card statement explain the other payment.</p>'
         f'<p>Check whether the LLC reimbursed the owner or recorded a contribution or loan. Under the <a href="{IRS}">IRS instructions for Parts IV and V</a>, a foreign-owned disregarded entity describes other reportable transactions, including relevant formation payments, contributions and distributions, on an attachment to Part V. Exclude amounts already reported in Part IV from that attachment.</p>'),
        ("/ Records", TASK, f"<ol>{checklist}</ol>"),
        ("/ Filing", "Which deadline and filing method apply?",
         f'<p>For a foreign-owned US disregarded entity that must report, attach Form 5472 to a pro forma Form 1120. Generally prepare a separate Form 5472 for each related party with reportable transactions. Check the owner’s US tax year, or use the calendar year if the owner has none. The applicable Form 1120 due date, including valid extensions, controls.</p>'
         f'<p>Use the dedicated fax number or mailing address under <a href="{IRS}">When and Where To File</a>. The IRS does not allow electronic filing of Form 5472 for these entities. To request an extension, use the special Form 7004 instructions by the original due date. Check the <a href="https://www.irs.gov/forms-pubs/about-form-5472">current form and revision</a> before filing.</p>'
         '<p>For an owner based in India, review <a href="form-odi-apr-annual-performance-report-india-2026.html">Indian overseas investment reporting</a> separately. The US return alone cannot determine Indian obligations.</p>'),
        ("/ Notices", "When can the $25,000 penalty increase?",
         f'<p>The <a href="{IRS}">IRS penalty instructions</a> specify $25,000 for failing to file as required or keep required records. A substantially incomplete form counts as a failure to file.</p>'
         '<p>If the failure continues beyond 90 days after IRS notification, another $25,000 applies for each affected related party for each subsequent 30-day period or part of one while the failure continues. The notice may specify an earlier response deadline. Record that date immediately and have the notice and filing history reviewed together.</p>'),
    ]
    doc = page(
        slug=SLUG, title=TITLE, description=DESC, keywords="Form 5472, foreign-owned US LLC, pro forma Form 1120",
        hero_kicker="/ US reporting &middot; Updated 18 December 2026",
        hero_title_html="Does a foreign-owned US LLC need Form 5472 <em>with no sales?</em>",
        hero_lead="It can. If a foreign owner funded a single-member LLC or paid its formation costs, there may be a reportable transaction. Check how the US taxes the LLC, who owned it and what changed hands during the year.",
        sections=sections, faqs=FAQS, related=[(slug+".html", "Related", label) for slug, label in RELATED],
        educational=True, cta_headline="", cta_body="",
        howto={"name": TASK, "description": DESC, "steps": [{"name": n, "text": t} for n, t in STEPS]})
    doc = doc.replace('href="insights.html" class="back"', 'href="all-guides.html" class="back"')
    doc = doc.replace("Prepared with AI assistance for general information.", "Prepared with AI assistance in research and drafting. General information only.")
    write_page(SLUG, doc, newline="\n")


if __name__ == "__main__":
    build()
