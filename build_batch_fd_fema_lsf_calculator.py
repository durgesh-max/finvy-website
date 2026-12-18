"""Build the single-return FEMA fee example with the tested client-side logic."""
from pathlib import Path
from build_lib import DOMAIN, ld, page, write_page

SLUG = "fema-late-submission-fee-calculator-fc-gpr-fc-trs-form-di-fla-apr-lsf-rbi-2026"
TITLE = "FEMA late submission fee calculator | APR, FC-GPR and ECB"
DESC = "Estimate the RBI late fee for one FEMA return. Compare a late APR with FC-GPR and ECB 2, check the three-year window and see what happens if fee advice lapses."
APR = "form-odi-apr-annual-performance-report-india-2026.html"
LINKS = [
    (APR, "Which accounts to use for Form APR"),
    ("form-fc-gpr-filing-checklist-india-2026.html", "FC-GPR issue dates"),
    ("form-fc-trs-filing-checklist-india-2026.html", "FC-TRS transfer and payment dates"),
    ("fla-return-foreign-liabilities-assets-rbi-india.html", "Annual FLA return"),
    ("downstream-investment-india-foreign-owned-company-fema-form-di-funding-rules-2026.html", "Downstream investment and Form DI"),
    ("fema-health-check-foreign-owned-indian-company-fc-gpr-fla-compounding-2026.html", "Foreign investment records"),
    ("fema-compounding-foreign-subsidiary-india.html", "Compounding and other compliance issues"),
    ("fema-consultant-india-fdi-odi-nri-rbi-filings-compounding-mumbai-delhi-bangalore-pune-hyderabad-chennai-2026.html", "FEMA reporting overview"),
]
STEPS = [
    ("Confirm the deadline", "Match the return to its reporting period and event. Check the original due date, any applicable extension and the date of complete submission with the authorised dealer bank."),
    ("Keep each return separate", "Save the filed return, bank acknowledgement, transaction records, amount calculation and any RBI advice together. Record missing documents and outstanding corrections."),
    ("Check the advice date", "The general payment window is 30 days from issue of the fee advice. If it lapses, the date the new application is received becomes the reference date for recalculation."),
]
FAQS = [
    ("What if an APR due on 31 December 2026 is filed in January 2027?", "For one eligible delayed Annual Performance Report, the standard late submission fee is ₹7,500. Confirm the foreign entity’s financial year and whether the report was complete."),
    ("What amount goes into the ECB 2 calculation?", "Compare the gross inflow with the gross outflow for that return, including interest and other charges. Use the larger amount. Do not net the two figures."),
    ("Does one loan registration number mean one fixed fee?", "Under the change effective 1 April 2026, each delayed ECB 2 return has its own fixed component, even for the same loan registration number."),
    ("Can I assume compounding applies after three years?", "No. The ordinary late fee window generally ends after three years from the due date. Compounding is a separate voluntary process subject to eligibility. Review the outstanding filing and any other contravention separately."),
]


