# -*- coding: utf-8 -*-
"""Batch BC (10 Nov 2026): demand-led pages.
1. FAST-DS payment: due date and interest calculator + how to pay (Form 2 -> ITNS 289 -> Form 3 -> Form 4).
   Facts: Finance Act 2026 s.135; e-Filing portal help on ITNS 289 (e-Pay Tax tile; post-login e-File > e-Pay Tax >
   Income Tax Act 1961 > New Payment > FAST-DS (ITNS 289)); one challan for the Form 2 amount; incorrect minor head payments
   cannot be corrected or refunded; Form 3 intimation with proof; Form 4 certificate.
2. Form 40 (formerly Form 10-EE): relief for income from foreign retirement accounts, section 158 Income-tax Act 2025,
   rule 74 Income-tax Rules 2026; official Form 40 FAQ: notified countries USA, UK, Canada and Australia at present;
   option cannot be revoked and applies to all later tax years; file electronically by the return due date.
   Up to FY 2025-26: section 89A / Form 10-EE (US, UK, Canada notified).
Calculator logic: tools/fastds-payment-logic.js (tests: node tools/fastds-payment-logic.test.js)."""
import json, re
from urllib.parse import quote
from build_lib import page, write_page
from fastds_corrections import FAQ, ORDER_HELP, ORDER_QUESTION

DOMAIN = "https://bharatquantumprospera.com"
UPDATED = "Last updated: 10 November 2026."


def wa(t):
    return "https://wa.me/917801887130?text=" + quote(t)


def ul(*x):
    return "<ul>" + "".join(f"<li>{i}</li>" for i in x) + "</ul>"


def ol(*x):
    return "<ol>" + "".join(f"<li>{i}</li>" for i in x) + "</ol>"


def table(head, rows):
    return ("<table><thead><tr>" + "".join(f"<th>{h}</th>" for h in head) + "</tr></thead><tbody>"
            + "".join("<tr>" + "".join(f"<td>{c}</td>" for c in r) + "</tr>" for r in rows) + "</tbody></table>")


def box(title, msg):
    return (f'<div style="border:1px solid var(--line);border-left:4px solid #C2312A;border-radius:10px;padding:16px 18px;margin:18px 0;background:var(--bg-soft)">'
            f'<p style="margin:0 0 8px;font-weight:600">{title}</p><p style="margin:0">Message CA Durgesh Chavda on '
            f'<a href="{wa(msg)}" target="_blank" rel="noopener"><strong>WhatsApp</strong></a> or email '
            f'<a href="mailto:info@bharatquantumprospera.com">info@bharatquantumprospera.com</a>.</p></div>')


CONTACT = ("WhatsApp +91 78018 87130 or email info@bharatquantumprospera.com with a short note of your situation. "
           "We reply the same working day with what is needed and a fixed-scope quote.")
PAGES = []

# ---------------------------------------------------------------- 1. FAST-DS payment calculator + steps
LOGIC = open("tools/fastds-payment-logic.js", encoding="utf-8").read().replace(
    'if (typeof module !== "undefined") module.exports = { fastdsPayment: fastdsPayment, endOfMonthAfter: endOfMonthAfter };', "")
_lrs = open("lrs-tcs-calculator.html", encoding="utf-8").read()
CALC_CSS = re.sub(r"\.calc-hero[^\n]*\n", "", re.search(r"<style>(.*?)</style>", _lrs, re.S).group(1))
CALC_CSS += ("\n  .calc-embed .calc-main{padding:0;max-width:none}\n  .calc-embed .rtrace{margin:8px 0 0;padding-left:18px;font-size:13px;line-height:1.55}\n"
             "  .calc-embed .rtrace li{margin:0 0 6px}\n  .calc-embed .result-card .rtrace strong,.calc-embed .result-card .rtrace b{color:#fff}\n")


def fld(fid, label, hint, kind):
    bounds = 'min="1" step="1" inputmode="numeric"' if kind == "number" else 'min="2026-08-16"'
    if fid == "pDecl":
        bounds += ' max="2026-12-31"'
    return (f'<div class="field"><label for="{fid}">{label} <span class="hint">{hint}</span></label>'
            f'<input id="{fid}" type="{kind}" autocomplete="off" {bounds}/></div>')


