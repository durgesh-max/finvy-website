"""Foreign investment guidance for Indian companies and shareholders."""
from build_lib import page, write_page

VAL = "fema-valuation-report-india-foreign-investment-fair-value-validity-90-days-2026"
TRS = "form-fc-trs-filing-checklist-india-2026"
GPR = "form-fc-gpr-filing-checklist-india-2026"
RAISE = "raise-money-from-foreign-or-nri-investor-india-startup-issue-shares-non-resident-fema-valuation-fc-gpr-2026"

TITLES = {
    VAL: "FEMA Valuation Report | RBI 90-Day Rule and Share Pricing",
    TRS: "Form FC-TRS Filing Checklist India 2026 | Share Transfer Guide - BQP",
    GPR: "Form FC-GPR Filing Timeline | 30 Days from Issue and Checklist",
    RAISE: "Raising Funds from Foreign or NRI Investors | FDI Checklist",
}
LABELS = {
    VAL: "FEMA valuation and the 90-day rule",
    TRS: "FC-TRS for existing shares",
    GPR: "FC-GPR for a fresh issue",
    RAISE: "Funding from overseas investors",
}
OTHER = {
    "best-ca-esop": ("best-ca-esop-valuation-409a-rule-11ua-india", "ESOP valuation"),
    "fema-compounding": ("fema-compounding-foreign-subsidiary-india", "FEMA compounding"),
    "foreign-company-india": ("foreign-company-india-advisor-market-research-entity-due-diligence-m-and-a-joint-venture-2026", "India market entry"),
    "how-to-acquire": ("how-to-acquire-a-company-in-india-foreign-buyer-process-fema-cci-tax-2026", "Acquisition checklist"),
    "registered-valuer": ("registered-valuer-india-ibbi-section-247-when-required-asset-classes-eligibility-rvo-vs-merchant-banker-rule-11ua-fema-2026", "Registered valuers"),
    "share-swap": ("share-swap-india-fema-rule-9a-fdi-odi-cross-border-swap-valuation-capital-gains-tax-50ca-56-2-x-2026", "Cross-border share swaps"),
    "tds-on-purchase": ("tds-on-purchase-of-shares-from-non-resident-nri-foreign-company-unlisted-listed-rate-section-393-195-india-2026", "Withholding on a share purchase"),
    "buy-sell": ("buy-sell-unlisted-pre-ipo-shares-india-legal-sebi-caution-tax-nri-fema-2026", "Unlisted share transactions"),
    "fdi-rules": ("fdi-rules-india-2026-automatic-government-route-reporting-draft-foreign-investment-rules", "FDI routes and sectors"),
    "fema-consultant": ("fema-consultant-india-fdi-odi-nri-rbi-filings-compounding-mumbai-delhi-bangalore-pune-hyderabad-chennai-2026", "Foreign investment compliance"),
    "fema-health": ("fema-health-check-foreign-owned-indian-company-fc-gpr-fla-compounding-2026", "Records for a FEMA review"),
    "fema-late": ("fema-late-submission-fee-calculator-fc-gpr-fc-trs-form-di-fla-apr-lsf-rbi-2026", "Late submission fee calculator"),
    "foreign-company-setup": ("foreign-company-setup-indian-subsidiary-wos", "Indian subsidiaries"),
    "form-15ca": ("form-15ca-15cb-foreign-remittance-india", "Remittance forms"),
    "post-acquisition": ("post-acquisition-integration-checklist-india-2026-first-100-days-finance-tax-gst-company-law-fema-fc-trs-dir-12-ben-2-loss-carry-forward-section-119", "After an acquisition"),
    "can-foreign": ("can-foreign-national-register-company-in-india-how-long-documents-resident-director-2026", "Foreign shareholders"),
    "form-inc": ("form-inc-20a-commencement-of-business-180-days-penalty-applicability-india-2026", "Commencement of business"),
    "press-note": ("press-note-2-2026-fdi-land-border-countries-china-10-percent-60-day-approval", "Land-border investment rules"),
    "private-placement": ("private-placement-shares-section-42-pas-4-pas-3-60-days-allotment-200-persons-startup-fundraise-2026", "Private placement and PAS-3"),
    "share-application": ("share-application-money-pending-allotment-2026-60-days-section-42-refund-15-days-12-percent-interest-deposit-balance-sheet-schedule-iii-journal-entry", "Pending share application money"),
    "angel-tax": ("angel-tax-abolished-effective-date-which-year-startups-section-56-2-viib-2026", "Share premium and income tax"),
    "convertible-instruments": ("convertible-instruments-india-ccd-ccps", "CCPS and CCDs"),
    "doing-business": ("doing-business-in-india-2026-guide-for-foreign-companies-entity-tax-fdi-compliance-repatriation", "Doing business in India"),
    "downstream": ("downstream-investment-india-foreign-owned-company-fema-form-di-funding-rules-2026", "Downstream investment"),
    "how-to-raise": ("how-to-raise-seed-funding-india-startup", "Seed funding"),
    "safe-vs": ("safe-vs-convertible-note-india-founder", "Convertible notes and SAFEs"),
    "triangular": ("triangular-structure-indian-founders-us-parent-indian-subsidiary-odi-schedule-iii-2026", "Cross-border structures"),
}
RELATED = {
    VAL: ['best-ca-esop', 'fema-compounding', 'foreign-company-india', 'how-to-acquire', 'registered-valuer', 'share-swap', 'tds-on-purchase'],
    TRS: ['buy-sell', 'fdi-rules', 'fema-consultant', 'fema-health', 'fema-late', 'foreign-company-setup', 'form-15ca', 'how-to-acquire', 'post-acquisition', 'tds-on-purchase'],
    GPR: ['can-foreign', 'fdi-rules', 'fema-compounding', 'fema-consultant', 'fema-health', 'fema-late', 'foreign-company-setup', 'form-inc', 'press-note', 'private-placement', 'share-application'],
    RAISE: ['angel-tax', 'convertible-instruments', 'doing-business', 'downstream', 'fdi-rules', 'fema-health', 'fema-late', 'how-to-raise', 'press-note', 'safe-vs', 'triangular'],
}


