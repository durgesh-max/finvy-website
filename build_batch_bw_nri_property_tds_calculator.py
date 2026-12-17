"""One TDS illustration for both historical calculator URLs and its usage guide."""
from pathlib import Path
from build_lib import DOMAIN, ld, page, write_page

CALC = "nri-property-tds-ldc-calculator"
ALIAS = "nri-property-sale-tds-calculator-lower-deduction-certificate-savings"
GUIDE = "how-to-use-nri-india-property-tds-ldc-calculator-guide"
TITLES = {
    CALC: "NRI property TDS calculator | Lower certificate limits",
    GUIDE: "NRI property sale | How to check TDS across instalments",
}
DESCS = {
    CALC: "Compare withholding and net proceeds on one NRI property payment. See how a lower deduction certificate’s unused limit affects the next instalment.",
    GUIDE: "Reconcile the certificate, earlier payments and the next instalment. See how Form 128, Form 129 and Form 141 Schedule E differ for an NRI property sale.",
}
BUYER = "buying-property-from-nri-no-tan-form-141-from-1-october-2026"
GAIN = "property-capital-gains-tax-calculator-india-indexation-12-5-vs-20-inherited-nri-2026"
REFERENCES = ("/ Official references", "Check the applicable year and documents",
    '<p><a href="https://www.incometaxindia.gov.in/documents/d/guest/income_tax_act_2025_as_amended_by_fa_act_2026-pdf#page=494">Income-tax Act, 2025</a>, sections 393(2), table entry 17, and 395(1)–(2). '
    '<a href="https://www.incometaxindia.gov.in/documents/81799/11848482/En-Notified-IT-Rules-2026-20-03-2026.pdf/a332bf2a-da14-8b94-dde2-5a2ea1428318?t=1773990110473#page=158">Income-tax Rules, 2026</a>, rules 213 and 214. The <a href="https://egazette.gov.in/WriteReadData/2026/271092.pdf">Gazette edition</a> also contains the rules.</p>'
    '<p>See the Income Tax Department’s <a href="https://www.incometax.gov.in/iec/foportal/help/all-topics/e-filing-services/form-141-faqs">Form 141 FAQs</a> for the buyer’s reporting process, including multiple deductors.</p>')
CERT = ("/ Before paying", "Who applies and what does the certificate cover?",
    "<p><strong>Seller.</strong> Under section 395(1) and rule 213, Form 128 is an application for lower or nil deduction. The buyer needs to see the issued certificate. Check the payer and recipient, specified payment, effective period, available amount and whether it has been cancelled. Rule 213(7)–(9) covers validity and scope.</p>"
    "<p><strong>Buyer.</strong> If only part of a payment to a non-resident is thought to be chargeable, Form 129 under section 395(2) and rule 214 asks the Assessing Officer to determine the chargeable proportion. That proportion and a withholding rate are different inputs. This calculator does not model a Form 129 determination.</p>"
    "<p><strong>Reporting.</strong> From 1 October 2026, resident individual and Hindu undivided family buyers can use Form 141 Schedule E for qualifying property payments to a non-resident seller. Each buyer checks their payment share and reporting obligations. Verify the deduction timing before a token payment or loan release.</p>"
    f'<p><a href="{BUYER}.html">Check Form 141 timing, co-buyers and the Form 132 certificate</a>.</p>')
EXAMPLE = ("/ Worked example", "What if the next instalment exceeds the unused limit?",
    "<p>Suppose an example certificate covers ₹30 lakh of payments. The buyer already used ₹18 lakh of that limit. This leaves ₹12 lakh for a ₹20 lakh instalment. Assume 4% on the covered portion and 13% on the rest. Both rates are hypothetical.</p>"
    "<ul><li>₹12 lakh × 4% gives ₹48,000.</li><li>₹8 lakh × 13% gives ₹1,04,000.</li>"
    "<li>Total withholding is ₹1,52,000. The seller receives ₹18,48,000 before other charges.</li></ul>"
    "<p>At 13% on the entire instalment, withholding would be ₹2,60,000. The ₹1,08,000 difference changes the cash received at this stage. It does not establish the final tax, a refund or a permanent saving.</p>")
TAX = ("/ Return reconciliation", "How does a refund differ from lower withholding?",
    "<p>Reconcile each deduction to the certificate and tax credit records. The seller’s final return considers taxable gains, other income, eligible exemptions and tax already paid. A refund depends on the complete calculation and available credit.</p>"
    "<p>Purchase cost and planned reinvestment can matter to the gain calculation. Neither gives a buyer authority to reduce a deduction. If withholding already occurred, retain the payment date, statement acknowledgement and evidence of credit. Review any discrepancy separately.</p>"
    f'<p><a href="{GAIN}.html">Explore a separate capital gains calculation</a>.</p>')
