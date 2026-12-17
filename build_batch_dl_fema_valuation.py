"""FEMA pricing rules for Indian equity investments."""
from foreign_investment_guides import SOURCES, VAL, guide


def build():
    guide(
        VAL, description="Check RBI paragraph 8.11 on the age of a FEMA valuation certificate, the SEBI pricing exception, who can sign and when to revisit a delayed closing.",
        keywords="FEMA valuation report validity, 90 days, share transfer, fair value, pricing guidelines",
        heading="FEMA valuation reports <em>and the 90-day rule</em>",
        lead="RBI paragraph 8.11 limits the age of a valuation certificate used for pricing to 90 days on the investment date. The paragraph excludes prices determined under SEBI guidelines. First check whether the pricing provisions apply to the transaction.",
        intro=("/ Delayed closing", "Does a later signature restart the 90 days?",
               """<p>Keep the effective valuation date, the certificate signature date and the investment date separately. A new signature on an old valuation does not establish that the financial information is current. Check which date the authorised dealer bank will verify.</p>
               <p>Suppose the valuation and signature are both dated <strong>1 November 2026</strong>. On 30 January 2027 the certificate is 90 days old. On 31 January it is 91 days old. If paragraph 8.11 applies and closing slips to the later date, arrange an updated valuation before proceeding. Keep the actual dates on all versions.</p>"""),
        task="How to check the valuation before closing",
        steps=[
            ("Identify the instrument", "Record the issuer, investor, seller, FEMA residence, repatriation basis and whether this is an issue, transfer, conversion or swap. Check the listed status and any special route."),
            ("Reconcile the value", "Compare the agreed price with the relevant floor or ceiling. Check the method, assumptions, financial statements, outstanding instruments and per-share calculation against the capitalisation table."),
            ("Recheck the dates", "Put the valuation date, signature, payment, issue or transfer and reporting dates on one timeline. Revisit the certificate if the terms, financial position or closing date change."),
        ],
        sections=[
            ("/ Unlisted shares", "Which way does the pricing limit work?",
             """<p>Where the general pricing provisions apply, an issue to a non-resident or sale by a resident to a non-resident normally has a fair value <strong>floor</strong>. A sale from a non-resident to a resident normally has a fair value <strong>ceiling</strong>.</p>
             <p>For example, a fair value of ₹120 per share would place an ordinary new issue at ₹110 below the floor. A resident buying from a non-resident at ₹130 would be above the ceiling. Check non-repatriation, rights issues, listed pricing and subscriptions to the memorandum separately.</p>"""),
            ("/ Who can sign", "Which professional can certify fair value?",
             """<p>For ordinary unlisted equity under paragraphs 8.1 to 8.3, the direction recognises a chartered accountant, a SEBI-registered merchant banker or a practising cost accountant. Use an internationally accepted arm’s-length method. Document the basis for the forecasts, asset values or comparable companies used.</p>
             <p>For an equity swap, paragraph 8.4 requires a SEBI-registered merchant banker or an overseas investment banker registered with the appropriate host regulator. For a preferential allotment, check the separate company-law valuation requirement. The same report may not meet every purpose.</p>"""),
            ("/ Other transactions", "What about preference shares, rights or a buyback?",
             """<p>For convertible equity instruments, set the price or formula when issued and check the conversion price against fair value at issue. An unlisted rights issue to an existing non-resident holder generally cannot be priced below the offer to residents. Renounced rights need a separate check.</p>
             <p>For a buyback, review the buyback mechanism, the holder’s original investment route, tax consequences and company approvals before applying an ordinary transfer example.</p>"""),
            SOURCES,
        ],
        faqs=[
            ("Is the 90-day period just a bank preference?", "No. Paragraph 8.11 of the RBI Master Direction specifies the age limit for certificates used under the pricing guidelines, with an exception where SEBI guidelines determine the price."),
            ("Does the FC-GPR filing date determine certificate age?", "Paragraph 8.11 refers to the investment date. Keep the valuation records and filing timetable separate."),
            ("Does a non-repatriable holding have the same pricing test?", "Paragraph 8.10.1 excludes investment in equity instruments on a non-repatriation basis from these pricing guidelines. Check eligibility and the original holding documents."),
            ("Can a tax valuation substitute for a FEMA certificate?", "Check the purpose, method, valuation date and signatory required under each law. A tax report alone does not establish compliance with the applicable FEMA rules."),
        ],
    )


if __name__ == "__main__":
    build()