INPUTS = (fld("pDecl", "Form 1 declaration date", "Optional when both Form 2 dates are known.", "date")
          + fld("pIssue", "Form 2 issue date", "Date on the order.", "date")
          + fld("pOrder", "Form 2 receipt date", "When the order was received.", "date")
          + fld("pAmt", "Example unpaid amount (₹)", "Optional. Whole rupees for a single full payment.", "number")
          + fld("pPay", "Example payment date", "Optional. Use with the amount to estimate interest.", "date"))
JS = LOGIC + r'''
(function(){
  function $(id){return document.getElementById(id);}
  function fmt(s){return new Date(s+"T00:00:00Z").toLocaleDateString("en-IN",{day:"numeric",month:"short",year:"numeric",timeZone:"UTC"});}
  function inr(n){return "₹"+n.toLocaleString("en-IN");}
  function show(){
    var out=$("pOut"), list=$("pList");
    list.textContent="";
    function note(text){var item=document.createElement("li");item.textContent=text;list.appendChild(item);}
    var r=fastdsPayment({declarationDate:$("pDecl").value,issueDate:$("pIssue").value,orderDate:$("pOrder").value,
                         amount:$("pAmt").value,paymentDate:$("pPay").value});
    if(!r.ok){out.textContent="Check the dates and amount";r.errors.forEach(note);return;}
    if(r.orderBy) note("Form 2 communication expected by "+fmt(r.orderBy)+".");
    if(r.status==="awaiting dates"){
      out.textContent="Both Form 2 dates needed";
      note("The declaration alone cannot establish a payment date.");return;
    }
    if(r.status==="different months"){
      out.textContent="Check the two months";
      note("The issue and receipt months differ. Check the order and portal with the Department before relying on a deadline. No payment date or interest is estimated.");return;
    }
    out.textContent="Initial deadline · "+fmt(r.dueDate);
    note("Outer limit for payment and Form 3 · "+fmt(r.extendedDate)+". File promptly after full payment.");
    if(r.status==="after the extended period"){
      out.textContent="Outside the extended period";note("The example payment falls after the outer limit. No total is shown. Obtain a review of the order.");return;
    }
    if(r.status) note("Estimated interest for "+r.months+" month(s) · "+inr(r.interest)+". Estimated total · "+inr(r.total)+".");
    else note("Add both an example amount and payment date to estimate interest.");
  }
  ["pDecl","pIssue","pOrder","pAmt","pPay"].forEach(function(id){$(id).addEventListener("input",show);$(id).addEventListener("change",show);});
})();'''
PAY_SLUG = "fast-ds-payment-due-date-interest-calculator-itns-289-form-3-form-4"
app = {"@context": "https://schema.org", "@type": "WebApplication", "name": "FAST-DS payment date and interest calculator",
       "url": f"{DOMAIN}/{PAY_SLUG}.html", "applicationCategory": "FinanceApplication", "operatingSystem": "Any",
       "description": "Estimates dates for matching Form 2 issue and receipt months and interest on a single full payment.",
       "author": {"@type": "Organization", "name": "Bharat Quantum Prospera", "url": DOMAIN}}
CALC_CSS += """
  .calc-embed .calc-main{grid-template-columns:repeat(2,minmax(0,1fr));gap:16px}
  .calc-embed .calc-card,.calc-embed .result-card{min-width:0;overflow-wrap:anywhere;padding:20px}
  .calc-embed .field input{min-width:0;max-width:100%;font-size:16px}
  .calc-embed .result-card .rtrace{color:white}
  @media(max-width:960px){.calc-embed .calc-main{grid-template-columns:minmax(0,1fr)}}
"""
CALC = (f'<style>{CALC_CSS}</style><script type="application/ld+json">{json.dumps(app, separators=(",", ":"))}</script>'
        '<p>Enter Form 1 alone to check when the order is expected. For payment dates, enter both Form 2 dates. '
        'The estimate assumes one payment of the entire unpaid amount. It cannot reconcile instalments, earlier payments or revised orders. '
        'Use example values only. This tool does not submit forms or make payments.</p>'
        f'<div class="calc-embed" data-clarity-mask="true"><div class="calc-main"><div class="calc-card">{INPUTS}</div>'
        '<div class="result-card" role="status" aria-live="polite" aria-atomic="true"><div class="rlabel">Illustration</div>'
        '<div class="rvalue red" id="pOut" style="font-size:22px;line-height:1.3">Enter dates to begin</div>'
        '<ul class="rtrace" id="pList"></ul><noscript>Enable JavaScript for estimates or use the examples above.</noscript></div></div></div>'
        f"<script>{JS}\n</script>")

