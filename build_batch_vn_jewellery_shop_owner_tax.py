"""Educational guide for jewellery shops. Keep the existing search URL."""
from advisory_lib import ul
from build_lib import page, write_page

SLUG = "jewellery-shop-owner-tax-india-2026-cash-sale-2-lakh-limit-269st-penalty-gst-3-percent-making-charges-old-gold-stock-records-44ad-194q"

P = {
    "jgst": "gst-on-gold-jewellery-india-3-percent-making-charges-5-percent-old-gold-exchange-margin-scheme-rule-32-5-jewellers-2026.html",
    "cash": "cash-transaction-limit-income-tax-india-2026-2-lakh-receipt-section-269st-now-186-loan-20000-269ss-269t-now-185-188-cash-expense-10000-40a-3-penalty.html",
    "raid": "income-tax-search-seizure-section-132-raid-what-to-do-rights-statement-jewellery-block-assessment-2026.html",
    "q": "section-194q-tds-purchase-goods-india.html",
    "shop": "income-tax-for-shop-owners-small-traders-india-section-44ad-8-percent-6-percent-digital-3-crore-limit-itr-4-upi-notice-gst-2026.html",
    "pan": "pan-quoting-rules-2026-when-pan-is-mandatory-rule-159-old-114b-cash-deposit-10-lakh-hotel-1-lakh-property-form-97-replaces-form-60.html",
    "gold": "tax-on-gold-india-2026-jewellery-digital-gold-etf-sovereign-gold-bond-ltcg-12-5-percent.html",
}

TITLE = "Jewellery Store Cash Tax Notice | Records to Check"
DESC = ("Received a notice about jewellery cash sales or deposits? Verify it, check the response date "
        "and match invoices, cash books, bank deposits and stock records.")
AUTH = "https://www.incometax.gov.in/iec/foportal/help/all-topics/e-filing-services/authenticate-noticeorder-issued-itd"
PROCEEDINGS = "https://www.incometax.gov.in/iec/foportal/help/respond-to-e-proceedings"
ACT = "https://www.incometaxindia.gov.in/documents/d/guest/income_tax_act_2025_as_amended_by_fa_act_2026-pdf"
OLD_ACT = ("https://www.incometaxindia.gov.in/documents/20117/42998/Penalties-under-the-Income-tax-Law_2026-01-23_03-16-20_5114b6_en.pdf/"
           "0e5b2ee7-53b0-18ff-1877-36439177ea8d?t=1774013423941&amp;version=1.0#page=6")
GST = "https://cbic-gst.gov.in/hindi/sectoral-faq.html"

