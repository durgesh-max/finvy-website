"""Shared tax year 2026-27 advance-tax guides and in-browser illustration."""
from pathlib import Path
from build_lib import DOMAIN, ld, page, write_page

Q3 = "advance-tax-q3-december-15-2026-india"
LATE = "advance-tax-q3-december-15-shortfall-234c-interest-urgent-india"
CALC = "advance-tax-calculator-fy-2026-27-15-december-instalment"
TITLES = {
    Q3: "Q3 advance tax due date | 15 December 2026 and the March balance",
    LATE: "Missed 15 December advance tax? Section 425 interest examples",
    CALC: "Advance tax calculator 2026-27 | March payments and interest",
}
LABELS = {Q3: "Q3 dates and shortfall reminders", LATE: "Late payments and capital gains", CALC: "Advance tax calculator"}
DESCS = {
    Q3: "The Q3 advance tax target was 75% by 15 December 2026. Check a reminder, reconcile TDS and see how much remains for 15 March 2027.",
    LATE: "See how a late advance tax payment affects December and March interest, when capital gains relief can apply and why the date on the challan matters.",
    CALC: "Estimate advance tax shortfalls and interest under sections 425 and 424. Compare payments by 15 March with payments from 16 to 31 March 2027.",
}
ACT = "https://www.incometaxindia.gov.in/documents/d/guest/income_tax_act_2025_as_amended_by_fa_act_2026-pdf"
RULES = "https://www.incometaxindia.gov.in/documents/81799/11848482/En-Notified-IT-Rules-2026-20-03-2026.pdf/a332bf2a-da14-8b94-dde2-5a2ea1428318?t=1773990110473"
HELP = "https://www.incometax.gov.in/iec/foportal/help/all-topics/e-filing-services/"
SOURCES = ("/ Primary sources", "Where to check the rules",
    f'<p>Income-tax Act, 2025 as amended by the Finance Act, 2026. See <a href="{ACT}#page=509">sections 403–408 on liability and instalments</a> and '
    f'<a href="{ACT}#page=526">sections 424–425 on interest and relief</a>.</p>'
    f'<p><a href="{RULES}#page=237">Income-tax Rules, 2026, rule 269</a> explains partial months and how to round the interest base.</p>')
SCHEDULE = ("/ Tax year 2026-27", "Which instalments apply?",
    "<p>Advance tax generally applies when the amount payable under sections 404–405 reaches ₹10,000. A resident individual aged 60 or more at any time in the tax year with no taxable business or professional income is exempt under section 403(3). Age alone gives a non-resident no such exemption.</p>"
    "<p><strong>Standard schedule.</strong> The cumulative targets are 15% by 15 June 2026, 45% by 15 September, 75% by 15 December and 100% by 15 March 2027. Each target includes previous instalments.</p>"
    "<p><strong>Single instalment.</strong> Taxpayers declaring profits under section 58(2), table entry 1 or 3, have one 100% target on 15 March 2027 under section 408(2).</p>")
INTEREST = ("/ Interest", "Why the two March dates matter",
    "<p><strong>15 March 2027.</strong> Section 425 (formerly 234C) generally charges 1% on the remaining instalment shortfall. The standard June, September and December rates are 3% per shortfall. June and September interest is waived for the respective instalment if cumulative payments reach 12% and 36% respectively. These concessions do not change the scheduled targets.</p>"
    "<p><strong>31 March 2027.</strong> Under section 408(3), advance tax paid through this date counts for the year. A payment on 20 March therefore counts for the annual test but leaves the 15 March shortfall in place, subject to relief.</p>"
    "<p><strong>From 1 April 2027.</strong> If advance tax was payable and payments fall below 90% of assessed tax, section 424 (formerly 234B) generally charges 1% for each month or part of a month on the unpaid assessed tax. The 90% figure is a threshold. The interest base is the full unpaid balance. Later payments can reduce it.</p>")