def guide(slug, *, description, keywords, heading, lead, intro, task, steps, sections, faqs):
    checklist = "".join(f"<li><strong>{name}.</strong> {text}</li>" for name, text in steps)
    reading = [(k, v) for k, v in LABELS.items() if k != slug] + [OTHER[key] for key in RELATED[slug]]
    html = page(
        slug=slug, title=TITLES[slug], description=description, keywords=keywords,
        hero_kicker="/ Foreign investment in India &middot; Updated 17 December 2026",
        hero_title_html=heading, hero_lead=lead,
        sections=[intro, ("/ Checklist", task, f"<ol>{checklist}</ol>"), *sections],
        faqs=faqs, related=[(path + ".html", "Related", label) for path, label in reading],
        cta_headline="", cta_body="", educational=True,
        howto={"name": task, "description": description,
               "steps": [{"name": name, "text": text} for name, text in steps]},
    )
    html = html.replace('href="insights.html" class="back"', 'href="all-guides.html" class="back"')
    html = html.replace("Prepared with AI assistance for general information.", "Prepared with AI assistance in research and drafting. General information only.")
    write_page(slug, html, newline="\n")


RBI = "https://www.rbi.org.in/Scripts/BS_ViewMasDirections.aspx?id=11200"
REPORTING = "https://www.rbi.org.in/SCRIPTs/BS_FemaNotifications.aspx?Id=11723"
ACT = "https://www.indiacode.nic.in/bitstream/123456789/2114/5/A2013-18.pdf"
SOURCES = (
    "/ RBI references", "Where to check the rules",
    f'<p>See the <a href="{RBI}">Master Direction on Foreign Investment in India</a>, especially paragraphs 3 and 8, and '
    f'<a href="{REPORTING}">FEMA 395, regulations 3.1, 4(1), 4(3) and 5</a> on payment, issue, transfer and delay.</p>'
    '<p>See also the <a href="https://firms.rbi.org.in/">RBI FIRMS portal</a>, '
    '<a href="https://www.rbi.org.in/Scripts/NotificationUser.aspx?Id=12433&amp;Mode=0">how the bank processes a submission</a> and '
    '<a href="https://www.rbi.org.in/scripts/NotificationUser.aspx?Id=12393&amp;Mode=0">RBI late submission fee circular</a>.</p>',
)
DELAY = (
    "/ After submission", "What if the filing is late or returned?",
    """<p>Keep the FIRMS acknowledgement, bank remarks, resubmission history and final status. A timestamp shows when the form arrived. Check the authorised dealer bank’s decision separately. If the bank returns a filing, address its reasons and check the applicable resubmission instructions promptly.</p>
    <p>For an eligible reporting delay, RBI allows the late submission fee route for up to three years from the reporting due date. For FC-GPR and FC-TRS, the circular uses ₹7,500 plus 0.025% of the amount involved multiplied by the delay in years. It specifies rounding, a cap and a 30-day payment period after advice. Confirm the official calculation before payment.</p>
    <p>A reporting fee does not resolve an ineligible investment, pricing problem or late issue of shares. Keep the original dates and seek a separate review of those facts.</p>""",
)
SPLIT = (
    "/ Two payments", "What if the round includes a founder sale?",
    """<p>Suppose an overseas investor subscribes ₹80 lakh to new shares and separately pays ₹20 lakh to a resident founder for existing shares. Reconcile the company’s receipt and the founder’s sale separately. If the issue is foreign direct investment (FDI), the company reports the issue in FC-GPR. Check the sale under FC-TRS and retain both sets of bank records.</p>""",
)