sections = [
    ("/ 01 &middot; The notice", "What is the department asking about?",
     f'<p><a href="{AUTH}">Authenticate the notice or order</a> on the Income Tax Department portal. '
     'Save the original notice and note its reference, the period under review, the response deadline and where to reply.</p>'
     + ul("<strong>Bank deposit.</strong> Match the deposit slip and bank statement to the cash book. "
          "Check the opening balance, other receipts, cash payments and cash left in the till.",
          "<strong>Customer payment.</strong> Match the invoice to advances, instalments, returns and refunds. "
          "Separate cash from card, UPI and bank receipts. Group related payments even if they fall on different dates.",
          "<strong>Old gold exchange.</strong> Match the exchange voucher, weight, purity and agreed value to the new sale invoice. "
          "Show the balance the customer paid and how they paid it.",
          "<strong>Stock difference.</strong> Reconcile opening stock, purchases, goods sent to and returned by goldsmiths, "
          "sales, returns and closing stock. Check weight and valuation separately.")),
    ("/ 02 &middot; Worked example", "Saturday sales, Monday deposit",
     "<p>Suppose the till held ₹20,000 on Saturday morning. The shop took ₹80,000 in cash sales and paid ₹5,000 in expenses. "
     "Saturday’s closing cash was <strong>₹95,000</strong>. There was no cash movement on Sunday.</p>"
     "<p>On Monday the shop deposited ₹90,000 and kept ₹5,000 in the till. The bank entry exceeds Saturday’s sales by ₹10,000. "
     "The opening cash and expenses explain the difference.</p>"
     "<p>Keep Saturday’s invoices, the expense voucher, the cash book for all three days and Monday’s deposit slip and bank entry together. "
     "If a balance still differs, identify the gap and preserve the original records.</p>"),
    ("/ 03 &middot; Cash receipts", "When does the ₹2 lakh limit apply?",
     "<p>For an ordinary retail jewellery sale, check whether the shop received <strong>₹2 lakh or more in cash</strong> "
     "under any of these three tests, subject to statutory exceptions.</p>"
     + ul("From the same person in one day, across bills.",
          "For one transaction, even if paid in instalments on different days.",
          "From the same person for transactions connected with one event or occasion.")
     + "<p>For example, ₹1.2 lakh in cash today and ₹90,000 in cash next week for the same necklace total ₹2.1 lakh. "
       "The single-transaction test applies even though each instalment is below ₹2 lakh. "
       "A later bank deposit alone does not establish how much any one customer paid.</p>"
       f'<p><strong>From 1 April 2026.</strong> Under the <a href="{ACT}">Income-tax Act, 2025</a>, section 186 covers receipts. '
       "Section 451 allows a penalty equal to the amount received in breach. Section 470 provides relief if reasonable cause is proved. "
       "Section 471 requires a hearing or reasonable opportunity to be heard before a penalty order.</p>"
       f'<p><strong>Earlier periods under the 1961 Act.</strong> Check <a href="{OLD_ACT}">sections 269ST and 271DA</a>. '
       "The penalty provision includes an exception where good and sufficient reasons are proved. "
       "Use the law for the period in question, even when the notice arrives later.</p>"),
    ("/ 04 &middot; Response checklist", "How to organise the reply",
     "<ol><li>Number the questions in the same order as the notice. For each one, list the amount, date, explanation and supporting records.</li>"
     "<li>Match every attachment to a question. Have unresolved differences or a proposed penalty reviewed before replying.</li>"
     f'<li>Follow the notice instructions. For a notice in <a href="{PROCEEDINGS}">Pending Actions &rarr; e-Proceedings</a>, '
     "open the relevant proceeding, check the response options and review the attachments before submission.</li>"
     "<li>Keep the submitted response, attachments, transaction ID and acknowledgement together.</li></ol>"
     "<p><strong>Protect customer information.</strong> Keep PANs, bank statements, customer records and unredacted notices out of "
     "initial messages. Use a secure channel for any necessary document exchange.</p>"),
    ("/ 05 &middot; Related records", "GST and purchase records",
     f'<p>For a retail sale of gold jewellery, <a href="{GST}">CBIC’s Gems &amp; Jewellery FAQ 7</a> explains that 3% GST '
     "applies to the total transaction value, including making charges even when shown separately. "
     "Distinguish a finished jewellery sale from separate job work. Match the invoice to the sales register and GST return.</p>"
     f'<p>For other questions, see <a href="{P["pan"]}">PAN quoting rules</a>, '
     f'<a href="{P["q"]}">tax deduction on purchases of goods</a> and '
     f'<a href="{P["gold"]}">tax on gold</a>.</p>'),
]

faqs = [
    ("Does an income-tax notice mean a jewellery shop owes a penalty?",
     "No. Check whether the notice asks for information, proposes a penalty or concerns an existing order. The response depends on the document and the period."),
    ("What if the sale and the cash deposit happened on different days?",
     "Show both dates. Carry forward the closing cash balance, record any intervening transactions and match the deposit slip to the bank entry."),
    ("Can several small cash payments for one sale reach the ₹2 lakh limit?",
     "Yes. Cash instalments for the same transaction count together even when paid on different days."),
    ("Which records help explain an old gold exchange?",
     "Keep the exchange voucher, weight, purity, agreed value, new jewellery invoice and evidence of how the balance was settled."),
]

html = page(
    slug=SLUG, title=TITLE, description=DESC,
    keywords="jewellery store cash tax notice, cash deposit reconciliation, section 186, section 269ST, old gold exchange",
    hero_kicker="/ India &middot; Jewellery shops &middot; Updated 16 December 2026",
    hero_title_html="Jewellery store cash tax notice <br/><em>Which records should you check?</em>",
    hero_lead="Verify the notice and mark the reply deadline. Then match each question to the right records. "
              "A bank deposit, a customer payment and a stock difference each need a different explanation.",
    sections=sections, faqs=faqs, educational=True, cta_headline="", cta_body="",
    related=[(P[key], "Related", label) for key, label in [
        ("cash", "Cash transaction limits"), ("jgst", "GST on gold and jewellery"),
        ("raid", "Search and seizure"), ("shop", "Presumptive tax for shops")]],
    howto={"name": "How to prepare records for a jewellery shop cash notice",
           "description": "Verify the notice, reconcile records and keep evidence of the response.",
           "steps": [
               {"name": "Verify", "text": "Authenticate the notice and record the deadline and period."},
               {"name": "Reconcile", "text": "Match the questions to sales, cash, bank or stock records."},
               {"name": "Organise", "text": "Index supporting documents in the same order as the questions."},
               {"name": "Retain", "text": "Follow the specified response route and keep the acknowledgement."}]})
write_page(SLUG, html, newline="\n")
