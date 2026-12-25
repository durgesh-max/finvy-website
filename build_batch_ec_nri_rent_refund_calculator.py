# -*- coding: utf-8 -*-
"""Batch EC (20 Nov 2026): NRI rental income TDS refund calculator - tenant TDS on gross rent (30% plus surcharge and
cess) vs tax on house-property income (rent less municipal taxes, 30% standard deduction, home-loan interest; new-regime
slabs FY 2025-26, no 87A for NRIs; house-property loss not set off under the new regime). Separate belated and revised return dates. Logic: tools/nri-rent-refund-logic.js
(node tools/nri-rent-refund-logic.test.js, 5 tests)."""
import re, json
from urllib.parse import quote
from build_lib import page, write_page, DOMAIN
import advisory_lib as A
from advisory_lib import ul, call_box

A.UPDATED = "Calculation period: April 2025 to March 2026."
UPDATED = A.UPDATED

LOGIC = open("tools/nri-rent-refund-logic.js", encoding="utf-8").read().replace(
    'if (typeof module !== "undefined") module.exports = { nriRentRefund: nriRentRefund, rentSlabTax: rentSlabTax };', "")
_lrs = open("lrs-tcs-calculator.html", encoding="utf-8").read()
CALC_CSS = re.sub(r"\.calc-hero[^\n]*\n", "", re.search(r"<style>(.*?)</style>", _lrs, re.S).group(1))
CALC_CSS += ("\n  .calc-embed .calc-main{padding:0;max-width:none}\n  .calc-embed .rtrace{margin:8px 0 0;padding-left:18px;font-size:13px;line-height:1.55}\n"
             "  .calc-embed .rtrace li{margin:0 0 6px}\n  .calc-embed .result-card .rtrace strong,.calc-embed .result-card .rtrace b{color:#fff}\n")


def fld(fid, label, hint, val):
    return (f'<div class="field"><label for="{fid}">{label} <span class="hint">{hint}</span></label>'
            f'<input id="{fid}" type="number" value="{val}" min="0" step="any" inputmode="decimal"/></div>')


INPUTS = (fld("rRent", "Annual rent received (INR)", "Gross rent before TDS for FY 2025-26. If the tenant paid you INR 34,400 and withheld INR 15,600 each month for 12 months, enter INR 6,00,000 (50,000 × 12).", "600000")
          + fld("rMuni", "Municipal / property tax paid (INR)", "Paid by you in the year.", "0")
          + fld("rInt", "Home-loan interest on this property (INR)", "0 if no loan.", "0")
          + fld("rOther", "Other Indian income (INR)", "NRO interest, gains at slab rates etc.; 0 if none.", "0"))
JS = LOGIC + r'''
(function(){
  function $(id){return document.getElementById(id);}
  function inr(n){ return "INR " + Math.round(n).toLocaleString("en-IN"); }
  function show(){
    var r=nriRentRefund({rent:$("rRent").value,municipal:$("rMuni").value,interest:$("rInt").value,other:$("rOther").value});
    var out=$("rOut"), list=$("rList");
    if(!r.ok){ out.textContent="Check inputs"; list.innerHTML=r.errors.map(function(e){return "<li>"+e+"</li>";}).join(""); return; }
    out.textContent=r.highIncome ? "Check surcharge before relying on this estimate" : r.refund > 0 ? inr(r.refund)+" estimated excess withholding" : "No excess withholding estimated";
    var items=["Assumed tenant TDS at 30% plus applicable surcharge and cess on gross rent: about <strong>"+inr(r.tds)+"</strong>.",
      "Taxable house-property income after municipal tax, the 30% standard deduction and loan interest: <strong>"+inr(r.houseProperty)+"</strong>.",
      "Tax on it at FY 2025-26 slab rates (new regime, no 87A rebate for NRIs): <strong>"+inr(r.tax)+"</strong>.",
      "For AY 2026-27, the ordinary belated deadline is 31 December 2026. Eligible revisions run to 31 March 2027 with a fee from January. Earlier completion of assessment closes either window."];
    if(r.highIncome) items.push("Total income is above INR 50 lakh, so surcharge may apply; get it computed on your figures.");
    items.push("Estimate only: new regime assumed; a house-property loss is not set off against other income under it.");
    list.innerHTML=items.map(function(e){return "<li>"+e+"</li>";}).join("");
  }
  ["rRent","rMuni","rInt","rOther"].forEach(function(id){$(id).addEventListener("input",show);$(id).addEventListener("change",show);});
  show();
})();'''
SLUG = "nri-rental-income-tds-refund-calculator-31-2-percent-vs-actual-tax-2026"
app = {"@context": "https://schema.org", "@type": "WebApplication", "name": "NRI Rental Income TDS Refund Calculator",
       "url": f"{DOMAIN}/{SLUG}.html", "applicationCategory": "FinanceApplication", "operatingSystem": "Any",
       "offers": {"@type": "Offer", "price": "0", "priceCurrency": "INR"},
       "description": "Compares tenant TDS on gross rent with tax on an NRI landlord's house-property income to estimate the refund.",
       "author": {"@type": "Person", "name": "CA Durgesh Chavda", "url": f"{DOMAIN}/durgesh.html"}}