RELIEF = ("/ Capital gains", "What if the gain arose in January?",
    "<p>Suppose a January sale adds ₹20,000 of tax. Trace the gain to its sale date and work out the additional tax after including it in total income. If underestimating or missing the gain caused an earlier shortfall, paying the full extra tax by 15 March can qualify that portion for relief under section 425(4). A separate shortfall on known salary or rent still needs its own calculation.</p>"
    "<p>Section 425(4) covers specified income, including capital gains, dividends and business or professional income arising for the first time. It requires full payment of the tax on that income in a remaining instalment or by 31 March of the tax year. For a gain arising after 15 March, check payment by 31 March. Keep the sale statement, cost records, working and dated challan.</p>")
EXAMPLE = ("/ Worked example", "How a ₹24,000 shortfall becomes ₹720 of interest",
    "<p>Assume tax due on returned income is ₹80,000 after eligible credits. The standard schedule applies, the June and September targets were met and no special relief applies.</p>"
    "<ul><li>By 15 December the target was ₹60,000. Payments totalled ₹36,000. The gap was ₹24,000, so December interest is ₹24,000 × 3% = <strong>₹720</strong>.</li>"
    "<li>Paying ₹24,000 on 17 December brings payments to ₹60,000. Another ₹20,000 by 15 March reaches ₹80,000. The December charge stays ₹720.</li>"
    "<li>Moving that last ₹20,000 to 20 March adds ₹200 under section 425. Total instalment interest is <strong>₹920</strong>. If assessed tax is also ₹80,000, the year-end payment covers it in full.</li></ul>"
    f'<p><a href="{CALC}.html">Compare the two payment dates in the calculator</a>.</p>')
RECORDS = [
    ("Verify a reminder", "Check the tax year, sender, response request and deadline on the e-filing portal. A section 407 order and section 289 demand have their own instructions."),
    ("Reconcile income and credits", "Combine salary from all employers, bonus, interest, rent, business income and realised gains. Match eligible TDS and TCS to source records and list advance tax challans by payment date."),
    ("Check the balance", "Update the full-year estimate and subtract advance tax paid once. For a payment through e-Pay Tax, check the Income-tax Act, 2025, tax year 2026-27 and Advance Tax selection. Keep the receipt and challan identification number."),
]
CHECK = ("/ Shortfall message", "How to check an advance tax reminder",
    "<ol>" + "".join(f"<li><strong>{a}.</strong> {b}</li>" for a,b in RECORDS) + "</ol>"
    f'<p>Income Tax Department instructions for <a href="{HELP}authenticate-noticeorder-issued-itd">authenticating a notice or order</a> and <a href="{HELP}tax-payment-modes-under-e-pay-tax-UM">using e-Pay Tax</a>.</p>')
LINKS = {
    "desk": ("deadline-desk-20-november-2026-to-31-january-2027-income-tax-gst-roc-nri-foreign-companies", "Filing calendar"),
    "regime": ("new-vs-old-tax-regime-calculator", "Tax regime calculator"),
    "challan": ("income-tax-challan-correction-online-2026-wrong-assessment-year-tax-year-minor-head-100-300-400-7-days-30-days-income-tax-act-2025-vs-1961-e-pay-tax", "Challan corrections"),
    "itr": ("itr-filing-ay-2026-27-deadlines-changes-india", "Earlier year returns for AY 2026-27"),
    "company": ("how-to-pick-section-115baa-vs-115bab-vs-standard-decision-tree", "Company tax regimes"),
    "news": ("india-tax-nri-cross-border-news-december-2026", "December tax news"),
    "map": ("income-tax-act-2025-section-mapping-old-vs-new-54-is-82-80c-is-123-nri", "Section numbers under the 2025 Act"),
    "interest": ("interest-income-tax-act-2025-section-423-old-234a-section-424-old-234b-section-425-old-234c-late-return-advance-tax-2026", "Sections 423, 424 and 425"),
    "nri": ("income-tax-act-2025-section-195-now-393-what-changed-nri-foreign", "Withholding for non-residents"),
}
FAQS = {
    Q3: [
        ("What was the Q3 advance tax due date?", "15 December 2026. The standard cumulative target was 75% of estimated advance tax for tax year 2026-27."),
        ("Can I pay after 15 December?", "Yes. Later payments count toward the next target. A December shortfall can still carry interest."),
        ("Do I owe advance tax if both employers deducted TDS?", "Possibly. Combine both salaries, check deductions and eligible credits once and apply the ₹10,000 threshold and any exemption."),
        ("Does a shortfall reminder prove that tax is due?", "A reminder calls for reconciliation. Check the actual income, credits, payments and any response deadline before drawing a conclusion."),
    ],
    LATE: [
        ("Is the December charge calculated daily?", "Section 425 generally uses 3% of the December shortfall under the standard schedule, even for a payment one day late."),
        ("Does a January capital gain automatically remove interest?", "No. Identify how much of the shortfall the gain caused and check the full payment condition in section 425(4)."),
        ("Does 31 March replace the 15 March due date?", "No. The instalment falls due on 15 March. Later March payments can still count as advance tax for the year."),
        ("Can sections 424 and 425 both apply?", "Yes. The first tests the annual payment against assessed tax. The second checks instalments against tax due on returned income."),
    ],
    CALC: [
        ("Should I enter cumulative payments?", "Enter each payment once in the period containing its payment date. The calculator adds earlier payments automatically."),
        ("Where does a payment on 20 March go?", "Use the 16 to 31 March field. It counts in the annual test and leaves the 15 March calculation unchanged."),
        ("Why is June interest zero below 15%?", "Section 425(2) provides a June interest concession at 12%. September has a corresponding 36% test against its 45% target."),
        ("Can the calculator apply capital gains relief?", "No. It shows the calculation before section 425(4) relief. Separate the income and payment dates to assess that relief."),
    ],
}


