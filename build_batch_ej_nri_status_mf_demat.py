"""Investor record changes in either direction. Provider examples are not universal rules."""
from build_lib import page, write_page

SLUG = "change-nri-status-mutual-funds-demat-resident-to-nri-nri-to-resident-kyc-2026"
TITLE = "How to change NRI status in mutual funds and demat accounts"
DESC = "Moving abroad or returning to India? Check KRA details, folio tax status, NRO bank proof, SIP debits and demat conversion with the right provider."
CHECK = "moving-abroad-from-india-becoming-nri-checklist-savings-account-to-nro-demat-mutual-funds-tax-2026"
RETURN = "nri-nre-nro-conversion-returning-india-2026"
RBI = "https://www.rbi.org.in/commonman/Upload/English/FAQs/PDFs/Accountresidents16012025.pdf#page=4"
AMFI = "https://www.amfiindia.com/investor/become-mf-distributor?zoneName=KnowYourCustomer"
BANK = "https://www.amfiindia.com/investor/become-mf-distributor?zoneName=changeBankDetails"
MF = "https://www.mfcentral.com/"
DSP = "https://www.dspim.com/faqs"
FORM = "https://www.dspim.com/media/pages/downloads/e96a75cf0c-1785240165/common-transaction-form-non-financial.pdf"
SIP = "https://www.sbimf.com/docs/default-source/pdf/form/investor/under-financial-transaction/systematic-investment-plan-%28sip%29-form/sip-enrolment-one-time-debit-mandate-form.pdf#page=3"
OUT = "https://support.zerodha.com/category/account-opening/nri-account-opening/process-nri/articles/convert-resident-account-to-nri-account"
BACK = "https://support.zerodha.com/category/account-opening/nri-account-opening/process-nri/articles/convert-nri-to-resident-account"
TASK = "What to gather before requesting the change"
CHECKLIST = [
    ("List the holdings", "Use your statements to list fund houses, folio numbers, joint holders, live SIPs and demat accounts. Mark which investments you hold through a depository."),
    ("Prepare status documents", "Check the provider’s current form and signature requirements. For an NRI update, prepare PAN details, passport, overseas and permanent address proof, and any required certification or translation. Review foreign tax residence and FATCA or CRS declarations."),
    ("Match the bank evidence", "Check the account type, first holder’s name and account number against the bank proof. Keep evidence of the old account where available. Use only a verified service channel for sensitive records."),
]
FAQS = [
    ("Where do I update my mutual fund status after becoming an NRI?", "For a non-demat folio, contact the fund house or its registrar for the tax status change. Check the KYC record as well. For demat units, start with the depository participant."),
    ("Can I change my tax status online?", "Check whether the service is available for your particular folio. If the option is missing or the holding is in demat form, ask the provider for the applicable process."),
    ("Does opening an NRE account take care of my resident savings account?", "No. When you become resident outside India under FEMA, notify the bank about the existing resident account and arrange NRO redesignation."),
    ("Will changing my SIP bank also change where redemption money goes?", "Check both instructions. For example, SBI Mutual Fund’s SIP debit bank change leaves the default folio bank unchanged."),
    ("How do I change from NRI to resident after returning to India?", "First establish whether your residence has changed. Update the bank, request resident status for the relevant folios, review KYC and tax declarations, and confirm the demat and trading changes with your provider."),
]
RELATED = [
    (CHECK, "Moving abroad from India"),
    (RETURN, "Returning to India with NRE, NRO and FCNR accounts"),
    ("nri-returning-india-tax-rnor-transition", "Tax residence after returning to India"),
    ("nri-oci-demat-trading-account-digital-kyc-from-abroad-sebi-3-december-2026", "Digital KYC from abroad"),
    ("nri-mutual-funds-india-tax", "Indian mutual fund taxation"),
    ("how-to-invest-in-indian-stock-market-from-usa-uk-uae-nri-oci-foreigner-demat-pis-tax-2026", "Indian shares and NRI accounts"),
    ("what-is-pfic", "US reporting terminology for foreign funds"),
]