PAGES.append(dict(
    slug=PAY_SLUG,
    title="FAST-DS Payment Dates | ITNS 289, Form 3 and Form 4",
    em="What happens after Form 1?",
    kicker="/ FAST-DS 2026 &middot; Payment and verification &middot; Updated 20 December 2026",
    lead=("31 December 2026 is the Form 1 declaration deadline. Payment follows the Form 2 order. "
          "After paying in full, including any interest, submit and e-verify Form 3 with proof. "
          "The portal accepts Form 3 only once per PAN. Keep the acknowledgement and the subsequent Form 4 order."),
    sections=[
        ("/ Payment timetable", "Which date starts the clock?",
         '<p>After electronic verification, the Department has one month from the end of the declaration month to communicate Form 2. '
         'For a December 2026 declaration, that is 31 January 2027. The payment clock depends on the order.</p>'
         '<p><strong>Record both issue and receipt.</strong> Section 135(2) counts two months from the end of the month of receipt. '
         'A further two months are available with simple interest of 1% for each month or part of a month on the unpaid amount. '
         'Section 135(4) also requires payment intimation within the extended period.</p>'
         '<p><strong>If the months differ, check before relying on a later date.</strong> CBDT FAQ 41 uses receipt for the initial period. '
         'FAQ 44 uses the order month for the outer limit, and the Form 3 manual’s table uses issue. '
         'Keep the order, delivery evidence and portal dates. Seek clarification from the Department before the earlier potential deadline.</p>'
         + ul("<strong>Form 2 issued and received in December 2026.</strong> Initial deadline 28 February 2027. Outer limit 30 April 2027.",
              "<strong>Form 2 issued and received in January 2027.</strong> Initial deadline 31 March 2027. Outer limit 31 May 2027.",
              "<strong>Interest example.</strong> If ₹1,00,000 remains unpaid at 31 March and is settled on 1 April, one part-month adds ₹1,000 of interest.")),
        ("/ Form 2 discrepancy", "What if the order differs from my calculation?",
         ORDER_HELP + f'<p>If the error was in the declaration itself, check the <a href="{FAQ}.html">Form 1 correction rules</a>. An accepted Form 2 prevents filing a replacement declaration.</p>'),
        ("/ Calculator", "Payment dates and interest estimate", CALC),
        ("/ ITNS 289", "Check the challan before payment",
         ol("Match the Form 2 amount to the declaration and check whether interest applies.",
            "In the e-Filing portal, go to e-File → e-Pay Tax → Income Tax Act 1961 → New Payment. Select the foreign assets disclosure scheme tile for ITNS 289.",
            "Check the PAN, major and minor heads, amount and prefilled AY 2026–27. The portal warns that a payment under the wrong minor head cannot be corrected or refunded.",
            "Keep each receipt with the bank BSR code, deposit date, challan serial number and amount. For multiple payments, reconcile each payment and the month-by-month unpaid balance.")),
        ("/ Forms 3 and 4", "What remains after payment?",
         '<p><strong>Paid ITNS 289 but the challan is missing from Form 3?</strong> Do not pay again for the same transaction. Wait 30 minutes and check Part C again. If the receipt still does not appear, contact e-Filing Customer Support. Keep the payment receipt handy. The <a href="https://www.incometax.gov.in/iec/foportal/newdownloads/form3-um">Form 3 manual (Step 7)</a> warns that payments are non-refundable.</p><p>Before submitting, match every receipt to Part C. The total should equal the amount in Form 2, row 2(ii), plus the interest in Form 3, Part B, row 3. Resolve any difference before filing.</p><p><strong>Form 3.</strong> Under e-File → Income Tax Forms → File Income Tax Forms, choose Forms as per other Acts and find Form 3 of FADS 2026. '
         'Reconcile the order, all challans and interest before filing. The portal does not allow revision or withdrawal. '
         'Submit the proof and e-verify promptly after full payment, within the permitted period. Save the acknowledgement.</p>'
         '<p><strong>Form 4.</strong> If the payment intimation matches the order, the Department communicates the certification of validity and payment '
         'within one month from the end of the month it receives the intimation. Retain all four forms and receipts. '
         'Check the scope of relief for the declared items and review ordinary return obligations separately.</p>'
         '<p>See <a href="fast-ds-vs-revised-return-vs-updated-return-itr-u.html">return options after the Form 1 deadline</a> and '
         '<a href="nri-nre-nro-conversion-returning-india-2026.html">banking changes on returning to India</a>.</p>'),
        ("/ Official references", "Rules and portal instructions",
         ul('<a href="https://egazette.gov.in/WriteReadData/2026/271439.pdf#page=74">Finance Act 2026, section 135(1)–(5)</a>',
            '<a href="https://egazette.gov.in/WriteReadData/2026/275490.pdf#page=34">Notification 114/2026, Rules 6–8</a>',
            '<a href="https://www.incometaxindia.gov.in/documents/d/guest/fast-ds-faqs">CBDT FAQs 40–46</a>',
            '<a href="https://www.incometax.gov.in/iec/foportal/newdownloads/foreign%2520assets%2520of%2520small%2520taxpayers-faqs">ITNS 289 FAQs 3, 5, 6 and 12–14</a>',
            '<a href="https://www.incometax.gov.in/iec/foportal/newdownloads/form3-um">Form 3 manual, sections 1.2, 1.3 and 3</a>')),
    ],
    faqs=[("Is 31 December 2026 the FAST-DS payment deadline?", "It is the Form 1 deadline. Payment depends on Form 2. Check both the issue and receipt dates."),
          ORDER_QUESTION,
          ("Can I file Form 3 before making the final payment?", "Wait until the full liability and applicable interest are paid. The portal accepts one Form 3 per PAN and does not allow revision or withdrawal."),
          ("Does paying ITNS 289 finish the process?", "No. Submit proof in Form 3, e-verify it and retain the acknowledgement. Check for Form 4 after the Department verifies the payment."),
          ("What if Form 2 was issued in December and received in January?", "Keep evidence of both dates and resolve the timing with the Department before relying on the later month. The calculator withholds an estimate when the months differ.")],
    related=[("fast-ds-2026-calculator-foreign-asset-disclosure-cost.html", "FAST-DS cost calculator"),
             ("fast-ds-2026-eligibility-checker.html", "Eligibility checklist"),
             ("fast-ds-2026-filing-help-chartered-accountant.html", "Declaration process"),
             ("fast-ds-what-happens-if-i-do-not-declare-black-money-act.html", "If you do not declare")],
    cta_h="", cta_b="",
    keywords="FAST-DS payment dates, ITNS 289, Form 2, FADS Form 3, Form 4, FAST-DS interest calculator",
    desc="Check FAST-DS payment dates after Form 2, estimate interest, verify ITNS 289 challans and see why Form 3 must wait until full payment.",
    howto={"name": "FAST-DS steps after Form 1", "description": "Check the order, payment proof and certification.", "steps": [
        {"name": "Check Form 2", "text": "Record issue and receipt dates and check the amount."},
        {"name": "Check ITNS 289", "text": "Verify payment heads, amount and applicable interest. Retain the challans."},
        {"name": "File Form 3", "text": "Reconcile all payments and interest, submit proof and e-verify within the permitted period."},
        {"name": "Keep Form 4", "text": "Save the certification order with the declaration and payment records."}]}))

