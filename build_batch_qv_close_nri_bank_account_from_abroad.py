"""Account closure, use of the balance and a change of residence are separate decisions."""
from pathlib import Path

from build_lib import page, write_page
from build_nro_guides import GENERAL, USA

SLUG = "how-to-close-nri-bank-account-from-abroad-nre-nro-closure-letter-form-repatriate-balance-usd-1-million-form-145-146-returning-nri-2026"
TITLE = "How to close an NRE or NRO bank account from abroad"
DESC = "Check the NRI account closure form, joint signatures, ID and payout instructions. See when Form 146 applies and what changes on a move back to India."
BANK = "https://www.icici.bank.in/nri-banking/popup/account-closure"
RBI = "https://www.rbi.org.in/commonman/english/scripts/FAQs.aspx?Id=3"
RETURN = "https://www.rbi.org.in/commonman/Upload/English/FAQs/PDFs/Accountresidents16012025.pdf#page=4"
ASSETS = "https://www.rbi.org.in/Scripts/NotificationUser.aspx?Id=10197"
RULE = "https://www.incometaxindia.gov.in/documents/81799/11848482/En-Notified-IT-Rules-2026-20-03-2026.pdf/a332bf2a-da14-8b94-dde2-5a2ea1428318?t=1773990110473#page=163"
FORMS = "https://www.incometax.gov.in/iec/foportal/help/all-topics/e-filing-services/income-tax-forms"
DOWNLOAD = "nri-bank-account-closure-checklist.txt"
TASK = "What documents do I need to close an NRI bank account?"
STEPS = [
    ("Get the current form", "Check the bank’s official instructions for your account type, the required signatures and the accepted delivery channel. Ask whether a linked demat account needs a separate or combined request."),
    ("Check identity and payout details", "Confirm which ID copies, address evidence and attestations the bank accepts. Check whether to clear the balance first or give details of an eligible account for the final payment."),
    ("Protect payments and records", "Redirect rent, refunds, loan instalments and investment mandates. Check linked deposits and pending cheques. Save statements, interest certificates and tax records before online access ends."),
]
FOLLOW_UP = [
    "If moving to India, confirm the change of residential status with the bank first.",
    "For an overseas payout, identify each source of funds and ask the bank which remittance records it needs. Check for unfinished instalments before closure.",
    "Use the bank’s verified channel. Keep proof of delivery and the request reference.",
    "Check the final credit and obtain written closure confirmation for each account.",
]
FAQS = [
    ("Can I close my NRE or NRO account without visiting India?", "Some banks accept signed documents from abroad. Verify the current address, signature requirements and delivery method directly with your bank before sending identity documents."),
    ("Is an account closure letter enough?", "Use the bank’s prescribed form where required. A covering letter can identify the account type, request a final statement and list the enclosures. Check whether every holder must sign."),
    ("Do I need Form 146 just to close an NRO account?", "No. Check the proposed payment separately. Form 146 supports the accountant’s certificate route under Part C of Form 145. Ask the bank what evidence it requires for the funds."),
    ("Should I close my account after returning to India?", "Tell the bank when and why you returned. If your residential status changes, check redesignation before closing an account that still receives rent, refunds or deposit proceeds."),
]
RELATED = [
    (GENERAL, "NRO current income and the annual asset limit"),
    ("nro-to-nre-transfer-limit-tax-form-145-146-15ca-15cb-documents-usd-1-million-2026", "Moving money from NRO to NRE"),
    ("nri-joint-bank-account-with-resident-parent-nre-nro-former-or-survivor-power-of-attorney-tax-2026", "Joint accounts with a parent"),
    ("best-ca-nri-returning-india-rnor-planning", "Returning to India and tax residence"),
    (USA, "Transfers from India to the US"),
    ("durgesh", "CA Durgesh Chavda, founder of Bharat Quantum Prospera"),
]


