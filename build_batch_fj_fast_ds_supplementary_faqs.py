"""Selected November clarifications with examples and official references."""
from fastds_corrections import (
    SUPP as SLUG, FAQ, FTC, RETURNS, PAY, NOV, CORRECTIONS, ORDER_HELP,
    ORDER_QUESTION, COST, publish,
)

TITLE = "FAST-DS Supplementary FAQs | Form 1, Joint Accounts and ₹20 Lakh"
DESCRIPTION = "Check when Form 1 can be replaced, how to flag a Form 2 calculation error, and what CBDT says about joint accounts, the ₹20 lakh example and Category B."


def build():
    publish(
        SLUG, TITLE, DESCRIPTION,
        "FAST-DS supplementary FAQs. <em>Can I correct an omission?</em>",
        "CBDT distinguishes a pending declaration, a rejection and acceptance through Form 2. Check the portal status first. If a calculation in Form 2 looks wrong, a grievance does not stop the payment clock.",
        [
            CORRECTIONS,
            ("/ FAQ 91", "How do I flag a calculation error in Form 2?",
             ORDER_HELP + f'<p>See the <a href="{PAY}.html">payment timetable and Form 3 checks</a>. A calculation grievance does not reopen Form 1.</p>'),
            ("/ FAQ 93", "Do I repeat the same asset for every missed year?",
             f'<p><a href="{NOV}#page=11">FAQ 93</a> explains that the same asset held across several years is entered once in the consolidated declaration, with the earliest relevant acquisition year and value on the scheme valuation date. Retain a separate year-by-year record of income and reporting.</p>'),
            ("/ FAQs 67–68", "How does the ₹20 lakh bank account example work?",
             f'<p><a href="{NOV}#page=5">FAQ 67</a> describes foreign bank accounts whose combined balance never exceeded ₹20 lakh at any time in the relevant previous year, with deposits from disclosed sources. It says no scheme declaration is needed for that fact pattern.</p>'
             '<p>For example, balances of ₹12 lakh and ₹10 lakh on the same day put the combined amount at ₹22 lakh, even if both accounts close the year near zero. The example in FAQ 67 would not resolve that situation. Crossing the threshold alone does not decide eligibility or liability.</p>'
             '<p>Check undisclosed interest and unexplained deposits separately. The threshold does not remove ordinary income or Schedule FA obligations where they apply. Rule 3(1)(e) uses deposits with specified exclusions for scheme valuation. Keep the transaction history.</p>'),
            ("/ FAQs 56–61", "What if only one joint holder funded the account?",
             f'<p>Each holder needs an individual review. <a href="{NOV}#page=2">FAQs 56–58</a> use identifiable ownership shares where available and equal allocation otherwise. If the scheme value is ₹12 lakh and documented shares are 75% and 25%, the allocation is ₹9 lakh and ₹3 lakh. This calculation alone does not establish a duty to file.</p>'
             '<p>Keep the mandate and evidence of beneficial interests. A person with signing authority on a company account should check FAQs 60–61 separately from the joint ownership example.</p>'),
            COST,
            ("/ Valuation and residence", "Which dates and records matter?",
             f'<ul><li><a href="{NOV}#page=2">FAQ 55</a> uses ₹94.6543 per US dollar for scheme valuation on 31 March 2026. It refers to the last available rate on 30 March. Other tax calculations may use different rates.</li>'
             '<li>FAQ 62 illustrates a current non-resident with a reporting gap in an earlier resident year. Prepare a residence timeline and check the return for each year.</li>'
             '<li>For gifts and inheritances, FAQ 80 points to the donor’s acquisition cost. Preserve original purchase and transfer evidence. Check the asset-specific valuation method before using a figure.</li>'
             f'<li>FAQ 87 addresses <a href="{FTC}.html">foreign tax credit under Category A</a>. Check ordinary return eligibility separately.</li></ul>'
             f'<p>See the <a href="{NOV}">full November FAQs 51–93</a>, <a href="{RETURNS}.html">return options</a> and <a href="income-tax-email-foreign-assets-fast-ds-what-to-do.html">foreign asset email checklist</a>.</p>'),
        ],
        [
            ("Can I file Form 1 after 31 December if Form 2 has not arrived?", "A pending order does not create an extension. CBDT FAQ 3 sets 31 December 2026 as the last date for declarations."),
            ("Does resubmission leave both declarations active?", "No. Under FAQ 84 only the latest valid submission counts. Include all the items being declared when replacing a form."),
            ORDER_QUESTION,
            ("Can I file a second declaration for one forgotten account after acceptance?", "FAQ 84 rules this out. Keep the omitted item’s records and review the relevant years and other obligations separately."),
            ("Is ₹20 lakh a separate threshold for every bank account?", "FAQ 67 looks at combined balances during the relevant year. Check the funding source and any unreported earnings as well."),
            ("Does each joint holder have to pay the fee?", "Ownership, residence, income, earlier disclosures and eligibility must be checked for each holder. The account title alone cannot settle the amount payable."),
            ("Is the Category B fee per asset?", "FAQs 82 and 83 describe one ₹1 lakh fee for the declarant’s eligible Category B assets across years within the ₹5 crore aggregate limit."),
        ],
        [
            (FAQ, "Main FAST-DS FAQ"), (PAY, "Payment and verification"),
            ("fast-ds-2026-filing-help-chartered-accountant", "Filing records"),
            ("fast-ds-2026-eligibility-checker", "Eligibility checklist"),
            ("fast-ds-2026-calculator-foreign-asset-disclosure-cost", "Cost calculator"),
            ("fast-ds-returning-nri-foreign-accounts-not-reported", "Returning NRIs"),
        ],
    )


if __name__ == "__main__":
    build()
