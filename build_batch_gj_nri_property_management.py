"""Owner records for Indian rental property. Keep the established canonical URL."""
from build_lib import page, write_page
from build_batch_cd_nri_rental_income_tds import SLUG as RENT, RBI, MANUAL, CONSULT
SLUG = 'nri-property-management-india-from-abroad-power-of-attorney-rent-tds-itr-repatriation-2026'
TITLE = 'NRI property management in India | Rent, repairs and TDS'
DESC = 'Manage a rented flat in India from abroad. Check what the manager collected, reconcile tenant TDS and bank credits, and document repairs and deposits.'
STEPS = [
    ('Set the limits', 'Write down who can sign a lease, hold keys, approve repairs, collect a deposit and return it. Agree a spending limit and a process for emergencies.'),
    ('Record the handover', 'Keep the signed lease, a dated inventory, meter readings, key count and agreed deposit balance. Record the owner’s share if the flat is jointly held.'),
    ('Reconcile each month', 'Ask for the gross rent, tax withheld, bank reference, itemised fees, repair invoices and balance due. Record a refundable security deposit separately.'),
    ('Close the quarter', 'Compare the tenant’s TDS certificate and tax credits with the ledger for each owner. Ask the tenant to investigate a missing credit before treating it as rent arrears.')]
FAQ = [
    ('Can my family manage my flat while I live abroad?', 'A relative can coordinate inspections and repairs within agreed limits. Before someone signs for you, have local counsel check the authority and formalities for that act.'),
    ('Does a manager’s fee reduce the rent I should record?', 'Record the gross rent and the manager’s fee separately. A cash expense is not automatically a deduction for income tax.'),
    ('Why does the bank credit differ from the rent agreement?', 'Compare the period, tax withheld, authorised expenses and actual transfers. Ask for evidence for each difference. Keep refundable deposits out of this reconciliation.'),
    ('What if the flat is vacant?', 'Agree who checks the flat, how often they visit and who handles a leak or a society notice. Keep dated inspection records, bills and vacancy dates for the annual tax review.')]
RELATED = [(RENT,'Tenant TDS and the December 2026 payment calendar'),(CONSULT,'Gujarat property records and NRI taxation'),('nri-inheritance-indian-property-tax-fema-2026','Inherited property in India'),('nri-sell-property-in-india-from-abroad-power-of-attorney-tds-repatriation-2026','Selling a property from abroad'),('durgesh','CA Durgesh Chavda at Bharat Quantum Prospera')]