def calculator():
    js = Path(__file__).with_name("tools").joinpath("advance-tax.js").read_text()
    fields = [
        ("aTax", "Annual tax after eligible credits, before advance tax", 80000),
        ("aP1", "Paid through 15 June 2026", 12000),
        ("aP2", "16 June to 15 September 2026", 24000),
        ("aP3", "16 September to 15 December 2026", 0),
        ("aP4", "16 December 2026 to 15 March 2027", 44000),
        ("aP5", "16 to 31 March 2027", 0),
        ("aLate", "Months or part months from 1 April 2027, including the month of full payment", 1),
    ]
    inputs = "".join(
        f'<label>{label}<input type="number" min="0" step="1" max="{120 if key == "aLate" else 999999999999}" inputmode="numeric" required autocomplete="off" id="{key}" value="{value}"></label>'
        for key, label, value in fields)
    rows = "".join(f'<p>{name}<strong id="period{i}"></strong></p>' for i,name in enumerate(["15 June", "15 September", "15 December", "15 March"]))
    return """<style>
#advance-example {display:grid;grid-template-columns:repeat(auto-fit,minmax(min(100%,285px),1fr));gap:1.3rem;align-items:start}
#advance-example label,#advance-example strong {display:block;line-height:1.45}
#advance-example label {margin:0 0 1em}
#advance-example input,#advance-example select {display:block;width:100%;max-width:100%;box-sizing:border-box;padding:12px 8px;font:16px system-ui;background:white;color:#211c14;border:1px solid #867960;border-radius:6px;margin-top:.35rem}
#advance-example aside {padding:1rem;background:#f7f3e9;overflow-wrap:anywhere;border-radius:8px;color:#29231c}
#advance-example aside p {margin:.7rem 0;font-variant-numeric:tabular-nums}
#advance-example #adv-status {color:#214839;font-size:1.15rem;font-weight:600}
</style>
<p>Example amounts are in whole rupees. Enter each payment once, using the date on the challan. Compare a payment of ₹44,000 by 15 March with ₹24,000 by 15 March and ₹20,000 later in March.</p>
<p>For illustration, the same annual amount represents advance tax payable, tax due on returned income and assessed tax. This assumes no special relief and one final settlement after March if needed. Actual amounts can differ. Calculations run in this browser.</p>
<div id="advance-example" data-clarity-mask="true"><div>
<label>Payment schedule<select id="aPres"><option value="standard">Four instalments</option><option value="single">One instalment, section 58</option><option value="exempt">Exempt under section 403(3)</option></select></label>""" + inputs + """
</div><aside aria-label="Interest illustration"><p role="status" id="adv-status">Enable JavaScript to compare amounts.</p>
<div id="adv-result" hidden><p>Target / Shortfall / Interest</p>""" + rows + """
<hr><p>Advance tax through 31 March<strong id="annual"></strong></p>
<p>Instalment interest under section 425<strong id="i425"></strong></p>
<p>Annual interest under section 424<strong id="i424"></strong></p></div></aside></div>
<script>""" + js + "</script>"


