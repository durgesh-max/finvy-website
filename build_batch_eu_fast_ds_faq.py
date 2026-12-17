"""Main FAST-DS FAQ with educational cross-links and no document collection."""
from fastds_corrections import (
    FAQ as SLUG, SUPP, PAY, FTC, RETURNS, CORRECTIONS, ORDER_HELP, ORDER_QUESTION,
    COST, NEXT, NOV, OFFICIAL, publish,
)

TITLE = "FAST-DS 2026 FAQ: Last Date, Cost, Forms and the November 2026 FAQs"
DESCRIPTION = "FAST-DS 2026 FAQ: last date 31 December 2026, the 60% and INR 1 lakh routes, Forms 1 to 4, NRIs, and what the November 2026 official FAQs added."


def build():
    publish(
        SLUG, TITLE, DESCRIPTION,
        "FAST-DS 2026 FAQ. <em>Which deadline applies?</em>",
        "31 December 2026 is the last date for Form 1 under the Foreign Assets of Small Taxpayers Disclosure Scheme, 2026. If Form 2 has already accepted your declaration, you cannot file another Form 1. Payment and Form 3 follow a separate timetable.",
        [
            CORRECTIONS,
            ("/ Form 2", "What if the order shows the wrong amount?", ORDER_HELP +
             "<p>For example, a shareholding left out of Form 1 is different from a system calculation that does not match a correctly entered amount. FAQ 91 addresses calculation errors. It does not authorise adding an omitted asset after acceptance.</p>"),
            NEXT, COST,
            ("/ Limits of relief", "What does a valid declaration cover?",
             f'<p><a href="{OFFICIAL}#page=8">CBDT FAQs 48–50</a> describe protection from further Black Money Act tax, penalty and prosecution for the income or asset validly declared and paid for. Do not extend that protection to omitted assets or other laws.</p>'
             '<p>Check for a completed Black Money Act assessment for the relevant year and any applicable exclusion for proceeds of crime subject to money-laundering proceedings. A pending notice needs its own review. For uncertain assets such as crypto held through an overseas platform, establish custody, location, ownership and income before deciding how the scheme applies.</p>'
             '<p>Scheme payments are non-refundable. Check the amount and challan carefully before paying.</p>'),
            ("/ November guidance", "Which records need a second look?",
             f'<!-- fastdsnews --><p>The <a href="{NOV}">43 supplementary FAQs</a> cover joint holdings, account balances, source of funds and the correction rules. Start with annual statements, ownership records, residency evidence and the returns actually filed.</p>'
             f'<!-- fastdssupp --><p>For the ₹20 lakh bank account example, multiple holders and the one-time Category B fee, see the <a href="{SUPP}.html">November FAQs explained</a>. Check interest and Schedule FA obligations independently.</p>'
             f'<!-- fastdsftc --><p>FAQ 87 does not allow foreign tax credit against the Category A charge. Review <a href="{FTC}.html">foreign taxes and ordinary return treatment</a> separately.</p>'),
            ("/ Other questions", "Where can I check a specific issue?",
             '<ul><li><a href="fast-ds-2026-calculator-foreign-asset-disclosure-cost.html">Cost estimates</a> and <a href="fast-ds-not-eligible-above-1-crore-5-crore-limit-what-are-the-options.html">amounts above the limits</a></li>'
             '<li><a href="fast-ds-rsu-espp-us-shares-401k-which-category.html">Employee shares and retirement plans</a> and <a href="us-stocks-bought-from-india-not-in-schedule-fa-fast-ds-vested-indmoney.html">US shares bought from India</a></li>'
             '<li><a href="fast-ds-returning-nri-foreign-accounts-not-reported.html">Returning NRIs</a> and <a href="fast-ds-uk-pension-isa-canada-rrsp-australia-super-schedule-fa.html">overseas pensions</a></li>'
             '<li><a href="income-tax-email-foreign-assets-fast-ds-what-to-do.html">Foreign asset emails</a> and <a href="fast-ds-what-happens-if-i-do-not-declare-black-money-act.html">consequences of an omission</a></li></ul>'
             f'<p>Consult the <a href="{OFFICIAL}">original CBDT FAQs</a> and <a href="{NOV}">supplementary FAQs</a> before applying an example to a particular year.</p>'),
        ],
        [
            ("What does FAST-DS stand for?", "Foreign Assets of Small Taxpayers Disclosure Scheme, 2026. The Form 1 filing window runs from 16 August to 31 December 2026."),
            ("Does a December filing guarantee time to revise Form 1?", "No. The Department may issue Form 2 before the end of December. Check the order status and the declaration deadline together."),
            ("Can I add just one forgotten account in another Form 1?", "A permitted replacement is consolidated and supersedes the earlier form. Once Form 2 accepts the declaration, another Form 1 is barred even for a missed account."),
            ("Can I file again after rejection?", "Supplementary FAQ 85 allows a fresh declaration after rejection. Check the reason and the original filing window. Do not assume a later filing date."),
            ORDER_QUESTION,
            ("What if I filed Form 1 in December but have no order yet?", "Check the acknowledgement and verification status. The communication period runs to the end of January 2027 for a December declaration. If overdue, raise the issue with the Department and keep the reference."),
            ("Is the 31 December deadline also the payment date?", "No. Payment depends on Form 2. Retain its issue date and evidence of receipt, especially when the months differ."),
            ("Can I file Form 3 twice?", "The portal permits one submission per PAN. Complete payment, including applicable interest, and reconcile the challan before e-verifying Form 3."),
            ("What should I retain after Form 4?", "Keep the order with the last valid declaration, valuation records, Form 2, payment proof and Form 3 acknowledgement. Review future return reporting separately."),
            ("How much does FAST-DS cost?", "Category A applies a combined 60% charge within its ₹1 crore ceiling. Category B has one ₹1 lakh fee within its ₹5 crore ceiling. Eligibility and valuation come first."),
            ("Which date applies to valuation?", "The valuation date is 31 March 2026. Apply the method for each asset class. A year-end bank balance alone does not establish the scheme value."),
            ("Is the ₹1 lakh fee charged each year?", "FAQs 82 and 83 specify one Category B fee across qualifying assets and years within the aggregate ceiling."),
            ("Can a current NRI have an earlier reporting gap?", "Yes. Review residency and reporting duties year by year. FAQ 62 illustrates an earlier resident period followed by non-residence."),
            ("Does RNOR status settle eligibility?", "Check when each asset was acquired, how it was funded and when reporting was required. A single year’s residence label cannot answer every year."),
            ("What should an employee with overseas shares gather?", "Keep grant, vesting, purchase and sale statements, payroll tax records, dividend entries and the corresponding returns. Separate acquisition funding from later earnings."),
            ("What should founders check for foreign company shares?", "Reconcile subscription and allotment records, funding, changes in ownership, distributions and prior disclosures. Review any company account signing authority separately."),
            ("Does a small account balance settle the issue?", "No. Check balances across accounts, the source of deposits and any undisclosed interest. FAQ 67 has specific assumptions."),
            ("What if foreign tax was already paid?", "FAQ 87 excludes foreign tax credit against the Category A charge. Check the rules for any ordinary income tax return independently."),
            ("Does filing Form 1 end a notice proceeding?", "Do not assume that a filing cancels a notice. Check the issuing authority, stage of proceedings, relevant year and response deadline with a professional."),
            ("Can an updated return replace FAST-DS protection?", "An updated return is a separate route with its own eligibility limits. It does not confer the scheme’s protections."),
        ],
        [
            ("fast-ds-2026-foreign-asset-disclosure-scheme-31-december-deadline", "Scheme overview"),
            ("fast-ds-2026-eligibility-checker", "Eligibility checklist"),
            ("fast-ds-2026-filing-help-chartered-accountant", "Filing records"),
            (PAY, "Payment and Form 3"), (RETURNS, "Return options after the deadline"),
        ],
    )


if __name__ == "__main__":
    build()
