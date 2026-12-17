"""Shared procedural answers for the FAST-DS FAQ and payment pages."""
from build_lib import page, write_page

FAQ = "fast-ds-2026-faq-full-form-last-date-eligibility-cost-form-1-nri-founders"
SUPP = "fast-ds-2026-supplementary-faqs-november-2026-20-lakh-bank-account-joint-accounts-one-fee-returning-nri"
PAY = "fast-ds-payment-due-date-interest-calculator-itns-289-form-3-form-4"
RETURNS = "fast-ds-vs-revised-return-vs-updated-return-itr-u"
FTC = "fast-ds-2026-no-foreign-tax-credit-category-1-us-dividends-rsu-updated-return-comparison"
OFFICIAL = "https://www.incometaxindia.gov.in/documents/d/guest/fast-ds-faqs"
NOV = "https://www.incometaxindia.gov.in/documents/d/guest/supplementary-faqs-fast-ds-pdf"
PORTAL = "https://www.incometax.gov.in/iec/foportal/newdownloads/form1/of%20fast-ds-faq"
FORM3 = "https://www.incometax.gov.in/iec/foportal/newdownloads/form3-um"

ORDER_QUESTION = (
    "Does a grievance about Form 2 extend the payment deadline?",
    "No. CBDT supplementary FAQ 91 allows an electronic grievance for an apparent arithmetic or system calculation error. The payment deadline continues to apply while the grievance is pending.",
)
ORDER_HELP = (
    '<p><strong>A grievance does not pause or extend the payment deadline.</strong> If Form 2 appears to contain an arithmetic or system calculation error, compare the order with your last valid Form 1. '
    f'Under <a href="{NOV}#page=11">CBDT supplementary FAQ 91</a>, you can raise an electronic grievance or representation through the e-filing portal with the designated Income Tax authority (Systems).</p>'
    '<p>Keep the filed schedules, acknowledgement, order, calculation showing the difference and grievance reference. Record the issue and receipt dates. If the amount remains disputed, seek prompt clarification before payment falls due.</p>'
)
CORRECTIONS = (
    "/ Correcting Form 1", "Can I change Form 1 up to 31 December 2026?",
    f'<p><strong>Form 2 can close the correction window earlier.</strong> Check your status on the <a href="https://www.incometax.gov.in/iec/foportal/">e-filing portal</a> before relying on the date.</p>'
    '<ul><li><strong>Pending and still within the filing window.</strong> Before Form 2 is issued, a fresh consolidated Form 1 replaces the earlier submission. Include all items still being declared, complete verification and retain the latest acknowledgement.</li>'
    '<li><strong>Rejected.</strong> Supplementary FAQ 85 allows a fresh Form 1 after rejection. Check the reason and the filing deadline. The FAQ gives no separate extension beyond 31 December.</li>'
    '<li><strong>Accepted through Form 2.</strong> No further Form 1 can be filed, even for a missed asset. Record the omission and review ordinary reporting obligations and any notice separately.</li></ul>'
    f'<p>See <a href="{OFFICIAL}#page=1">CBDT FAQ 3</a>, <a href="{NOV}#page=9">supplementary FAQs 84–86</a> and <a href="{PORTAL}">portal FAQ 13</a>. A Form 2 still pending in January does not itself extend the declaration deadline.</p>',
)
COST = (
    "/ Categories", "Where do the 60% and ₹1 lakh amounts apply?",
    f'<p>The <a href="{PORTAL}">Form 1 FAQs</a> distinguish two routes. Check the source of each asset, relevant years, valuation rules and exclusions before applying the limits.</p>'
    '<ul><li><strong>Category A.</strong> For qualifying undisclosed foreign income and assets, 30% tax plus an equal amount gives an effective 60%. The aggregate ceiling is ₹1 crore.</li>'
    '<li><strong>Category B.</strong> For eligible unreported assets acquired from disclosed or taxed sources or during non-residence, the aggregate ceiling is ₹5 crore. The single ₹1 lakh fee covers eligible assets across years (FAQs 82–83).</li></ul>'
    f'<p>Under <a href="{NOV}#page=6">FAQs 70–71</a>, mixed funding involving undisclosed income rules out Category B for that asset. Check Category A eligibility. Different qualifying items can fall under both categories in one declaration.</p>',
)
NEXT = (
    "/ After filing", "What happens after 31 December 2026?",
    '<p>For a timely, verified December declaration, Form 2 should be communicated by 31 January 2027. It may arrive earlier. If issued and received in January, the initial payment deadline is <strong>31 March 2027</strong>. The outer limit is <strong>31 May 2027</strong>, with 1% simple interest per month or part of a month of delay on the outstanding amount.</p>'
    '<p>Section 135(2) measures the initial two months from the end of the month of receipt. FAQ 44 refers to the month of the order for the outer limit. If issue and receipt fall in different months, retain evidence of both and resolve the dates before relying on the later one.</p>'
    f'<p>Pay through ITNS 289. After full payment, including any interest, submit proof and e-verify Form 3 within the permitted period. The portal accepts it only once per PAN. Save Form 4 after the Department confirms validity and payment. See the <a href="{PAY}.html">payment calculator</a>, <a href="{OFFICIAL}#page=7">FAQs 40–46</a> and <a href="{FORM3}">Form 3 manual</a>.</p>'
    f'<p>If no declaration was filed by the cutoff, or an item was omitted, review <a href="{RETURNS}.html">ordinary return and notice options</a> by year. A revised or updated return cannot reopen the scheme or confer its protections.</p>',
)


def publish(slug, title, description, heading, lead, sections, faqs, related):
    html = page(
        slug=slug, title=title, description=description,
        keywords="FAST-DS 2026, Form 1 correction, Form 2 grievance, Form 3, ITNS 289, 31 December 2026, foreign assets, returning NRIs",
        hero_kicker="/ FAST-DS &middot; Updated 17 December 2026",
        hero_title_html=heading, hero_lead=lead, sections=sections, faqs=faqs,
        related=[(path + ".html", "Related", name) for path, name in related],
        cta_headline="", cta_body="", educational=True,
    )
    html = html.replace('href="insights.html" class="back"', 'href="all-guides.html" class="back"')
    html = html.replace("Prepared with AI assistance for general information.", "Prepared with AI assistance in research and drafting. General information only.")
    write_page(slug, html, newline="\n")
