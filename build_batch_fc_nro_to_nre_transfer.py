"""NRO to NRE transfers. Keep tax reporting distinct from a bank's checklist."""
from build_lib import page, write_page
from build_nro_guides import FORMS, GENERAL, LINKS, RBI, TAX

SLUG = LINKS["nre"][0][:-5]
TITLE = "How to Transfer Money from NRO to NRE | Limit and Forms 145–146"
CHECKER = "nri-send-money-to-from-india-checker"
DEPOSITS = "https://www.rbi.org.in/Scripts/BS_ViewMasDirections.aspx?id=10198"
BANK = ("https://www.hdfc.bank.in/malayalam/content/dam/hdfcbankpws/in/en/personal-banking/"
        "discover-products/nri-banking/forms-centre/nro-to-nre-fund-transfer-13-feb-2025.pdf")
READING = [
    LINKS[GENERAL], LINKS["inheritance"],
    ("nri-sell-property-in-india-from-abroad-power-of-attorney-tds-repatriation-2026.html", "Property sale documents"),
    ("nri-nro-interest-tds-refund-calculator-treaty-rate-by-country-2026.html", "NRO interest and tax deducted"),
    ("nre-nro-fcnr-account-tax-rules.html", "NRE, NRO and FCNR accounts"),
    ("old-vs-new-income-tax-form-numbers-2026-15ca-145-15cb-146-10f-41.html", "Old and new tax form numbers"),
    (CHECKER + ".html", "Money transfer checker"),
    ("nri-nre-nro-conversion-returning-india-2026.html", "Accounts after returning to India"),
    ("how-to-invest-in-indian-stock-market-from-usa-uk-uae-nri-oci-foreigner-demat-pis-tax-2026.html", "Investing in Indian shares"),
    ("how-to-send-money-to-nre-account-from-india-parents-gift-to-nri-nro-route-lrs-nro-to-nre-transfer-form-145-146-2026.html", "Family gifts and account credits"),
]


def build():
    task = "How to transfer funds from NRO to NRE"
    description = ("Check the USD 1 million limit, bank evidence and when Form 146 goes with Form 145. "
                   "See how current income differs from an NRO balance transfer.")
    steps = [
        ("Trace the credits", "Match each amount on the NRO statement to its source. Collect rent agreements, interest statements, sale deeds or inheritance records as applicable, plus evidence of tax deducted or paid."),
        ("Reconcile earlier transfers", "List transfers using the asset facility since 1 April across all banks, including earlier credits to NRE under that facility. Use the same authorised dealer for instalments of one remittance."),
        ("Confirm the bank requirements", "Ask the bank holding the NRO account for its current transfer request, declarations, proof of the destination account and applicable tax documents. Use a secure bank channel and keep both statements after the credit."),
    ]
    checklist = "".join(f"<li><strong>{name}.</strong> {text}</li>" for name, text in steps)
    sections = [
        ("/ Source of funds", "Is this a balance transfer or current income?",
         """<p><strong>Moving an existing balance.</strong> The RBI permits a transfer from a non-resident ordinary (NRO) account to a non-resident external (NRE) account within the asset facility. Eligible savings, sale proceeds and inherited funds using this facility share one April–March limit.</p>
         <p><strong>Receiving current income.</strong> Rent, dividends, pension or interest may be credited to NRE when the authorised dealer is satisfied about the source and the tax deducted, paid or provided for. RBI also permits remittance of current income from NRO directly abroad. For a mixed or accumulated balance, ask the bank to identify the route for each credit before counting it.</p>"""),
        ("/ Bank checklist", task, f"<ol>{checklist}</ol>"),
        ("/ Example", "What if two banks are involved?",
         """<p>Suppose an NRI used USD 700,000 of the asset facility in October 2026 and plans to move another USD 250,000 equivalent from NRO to NRE in January 2027 under the same facility. Both dates fall in 2026–27. The combined amount is USD 950,000, leaving USD 50,000 before any other use. A second bank does not create a second allowance.</p>
         <p>For accounts at different banks, confirm whether the sending bank supports a direct credit and what it accepts as proof of ownership. Keep a record of prior utilisation. If a transfer is pending near 31 March, confirm the date on which the bank counted it.</p>"""),
        ("/ Tax documents", "Does every transfer require a Form 146 certificate?",
         """<p>Moving your own funds does not itself create income. Check the tax on the original rent, interest or gain separately. A large transfer alone does not establish that a certificate is required.</p>""" + FORMS +
         f'<p>For example, <a href="{BANK}">HDFC Bank’s transfer checklist</a> identifies Form 146 as mandatory when Part C of Form 145 is used. Confirm the latest checklist with the bank handling the transfer. Where the tax character is unclear, have the underlying records reviewed before selecting a part.</p>'),
        ("/ Primary sources", "RBI and income-tax references",
         f'<ul><li><a href="{DEPOSITS}">RBI direction on deposits, paragraphs 4.7 and 6.8</a> and the <a href="https://www.rbi.org.in/Scripts/BS_FemaNotifications.aspx?Id=13553">18 June 2026 amendment to Schedules 1 and 3</a>.</li>{RBI}{TAX}</ul>'),
    ]
    faqs = [
        ("Can I transfer money from my NRO account to my NRE account?", "Yes, an eligible NRI can request a transfer of documented funds within the applicable facility. Confirm both accounts are correctly designated, especially after returning to India."),
        ("Does the USD 1 million limit restart in January?", "No. The financial year runs from 1 April to 31 March. January and the preceding December fall in the same year."),
        ("Is an NRO to NRE transfer taxable?", "Moving your own balance does not itself create taxable income. Keep records of the underlying income or sale and the tax treatment."),
        ("Do I need both Form 15CA and Form 15CB?", "From 1 April 2026 the corresponding forms are 145 and 146. Check rule 220 and the bank checklist. Form 146 supports Part C of Form 145 and is not automatic for every NRO transfer."),
        ("Can rent be credited to NRE?", "Current rent can qualify when the authorised dealer is satisfied about the income and applicable tax. Ask how accumulated rent already held with other funds in NRO will be treated."),
        ("Can the NRO and NRE accounts be at different banks?", "Check the sending bank’s process for an NRE account at another bank. It may request proof of account type, holder name and earlier use of the facility."),
    ]
    result = page(
        slug=SLUG, title=TITLE, description=description, keywords="NRO to NRE transfer, Form 145, Form 146, bank documents",
        hero_kicker="/ NRI banking &middot; Updated 17 December 2026",
        hero_title_html="How to transfer money <em>from NRO to NRE</em>",
        hero_lead="An eligible NRI can move funds between their own accounts under the USD 1 million annual asset facility. Start with the source of each credit and earlier use of the limit. Form 146 is required for Part C of Form 145. The account type alone does not decide the paperwork.",
        sections=sections, faqs=faqs, related=[(row[0], "Related", row[-1]) for row in READING],
        cta_headline="", cta_body="", educational=True,
        howto={"name": task, "description": description,
               "steps": [{"name": name, "text": text} for name, text in steps]},
    )
    write_page(SLUG, result.replace("Prepared with AI assistance for general information.",
                                  "Prepared with AI assistance in research and drafting. General information only."), newline="\n")


if __name__ == "__main__":
    build()