# ---------------------------------------------------------------- 2. Form 40
F40_SLUG = "form-40-foreign-retirement-account-401k-ira-uk-pension-rrsp-super-defer-tax-india"
PAGES.append(dict(
    slug=F40_SLUG,
    title="Is a 401(k) Taxable in India? Form 40 (Formerly 10-EE) to Defer Tax on 401(k), IRA, UK Pension, RRSP or Super After Moving Back",
    em="section 158 of the Income-tax Act, 2025.",
    kicker="/ Returning NRIs &middot; Foreign retirement accounts &middot; Updated 2026-11-10",
    lead=("When you become resident in India, growth inside a foreign retirement account can be taxable in India every year, even though the US, UK, Canada or Australia taxes it only when you withdraw. "
          "The relief lets you align the two: income from the account is taxed in India when it is taxed abroad on withdrawal. From tax year 2026-27 it sits in section 158 of the Income-tax Act, 2025 and rule 74 of the Income-tax Rules, 2026, and you claim it by filing Form 40 electronically by the return due date. "
          "Up to FY 2025-26 the same relief was section 89A, claimed in Form 10-EE. The official Form 40 FAQ lists the USA, the UK, Canada and Australia as notified countries at present."),
    sections=[
        ("/ At a glance", "Old and new.",
         table(["", "Up to FY 2025-26", "From tax year 2026-27"], [
             ["Law", "Section 89A, Income-tax Act, 1961; rule 21AAA", "Section 158, Income-tax Act, 2025; rule 74, Income-tax Rules, 2026"],
             ["Form", "Form 10-EE", "Form 40"],
             ["Notified countries", "USA, UK, Canada", "USA, UK, Canada and Australia (per the official Form 40 FAQ, at present)"],
             ["When to file", "By the due date of the return", "Electronically by the due date of the return"],
             ["Can you withdraw the option?", "No, it continues for later years", "No; once exercised it applies to that year and all later years"]])
         + box("Moved back with a 401(k), IRA, pension, RRSP or super?", "Hi Durgesh, I moved back to India and have a foreign retirement account. Should I file Form 40?")),
        ("/ Who it helps", "Typical cases.",
         ul("Returning from the US with a <strong>401(k) or IRA</strong> that keeps growing while you live in India.",
            "Returning from the UK with a <strong>workplace pension or SIPP</strong>.",
            "Returning from Canada with an <strong>RRSP</strong>.",
            "Returning from Australia with <strong>superannuation</strong>: now listed as notified in the Form 40 FAQ, which matters because super was outside the old section 89A list.")
         + "<p>The relief is about <em>when</em> income is taxed, not whether. You still report the account every year in Schedule FA, and withdrawals are taxed in India in the year they are taxed abroad, with credit for foreign tax under the treaty.</p>"),
        ("/ Before you file", "Check these first.",
         ol("Your residential status for the year: in RNOR years foreign income is generally not taxed in India, so the relief may not be needed yet.",
            "That the account was opened while you were resident in the notified country.",
            "Every retirement account you hold in that country: the option covers all of them and cannot be revoked later.",
            "That the return due date has not passed: miss it and the relief is lost for that year.",
            "Whether earlier years were reported. If the account was never in Schedule FA, look at FAST-DS (Form 1 due by 31 December 2026).")
         + f'<p>Related: <a href="fast-ds-rsu-espp-us-shares-401k-which-category.html">FAST-DS for RSUs and 401(k)</a> &middot; <a href="fast-ds-uk-pension-isa-canada-rrsp-australia-super-schedule-fa.html">FAST-DS for UK pensions, RRSP and super</a> &middot; <a href="h1b-holders-returning-to-india-tax-rnor-401k-2026.html">H-1B holders returning to India</a> &middot; <a href="residential-status-calculator-india-nri-rnor-section-6.html">residential status calculator</a>.</p>'
         f'<p><strong>Sources:</strong> Income-tax Act, 2025, section 158; Income-tax Rules, 2026, rule 74 and Form 40; Income Tax Department FAQs on Form 40; Income-tax Act, 1961, section 89A and rule 21AAA (Form 10-EE). <em>{UPDATED}</em> General information, not advice for your situation.</p>'),
    ],
    faqs=[("What is Form 40 in the Income-tax Rules, 2026?", "The form to opt for relief on income from a retirement account in a notified country, under section 158 of the Income-tax Act, 2025 and rule 74. It replaces Form 10-EE, which was used under section 89A."),
          ("Is Form 10-EE still used?", "For income up to FY 2025-26 under the Income-tax Act, 1961, yes. From tax year 2026-27 the relief is claimed in Form 40."),
          ("Which countries are notified for the foreign retirement account relief?", "The official Form 40 FAQ lists the USA, the UK, Canada and Australia at present. Under the old section 89A, the notified countries were the USA, the UK and Canada."),
          ("When must Form 40 be filed?", "Electronically by the due date for filing the income-tax return for the year. Missing it means losing the relief for that year."),
          ("Can I withdraw the Form 40 option later?", "No. Once exercised it cannot be revoked for that tax year and applies to all subsequent tax years."),
          ("Does Form 40 mean my 401(k) is tax-free in India?", "No. It defers Indian tax so that income is taxed when it is taxed abroad on withdrawal. You still report the account in Schedule FA every year."),
        ("Is a 401(k) taxable in India?", "It depends on your residential status. While you are a non-resident or RNOR, income earned inside a US 401(k) is foreign income and is not taxed in India. Once you become resident and ordinarily resident, the yearly income inside the account can be taxed in India as it accrues, even though the US taxes it only on withdrawal. To avoid that mismatch, file Form 40 under section 158 of the Income-tax Act, 2025 (Form 10-EE under section 89A earlier), so the income is taxed in India in the year it is taxed in the US, usually on withdrawal, with credit for US tax under the India-US treaty. Either way, report the account in Schedule FA every year."),
          ("Can BQP file Form 40 and my return?", "Yes. " + CONTACT)],
    related=[("fast-ds-rsu-espp-us-shares-401k-which-category.html", "FAST-DS for RSUs and 401(k)"), ("h1b-holders-returning-to-india-tax-rnor-401k-2026.html", "H-1B holders returning to India"),
             ("residential-status-calculator-india-nri-rnor-section-6.html", "Residential status calculator")],
    cta_h="Back in India with a foreign pension?", cta_b=CONTACT,
    keywords="Form 40 income tax, Form 10-EE replaced, section 158 Income-tax Act 2025, section 89A foreign retirement account, 401k tax India returning NRI, IRA tax India, UK pension tax India, RRSP tax India, Australian super tax India, defer tax foreign retirement account India",
    desc="Form 40 (formerly Form 10-EE): how returning NRIs defer Indian tax on a 401(k), IRA, UK pension, RRSP or Australian super under section 158 of the Income-tax Act, 2025. Notified countries, due date, and why the option is permanent.",
    howto={"name": "How to claim relief on a foreign retirement account with Form 40", "description": "Steps for a resident in India with a retirement account in the USA, UK, Canada or Australia.", "steps": [
        {"name": "Confirm residential status", "text": "Check whether you are resident and ordinarily resident for the tax year; in RNOR years the relief may not be needed."},
        {"name": "List all accounts in the country", "text": "The option covers every retirement account you hold in that notified country."},
        {"name": "File Form 40", "text": "File Form 40 electronically on the e-Filing portal by the due date of the return."},
        {"name": "Report in your return", "text": "Report the accounts in Schedule FA and tax withdrawals in the year they are taxed abroad."}]}))