CALC = (f"<style>{CALC_CSS}</style><script type=\"application/ld+json\">{json.dumps(app, separators=(',', ':'))}</script>"
        f'<div class="calc-embed"><div class="calc-main"><div class="calc-card"><h2>Your rental income</h2><p class="sub">Use FY 2025-26 figures from your tenant&rsquo;s TDS certificates.</p>{INPUTS}</div>'
        '<div class="result-card"><div class="rlabel">Estimate using assumed TDS</div><div class="rvalue red" id="rOut" role="status" aria-atomic="true" style="font-size:22px;line-height:1.3">-</div>'
        '<ul class="rtrace" id="rList"></ul><p><strong>What if the tenant did not deduct this much?</strong> The calculator does not use your actual TDS. If the tenant deducted nothing, this estimate does not create a tax credit. If Form 16A and Form 26AS disagree, ask the tenant to check the filing. See the <a href="https://www.incometax.gov.in/iec/foportal/help/all-topics/e-filing-services/tax-credit-mismatch">Income Tax Department guide to credit mismatches</a>.</p>'
        f'<p style="font-size:13px;margin:14px 0 0"><a href="nri-year-end-tax-checklist-before-31-december-2026-refund-belated-itr-fast-ds-residency.html">Check the filing dates &rarr;</a></p></div></div></div>'
        f"<script>{JS}\n</script>")
CONTACT = 'For an initial enquiry, describe the tax year and the mismatch in words. Leave out PAN, bank details and document scans. Confirm the recipient and a secure way to share records before sending anything.'