STEPS = [
    ("Separate each payment", "List the buyer, seller, date of credit or payment, gross amount, TDS and net transfer for each instalment. Keep different buyer and seller combinations separate."),
    ("Match the certificate", "Check the covered parties, payment, rate and dates. Subtract earlier covered payments from the specified payment limit. Keep TDS in a separate column."),
    ("Reconcile the balance", "Compare the unused limit with the current instalment. Check the rate on any uncovered portion independently and reconcile the bank transfer to the payment record."),
]
FAQS = {
    CALC: [
        ("Does the calculator tell me the correct TDS rate?", "No. Both percentages are assumptions supplied for a cash-flow comparison. Confirm the applicable basis, rate, surcharge and cess separately."),
        ("What if Form 128 is still pending?", "A pending application does not establish a lower rate. Use the no-certificate scenario for the illustration until coverage is confirmed."),
        ("Can a nil certificate cover part of the instalment?", "Use zero for the covered portion only if the certificate specifies nil deduction. Check withholding on the remaining portion separately."),
        ("Is the difference a refund?", "No. It is a difference in cash withheld on one payment. The return and available tax credits determine the final position."),
    ],
    GUIDE: [
        ("Do I subtract earlier TDS or earlier payments?", "Subtract the gross payment amounts already covered by that certificate from its payment limit. Keep the tax withheld in a separate column."),
        ("Can two buyers share one certificate limit?", "Check the named deductor and covered payments for each buyer. Do not assume unused coverage can move between buyers."),
        ("Can I enter a Form 129 proportion as the rate?", "No. That proportion addresses how much of the sum is chargeable. The percentage rate of deduction is a separate question."),
        ("Is Form 141 the lower deduction certificate?", "No. Schedule E is a reporting route for eligible buyers. The seller applies for lower or nil deduction through Form 128."),
    ],
}


def calculator():
    def field(key, label, value, rate=False):
        step, maximum, mode = ("0.0001",100,"decimal") if rate else ("1",999999999999,"numeric")
        return (f'<label>{label}<input type="number" id="tds-{key}" min="0" max="{maximum}" '
                f'step="{step}" inputmode="{mode}" value="{value}" autocomplete="off" required></label>')
    script = Path(__file__).with_name("tools").joinpath("nri-property-tds-logic.js").read_text()
    rows = "".join(f'<p>{label}<strong id="tds-{key}"></strong></p>' for key,label in [
        ("reference","TDS at the comparison rate"),("covered","Payment covered"),("uncovered","Payment outside coverage"),
        ("withheld","TDS in this scenario"),("net","Net proceeds before other charges"),
        ("difference","Difference in cash received"),("unused","Limit left in this scenario")])
    return """<style>
#tds-example{display:grid;grid-template-columns:repeat(auto-fit,minmax(min(100%,282px),1fr));gap:1.25rem;align-items:start}
#tds-example label,#tds-example strong{display:block;line-height:1.45}
#tds-example label{margin-bottom:1rem}
#tds-example input,#tds-example select,#tds-example button{display:block;width:100%;max-width:100%;box-sizing:border-box;padding:11px 7px;font:16px system-ui;background:white;color:#221e13;border:1px solid #85765f;border-radius:6px;margin-top:.35rem;min-height:44px}
#tds-example button{background:#254839;color:white;cursor:pointer}
#tds-example aside{padding:1rem;background:#f7f3e9;overflow-wrap:anywhere;border-radius:.5rem}
#tds-example aside p{margin:.7rem 0;font-variant-numeric:tabular-nums}
#tds-status{color:#214839;font-weight:600;font-size:1.15rem}
#tds-example [hidden]{display:none}
</style>
<p>Use sample amounts only. The example uses the whole instalment as its calculation base. The actual chargeable amount requires separate review. Enter all-in percentages including applicable surcharge and cess. The rates below are illustrative. No data is submitted.</p>
<div id="tds-example" data-clarity-mask="true"><div>""" + field("amount","Current gross instalment (₹)",2000000) + field("baseRate","Comparison rate (%)",13,True) + """
<label>Certificate scenario<select id="tds-mode" autocomplete="off"><option value="covered">Example with a certificate</option><option value="none">No certificate or still pending</option></select></label>
<div id="tds-terms">""" + field("limit","Payment limit on certificate (₹)",3000000) + field("used","Earlier payments covered (₹)",1800000) + field("lowerRate","Rate on covered amount (%)",4,True) + """
</div><button type="button" id="tds-reset">Restore example</button></div>
<aside aria-label="Illustrative withholding"><p role="status" id="tds-status">Enable JavaScript or read the worked example below.</p>
<div id="tds-values" hidden><p id="tds-warning"></p>""" + rows + """
</div></aside></div><p>Results round the combined deduction to the nearest rupee for illustration. Verify the actual certificate and payment rules before acting.</p>
<script>""" + script + "</script>"