def calculator():
    logic = Path(__file__).with_name("tools").joinpath("fema-lsf-logic.js").read_text()
    return """<style>
#lsf{display:grid;grid-template-columns:repeat(auto-fit,minmax(min(100%,280px),1fr));align-items:start;gap:1.3rem}
#lsf label{display:block;margin-bottom:1rem;line-height:1.5}
#lsf input,#lsf select,#lsf button{display:block;width:100%;max-width:100%;min-height:48px;padding:10px 7px;border:1px solid #837c70;border-radius:6px;box-sizing:border-box;font:16px system-ui;background:white;color:#241f19}
#lsf button{background:#244638;color:white;cursor:pointer}
#lsf aside{background:#f6f2e9;padding:1rem;border-radius:8px;overflow-wrap:anywhere;font-variant-numeric:tabular-nums}
#lsf h3{font-size:1.3rem;color:#234738;line-height:1.35;margin:0 0 .8rem}
#lsf [hidden]{display:none}
</style>
<p>Use sample dates and whole rupees. The calculation runs in this browser. No name, bank details or loan number are needed.</p>
<div id="lsf" data-clarity-mask="true"><div>
<label>Return<select id="lForm"></select></label>
<label id="single" hidden>Amount involved (₹)<input type="number" id="lAmount" inputmode="numeric" min="1" max="9999999999999" value="10000000"></label>
<div id="gross" hidden>
<label>Gross inflow (₹)<input type="number" id="inflow" min="0" max="9999999999999" inputmode="numeric" value="10000000"></label>
<label>Gross outflow including interest and charges (₹)<input type="number" id="outflow" min="0" max="9999999999999" inputmode="numeric" value="8000000"></label>
<p>Use zero for a side with no movement. This example covers one ECB 2 return.</p></div>
<label>Reporting due date<input id="lDue" type="date" value="2026-12-31"></label>
<label>Example submission date<input id="lFiled" type="date" value="2027-01-05"></label>
<button type="button" id="lsf-reset">Reset to the APR example</button></div>
<aside aria-live="polite" aria-atomic="true"><h3 id="lOut">Fee illustration</h3><div id="lList"></div>
<p>Confirm the applicable procedure and amount with the designated bank. This tool cannot establish eligibility or submit a return.</p></aside>
</div><noscript>Enable JavaScript to change the example, or read the worked calculations below.</noscript>
<script>""" + logic + """
(function(){
  const root = document.getElementById("lsf");
  const by = id => root.querySelector("#" + id);
  const money = n => "₹" + n.toLocaleString("en-IN", {maximumFractionDigits: 2});
  const select = by("lForm");
  for (const [key,form] of Object.entries(LSF_FORMS)) {
    select.add(new Option(form.name, key));
  }
  function display(title, lines) {
    by("lOut").textContent = title;
    by("lList").replaceChildren(...lines.map(line => {
      const p = document.createElement("p");
      p.textContent = line;
      return p;
    }));
  }
  function show() {
    const form = select.value;
    by("single").hidden = !LSF_FORMS[form].flow || form === "ecb2";
    by("gross").hidden = form !== "ecb2";
    const r = femaLsf({form, amount:by("lAmount").value, inflow:by("inflow").value,
      outflow:by("outflow").value, due:by("lDue").value, filed:by("lFiled").value});
    if (!r.ok) return display("Check the example", r.errors);
    if (!r.late) return display("No delay on these dates", ["The example submission is on or before the due date."]);
    if (!r.available) return display("Outside the usual three-year window", [
      "No fee estimated. Record the missing filing and ask the bank about the applicable process. Compounding requires a separate eligibility review."]);
    const lines = [r.months + (r.months === 1 ? " month" : " months") + " of delay after rounding."];
    if (r.flow) {
      if (form === "ecb2") lines.push("Larger gross flow for this return is " + money(r.amount) + ".");
      lines.push("₹7,500 + 0.025% × " + money(r.amount) + " × " + r.n.toFixed(2) + " years.");
      if (r.checkRounding) return display("Check the small-amount limit", lines.concat(
        "Rounding to a full ₹100 would exceed the amount involved. Confirm the final figure with the bank."));
      lines.push(r.capped ? "The amount limit applies." : "The result is rounded up to a multiple of ₹100.");
    } else {
      lines.push("One flat fee for this delayed return. The amount invested does not enter this calculation.");
    }
    display("Illustrative fee " + money(r.fee), lines);
  }
  function reset(){
    for (const el of root.querySelectorAll("input")) el.value = el.defaultValue;
    select.value = "apr";
    show();
  }
  root.addEventListener("input", show);
  root.addEventListener("change", show);
  by("lsf-reset").addEventListener("click", reset);
  reset();
})();
</script>"""


