"""IPO issuer education. The worksheet tracks documents only."""
from build_lib import DOMAIN, ld, page, write_page

COMPARE = "sme-ipo-vs-main-board"
CHECK = "sme-ipo-eligibility-checker"
PAPER = "sebi-sme-ipo-consultation-paper-october-2026-proposed-rules"
TITLES = {
    COMPARE: "SME IPO vs Main Board IPO | Profit, capital and allotment",
    CHECK: "SME IPO eligibility checklist | NSE Emerge and BSE SME",
    PAPER: "SEBI SME IPO proposals | What the October 2026 paper says",
}
LABELS = {COMPARE:"SME IPO vs Main Board IPO", CHECK:"IPO document checklist", PAPER:"SEBI consultation explained"}
DESCS = {
    COMPARE:"Compare SME and Main Board IPO requirements in India. Check the operating profit tests, the alternative book-built route and the minimum allottees.",
    CHECK:"Build a list of records for an NSE Emerge, BSE SME or Main Board discussion. Check cash flow, restated profits, capital and promoter history.",
    PAPER:"Compare SEBI’s October 2026 SME IPO proposals with the published ICDR text, including the ₹3 crore average profit proposal and 500 allottees.",
}
ICDR = "https://www.sebi.gov.in/legal/regulations/mar-2026/securities-and-exchange-board-of-india-issue-of-capital-and-disclosure-requirements-regulations-2018-last-amended-on-march-21-2026-_100581.html"
CONSULT = "https://www.sebi.gov.in/reports-and-statistics/reports/oct-2026/consultation-paper-on-recommendations-pursuant-to-review-of-provisions-of-sebi-issue-of-capital-and-disclosure-requirements-regulations-2018-related-to-initial-public-offer-by-small-and-medium-ente-_105252.html"
NSE = "https://nsearchives.nseindia.com/content/circulars/SME73818.pdf"
BSE = "https://www.bseindia.com/markets/MarketInfo/DownloadAttach.aspx?attachedId=d6f4c5cb-9999-4970-80e7-53b7e0978294&amp;id=20231124-54"
SOURCES = ("/ Official documents", "Check the version for the filing date",
    f'<p><a href="{ICDR}">SEBI Issue of Capital and Disclosure Requirements (ICDR) Regulations</a>, consolidated through 21 March 2026. See regulations 6, 49, 229 and 268.</p>'
    f'<p><a href="{NSE}">NSE Emerge circular 73818</a>, 20 April 2026, including the calculation and FAQs in Annexures A and B. '
    f'<a href="{BSE}">BSE SME eligibility criteria</a>, notice 20231124-54, is an earlier reference for the records to check.</p>'
    f'<p><a href="{CONSULT}">SEBI consultation dated 14 October 2026</a>, sections 5.1.1, 5.1.3 and 5.5.2. Check later SEBI amendments, effective dates, transition clauses and current exchange notices with the lead manager before filing.</p>')
SME = ("/ SME platform", "What does the SME profit test measure?",
    "<p>Regulation 229(6) looks for operating profit from operations of at least ₹1 crore in at least two of the three previous financial years. Use the definition in the regulation and reconcile it to the accounts. A three-year average alone cannot answer this question.</p>"
    "<p>Regulation 229(1)–(3) covers post-issue paid-up capital up to ₹10 crore and also allows the SME route above ₹10 crore through ₹25 crore. Check the exchange’s track record and other criteria separately. Issue proceeds, face-value capital and market capitalisation measure different things.</p>"
    "<p>Review conversion and promoter dates under regulation 229(4)–(5). For example, a company converted from an LLP must have existed as a company for at least one full financial year before filing the draft offer document under the cited text.</p>")
MAIN = ("/ Main Board", "How does the ₹15 crore test work?",
    "<p>Regulation 6(1)(b) uses <strong>average operating profit</strong> of at least ₹15 crore over the preceding three 12-month years on a restated consolidated basis. Each of the three years must show an operating profit. Profit after tax is a different figure.</p>"
    "<p>For example, operating profits of ₹12 crore, ₹15 crore and ₹18 crore average ₹15 crore. A loss of ₹1 crore followed by profits of ₹20 crore and ₹26 crore gives the same average but fails the positive-profit condition for year one.</p>"
    "<p>Also check net tangible assets of at least ₹3 crore and net worth of at least ₹1 crore in each of those full years on the required basis. Review the monetary asset conditions, exceptions and any recent name change under regulation 6(1).</p>"
    "<p>Regulation 6(2) provides an alternative book-built route where regulation 6(1) is unmet. It requires an undertaking to allot at least 75% of the net offer to qualified institutional buyers and refund the full subscription money if that allocation fails. Other conditions still apply.</p>")