for p in PAGES:
    is_payment = p["slug"] == PAY_SLUG
    html = page(slug=p["slug"], title=p["title"], description=p["desc"], keywords=p["keywords"], hero_kicker=p["kicker"],
                hero_title_html=('FAST-DS payment <br/><em>What happens after Form 1?</em>' if is_payment else f'{p["title"]}, <em>{p["em"]}</em>'), hero_lead=p["lead"], sections=p["sections"], faqs=p["faqs"],
                related=[(h, "Related", t) for h, t in p["related"]], cta_headline=p["cta_h"], cta_body=p["cta_b"], howto=p["howto"], educational=is_payment)
    if is_payment:
        html = html.replace("Prepared with AI assistance for general information.", "Prepared with AI assistance in research and drafting. General information only.")
        html = html.replace('href="insights.html" class="back"', 'href="all-guides.html" class="back"')
        # Preserve the supplementary FAQ link without duplicating promotional callouts.
        note = ('<!-- fastdssupp --><!-- fastdsnews --><section class="section"><div class="card">'
                '<h2 class="card-h2">Supplementary FAQs</h2><p class="card-body"><a href="fast-ds-2026-supplementary-faqs-november-2026-20-lakh-bank-account-joint-accounts-one-fee-returning-nri.html">'
                'November clarifications on joint accounts, balances and the scheme fee</a></p></div></section>')
        html = html.replace("</main>", note + "\n</main>")
        write_page(p["slug"], html, newline="\n")
    else:
        write_page(p["slug"], html)
print("Batch BC complete:", len(PAGES), "pages")