def build_trs():
    guide(
        TRS, description="For a reportable share transfer, compare the transfer and payment dates. See who files FC-TRS, the 60-day timeline, documents and late reporting options.",
        keywords="form FC-TRS, FC TRS filing timeline, resident share transfer, FIRMS",
        heading="Form FC-TRS <em>filing checklist</em>",
        lead="For a reportable share transfer, file FC-TRS within 60 days of the earlier of the share transfer and the receipt or remittance of funds. Check both dates even if the parties signed a single sale agreement.",
        intro=("/ Example", "What if payment comes before the transfer?",
               """<p>Assume an ordinary reportable sale with one payment. The resident seller receives the price on <strong>18 December 2026</strong>. The shares transfer on 5 January 2027. Count from the December receipt. Adding 60 calendar days gives <strong>16 February 2027</strong>.</p>
               <p>If the shares instead transfer on 18 December and the price is paid on 5 January, the transfer is earlier. The same February date follows. A contract date alone cannot establish the deadline.</p>"""),
        task="How to prepare an FC-TRS filing",
        steps=[
            ("Identify the parties", "Record FEMA residence, whether the holding is repatriable and who must report. Reconcile the register of members or depository record before and after the sale."),
            ("Match payment to ownership", "Gather the agreement, transfer evidence, bank debit or credit advice, investor identity documents, applicable approvals and pricing support. Mark the earlier date and explain any differences."),
            ("Check the submission", "Confirm the correct entity and business user in FIRMS. Reconcile share count, price, currency and consideration with the authorised dealer bank. Save the reference and follow the status through disposal."),
        ],
        sections=[
            ("/ Filing responsibility", "Who files FC-TRS?",
             """<p>For a standard off-market transfer between a resident and a non-resident holding on a repatriable basis, responsibility generally rests with the resident buyer or seller. For a covered transfer between repatriable and non-repatriable foreign holdings, the non-repatriable holder is responsible.</p>
             <p>A compliant sale between a resident and a person resident outside India holding on a non-repatriation basis is excluded under regulation 4(3)(a). Keep the evidence of that status. For a recognised stock exchange transaction, check regulation 4(3)(b) separately.</p>
             <p>For transfers covered by rule 9(6), regulation 4(3)(c) requires reporting on receipt of each tranche. Map payments individually and check the reporting timetable with the bank before relying on a single closing date.</p>"""),
            SPLIT, DELAY, SOURCES,
        ],
        faqs=[
            ("What is Form FC-TRS?", "It reports specified transfers of existing equity instruments of an Indian company. Check the parties, residence and repatriation basis before deciding whether it applies."),
            ("Is the FC-TRS deadline always 60 days after transfer?", "No. Earlier receipt or remittance of funds can start the 60-day period. Special arrangements such as staged consideration need separate checks."),
            ("Who reports when a resident buys from a foreign shareholder?", "In an ordinary covered off-market sale from a repatriable holding, the resident buyer generally reports. Verify the basis on which the seller held the shares."),
            ("Does a new issue also require FC-TRS?", "A fresh issue qualifying as FDI is reported through FC-GPR. A separate purchase of existing shares in the same round needs its own transfer analysis."),
        ],
    )