CASH = ("/ NSE Emerge", "Can operating profit be positive while cash flow is negative?",
    "<p>Yes. NSE circular 73818 calls for positive free cash flow to equity (FCFE) in at least two of the three preceding financial years. Use the restated figures in the offer document. Projections and a partial period do not replace the three years. Use consolidated statements where available.</p>"
    "<p><strong>One-year example for an operating business.</strong> Start with ₹4 crore of operating cash flow. Subtract ₹5 crore of net fixed asset purchases, add ₹0.5 crore of capital proceeds and ₹0.4 crore of net borrowing, then deduct ₹0.2 crore of after-tax interest. FCFE is <strong>negative ₹0.3 crore</strong> even if the income statement shows a profit.</p>"
    "<p>Check capital issue proceeds including securities premium under the April 2026 methodology. Reconcile borrowing movements so the same cash flow is counted once. Annexure B includes separate guidance for non-banking financial companies.</p>")
STATUS = ("/ Regulatory status", "Is the ₹3 crore SME threshold in force?",
    "<p>The ₹3 crore average appears in SEBI’s October consultation. No final notification bringing that proposal into force was identified in this review on 17 December 2026. The examples use the cited regulatory text. For a 2027 filing, check the notification and its application date again.</p>")
STEPS = {
    COMPARE: [
        ("Reconcile capital", "Prepare the pre-issue and post-issue share counts and face value. Separate new shares from existing shares sold by shareholders."),
        ("Check three full years", "List operating profit, net tangible assets, net worth and cash flows year by year. Keep the restatement adjustments beside the original accounts."),
        ("Check the separate exchange rules", "Identify the intended platform, applicable circular dates and outstanding questions for the merchant banker."),
    ],
    CHECK: [
        ("Choose a platform", "Select the route being examined. Each route has its own list of supporting records."),
        ("Mark the records available", "Tick a group only when the documents and the corresponding reconciliation are available. Leave uncertain groups unchecked."),
        ("Review the open items", "Use the remaining list to prepare questions for the lead manager. The count measures document coverage only."),
    ],
    PAPER: [
        ("Identify the provision", "Write down the existing ICDR regulation and the separate consultation paragraph for each proposed change."),
        ("Find the final instrument", "Look for a notified amendment and its commencement clause. A consultation deadline does not start the new rule."),
        ("Check the transaction stage", "Match any transition wording to the actual draft filing date and obtain the current checklist from the proposed exchange."),
    ],
}
FAQS = {
    COMPARE: [
        ("What is the difference between an SME IPO and a Main Board IPO?", "The SME route uses a separate ICDR chapter and SME exchange criteria. The Main Board has its own financial conditions and an alternative institutional allocation route."),
        ("Does ₹15 crore mean profit after tax?", "Regulation 6(1)(b) measures average operating profit on a restated consolidated basis and also checks each year for operating profit."),
        ("How many allottees does an SME IPO need?", "Regulation 268(1) in the cited text sets a minimum of 200. The October paper proposes 500. Main Board regulation 49(1) refers to 1,000 prospective allottees."),
        ("Does raising ₹25 crore decide the platform?", "The SME capital provision uses post-issue paid-up capital. The money raised can include a premium and can differ from the increase in paid-up capital."),
    ],
    CHECK: [
        ("Does a completed checklist establish IPO eligibility?", "No. It records which documents are available. The issuer, lead manager and exchange still need to assess the applicable requirements."),
        ("Do BSE SME and NSE Emerge use the same checks?", "Each exchange sets additional conditions. Apply the NSE cash flow circular to NSE Emerge and obtain the current BSE SME checklist for BSE."),
        ("Can projected cash flow fill a missing year?", "The NSE circular requires preceding years’ restated figures for this calculation and excludes forecasts and stub periods."),
        ("Should I upload financial statements?", "No. This page only uses checkboxes. It does not request names, accounts or supporting files."),
    ],
    PAPER: [
        ("Was 4 November 2026 the start date for new rules?", "It was the deadline for comments on the consultation. Check a final notification for commencement and transition provisions."),
        ("What profit measure did SEBI propose?", "The paper proposed at least ₹3 crore of average annual operating profit over three preceding financial years on restated consolidated figures."),
        ("Is the proposed ₹1,000 crore figure the issue size?", "It refers to post-issue market capitalisation in the proposed platform framework. The issue size measures the value of the offer."),
        ("Was a minimum of 500 allottees proposed?", "Yes. Section 5.5.2 discusses raising the SME allottee minimum from 200 to 500."),
    ],
}