def build():
    task = "How to check a delayed FEMA return"
    checklist = "".join(f"<li><strong>{name}.</strong> {body}</li>" for name,body in STEPS)
    sections = [
        ("/ One return", "Estimate the late submission fee", calculator()),
        ("/ Examples", "How does a late APR differ from a late FC-GPR?",
         f'<p><strong>APR.</strong> A foreign entity with a 31 December 2025 year-end normally has a reporting deadline of 31 December 2026. If an eligible <a href="{APR}">Annual Performance Report</a> is submitted on 5 January 2027, the example fee for this return is ₹7,500. Check any restrictions on further commitments or transfers while reporting is overdue under <a href="https://www.rbi.org.in/Scripts/BS_FemaNotifications.aspx?Id=12380">Overseas Investment Regulations 10–12</a>.</p>'
         '<p><strong>FC-GPR.</strong> Assume ₹1 crore, a due date of 10 June 2026 and submission on 5 November 2026. Count five months including the part month. Five divided by twelve gives 0.42 years when rounded to two decimals. The variable amount is ₹1,050. Adding ₹7,500 gives ₹8,550, which rounds up to ₹8,600.</p>'
         '<p><a href="https://www.rbi.org.in/Scripts/NotificationUser.aspx?Id=12393">RBI Circular 16, fee table and notes (a)–(g)</a> sets out the formula, the limit of 100% of the amount involved, rounding and the usual three-year window. For overseas investment, see also <a href="https://rbi.org.in/scripts/BS_ViewMasDirections.aspx?id=12710">Master Direction, paragraphs 17–18</a>.</p>'),
        ("/ External commercial borrowing", "Which ECB return is late?",
         '<p>Under <a href="https://www.rbi.org.in/Scripts/NotificationUser.aspx?Id=13345&amp;Mode=0">RBI Circular 25, paragraphs 2–3</a>, effective 1 April 2026, Form ECB 1 and Revised Form ECB 1 use the flat fee. Calculate each delayed Form ECB 2 separately, including multiple returns for one loan registration number.</p>'
         '<p>For ECB 2, compare the gross inflow and gross outflow for that return, including interest and charges. If ₹1 crore came in and ₹80 lakh went out, use ₹1 crore. Check older cases that cross the rule change, nil returns and currency conversion with the bank.</p>'),
        ("/ Timing", task, f"<ol>{checklist}</ol>"),
        ("/ Older delays", "What happens after three years?",
         '<p>Keep the due date, earlier submission attempts, fee advice and bank correspondence. The calculator gives no figure outside the ordinary window. An overdue filing may still need attention and may expose the filer to enforcement action.</p>'
         '<p><a href="https://www.rbi.org.in/commonman/Upload/English/FAQs/PDFs/FAQFEMA1999011024F.pdf">RBI’s compounding FAQs</a> describe a voluntary application for an admitted contravention. <a href="https://www.rbi.org.in/Scripts/BS_ViewMasterDirections.aspx?id=12839">Section 4 of the compounding directions</a> lists exclusions. Seek individual review of the available procedure. Paying a reporting fee does not resolve a separate approval, pricing or transaction issue.</p>'),
    ]
    html = page(slug=SLUG, title=TITLE, description=DESC, keywords="FEMA late submission fee, APR, FLA, Form FC, FC-GPR, FC-TRS, ECB 1, ECB 2",
                hero_kicker="/ FEMA &middot; Updated 18 December 2026",
                hero_title_html="FEMA late submission <em>fee calculator</em>",
                hero_lead="The standard late fee for one eligible APR or FLA return is ₹7,500. For FC-GPR, FC-TRS and other transaction reports, the amount involved and length of delay also matter. Start with the January 2027 APR example or choose another return.",
                sections=sections, faqs=FAQS, related=[(url,"Related",name) for url,name in LINKS],
                educational=True, cta_headline="", cta_body="",
                howto={"name":task,"description":DESC,"steps":[{"name":a,"text":b} for a,b in STEPS]})
    html = html.replace('href="insights.html" class="back"', 'href="all-guides.html" class="back"')
    html = html.replace("Prepared with AI assistance for general information.",
                        "Prepared with AI assistance in research and drafting. General information only.")
    app = ld({"@context":"https://schema.org","@type":"WebApplication","name":TITLE,
              "url":f"{DOMAIN}/{SLUG}.html","applicationCategory":"FinanceApplication",
              "operatingSystem":"Any","description":DESC,"author":{"@type":"Organization","name":"Bharat Quantum Prospera"}})
    write_page(SLUG, html.replace("</head>",app+"\n</head>"), newline="\n")


if __name__ == "__main__":
    build()