PAGES = [dict(
    slug=SLUG,
    title="NRI rental income TDS refund calculator | FY 2025-26",
    em="Compare withholding with estimated tax for FY 2025-26.",
    kicker="/ Calculator &middot; NRIs &middot; Rental income &middot; FY 2025–26",
    lead=("Use this estimate for rent from April 2025 through March 2026. Enter your share of the gross rent before withholding. The calculator estimates tenant TDS from the rent you enter. It does not read your tax records. Compare the estimate with Form 16A and Form 26AS before drawing conclusions. "
          "For AY 2026-27, the ordinary belated deadline is 31 December 2026. Eligible revisions run to 31 March 2027 with a fee from January. Earlier completion of assessment closes either window. Enter your figures to estimate the refund."),
    sections=[
        ("/ Calculator", "How much tax might the rent add?", CALC
         + '<p><strong>Before using the estimate</strong></p><p>Use the <a href="nri-property-management-india-from-abroad-power-of-attorney-rent-tds-itr-repatriation-2026.html#rent-sheet">monthly rent worksheet</a> to reconcile the amount withheld with the amount received. The calculator uses assumptions. It cannot confirm a refund or whether a lower deduction certificate will be issued.</p>'),
        ("/ How it works", "The rules behind the numbers.",
         ul("<strong>Tenant TDS:</strong> 30% plus surcharge and cess on rent paid to a non-resident, deducted from the gross rent.",
            "<strong>Your taxable income:</strong> this simplified model assumes rent equals annual value before municipal taxes. It subtracts municipal taxes paid by the owner, then 30% of the balance and eligible loan interest. Vacancy, deemed rent or losses can require a separate calculation.",
            "<strong>Slab tax:</strong> FY 2025-26 new-regime slabs with 4% cess; NRIs do not get the section 87A rebate; under the new regime a house-property loss cannot reduce other income.",
            "<strong>Treaty:</strong> check the immovable property and tax relief articles of the relevant treaty. This estimate excludes overseas tax and foreign credits.",
            "<strong>Lower deduction certificate:</strong> apply to the Income Tax Department so the tenant deducts at the certified rate.")
         + '<p><a href="contact.html#methods">Contact details</a> for questions about the calculation. Leave out PAN and bank details.</p><p>Related guides: <a href="nri-rental-income-india-tenant-tds-31-2-percent-tan-form-144-2026.html">Tenant reporting for rent from April 2026</a> &middot; <a href="nri-year-end-tax-checklist-before-31-december-2026-refund-belated-itr-fast-ds-residency.html">NRI year-end checklist</a> &middot; <a href="nri-nro-interest-tds-refund-calculator-treaty-rate-by-country-2026.html">NRO interest refund calculator</a> &middot; <a href="repatriate-money-from-india-to-abroad-nro-usd-1-million-15ca-15cb-2026.html">repatriating rent</a>.</p>'
         f'<p><strong>Sources:</strong> Income-tax Act provisions on income from house property (30% standard deduction, interest), TDS on payments to non-residents and FY 2025-26 slab rates; India&rsquo;s tax treaties (immovable property article). <em>{UPDATED}</em> Estimates only, not advice for your situation.</p>'),
    ],
    faqs=[("Can I use this for rent paid from April 2026?", "No. This estimate uses FY 2025-26 figures. For rent from April 2026, use the tenant guide for the new reporting forms and dates."),
          ("Why might my certificate show less than the estimate?", "The estimate applies an assumed rate to the gross rent entered. A lower deduction certificate, a part year or the wrong ownership share can change the comparison. Check the actual entries with the tenant."),
        ("What records explain a difference between rent and the bank credit?", "Compare the lease, tenant payment record, Form 16A and Form 26AS for FY 2025-26. List fees and repairs separately. If a manager collects rent, ask for the statement showing the amount transferred and any balance held."),
          ("Does this estimate confirm a refund?", 'No. Check all income, tax credits and payments for the year before relying on this estimate. A missing credit needs separate follow-up with the tenant.')],
    related=[("nri-rental-income-india-tenant-tds-31-2-percent-tan-form-144-2026.html", "Tenant reporting for rent from April 2026"),
             ("nri-nro-interest-tds-refund-calculator-treaty-rate-by-country-2026.html", "NRO interest refund calculator"),
             ("nri-year-end-tax-checklist-before-31-december-2026-refund-belated-itr-fast-ds-residency.html", "NRI year-end checklist")],
    cta_h="Rent from Indian property while living abroad?", cta_b=CONTACT,
    keywords="NRI rental income TDS refund calculator, TDS on rent paid to NRI 31.2 percent, NRI landlord tax India, NRI rent refund filing dates, lower deduction certificate rent NRI, house property income NRI 30 percent deduction",
    desc="Estimate the gap between tenant TDS and Indian tax on rental income for FY 2025-26. Check gross rent, municipal tax, loan interest and other income.",
    howto={"name": "How an NRI landlord claims back excess TDS on rent", "description": "Estimate, file and reduce future TDS.", "steps": [
        {"name": "Enter your figures", "text": "Rent, municipal tax, loan interest and other Indian income."},
        {"name": "Compare TDS with tax", "text": "See tenant TDS against tax on your actual income."},
        {"name": "Check filing status", "text": "For AY 2026-27, the ordinary belated deadline is 31 December 2026. Eligible revisions run to 31 March 2027 with a fee from January. Earlier completion of assessment closes either window."},
        {"name": "Get a lower deduction certificate", "text": "So tenants deduct less from the next payment."}]})]

for p in PAGES:
    html = page(slug=p["slug"], title=p["title"], description=p["desc"], keywords=p["keywords"], hero_kicker=p["kicker"],
                hero_title_html=f'NRI rental income TDS refund calculator <em>{p["em"]}</em>', hero_lead=p["lead"], sections=p["sections"], faqs=p["faqs"],
                related=[(h, "Related", t) for h, t in p["related"]], cta_headline=p["cta_h"], cta_body=p["cta_b"], howto=p["howto"], educational=True)
    write_page(p["slug"], html, newline="\n")
print("Batch EC complete")