COMMON = [
    "Share capital before and after the issue, face value, premium and dilution",
    "Three years of financial statements and a reconciliation to restated figures",
    "Promoter changes, incorporation, conversions and ownership records",
    "Proposed use of proceeds, existing borrowing and any offer for sale",
]
ROUTES = {
    "NSE Emerge": [
        "Operating profit calculation for each year under regulation 229(6)",
        "NSE FCFE working with fixed assets, capital raised, borrowing and interest reconciled",
        "Current NSE Emerge circulars, track record and filing checklist",
    ],
    "BSE SME": [
        "Operating profit calculation for each year under regulation 229(6)",
        "Net worth, net tangible assets and business track record with supporting schedules",
        "Current BSE SME notices and checklist, including any conversion conditions",
    ],
    "Main Board": [
        "Annual operating profits and three-year average on restated consolidated figures",
        "Net tangible assets, monetary assets, net worth and any name change analysis",
        "Lead manager review of regulation 6 routes and current exchange conditions",
    ],
}


def worksheet():
    def item(text):
        return f'<label><input type="checkbox" autocomplete="off"><span>{text}</span></label>'
    options = "".join(f'<option value="{n}">{name}</option>' for n,name in enumerate(ROUTES))
    groups = "".join(f'<fieldset><legend>{name}</legend>' + "".join(map(item, records)) + "</fieldset>"
                     for name,records in ROUTES.items())
    return """<style>
#ipo-list{display:grid;gap:1rem;color:#272116}
#ipo-list fieldset{min-width:0;margin:0;padding:.65rem 1rem;border:1px solid #d0c4ac;border-radius:.5rem}
#ipo-list legend{font-weight:600;padding:0 .45rem}
#ipo-list label{display:flex;align-items:flex-start;gap:.8rem;padding:.85rem 0;line-height:1.45;cursor:pointer}
#ipo-list label+label{border-top:1px solid #e9e2d5}
#ipo-list input{flex:0 0 1.2rem;width:1.2rem;height:1.2rem;margin:.15rem 0 0;accent-color:#215741}
#ipo-list select,#ipo-list button{font:inherit;font-size:16px;border:1px solid #847455;background:white;color:inherit;border-radius:6px;padding:.65rem;min-height:44px;max-width:100%}
#ipo-list button{cursor:pointer;justify-self:start}
#ipo-list aside{background:#f6f3e9;border-radius:.5rem;padding:1rem}
#ipo-list [hidden]{display:none}
#ipo-list progress{width:100%;accent-color:#215741}
</style>
<p>Choose a route and tick the records already assembled. Common checks carry over when switching routes. No company figures or uploads are required. The checklist resets when you reload.</p>
<div id="ipo-list" data-clarity-mask="true"><noscript>All three lists are shown. Enable JavaScript for a progress count.</noscript>
<select aria-label="Listing route" autocomplete="off" hidden>""" + options + """</select>
<fieldset><legend>Common records</legend>""" + "".join(map(item, COMMON)) + "</fieldset>" + groups + """
<aside hidden><strong role="status"></strong><progress aria-label="Records available" value="0" max="7"></progress>
<details><summary>View outstanding records</summary><ul></ul></details></aside>
<button type="button" hidden>Clear all selections</button></div>
<script>
(() => {
  const root = document.getElementById('ipo-list');
  const find = s => root.querySelector(s);
  const [common, ...routes] = root.querySelectorAll('fieldset');
  const select = find('select'), reset = find('button');
  const boxes = root.querySelectorAll('input');
  const update = () => {
    const current = routes[select.selectedIndex];
    routes.forEach(group => { group.hidden = group !== current; });
    const relevant = [...common.querySelectorAll('input'), ...current.querySelectorAll('input')];
    const remaining = relevant.filter(input => !input.checked);
    const count = relevant.length - remaining.length;
    find('progress').max = relevant.length;
    find('progress').value = count;
    find('strong').textContent = count + ' of ' + relevant.length + ' groups marked available for ' +
      current.querySelector('legend').textContent + '. ' +
      (remaining.length ? remaining.length + ' still to check.' : 'Have the evidence reviewed. This count does not establish eligibility.');
    find('details').hidden = !remaining.length;
    find('ul').replaceChildren(...remaining.map(input => {
      const li = document.createElement('li');
      li.textContent = input.nextElementSibling.textContent;
      return li;
    }));
  };
  function clearAll() {
    boxes.forEach(b => { b.checked = false; });
    find('details').open = false;
    select.selectedIndex = 0;
    update();
  }
  root.addEventListener('change', update);
  reset.addEventListener('click', clearAll);
  clearAll();
  select.hidden = reset.hidden = find('aside').hidden = false;
})();
</script>"""


