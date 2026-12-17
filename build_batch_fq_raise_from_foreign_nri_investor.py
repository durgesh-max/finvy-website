"""Educational checklist for Indian companies raising overseas equity."""
from foreign_investment_guides import ACT, RAISE as SLUG, SOURCES, SPLIT, guide


def build():
    guide(
        SLUG, description="Before taking foreign or NRI equity funding, check the investment route, pricing evidence, 60-day issue period and 30-day FC-GPR timeline.",
        keywords="foreign investor Indian startup, NRI investment, FEMA valuation, FDI, FC-GPR",
        heading="Raising funds from a <em>foreign or NRI investor</em>",
        lead="Start by identifying who receives the money. A new issue funds the company. A purchase of existing shares pays the seller. The same investor can do both, but the two payments have different reporting dates.",
        intro=SPLIT,
        task="How to prepare an overseas equity round",
        steps=[
            ("Confirm the route", "Record FEMA residence, the proposed instrument, sector, ownership chain and voting or control rights. Check entry restrictions, sectoral caps and any government approval before accepting funds."),
            ("Agree the price", "Reconcile the term sheet to the capitalisation table, valuation, currency and issue terms. For a convertible equity instrument, document the price or conversion formula upfront."),
            ("Create a closing record", "Keep investor KYC, subscription documents, bank advice, approvals, the issue resolution and ownership before and after the round. Give each reporting date a named owner."),
        ],
        sections=[
            ("/ Investor status", "Does an NRI investment always count as FDI?",
             """<p>An eligible NRI or OCI investment on a non-repatriation basis under Schedule IV can be treated as domestic investment. Verify the restrictions and treatment of exit proceeds before choosing that route. A passport or the name of a bank account alone cannot establish it.</p>
             <p>For a repatriable round, check the beneficial ownership and land-border provisions in RBI paragraphs 3.2 to 3.4, including indirect ownership and control. Document any approval and its conditions. An automatic sector route alone does not settle these checks.</p>"""),
            ("/ Before payment", "What if the valuation is already several weeks old?",
             """<p>For an ordinary unlisted issue under the pricing rules, the issue price generally cannot fall below certified fair value. Paragraph 8.11 caps certificate age at 90 days on the investment date, except where SEBI guidelines determine the price. Check this again if the investment date moves.</p>
             <p>Review convertible notes, overseas SAFE documents and instruments with repayment or assured return terms separately. Confirm the permissible instrument and applicable reporting route before using an equity timetable.</p>"""),
            ("/ After receipt", "Which dates belong in the company calendar?",
             f"""<p>For an ordinary cash subscription under Schedule I, record receipt and issue separately. Issue the equity instruments within 60 days of receipt or refund the money within 15 days after that period expires. An issue treated as FDI has a separate FC-GPR reporting deadline of 30 days from issue.</p>
             <p>Check <a href="{ACT}">Companies Act sections 42 and 62</a> separately. For a private placement under section 42, the return of allotment is due within 15 days of allotment. Keep the bank evidence and incorporation or corporate approvals alongside the FEMA file.</p>"""),
            SOURCES,
        ],
        faqs=[
            ("Can a foreign investor buy new shares and founder shares together?", "Yes, subject to eligibility and approvals. Keep separate amounts, documents, pricing checks and reporting dates for the two parts."),
            ("Does a foreign term sheet start the FC-GPR period?", "The 30-day reporting period runs from the qualifying issue. Receipt of consideration starts the separate Schedule I issue period."),
            ("Is every NRI investment reportable on FC-GPR?", "Check the investment route first. Eligible non-repatriation investment can be treated as domestic. Preserve the evidence supporting that treatment."),
            ("What should the company do if funds arrived but shares were never issued?", "Reconstruct actual receipt, approval and refund dates. Ask the authorised dealer bank and advisers to review the issue or refund position separately from any reporting delay."),
        ],
    )


if __name__ == "__main__":
    build()