def build():
    checklist = "".join(f"<li><strong>{name}.</strong> {text}</li>" for name, text in STEPS)
    sections = [
        ("/ Before sending anything", TASK,
         f'<ol>{checklist}</ol><p><a href="{DOWNLOAD}" download>Download the offline account closure checklist (text)</a>. It contains no fields for passwords, account numbers or ID copies.</p>'),
        ("/ Bank example", "Can I send the closure form by courier?",
         f'<p><a href="{BANK}">ICICI Bank’s NRI closure instructions</a> allow post or courier and list different forms for savings accounts with and without demat. All holders sign. The bank asks for self-attested identity copies and gives the current delivery address on its website.</p>'
         '<p>ICICI asks customers to clear the balance or give repayment account details. It excludes payouts to relatives or other third parties. It also asks customers to close linked fixed deposits digitally first. Check any early closure costs before deciding when to proceed.</p>'
         '<p>Other banks may use different procedures. Confirm the instructions through the bank’s own site or branch. Retain a copy of the request, proof of delivery, the final statement and written confirmation of closure.</p>'),
        ("/ Balance", "Can I send the remaining balance overseas?",
         f'<p><strong>Non-Resident External (NRE).</strong> The balance is repatriable. Confirm how the bank will pay it out before closing the account. See the <a href="{RBI}">RBI account comparison</a>.</p>'
         '<p><strong>Non-Resident Ordinary (NRO).</strong> Separate current income such as rent, pension, interest or dividends from asset proceeds. Current income can be remitted abroad subject to applicable tax and supporting documents.</p>'
         f'<p>For eligible NRO balances and other qualifying assets, the <a href="{ASSETS}">RBI’s remittance direction, paragraph 3.2</a>, allows eligible NRIs and persons of Indian origin up to USD 1 million in total per April–March financial year. Count earlier transfers under that facility, including transfers to NRE. Closing another account does not restart the limit.</p>'
         '<p>If you remit under paragraph 3.2 in instalments, use the same authorised dealer for all instalments. Check for any outstanding transfer before you close the account.</p>'
         '<p><strong>Example.</strong> An NRO account receives rent from a flat in Ahmedabad and proceeds from an inherited asset. Keep rent statements and tax records separate from inheritance and sale documents. Ask the authorised dealer bank to identify the route for each amount before combining them in a transfer.</p>'),
        ("/ Tax forms", "When does an overseas payment need Form 146?",
         f'<p>Closing the account alone does not trigger Form 146. For a payment from 1 April 2026, first check whether <a href="{RULE}">Income-tax Rule 220(1)–(3)</a> applies and whether the sum is chargeable to Indian tax.</p>'
         '<ul><li><strong>Chargeable sum up to ₹5 lakh in aggregate for the tax year.</strong> Use Part A of Form 145 for a covered payment.</li>'
         '<li><strong>Chargeable sum above that threshold.</strong> Part B applies with a qualifying Assessing Officer order or certificate under section 395(1) or (2). If Part B is furnished, Form 146 is unnecessary. The accountant’s certificate route uses Part C with Form 146.</li>'
         '<li><strong>Non-chargeable sum.</strong> Check the exceptions in rule 220(3). Where one applies, no information is required under that rule. Otherwise, use Part D for a covered payment.</li></ul>'
         f'<p>The ₹5 lakh test concerns tax reporting. The USD 1 million facility concerns the transfer of eligible assets. The bank can request evidence of source and tax separately. See the <a href="{FORMS}">Income Tax Department’s explanation of Forms 145 and 146</a>, which replaced Forms 15CA and 15CB.</p>'),
        ("/ Returning to India", "What if I am moving back to India?",
         f'<p>Tell the bank the return date and purpose. Under the <a href="{RETURN}">RBI guidance on a change to resident status</a>, on returning for employment in India or on a change in residential status, arrange immediate redesignation of the NRE account as resident or transfer the funds to a Resident Foreign Currency (RFC) account if eligible.</p>'
         '<p>For an NRO account, ask about redesignation as resident if you return intending to stay for an uncertain period. If a deposit is still running, check <a href="nri-nre-nro-conversion-returning-india-2026.html">the options for NRE, NRO and FCNR deposits on return</a>.</p>'),
    ]
    doc = page(
        slug=SLUG, title=TITLE, description=DESC, keywords="NRI account closure form, close NRE account, close NRO account from abroad, Form 146",
        hero_kicker="/ NRI banking &middot; Updated 18 December 2026",
        hero_title_html="How to close an NRE or NRO account <em>from abroad</em>",
        hero_lead="Some banks let you close an NRI savings account by post or courier. Confirm who must sign and where the balance can go. Sending money abroad is a separate step. If you are moving back to India, ask about changing the account to resident status first.",
        sections=sections, faqs=FAQS, related=[(slug+".html", "Related", label) for slug, label in RELATED],
        educational=True, cta_headline="", cta_body="",
        howto={"name": TASK, "description": DESC, "steps": [{"name": n, "text": t} for n, t in STEPS]})
    doc = doc.replace('href="insights.html" class="back"', 'href="all-guides.html" class="back"')
    doc = doc.replace("Prepared with AI assistance for general information.", "Prepared with AI assistance in research and drafting. General information only.")
    write_page(SLUG, doc, newline="\n")
    items = [FOLLOW_UP[0], *(text for _, text in STEPS), *FOLLOW_UP[1:]]
    text = ("NRE and NRO account closure checklist\nBharat Quantum Prospera | 18 December 2026\n"
            "Prepared with AI assistance in research and drafting. General information only.\n"
            "For personal use. Use the bank’s actual form to request closure.\n\n"
            + "\n\n".join("[ ] " + item for item in items)
            + f"\n\nGuide and official sources\nhttps://bharatquantumprospera.com/{SLUG}.html\n")
    Path(DOWNLOAD).write_bytes(text.encode("utf-8"))


if __name__ == "__main__":
    build()
