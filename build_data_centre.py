"""Annual information returns under Rules 281C and 281D."""
from build_lib import page, write_page

SLUG = "foreign-cloud-companies-tax-holiday-indian-data-centres-2047"
TITLE = "Forms 173C and 173D | India data centre tax holiday to 2047"
TOLA = "taxation-and-other-laws-amendment-act-2026-foreign-companies-electronics-contract-manufacturing-funds-fii"
RULES = "https://www.incometax.gov.in/iec/foportal/sites/default/files/2026-12/Notification-no-167-2026.pdf"


def build():
    steps = [
        ("Map the contracts", "List each centre, its Indian operator and the foreign company buying the services. Trace sales to Indian users through the Indian reseller."),
        ("Match the amounts", "Compare invoices, credit notes and open balances by service and tax year. Keep reseller revenue separate from the cost of data centre services."),
        ("Check both declarations", "Compare the contracts with asset registers and actual operating responsibilities. Resolve any uncertainty about who owns or operates the equipment before signing."),
    ]
    checklist = "".join(f"<li><strong>{name}.</strong> {text}</li>" for name, text in steps)
    html = page(
        slug=SLUG, title=TITLE,
        description="Who files Form 173C or 173D for India’s data centre tax holiday? Check the agreements, reseller revenue and annual due dates under Rules 281C and 281D.",
        keywords="India data centre tax holiday, Form 173C, Form 173D, Rule 281C, Rule 281D, foreign cloud companies, Schedule IV 13C",
        hero_kicker="/ Foreign companies &middot; Updated 17 December 2026",
        hero_title_html="India’s data centre tax holiday. <em>Who files which form?</em>",
        hero_lead="The foreign company claiming the exemption files Form 173C. The specified data centre files Form 173D with details of its Indian operator. Both forms are annual, and each filer must check its own income tax return due date.",
        sections=[
            ("/ What changed", "Has the exemption been implemented?",
             f'<p>Yes. On 14 December 2026, the Central Board of Direct Taxes (CBDT) <a href="{RULES}">notified Rules 281C and 281D and both forms</a>. Check the e-filing portal for the current submission procedure. Portal availability has not been verified here.</p>'
             "<p>Section 11 and Schedule IV, item 13C of the Income-tax Act, 2025 cover qualifying income of a foreign company arising or deemed to arise in India from procuring services from a specified data centre. The exemption runs through the tax year ending <strong>31 March 2047</strong>. Other income, including the operator’s service fees and the reseller’s own earnings, needs a separate assessment.</p>"
             "<p>An Indian company must operate the centre, which it may own or lease. The foreign company cannot own or operate any of the centre’s physical infrastructure or resources. Sales to users in India must go through an Indian company acting as reseller. The information requirements also apply. The August 2026 amendment removed the requirement for individual notification of the foreign company.</p>"),
            ("/ Rule 281C", "Form 173C checklist for the foreign company",
             "<ul><li><strong>For each centre</strong> record its name and address, the start date, services, amounts paid or payable, and the Indian operator’s details and PAN. Check whether the operator is an associated enterprise.</li>"
             "<li><strong>For Indian sales</strong> identify the reseller, its associated enterprise status and total revenue earned from India through it. Keep this figure separate from payments to the operator.</li>"
             "<li><strong>For the annexures</strong> gather the procurement and reseller agreements, the reseller’s GST registration if available, and a group chart showing the parent and subsidiaries operating in India. Add other relevant information. See Part B, items 9–14 and note 5.</li></ul>"),
            ("/ Rule 281D", "Form 173D checklist for the specified data centre",
             "<ul><li><strong>Identify the operator.</strong> Gather the Indian company’s name, PAN and contact details. Record whether it owns or leases the centre.</li>"
             "<li><strong>List each foreign company.</strong> Include its address, tax identification number, PAN if available, associated enterprise status, services provided and amounts received or receivable.</li>"
             "<li><strong>Check the agreement.</strong> Part B, item 8 and note 5 describe the agreement with the foreign company buying services and serving users in India. Gather it and any other relevant information. If there are no Indian users, check how the annexure applies before drawing a conclusion about filing.</li></ul>"),
            ("/ Worked example", "What if the invoice is only partly paid?",
             "<p>Assume one ₹10 lakh service invoice for the year, with ₹8 lakh paid and ₹2 lakh still due. There are no taxes, credits or other adjustments in this example. The foreign company’s ₹2 lakh payable should correspond to the operator’s ₹2 lakh receivable. Using only the bank payment would miss part of the charge.</p>"
             "<p>If the foreign company also earned ₹14 lakh through its Indian reseller, that revenue belongs in item 13 of Form 173C. It does not change the ₹10 lakh service charge.</p>"),
            ("/ Deadlines", "When are Forms 173C and 173D due?",
             '<p>Each form is due on or before the relevant return deadline under <a href="https://www.incometaxindia.gov.in/documents/d/guest/income_tax_act_2025_as_amended_by_fa_act_2026-pdf#page=342">section 263(1)(c)</a>. For a company for the tax year from 1 April 2026 to 31 March 2027, the statutory dates are</p>'
             "<ul><li><strong>31 October 2027</strong> if the company is outside the section 172 reporting category.</li>"
             "<li><strong>30 November 2027</strong> if the company must furnish the report under section 172.</li></ul>"
             "<p>Check each company separately and confirm any later changes or extensions. Both forms require electronic filing with a digital signature and verification by a chartered accountant or an authorised person, as applicable.</p>"),
            ("/ Before filing", "How to reconcile the two forms", f"<ol>{checklist}</ol>"),
            ("/ Legal sources", "Where to check the rules",
             '<ul><li><a href="https://www.incometaxindia.gov.in/documents/d/guest/finance-act-2026-pdf-1#page=69">Finance Act, 2026</a> introduced Schedule IV, item 13C.</li>'
             '<li><a href="https://prsindia.org/files/bills_acts/acts_parliament/2026/Taxation_and_Other_Laws_%28A%29_Act_2026.pdf#page=3">Taxation and Other Laws (Amendment) Act, 2026</a>, section 4(b) and 4(f), amended item 13C and note 3(c).</li>'
             f'<li><a href="{RULES}">CBDT Notification No. 167/2026 of 14 December</a> contains the annual filing rules, form fields, declarations and annexures.</li></ul>'),
        ],
        faqs=[
            ("Who files Form 173C?", "The foreign company claiming the Schedule IV, item 13C exemption files Form 173C every tax year. It reports the services bought from each specified data centre and Indian reseller revenue."),
            ("Does Form 173C cover the data centre’s filing?", "No. Rule 281D requires a separate annual Form 173D for the specified data centre, identifying the Indian operator and the foreign companies it serves."),
            ("Can the Indian operator lease the centre?", "Yes. The Indian operating company may own or lease the centre. The other conditions, including restrictions on the foreign company’s ownership and operation of resources, still apply."),
            ("Do the two forms always have the same deadline?", "No. Check the applicable return due date for each filer, including whether a section 172 report is required and whether an extension applies."),
        ],
        related=[
            (TOLA + ".html", "Related", "August 2026 changes for foreign companies"),
            ("transfer-pricing-india-foreign-mnc.html", "Related", "Transfer pricing for foreign groups in India"),
            ("does-foreign-company-need-to-file-income-tax-return-in-india-royalty-fees-dividend-capital-gains-itr-6-2026.html", "Related", "When a foreign company needs an Indian tax return"),
        ],
        cta_headline="", cta_body="", educational=True,
        howto={"name": "How to reconcile the two forms", "description": "Compare data centre records before signing Forms 173C and 173D.",
               "steps": [{"name": name, "text": text} for name, text in steps]},
    )
    html = html.replace('href="insights.html" class="back"', 'href="all-guides.html" class="back"')
    html = html.replace("Prepared with AI assistance for general information.", "Prepared with AI assistance in research and drafting. General information only.")
    write_page(SLUG, html, newline="\n")


if __name__ == "__main__":
    build()