LINKS = [
    (BUYER,"Property buyer deadlines"),
    ("nil-lower-tds-certificate-form-128-formerly-form-13-section-395-how-to-apply-2026","Form 128 application"),
    ("nri-selling-indian-property-capital-gains","Capital gains on a sale"),
    ("nri-sell-property-in-india-from-abroad-power-of-attorney-tds-repatriation-2026","Selling from abroad"),
    ("repatriate-money-from-india-to-abroad-nro-usd-1-million-15ca-15cb-2026","Moving sale proceeds abroad"),
    ("nri-india-property-ldc-lower-deduction-certificate","Lower deduction certificates"),
    ("income-tax-act-2025-section-mapping-old-vs-new-54-is-82-80c-is-123-nri","Old and new section numbers"),
]
COUNTRIES = [
    ("sell-property-in-india-living-in-uk-usa-canada-australia-tax-both-countries-2026","Tax in two countries"),
    ("nri-year-end-tax-checklist-before-31-december-2026-refund-belated-itr-fast-ds-residency","Year-end tax records"),
    ("canadian-citizen-selling-property-in-india-tds-tax-repatriation-canada-capital-gains-2026","Canada"),
    ("us-citizen-selling-property-in-india-inherited-tds-tax-power-of-attorney-us-capital-gains-2026","United States"),
    ("uk-resident-british-citizen-selling-property-in-india-tds-tax-repatriation-uk-cgt-2026","United Kingdom"),
    ("australian-citizen-resident-selling-property-in-india-tds-tax-repatriation-australia-cgt-2026","Australia"),
    ("is-nri-eligible-87a-rebate-indexation-nps-ppf-scss-sukanya-post-office-schemes-2026","NRI tax provisions"),
]


def build(slug):
    task = "How to check an instalment against a certificate"
    checklist = ("/ Checklist", task, "<ol>" + "".join(
        f"<li><strong>{a}.</strong> {b}</li>" for a,b in STEPS) + "</ol>")
    if slug == CALC:
        title = "NRI property TDS calculator <em>How much reaches the seller?</em>"
        lead = ("Compare the same instalment with and without a lower deduction certificate. Only the amount still covered gets the example lower rate. "
                "This illustration cannot determine the legal rate, final capital gains tax or refund.")
        sections = [("/ Payment comparison", "Compare one instalment", calculator()), EXAMPLE, checklist, CERT, TAX]
        links = [(GUIDE,"How to use the calculator")] + LINKS + COUNTRIES
    elif slug == GUIDE:
        title = "NRI property sale <em>How much of the certificate is left?</em>"
        lead = ("Start with the payment limit on the issued certificate and subtract earlier payments it covered. Compare the balance with the next gross instalment. "
                f'<a href="{CALC}.html">Open the NRI property TDS calculator</a>.')
        sections = [checklist, EXAMPLE, ("/ Payment record", "Which evidence should the buyer and seller keep?",
            "<p>Keep the sale agreement, payment schedule, ownership shares, certificate and any cancellation or replacement together. For every advance and loan disbursement, record the gross payment and amount covered by that certificate.</p>"
            "<p>Match the deduction and net receipt to the bank record, challan, statement and TDS certificate. Check mismatches by buyer and payment date. Avoid counting one payment twice when the lender pays the seller directly.</p>"
            "<p>When a certificate expires or its amount is exhausted, check the basis for the next payment afresh. A balance on an expired certificate is insufficient.</p>"), CERT, TAX]
        links = [(CALC,"Compare instalments")] + LINKS
    else:
        raise ValueError(slug)
    html = page(slug=slug,title=TITLES[slug],description=DESCS[slug],
                keywords="NRI property TDS calculator, lower deduction certificate, section 395, Form 128, Form 129, instalments",
                hero_kicker="/ NRI property &middot; Updated 17 December 2026",hero_title_html=title,hero_lead=lead,
                sections=sections+[REFERENCES],faqs=FAQS[slug],related=[(s+".html","Related",name) for s,name in links],
                educational=True,cta_headline="",cta_body="",
                howto={"name":task,"description":DESCS[slug],"steps":[{"name":a,"text":b} for a,b in STEPS]})
    html = html.replace('href="insights.html" class="back"', 'href="all-guides.html" class="back"')
    html = html.replace("Prepared with AI assistance for general information.",
                        "Prepared with AI assistance in research and drafting. General information only.")
    if slug == CALC:
        app = ld({"@context":"https://schema.org","@type":"WebApplication","name":TITLES[slug],
                  "url":f"{DOMAIN}/{slug}.html","applicationCategory":"FinanceApplication",
                  "operatingSystem":"Any","description":DESCS[slug]})
        html = html.replace("</head>",app+"\n</head>")
    write_page(slug,html,newline="\n")
    if slug == CALC:
        # Older inbound links share the canonical calculator, including its metadata.
        base = Path(__file__).parent
        (base/(ALIAS+".html")).write_bytes((base/(CALC+".html")).read_bytes())


if __name__ == "__main__":
    for entry in TITLES:
        build(entry)
