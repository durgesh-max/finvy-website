"""Build the IRIS guide for 2026 payments."""
from us_information_returns import IRIS as SLUG, guide


def build():
    guide(
        SLUG,
        description="FIRE has closed. Check the 1 February 2027 Form 1099-NEC deadline, how to file through IRIS and when foreign filer registration applies.",
        keywords="IRS FIRE retirement, IRIS TCC, 1099-NEC deadline 2027, foreign filer",
        heading="FIRE has closed. How do businesses <em>file 1099s in 2027?</em>",
        lead="For reportable 2026 payments, file Form 1099-NEC with the IRS and furnish the recipient copy by Monday 1 February 2027. The usual 31 January deadline falls on Sunday. Electronic filers moving from FIRE need an IRIS filing route.",
        intro=("/ Filing dates", "What changed after FIRE closed?",
               """<p>The IRS accepted its last FIRE submissions on 19 November 2026. In 2027, use the Information Returns Intake System (IRIS) for electronic filing of the forms that FIRE supported, including earlier years and corrections. A FIRE transmitter control code (TCC) will not work in IRIS.</p>
               <p>The switch does not bring all forms onto one deadline. The 1 February date applies to Form 1099-NEC whether filed electronically or on paper where allowed. Check the specific form for other federal deadlines and check state obligations separately.</p>"""),
        task="How to prepare for an IRIS filing",
        steps=[
            ("Count returns", "Combine covered original information returns for the electronic filing test. Seven Forms W-2 and three Forms 1099 generally reach the ten-return threshold, subject to exceptions or a waiver. File W-2s with Social Security separately."),
            ("Choose who transmits", "Direct filers should check their IRIS TCC and access early. If a provider transmits, confirm whose code is used and who sends recipient copies. Buying software alone does not answer either question."),
            ("Check the result", "Reconcile payees and amounts to the ledger. Keep the submission receipt, check acceptance and resolve any rejections. Retain evidence of when recipient copies were furnished."),
        ],
        sections=[
            ("/ Direct filing", "Which IRIS option fits the filing?",
             """<p>The free Taxpayer Portal supports manual entry or a CSV upload of up to 100 returns at a time. Application to Application (A2A) is the software transmission route. If the original was accepted but needs correction, keep its identifying information and follow the correction instructions for that year. Avoid sending a second original.</p>"""),
            ("/ Indian ownership", "Does an owner in India qualify the business for foreign filer registration?",
             """<p>The IRS looks at the filer and its authorised users. An owner living in India does not by itself establish eligibility for a US company. The separate route is for a foreign person required to file information returns who cannot obtain or maintain a regular TCC because no authorised user has an SSN or ITIN.</p>
             <p>Where an authorised user has either number, the IRS directs filers to the regular IRIS application. Eligible foreign filers follow the IRS registration process for a TCC GIIN, a TCC and enrolment in the International Data Exchange Service (IDES). Confirm the filer’s status with the IRS or a qualified adviser if the entity or access arrangements are unclear.</p>"""),
            ("/ IRS references", "Dates, access and registration",
             """<p>See the <a href="https://www.irs.gov/newsroom/irs-reminder-information-return-e-file-system-transitioning-to-a-new-platform">FIRE transition notice</a>, <a href="https://www.irs.gov/publications/p1099">2026 instructions and due-date table</a> and <a href="https://www.irs.gov/publications/p509">2027 tax calendar</a>.</p>
             <p>For access, check the <a href="https://www.irs.gov/filing/e-file-information-returns-with-iris">IRIS filing options</a>, <a href="https://www.irs.gov/tax-professionals/iris-application-for-tcc">IRIS TCC application</a> and <a href="https://www.irs.gov/filing/foreign-filer-transmitter-control-code-tcc-registration">foreign filer eligibility rules</a>.</p>"""),
        ],
        faqs=[
            ("Can I use my FIRE code in IRIS?", "No. Check for an existing IRIS code or apply for one if filing directly. If a provider files, confirm the transmission arrangements."),
            ("Is the deadline 31 January 2027?", "That is a Sunday. For 2026 Form 1099-NEC, the normal federal deadline for both the IRS return and the recipient copy moves to Monday 1 February 2027."),
            ("Does the ten-return test apply separately to each form?", "Generally, count covered original returns together. Their filing destinations can still differ."),
            ("Can I use FIRE to correct a 2025 return in 2027?", "FIRE is closed. For a supported electronic correction, use the IRIS process for the original form and year."),
        ],
    )


if __name__ == "__main__":
    build()