def build():
    items = "".join(f"<li><strong>{name}.</strong> {text}</li>" for name, text in CHECKLIST)
    sections = [
        ("/ Where to start", "Should I contact the KRA, registrar or fund house?",
         '<ul><li><strong>Basic KYC.</strong> Ask the fund house or a service point of the KYC registration agency (KRA) how to update your address and residential status. Check the KYC of joint holders too.</li>'
         '<li><strong>Units held directly in a folio.</strong> Ask the asset management company (AMC) or its registrar and transfer agent (RTA) for a change of tax status. Check which folios the request covers and which bank will receive payouts.</li>'
         '<li><strong>Units or shares in demat.</strong> Contact the depository participant (DP) and confirm any separate trading account steps with the broker.</li></ul>'
         f'<p>These updates can be submitted together in some cases. For example, <a href="{FORM}#page=2">DSP Mutual Fund’s form</a> accepts an existing NRI update in KRA records or revised KYC documents with the overseas address alongside the tax status request.</p>'),
        ("/ Bank accounts", "Which bank account belongs on the form?",
         f'<p><strong>Moving abroad.</strong> When a resident Indian becomes resident outside India under FEMA, the <a href="{RBI}">RBI account FAQ, question 3</a>, says the existing resident account should be redesignated as Non-Resident Ordinary (NRO). Opening a Non-Resident External (NRE) account leaves that step outstanding.</p>'
         f'<p>Check the funding history of existing investments. For example, <a href="{DSP}">DSP’s Tax Status Change FAQ</a> requires an NRO mandate for the resident-to-NRI change it describes because the original funds came from savings or NRO accounts. Confirm the accepted account with your own fund.</p>'
         f'<p><strong>Returning to India.</strong> On return for employment or a change to resident status, arrange immediate NRE redesignation or transfer to an eligible Resident Foreign Currency account. Discuss NRO redesignation when returning for an uncertain period. A visit alone does not settle the question. See the <a href="{RETURN}.html">returning NRI banking checklist</a>.</p>'),
        ("/ Documents", TASK, f'<ol>{items}</ol><p>See AMFI’s guidance on <a href="{AMFI}">NRI identification and address documents</a> and <a href="{BANK}">bank changes</a>. Check whether your provider requires a personalised cancelled cheque or accepts other bank proof.</p>'),
        ("/ Online and offline", "How do I change tax status in a mutual fund online?",
         f'<p>For units held outside demat, check <a href="{MF}">MFCentral</a>, the investor service portal from CAMS and KFintech. Look under Service Requests for Change of Tax Status. Check the fund house and eligible folios before attaching the requested evidence. Keep the reference and verify the result on a fresh statement.</p>'
         '<p>If the folio is missing or the option is unavailable, contact the AMC or its registrar. Ask for the current form, where to submit it and whether a signed physical request is needed. On returning, check the resident bank proof and update the tax residence declaration to reflect your actual position.</p>'),
        ("/ Bank instructions", "My next SIP is due. Which account will it use?",
         '<p>Check where money goes in both directions. The default folio bank receives redemption proceeds. The systematic investment plan (SIP) uses a debit authorisation to collect instalments.</p>'
         f'<p><strong>Example.</strong> An investor switches the SIP debit to a new account and sees a successful instalment. The <a href="{SIP}">SBI Mutual Fund SIP form, change of debit bank instructions</a>, says the default bank in the folio stays the same. A successful debit therefore cannot confirm the payout account.</p>'
         '<p>Before the next instalment, confirm the active mandate, effective date and whether the fund accepts fresh purchases from your country of residence. Before a redemption, confirm the payout bank and ask about any waiting period after a bank change.</p>'),
        ("/ Demat", "Do I need to sell or open a new demat account?",
         f'<p>Check the available conversion process before placing a sale order. For example, one broker’s <a href="{OUT}">resident-to-NRI instructions</a> permit conversion to an NRO-linked account. Its <a href="{BACK}">return-to-resident instructions</a> limit holders of both NRE and NRO accounts to converting one of them.</p>'
         '<p>Ask your DP which holdings can stay in place, whether a separate account or transfer is required and how repatriation status will be recorded. Save the old and new statements and the original acquisition records. Confirm the linked trading account and bank details before using the updated account.</p>'),
    ]
    article = page(
        slug=SLUG, title=TITLE, description=DESC, keywords="NRI to resident, mutual fund tax status, KRA, CAMS, KFintech, MFCentral, demat, SIP mandate",
        hero_kicker="/ NRI accounts &middot; Updated 18 December 2026",
        hero_title_html="Changing NRI status <em>Mutual funds and demat</em>",
        hero_lead="Start with how you hold the investment. For a mutual fund folio outside demat, ask the fund house or its registrar to update tax status. For demat holdings, start with your depository participant. Check KYC, the payout bank and each SIP debit separately.",
        sections=sections, faqs=FAQS, related=[(slug + ".html", "Related", label) for slug,label in RELATED],
        cta_headline="", cta_body="", educational=True,
        howto={"name": TASK, "description": DESC, "steps": [{"name": n, "text": t} for n,t in CHECKLIST]},
    )
    article = article.replace('href="insights.html" class="back"', 'href="all-guides.html" class="back"')
    article = article.replace("Prepared with AI assistance for general information.",
                              "Prepared with AI assistance in research and drafting. General information only.")
    write_page(SLUG, article, newline="\n")


if __name__ == "__main__":
    build()