def build(slug):
    if slug == COMPARE:
        title = "SME IPO vs Main Board <em>Which figures matter?</em>"
        lead = ("An SME IPO tests operating profit in individual years and adds exchange conditions. The Main Board financial route tests a three-year average and each year’s result. Start with restated accounts and post-issue share capital.")
        sections = [("/ Comparison", "How do the two routes differ?",
            "<p><strong>SME.</strong> The cited ICDR text tests ₹1 crore of operating profit in at least two of three years. The minimum is 200 allottees under regulation 268(1). Both NSE Emerge and BSE SME have exchange checks.</p>"
            "<p><strong>Main Board.</strong> The regulation 6(1) route tests a ₹15 crore average operating profit and requires profit in each year. Regulation 49(1) sets a minimum of 1,000 prospective allottees. The number of applications alone does not establish the number of allottees.</p>"
            f'<p><a href="{CHECK}.html">Build a document checklist for each route</a>.</p>'),
            MAIN, SME, CASH, STATUS]
    elif slug == CHECK:
        title = "IPO eligibility <em>Which records are ready?</em>"
        lead = ("Use this checklist to organise records for NSE Emerge, BSE SME or the Main Board. It shows what remains to collect. Only a review of the issuer and applicable rules can establish whether a listing route is available.")
        sections = [("/ Interactive checklist", "Check the supporting records", worksheet()), CASH, SME, MAIN, STATUS]
    elif slug == PAPER:
        title = "SEBI’s SME IPO consultation <em>What could change?</em>"
        lead = ("The October 2026 paper proposed changing the profit test, the basis for choosing a platform and the minimum number of allottees. The public comment period ended on 4 November 2026.")
        sections = [STATUS,
            ("/ Profit example", "Two profitable years and a three-year average give different answers",
             "<p>Assume operating profits of ₹1.4 crore, ₹0.8 crore and ₹1.1 crore. Two years reach ₹1 crore. The average is ₹1.1 crore. The same company therefore clears the profit figure in regulation 229(6) and falls below the proposed ₹3 crore average.</p>"
             "<p>Section 5.1.3 of the paper proposes using the restated consolidated operating profit over the preceding three financial years. The example isolates this one test. Other listing conditions need separate review.</p>"),
            ("/ Platform", "Which value does the proposal use?",
             "<p>The cited regulation 229 uses post-issue paid-up capital. Section 5.1.1 of the paper instead proposes a post-issue market capitalisation test. It would require the SME platform up to ₹1,000 crore and allow an SME choice above ₹1,000 crore through ₹4,000 crore.</p>"
             "<p>For example, 2 crore fully paid shares of ₹10 face value represent ₹20 crore of paid-up capital. At an illustrative price of ₹80 each, those shares represent ₹160 crore of market capitalisation. Neither figure tells you how many shares the company is selling.</p>"),
            ("/ Allotment", "Why do 200 and 500 both appear?",
             "<p>Regulation 268(1) in the cited text requires at least 200 allottees. Section 5.5.2 of the paper proposes 500. Keep the proposed figure separate when preparing the issue timetable.</p>")]
    else:
        raise ValueError(slug)
    heading = {CHECK:"How to use the checklist", PAPER:"How to check whether a proposal applies", COMPARE:"How to prepare for a listing discussion"}[slug]
    steps = STEPS[slug]
    sections.append(("/ Preparation", heading, "<ol>" + "".join(
        f"<li><strong>{a}.</strong> {b}</li>" for a,b in steps) + "</ol>"))
    sections.append(SOURCES)
    html = page(slug=slug, title=TITLES[slug], description=DESCS[slug],
                keywords="SME IPO, Main Board IPO, SEBI ICDR, NSE Emerge, BSE SME, operating profit, FCFE",
                hero_kicker="/ IPO planning &middot; Updated 17 December 2026",
                hero_title_html=title, hero_lead=lead, sections=sections, faqs=FAQS[slug],
                related=[(s+".html","IPO guide",label) for s,label in LABELS.items() if s != slug],
                educational=True, cta_headline="", cta_body="",
                howto={"name":heading, "description":DESCS[slug],
                       "steps":[{"name":a, "text":b} for a,b in steps]})
    html = html.replace("Prepared with AI assistance for general information.",
                        "Prepared with AI assistance in research and drafting. General information only.")
    if slug == CHECK:
        app = ld({"@context":"https://schema.org","@type":"WebApplication","name":TITLES[slug],
                  "url":f"{DOMAIN}/{slug}.html","applicationCategory":"BusinessApplication",
                  "operatingSystem":"Any","description":DESCS[slug]})
        html = html.replace("</head>",app+"\n</head>")
    write_page(slug, html, newline="\n")


if __name__ == "__main__":
    for entry in TITLES:
        build(entry)