def build():
    sections = [
        ('/ Monthly statement','The rent is ₹40,000. Why did only ₹35,500 arrive?',
         '<p>Suppose the tenant’s records show ₹4,000 of tax withheld under a valid certificate and the manager retained an agreed ₹500 fee. The transfer should be ₹40,000 − ₹4,000 − ₹500 = <strong>₹35,500</strong>. These are illustrative ledger entries, not a suggested tax rate.</p>'
         '<p>If the bank shows ₹34,000, ask for the missing ₹1,500. A plumber’s bill explains the difference only if it was authorised, paid and deducted from this transfer. If you paid the plumber separately, do not count it twice.</p>'),
        ('/ Owner checklist','What should I ask for each month?',
         '<ol>'+''.join('<li><strong>'+n+'.</strong> '+t+'</li>' for n,t in STEPS)+'</ol>'),
        ('/ Responsibilities','Who handles what when the owner lives abroad?',
         '<p><strong>Local manager or relative.</strong> Agree inspection dates, tenant communication, fee terms and repair approvals. For a paid manager, ask for a sample monthly statement and an exit process before signing.</p>'
         '<p><strong>Local property lawyer.</strong> Check the lease, stamp duty, registration and whether a limited power of attorney is needed. Give the lawyer the property location and the exact acts you want to delegate.</p>'
         '<p><strong>Tax adviser.</strong> Review the owner’s residence, rent, tax credits and return requirements. Keep municipal tax receipts, loan interest statements and the split between co-owners. Ask an adviser in your country of residence about local reporting.</p>'),
        ('/ Tenant and bank','Where should rent go and who checks TDS?',
         f'<p>Agree payment instructions with the owner and bank. An NRO account can receive rent. For NRE credit the bank must be satisfied this is the holder’s current income and applicable tax has been deducted, paid or provided for. See <a href="{RBI}">RBI deposit direction, paragraph 4.7</a>.</p>'
         f'<p>Check each landlord’s tax residence separately. For a non-resident landlord, see the <a href="{RENT}.html">tenant’s rent and TDS example</a> and the Income Tax Department’s <a href="{MANUAL}">Form 144 manual</a>. Before transferring funds abroad, ask the authorised dealer what documents apply to the source and purpose.</p>'),
        ('/ Copy into your ledger','Which columns belong in a rent tracker?',
         '<p>Month · owner share · rent due · rent collected · TDS · fee · approved repairs paid from rent · expected transfer · bank credit · unexplained difference · supporting reference.</p>'
         '<details id="rent-sheet"><summary><strong>Open the monthly rent worksheet for printing</strong></summary>'
         '<p>Open this section and choose Print in your browser. Use one copy per property and month. Write on the printed copy. Keep account numbers and identity documents off the sheet.</p>'
         '<p>Month __________ &nbsp; Property reference __________</p>'
         '<ol><li>Rent due under the lease ₹__________</li><li>Gross rent settled for this month, including tax withheld ₹__________</li>'
         '<li>Tenant TDS within that amount ₹__________</li><li>Manager fee taken from rent ₹__________</li>'
         '<li>Approved repairs paid from rent ₹__________</li><li>Expected transfer (2 − 3 − 4 − 5) ₹__________</li>'
         '<li>Actual bank credit for this month ₹__________</li><li>Difference to explain (6 − 7) ₹__________</li></ol>'
         '<p>Check unpaid rent separately (1 − 2). Exclude refundable deposits and expenses paid outside this rent collection. Record any transfer still in transit.</p>'
         '<p>Collector (role only) __________ &nbsp; Transfer date __________</p><p>If a relative or manager collected it, match the tenant’s receipt to the onward transfer. Record any amount still held separately.</p><p>Evidence checked ________________________</p><p>Next action and date ________________________</p></details>'
         '<p><strong>At move-out, what came out of the deposit?</strong> Suppose a manager holds INR 60,000 and both sides agree in writing to a repair charge of INR 4,000. A refund of INR 56,000 leaves a zero deposit balance. Match the charge to the invoice and the refund to a transfer receipt. If you already recorded that repair against rent, flag it before counting it again. Keep disputed charges separate for review against the lease.</p>'
         '<p>Keep a separate deposit ledger with its opening balance, receipts, agreed adjustments, refunds and closing balance. Share financial documents only through an agreed private channel.</p><p><strong>Still short on rent?</strong> Write down the month, agreed rent and unexplained difference. The <a href="contact.html#methods">contact page</a> lists ways to ask a records question. Leave names, account numbers and documents out of the first message.</p>')]
    doc = page(slug=SLUG,title=TITLE,description=DESC,keywords='NRI rental property, rent reconciliation, tenant TDS, property manager records',
        hero_kicker='/ Property in India &middot; Owner records',
        hero_title_html='NRI property management in India <em>How to check the rent from abroad</em>',
        hero_lead='Ask for one monthly statement that explains the difference between the agreed rent and the money in your bank. Keep repair approvals, tenant tax records and refundable deposits separate.',
        sections=sections,faqs=FAQ,related=[(slug+'.html','Related',label) for slug,label in RELATED],
        educational=True,cta_headline='',cta_body='',
        howto={'name':'How to manage a rented flat in India from abroad','description':DESC,'steps':[{'name':n,'text':t} for n,t in STEPS]})
    doc=doc.replace('href="insights.html" class="back"', 'href="all-guides.html" class="back"')
    doc=doc.replace('Prepared with AI assistance for general information.', 'Prepared with AI assistance in research and drafting. General information only.')
    doc=doc.replace('</head>', '''<style>
#rent-sheet{margin:1rem 0;padding:1rem;border:1px solid #a7b6af;border-radius:.5rem;overflow-wrap:anywhere}
#rent-sheet summary{cursor:pointer}
#rent-sheet li{padding:.3rem 0}
@media print{
body:has(#rent-sheet[open]) *:not(:has(#rent-sheet)):not(#rent-sheet):not(#rent-sheet *){display:none!important}
body:has(#rent-sheet[open]) *:has(#rent-sheet){display:block!important;margin:0!important;padding:0!important;border:none!important}
#rent-sheet[open]{font:11pt/1.4 system-ui;color:#111;break-inside:avoid}
#rent-sheet[open] summary{display:none}
#rent-sheet[open]::before{content:"Monthly rent worksheet · Bharat Quantum Prospera";font-weight:bold}
#rent-sheet[open]::after{content:"General information prepared with AI assistance."}
}
</style></head>''')
    write_page(SLUG,doc,newline='\n')

if __name__=='__main__':
    build()