def build(slug):
    if slug == Q3:
        title = "Q3 advance tax <em>What remains after 15 December?</em>"
        lead = ("The Q3 due date was 15 December 2026. The standard target was 75% of estimated advance tax. "
                "By 15 March 2027 the target reaches 100%. Recheck the annual estimate before calculating the balance.")
        sections = [("/ Balance", "How much remains for March?",
                     "<p>Suppose the annual estimate after eligible credits is ₹80,000. The December target was ₹60,000. If payments totalled ₹36,000 by 15 December, the December gap was ₹24,000. With no further payments or changes to income, ₹44,000 remains to reach the March target.</p>"
                     f'<p>If ₹24,000 was paid on 17 December, the remaining March balance falls to ₹20,000. Check <a href="{LATE}.html">interest on the December gap</a> separately or <a href="{CALC}.html">compare the instalments</a>.</p>'),
                    CHECK, SCHEDULE, INTEREST]
        keys = ["challan","regime","desk","itr","news","company"]
    elif slug == LATE:
        title = "Missed the December instalment? <em>How interest works</em>"
        lead = ("Paying after 15 December 2026 reduces the balance for March. Under the standard schedule, section 425 generally charges 3% on the December shortfall. Check the income dates before assuming the entire gap attracts interest.")
        sections = [EXAMPLE, RELIEF, INTEREST, CHECK, SCHEDULE]
        keys = ["challan","interest","map","regime","desk"]
    elif slug == CALC:
        title = "Advance tax calculator <em>2026-27 instalments and interest</em>"
        lead = ("Compare the December shortfall, the 15 March 2027 instalment and the 31 March annual total. The example estimates interest under sections 425 and 424 before any relief for unexpected income.")
        sections = [("/ Calculator", "Compare two payment dates", calculator()), SCHEDULE, INTEREST,
                    ("/ Assumptions", "What can change the result?",
                     "<p>Each interest calculation ignores the portion of its base below a full ₹100 under rule 269(c). For monthly interest, a part month counts as a full month. A zero month count excludes post-March interest from the illustration.</p>"
                     "<p>The estimate assumes unchanged credits. Different assessed tax, staggered payments after March, an earlier assessment or relief under section 425(4) require a separate calculation. No payment or return is submitted here.</p>"), RELIEF]
        keys = ["desk","nri","challan"]
    else:
        raise ValueError(slug)
    related = [(s+".html","Advance tax",label) for s,label in LABELS.items() if s != slug]
    related += [(LINKS[k][0]+".html","Related",LINKS[k][1]) for k in keys]
    howto = None if slug == CALC else {
        "name": CHECK[1], "description": "Reconcile a shortfall message for tax year 2026-27.",
        "steps": [{"name": a, "text": b} for a,b in RECORDS]}
    html = page(slug=slug, title=TITLES[slug], description=DESCS[slug],
                keywords=LABELS[slug]+", advance tax 2026-27, section 425, section 424, 15 March 2027",
                hero_kicker="/ Advance tax &middot; Updated 17 December 2026",
                hero_title_html=title, hero_lead=lead, sections=sections+[SOURCES],
                faqs=FAQS[slug], related=related, cta_headline="", cta_body="", educational=True, howto=howto)
    html = html.replace('href="insights.html" class="back"', 'href="all-guides.html" class="back"')
    html = html.replace("Prepared with AI assistance for general information.",
                        "Prepared with AI assistance in research and drafting. General information only.")
    if slug == CALC:
        app = ld({"@context":"https://schema.org","@type":"WebApplication","name":TITLES[slug],
                  "url":f"{DOMAIN}/{slug}.html","applicationCategory":"FinanceApplication",
                  "operatingSystem":"Any", "description":DESCS[slug]})
        html = html.replace("</head>", app+"\n</head>")
    write_page(slug, html, newline="\n")


if __name__ == "__main__":
    for entry in TITLES:
        build(entry)