def build_gpr():
    guide(
        GPR, description="FC-GPR is due within 30 days of an FDI issue. Check the separate 60-day issue period, refund window, private placement dates and bank records.",
        keywords="FC GPR filing timeline, FC-GPR due date, FIRMS, FDI allotment",
        heading="FC-GPR filing timeline <em>after an investment</em>",
        lead="An Indian company issuing equity instruments to a person resident outside India must file FC-GPR within 30 days of issue when the issue qualifies as FDI. The date the company received the funds has a separate role.",
        intro=("/ Example", "Which date starts each deadline?",
               """<p>Assume the company receives a cash subscription under Schedule I on 10 December 2026 and issues the shares on <strong>30 December 2026</strong>. The 30-day FC-GPR period runs from issue. Adding 30 calendar days gives <strong>29 January 2027</strong>.</p>
               <p>For the usual Schedule I subscription, issue the instruments within 60 days of receipt. If they remain unissued, the refund period is 15 days after those 60 days end. The refund period does not extend the issue window. Partly paid equity shares have a separate rule for each call payment.</p>"""),
        task="How to prepare the FC-GPR records",
        steps=[
            ("Reconcile the receipt", "Collect remittance advice, the bank reference, investor KYC and the subscription terms. Explain differences in the remitter name, currency or amount and identify the investment route."),
            ("Document the issue", "Match the resolution, issue date, instrument terms, pricing evidence, applicable approvals and ownership percentages before and after the issue. Check the certificate age against the investment date."),
            ("Track the filing", "Check the entity record and business user on FIRMS. Use the FC-GPR section of the Single Master Form, confirm required attachments with the authorised dealer bank and retain the final status."),
        ],
        sections=[
            ("/ Company records", "Does PAS-3 replace FC-GPR?",
             f'<p>No. For a private placement covered by <a href="{ACT}">Companies Act section 42(8)</a>, the company must file its return of allotment with the Registrar within 15 days of allotment. If allotment and issue both occur on 30 December 2026, the private placement return falls on 14 January 2027, before the FC-GPR date in the example.</p>'),
            SPLIT, DELAY, SOURCES,
        ],
        faqs=[
            ("FC-GPR has to be filed within how many days?", "Within 30 days of the issue of equity instruments where the issue is treated as FDI. Track receipt and issue separately."),
            ("Is the company allowed another 15 days to issue shares?", "The additional 15 days concern refund after the ordinary 60-day Schedule I issue period expires. They do not extend the issue period."),
            ("Does every NRI subscription require FC-GPR?", "No. Confirm whether the investment qualifies as FDI. An eligible investment under the non-repatriation route can be treated as domestic investment."),
            ("What if FIRMS has acknowledged the form?", "Check the bank’s processing status and any return or rejection remarks. Keep the receipt and evidence of final disposal."),
        ],
    )
