# -*- coding: utf-8 -*-
"""Batch AZ: FAST-DS 2026 cluster built from the Finance Act, 2026, Chapter IV (sections 130-144), as published on incometaxindia.gov.in.
Eligibility logic: tools/fastds-eligibility-logic.js (tests: node tools/fastds-eligibility-logic.test.js)."""
import json
import re
from urllib.parse import quote
from build_lib import page, write_page

DOMAIN = "https://bharatquantumprospera.com"
WA = "https://wa.me/917801887130?text=" + quote("Hi Durgesh, I need help with FAST-DS 2026. My situation: ")
CONTACT = ("WhatsApp +91 78018 87130 or email info@bharatquantumprospera.com with a short note of your foreign accounts or assets and the years you were resident. "
           "Fixed-scope quote within 48 hours.")
UPDATED = "Last updated: 4 November 2026."
DEADLINE = "Declarations close on 31 December 2026."
LAW = "https://wm.incometaxindia.gov.in/w/section-133-93"
SRC_LAW = f'<p><strong>Source:</strong> Finance Act, 2026, Chapter IV (sections 130 to 144), the Foreign Assets of Small Taxpayers Disclosure Scheme, 2026, as published by the <a href="{LAW}" rel="nofollow noopener" target="_blank">Income Tax Department</a>. Forms, valuation and payment mechanics are in the FAST-DS Rules. <em>{UPDATED}</em></p>'


def ul(*items):
    return "<ul>" + "".join(f"<li>{i}</li>" for i in items) + "</ul>"


def cta_box(text="Not sure which category applies to you?"):
    return (f'<div style="border:1px solid var(--line);border-radius:10px;padding:16px 18px;margin:18px 0;background:var(--bg-soft)">'
            f'<p style="margin:0 0 8px;font-weight:600">{text}</p>'
            f'<p style="margin:0">Send us your situation on <a href="{WA}" target="_blank" rel="noopener"><strong>WhatsApp</strong></a> or use the <a href="fast-ds-2026-eligibility-checker.html">FAST-DS eligibility checker</a>. {DEADLINE}</p></div>')


RELATED_ALL = [("fast-ds-2026-filing-help-chartered-accountant.html", "FAST-DS filing help"), ("fast-ds-2026-eligibility-checker.html", "FAST-DS eligibility checker"),
               ("fast-ds-2026-calculator-foreign-asset-disclosure-cost.html", "FAST-DS amount calculator")]

CATS = ("<table><thead><tr><th></th><th>Category 1</th><th>Category 2</th></tr></thead><tbody>"
        "<tr><td>What</td><td>Undisclosed asset located outside India (no satisfactory explanation of the source of investment), or undisclosed foreign income (chargeable to tax in India but not offered to tax)</td><td>Asset outside India bought (a) from foreign income earned while non-resident, or (b) from income already offered to tax in India, but not shown in the foreign-assets schedule of the return</td></tr>"
        "<tr><td>Amount payable</td><td>30% tax on the asset value as on 31 March 2026 and on the income, plus an equal amount: 60% in all</td><td>A fee of INR 1 lakh</td></tr>"
        "<tr><td>Limit</td><td>Aggregate of such assets and income up to INR 1 crore</td><td>Total value of foreign assets up to INR 5 crore</td></tr>"
        "<tr><td>Law</td><td>Section 133, Table, item 1</td><td>Section 133, Table, item 2</td></tr></tbody></table>")

TIMELINE = ul("<strong>Declaration (Form 1)</strong>: filed electronically on the e-filing portal by <strong>31 December 2026</strong> (sections 132 and 134).",
              "<strong>Order of amount payable</strong>: issued within one month from the end of the month in which you declare (section 135(1)).",
              "<strong>Payment</strong>: within two months from the end of the month in which you receive the order; or within a further two months with simple interest of 1% a month or part of a month (section 135(2) and (3)).",
              "<strong>Intimation of payment</strong>: within the extended period (section 135(4)).",
              "<strong>Certificate</strong>: an order certifying payment within one month from the end of the month of the intimation, conclusive as to the matters stated (section 135(5) and (6)).")

PAGES = []

# 1. Money page
PAGES.append(dict(
    slug="fast-ds-2026-filing-help-chartered-accountant",
    title="FAST-DS 2026 Filing Help From a Chartered Accountant: Category, Form 1 and Payment Before 31 December",
    em="declare foreign assets the right way, once.",
    kicker="/ FAST-DS 2026 &middot; Filing Help &middot; Updated 2026-11-04",
    lead=("FAST-DS 2026 lets eligible taxpayers declare foreign assets and income they left out of their Indian returns, pay either 60% (Category 1) or a flat INR 1 lakh (Category 2), and get immunity from tax, penalty and prosecution under the Black Money Act. Getting the category, residential status and valuation right matters: a declaration with a false material particular is invalid (section 134(3)) and nothing paid is refundable (section 138). "
          "Bharat Quantum Prospera, led by CA Durgesh Chavda, handles the whole process. " + DEADLINE),
    sections=[
        ("/ Who we help", "The situations we see most.",
         ul("Employees holding RSUs or ESPP shares of a foreign employer that were taxed through Indian payroll but never shown in the foreign-assets schedule.",
            "Returning NRIs with US 401(k)/IRA, UK pensions, foreign bank or brokerage accounts not reported after becoming resident and ordinarily resident.",
            "Students and professionals with old foreign bank accounts, deposits or crypto accounts left open after returning to India.",
            "Taxpayers who received the Income Tax Department's email about foreign assets in their AIS.",
            "Current NRIs who were resident when the foreign income arose or the asset was acquired (they are eligible under section 131(1)(a)(ii)).") + cta_box()),
        ("/ The two categories", "What you pay and when.", CATS),
        ("/ What we do", "End to end, fixed scope.",
         "<ol><li>Review your AIS (foreign assets information), past returns and residential status year by year.</li>"
         "<li>Classify each asset and income item: no action, revised or updated return, Category 1, or Category 2, and check the INR 1 crore and INR 5 crore limits and the exclusions in section 140.</li>"
         "<li>Value each asset as on 31 March 2026 in the prescribed manner.</li>"
         "<li>Prepare and file Form 1 on the e-filing portal and verify it electronically.</li>"
         "<li>Track the order of amount payable, arrange payment in time, file the payment intimation and obtain the certificate.</li></ol>"
         "<p><strong>What to send us</strong>: a list of foreign accounts and assets with opening dates, statements, the source of funds for each, your Indian returns for the relevant years, your AIS and the dates you lived abroad.</p>"),
        ("/ Timeline", "From declaration to certificate.", TIMELINE + SRC_LAW),
    ],
    faqs=[
        ("Can a chartered accountant file FAST-DS for me?", "Yes. We review your residential status and records, determine the category, value the assets, file Form 1, and manage payment and the final certificate. " + CONTACT),
        ("What is the last date for FAST-DS 2026?", "31 December 2026 for filing the declaration. Payment follows the order issued after the declaration."),
        ("Will the FAST-DS deadline be extended beyond 31 December 2026?", "No extension has been announced (checked 24 November 2026). The rules allow Form 1 to be filed only up to 31 December 2026, and the department's FAQs say no declaration can be filed after that date. Plan to file well before it: valuation and residence checks take time."),
        ("How much does FAST-DS cost in tax?", "Category 1: 60% of the value of undisclosed foreign assets (as on 31 March 2026) and undisclosed foreign income, if the total is INR 1 crore or less. Category 2: a fee of INR 1 lakh for assets bought from explained income but not reported in the foreign-assets schedule, if the asset value is INR 5 crore or less."),
        ("Is the amount paid under FAST-DS refundable?", "No. Section 138 of the scheme says no amount paid is refundable, so check the category before filing."),
        ("What immunity does FAST-DS give?", "A valid declaration with payment gives immunity from further tax, penalty and prosecution under the Black Money Act for the declared income or asset, for years up to 2025-26 (section 139)."),
    ],
    related=RELATED_ALL[1:] + [("fast-ds-2026-foreign-asset-disclosure-scheme-31-december-deadline.html", "FAST-DS 2026 guide")],
    cta_h="Declare before 31 December 2026", cta_b=CONTACT,
    keywords="FAST-DS filing help, FAST-DS chartered accountant, FAST-DS consultant, FAST-DS 2026 CA, foreign asset disclosure scheme help, FAST-DS Form 1 filing, FAST-DS category 1 category 2, declare foreign assets India 2026",
    desc="FAST-DS 2026 filing by a Chartered Accountant: residential status review, Category 1 (60%) or Category 2 (INR 1 lakh), valuation as on 31 March 2026, Form 1, payment and certificate. Declarations close 31 December 2026.",
    howto=None))

# 2. Eligibility checker (tool)
LOGIC = open("tools/fastds-eligibility-logic.js", encoding="utf-8").read().replace('if (typeof module !== "undefined") module.exports = { fastds: fastds };', "")
_lrs = open("lrs-tcs-calculator.html", encoding="utf-8").read()
CALC_CSS = re.sub(r"\.calc-hero[^\n]*\n", "", re.search(r"<style>(.*?)</style>", _lrs, re.S).group(1))
CALC_CSS += "\n  .calc-embed .calc-main{padding:0;max-width:none}\n  .calc-embed .rtrace{margin:14px 0 0;padding-left:18px;font-size:13px;line-height:1.55}\n  .calc-embed .rtrace li{margin:0 0 6px}\n  .calc-embed .result-card .rtrace strong,.calc-embed .result-card .rtrace b{color:#fff}\n"


def fld(fid, label, hint, opts=None, num=None):
    if opts:
        ctrl = f'<select id="{fid}">' + "".join(f'<option value="{v}">{t}</option>' for v, t in opts) + "</select>"
    else:
        ctrl = f'<input id="{fid}" type="number" min="0" step="1000" value="{num}" inputmode="numeric" />'
    return f'<div class="field" id="w_{fid}"><label for="{fid}">{label} <span class="hint">{hint}</span></label>{ctrl}</div>'


YN = [("no", "No"), ("yes", "Yes")]
INPUTS = (fld("fKind", "What are you checking?", "Check one asset or income item at a time; for Category 2 the INR 5 crore limit applies to the total of all your undisclosed foreign assets.", [("asset", "A foreign asset (bank account, shares, RSUs, 401(k), property, crypto)"), ("income", "Foreign income (interest, dividends, rent, salary) not shown in my return")])
          + fld("fResThen", "Were you resident in India when you acquired it / earned it?", "Resident under section 6 in that year.", [("yes", "Yes, resident"), ("no", "No, I was a non-resident (or RNOR)")])
          + fld("fResSince", "Have you been resident and ordinarily resident in India in any later year up to 2025-26?", "Only asked if you were non-resident at the time.", YN)
          + fld("fSource", "Where did the money to buy it come from?", "", [("taxedIndia", "Income already taxed in India (salary, RSU/ESPP taxed via payroll, savings)"), ("foreignWhileNR", "Foreign income earned while I was a non-resident"), ("mixed", "Partly taxed income and partly income never taxed in India"), ("untaxed", "Income never taxed in India / I cannot explain the source")])
          + fld("fSmall", "Is it a bank account, and did all your foreign bank accounts together stay at or below INR 20 lakh at all times in every year?", "New in the November 2026 FAQs: such accounts, if funded from taxed money, need no declaration.", YN)
          + fld("fFA", "Was it shown in the foreign-assets schedule (Schedule FA) of every return where required?", "Required in years you were resident and ordinarily resident.", YN)
          + fld("fInc", "Was all income from it (interest, dividends, gains) offered to tax in India in resident years?", "", [("yes", "Yes"), ("no", "No")])
          + fld("fVal", "Value in INR", "Asset: value as on 31 March 2026. Income: amount of the income.", num=2000000)
          + fld("fOther", "Other Category 1 items you are also declaring (INR)", "For the INR 1 crore aggregate limit. Leave 0 if none.", num=0)
          + fld("fPmla", "Any proceedings under the Prevention of Money-laundering Act on this income or asset?", "", YN)
          + fld("fBma", "Has a Black Money Act assessment already been completed for the year?", "", YN))
CHECK_JS = LOGIC + r'''
(function(){
  function $(id){return document.getElementById(id);}
  var LABEL={CAT1:"Category 1 (60%)",CAT2:"Category 2 (INR 1 lakh fee)",NOT_NEEDED:"No FAST-DS needed",INCOME_ONLY:"Declare the income only",NOT_ELIGIBLE:"Not eligible for FAST-DS",EXCLUDED:"Excluded from FAST-DS"};
  function show(){
    var kind=$("fKind").value, resThen=$("fResThen").value==="yes";
    $("w_fResSince").style.display=resThen?"none":""; ["w_fSource","w_fSmall","w_fFA"].forEach(function(w){$(w).style.display=kind==="asset"?"":"none";});
    var r=fastds({kind:kind,residentThen:resThen,residentSince:resThen||$("fResSince").value==="yes",source:$("fSource").value,smallBank:$("fSmall").value==="yes",reportedFA:$("fFA").value==="yes",incomeReported:$("fInc").value==="yes",
      value:Number($("fVal").value),otherCat1:Number($("fOther").value||0),pmla:$("fPmla").value==="yes",bmaDone:$("fBma").value==="yes"});
    if(!r.ok){$("fOut").textContent="Check inputs";$("fAmt").textContent="";$("fWhy").innerHTML=r.errors.map(function(e){return "<li>"+e+"</li>";}).join("");return;}
    $("fOut").textContent=LABEL[r.result];
    $("fAmt").textContent=r.amount?("Amount payable on this item: INR "+r.amount.toLocaleString("en-IN")):"";
    $("fWhy").innerHTML=r.why.map(function(t){return "<li>"+t+"</li>";}).join("");
  }
  ["fKind","fResThen","fResSince","fSource","fSmall","fFA","fInc","fVal","fOther","fPmla","fBma"].forEach(function(id){$(id).addEventListener("input",show);$(id).addEventListener("change",show);});
  // Prefill from a link (used by the FAST-DS self-check newsletter): ?kind=&then=&since=&src=&fa=&inc=&val=
  try {
    var q=new URLSearchParams(location.search), MAP={kind:"fKind",then:"fResThen",since:"fResSince",src:"fSource",fa:"fFA",inc:"fInc",val:"fVal"}, hit=false;
    Object.keys(MAP).forEach(function(k){ var v=q.get(k), el=$(MAP[k]); if(v===null||!el) return;
      if(el.tagName==="SELECT"){ if([].some.call(el.options,function(o){return o.value===v;})){ el.value=v; hit=true; } }
      else if(/^\d+(\.\d+)?$/.test(v)){ el.value=v; hit=true; } });
    if(hit){ var go=function(){ var c=document.querySelector(".calc-embed"); if(c){ window.scrollTo(0, c.getBoundingClientRect().top + window.pageYOffset - 80); } }; if(document.readyState==="complete") setTimeout(go,150); else window.addEventListener("load", function(){ setTimeout(go,150); }); }
  } catch(e) {}
  show();
})();'''
app = {"@context": "https://schema.org", "@type": "WebApplication", "name": "FAST-DS 2026 Eligibility Checker", "url": f"{DOMAIN}/fast-ds-2026-eligibility-checker.html",
       "applicationCategory": "FinanceApplication", "operatingSystem": "Any", "description": "Checks whether a foreign asset or income falls under Category 1, Category 2, or neither, under the Foreign Assets of Small Taxpayers Disclosure Scheme, 2026.",
       "offers": {"@type": "Offer", "price": "0", "priceCurrency": "INR"}, "author": {"@type": "Person", "name": "CA Durgesh Chavda", "url": f"{DOMAIN}/durgesh.html"},
       "publisher": {"@type": "AccountingService", "name": "Bharat Quantum Prospera", "url": DOMAIN}}
BLOCK = (f"<style>{CALC_CSS}</style>"
         f'<script type="application/ld+json">{json.dumps(app, separators=(",", ":"), ensure_ascii=False)}</script>'
         f'<div class="calc-embed"><div class="calc-main"><div class="calc-card"><h2>Your item</h2><p class="sub">Answer for one asset or income item.</p>{INPUTS}</div>'
         '<div class="result-card"><div class="rlabel">Result</div><div class="rvalue red" id="fOut" style="font-size:26px">-</div><div class="rhint" id="fAmt"></div>'
         '<p style="font-size:13px;margin:14px 0 0;font-weight:600">Why</p><ol class="rtrace" id="fWhy"></ol>'
         f'<p style="font-size:13px;margin:12px 0 0"><a href="{WA}" target="_blank" rel="noopener">Get this checked by a CA on WhatsApp &rarr;</a></p></div></div></div>'
         f"<script>{CHECK_JS}\n</script>")
PAGES.append(dict(
    slug="fast-ds-2026-eligibility-checker",
    title="FAST-DS 2026 Eligibility Checker: Category 1, Category 2 or Not Needed?",
    em="answer a few questions per asset.",
    kicker="/ Free Tool &middot; FAST-DS 2026 &middot; Updated 2026-11-04",
    lead="Check each foreign asset or income item against the scheme's own tests: whether you were resident when you acquired or earned it, where the money came from, whether it was shown in the foreign-assets schedule, and the INR 1 crore and INR 5 crore limits. The checker cites the section of the Finance Act, 2026 behind each answer. " + DEADLINE,
    sections=[("/ Checker", "Check an asset or income item.", BLOCK),
              ("/ How the checker decides", "The scheme's tests.",
               ul("<strong>Eligible person</strong> (section 131(1)(a)): resident in the year; or a non-resident/RNOR who was resident in the year the income arose or the asset was acquired.",
                  "<strong>Undisclosed foreign asset</strong> (section 131(1)(j)): an asset outside India whose source of investment you cannot satisfactorily explain. Category 1.",
                  "<strong>Undisclosed foreign income</strong> (section 131(1)(k)): foreign-source income chargeable to tax in India but not offered to tax. Category 1.",
                  "<strong>Category 2</strong> (section 133, item 2): asset bought from foreign income while non-resident, or from income taxed in India, not shown in the foreign-assets schedule.",
                  "<strong>Exclusions</strong> (section 140): proceeds of crime with PMLA proceedings initiated or pending; years where a Black Money Act assessment is completed.") + SRC_LAW)],
    faqs=[("How do I know if I am eligible for FAST-DS?", "You are eligible if you were resident in India in the year, or are now non-resident but were resident when the foreign income arose or the asset was acquired, and the item is an undisclosed foreign asset or income (Category 1, total up to INR 1 crore) or an asset bought from explained income but missing from the foreign-assets schedule (Category 2, up to INR 5 crore)."),
          ("Can an NRI use FAST-DS?", "Yes, if he or she was resident in India in the year the income arose or the asset was acquired (section 131(1)(a)(ii))."),
          ("Do I need FAST-DS if I reported everything?", "No. If the asset was bought from explained funds, shown in the foreign-assets schedule and its income was taxed, nothing is undisclosed."),
          ("Can BQP confirm the checker's result?", "Yes. " + CONTACT)],
    related=[("fast-ds-2026-filing-help-chartered-accountant.html", "FAST-DS filing help"), ("fast-ds-2026-calculator-foreign-asset-disclosure-cost.html", "FAST-DS amount calculator")],
    cta_h="Want a CA to confirm your category?", cta_b=CONTACT,
    keywords="FAST-DS eligibility, FAST-DS eligibility checker, am I eligible for FAST-DS, FAST-DS category 1 or 2, FAST-DS NRI eligible, FAST-DS 2026 who can apply",
    desc="Free FAST-DS 2026 eligibility checker: Category 1 (60%, up to INR 1 crore), Category 2 (INR 1 lakh fee, up to INR 5 crore) or not needed, per asset, citing sections 131, 133 and 140 of the Finance Act, 2026.",
    howto=None))

# 3. RSUs / ESPP / 401(k)
PAGES.append(dict(
    slug="fast-ds-rsu-espp-us-shares-401k-which-category",
    title="FAST-DS for RSUs, ESPP Shares and 401(k): Which Category Applies?",
    em="most tech employees fall in Category 2.",
    kicker="/ FAST-DS 2026 &middot; Employees &middot; Updated 2026-11-04",
    lead="If your foreign employer's RSUs or ESPP shares were taxed through Indian payroll, the shares were bought from income already offered to tax. If they were never shown in the foreign-assets schedule of your return, they fall in Category 2: a fee of INR 1 lakh, if the value is INR 5 crore or less. A 401(k) or IRA built while you were non-resident is also Category 2 if you did not report it after becoming resident and ordinarily resident. Unreported dividends or sale gains are separate: they are undisclosed foreign income under Category 1 (60%). " + DEADLINE,
    sections=[("/ Common holdings", "How each is treated.",
               "<table><thead><tr><th>Holding</th><th>Usual category</th><th>Why</th></tr></thead><tbody>"
               "<tr><td>RSUs vested and taxed as a perquisite through Indian payroll, not in Schedule FA</td><td>Category 2</td><td>Bought from income offered to tax (section 133, item 2(b))</td></tr>"
               "<tr><td>ESPP shares bought from Indian salary, not in Schedule FA</td><td>Category 2</td><td>Same reason</td></tr>"
               "<tr><td>401(k), IRA or foreign pension built while non-resident, not reported after becoming resident and ordinarily resident</td><td>Category 2</td><td>Foreign income earned while non-resident (section 133, item 2(a))</td></tr>"
               "<tr><td>Dividends or sale gains on these, not offered to tax in resident years</td><td>Category 1</td><td>Undisclosed foreign income (section 131(1)(k))</td></tr>"
               "<tr><td>Shares bought from money never taxed in India</td><td>Category 1</td><td>Undisclosed asset (section 131(1)(j))</td></tr></tbody></table>"
               + cta_box("Holding RSUs, ESPP or a 401(k)?")),
              ("/ Before you file", "Check these first.",
               ul("Your residential status for each year: the foreign-assets schedule is required in years you are resident and ordinarily resident, not in RNOR years.",
                  "Whether the dividends and gains were reported; for 2025-26, a revised return (free until 31 December 2026, or with a fee until 31 March 2027) can fix the return itself.",
                  "Whether the total of Category 2 assets is within INR 5 crore, and any Category 1 items within INR 1 crore.") + SRC_LAW)],
    faqs=[("Do RSUs need FAST-DS?", "If the RSU shares were taxed through Indian payroll but never shown in the foreign-assets schedule, they usually fall under Category 2: a fee of INR 1 lakh, if the value is INR 5 crore or less."),
          ("Is a US 401(k) covered by FAST-DS?", "A 401(k) built while you were non-resident and not reported after you became resident and ordinarily resident usually falls in Category 2 (asset bought from foreign income earned while non-resident)."),
          ("What about unreported dividends on RSUs?", "Dividends or gains not offered to tax in resident years are undisclosed foreign income, declared under Category 1 at 60%, unless corrected through a return that can still be revised."),
          ("Can BQP handle FAST-DS for RSUs and 401(k)?", "Yes. " + CONTACT)],
    related=[("fast-ds-2026-eligibility-checker.html", "FAST-DS eligibility checker"), ("fast-ds-2026-filing-help-chartered-accountant.html", "FAST-DS filing help")],
    cta_h="RSUs, ESPP or 401(k) not in your return?", cta_b=CONTACT,
    keywords="FAST-DS RSU, FAST-DS ESPP, FAST-DS 401k, RSU not declared in Schedule FA, foreign shares not reported ITR, FAST-DS category 2 RSU, US stocks Schedule FA missed",
    desc="FAST-DS 2026 for RSUs, ESPP shares and 401(k): shares taxed through Indian payroll but missing from Schedule FA are usually Category 2 (INR 1 lakh fee, up to INR 5 crore); unreported dividends and gains are Category 1 (60%).",
    howto=None))

# 4. Returning NRIs / current NRIs
PAGES.append(dict(
    slug="fast-ds-returning-nri-foreign-accounts-not-reported",
    title="FAST-DS for Returning NRIs: Foreign Accounts and Pensions Not Reported After Coming Back",
    em="and whether current NRIs can use it.",
    kicker="/ FAST-DS 2026 &middot; NRIs &middot; Updated 2026-11-04",
    lead="Many returning NRIs kept foreign bank accounts, brokerage accounts, pensions or property but did not list them in the foreign-assets schedule once they became resident and ordinarily resident. Assets built from foreign income earned while non-resident fall in Category 2 of FAST-DS (fee INR 1 lakh, value up to INR 5 crore). Interest, dividends or rent on them that were not offered to tax in resident years are Category 1 (60%). A current NRI can also use the scheme if he or she was resident when the income arose or the asset was acquired. " + DEADLINE,
    sections=[("/ Where returning NRIs stand", "Year by year.",
               ul("<strong>RNOR years</strong>: foreign income is generally not taxable and the foreign-assets schedule is not required, so there is usually nothing undisclosed for those years.",
                  "<strong>First resident and ordinarily resident year onwards</strong>: foreign assets must be listed in the schedule and worldwide income taxed. Missing these is what FAST-DS cures.",
                  "<strong>Eligibility</strong>: a person resident in the year, or a non-resident/RNOR who was resident when the income arose or the asset was acquired (section 131(1)(a)).") + cta_box("Returned to India with foreign accounts?")),
              ("/ Steps", "What to do now.",
               "<ol><li>Work out your residential status for each year since you returned (use our <a href=\"residential-status-calculator-india-nri-rnor-section-6.html\">residential status calculator</a>).</li>"
               "<li>List each foreign asset with its value as on 31 March 2026 and the source of funds.</li>"
               "<li>Check the AIS foreign-assets information on the e-filing portal.</li>"
               "<li>Classify each item (<a href=\"fast-ds-2026-eligibility-checker.html\">eligibility checker</a>) and file Form 1 by 31 December 2026.</li></ol>" + SRC_LAW)],
    faqs=[("I returned to India and kept my US accounts. Do I need FAST-DS?", "If you have been resident and ordinarily resident and did not list them in the foreign-assets schedule, yes, usually under Category 2 for assets built while non-resident (INR 1 lakh fee), with any untaxed income from them under Category 1."),
          ("Can a current NRI file FAST-DS?", "Yes, if he or she was resident in India in the year the income arose or the asset was acquired (section 131(1)(a)(ii))."),
          ("Did I need to report foreign assets in RNOR years?", "No. The foreign-assets schedule is for residents who are ordinarily resident; RNOR years are generally outside it."),
          ("Can BQP help returning NRIs with FAST-DS?", "Yes. " + CONTACT)],
    related=[("residential-status-calculator-india-nri-rnor-section-6.html", "Residential status calculator"), ("fast-ds-2026-eligibility-checker.html", "FAST-DS eligibility checker")],
    cta_h="Returned NRI with foreign assets?", cta_b=CONTACT,
    keywords="FAST-DS returning NRI, FAST-DS NRI eligibility, foreign bank account not declared after returning India, 401k not reported ITR returning NRI, can NRI file FAST-DS, Schedule FA returning NRI",
    desc="FAST-DS 2026 for returning NRIs: foreign accounts, pensions and property built while non-resident but not reported after becoming resident and ordinarily resident are usually Category 2 (INR 1 lakh); current NRIs are eligible if they were resident when the asset was acquired.",
    howto=None))

# 5. FAST-DS vs revised return vs ITR-U
PAGES.append(dict(
    slug="fast-ds-vs-revised-return-vs-updated-return-itr-u",
    title="Foreign Assets in AIS: When to Revise Your ITR or Use FAST-DS",
    em="",
    kicker="/ FAST-DS 2026 &middot; Updated 16 December 2026",
    lead=("If a foreign account, investment or payment appears in your Annual Information Statement (AIS), "
          "match it to your own records and the return for the right year. Check whether you missed an asset disclosure, "
          "taxable foreign income, or both. Revise AY 2026-27 if that return contains an omission and you are still eligible. "
          "For older years or an unexplained source of funds, check FAST-DS eligibility before <strong>31 December 2026</strong>."),
    sections=[
        ("/ After FAST-DS", "What to do after the 31 December 2026 FAST-DS deadline",
         "<p>31 December 2026 is the last date to file a new FAST-DS Form 1 under the current rules. The next step depends on whether you submitted Form 1, whether you already filed the relevant ITR, and which years are affected.</p>"
         "<ul><li><strong>Form 1 filed by the deadline.</strong> Keep the submission acknowledgement. Watch the portal for Form 2 and record when you receive it. Follow the scheme’s payment and Form 3 steps, then save Form 4 once issued. See the <a href=\"fast-ds-payment-due-date-interest-calculator-itns-289-form-3-form-4.html\">FAST-DS payment and forms guide</a>.</li>"
         "<li><strong>AY 2026-27 return already filed.</strong> If the original or belated return is eligible for revision, the deadline is 31 March 2027 or completion of assessment, whichever comes first. Section 234-I applies from 1 January 2027. The fee is ₹1,000 for total income up to ₹5 lakh and ₹5,000 otherwise.</li>"
         "<li><strong>AY 2026-27 return missing, or an earlier year affected.</strong> The ordinary AY 2026-27 belated-return window ends on 31 December 2026 or completion of assessment, if earlier. Check ITR-U separately for each year. Eligibility can depend on the type of correction, statutory bars and prior communications. An ITR-U cannot increase a refund or reduce the tax liability shown on an earlier return. It does not confer FAST-DS protection.</li>"
         "<li><strong>Formal notice received.</strong> Record the notice section, assessment year and response deadline. Gather the complete notice, AIS, filed ITR and bank or broker statements. The response follows the procedure stated in the notice.</li></ul>"
         "<p>Returning to India or moving money between accounts? Review <a href=\"nri-returning-india-tax-rnor-transition.html\">tax residence when returning to India</a> and the <a href=\"nro-to-nre-transfer-limit-tax-form-145-146-15ca-15cb-documents-usd-1-million-2026.html\">NRO-to-NRE transfer guide</a> for the separate residence and banking questions.</p>"
         "<p><a href=\"https://www.incometax.gov.in/iec/foportal/newdownloads/form1/of%20fast-ds-faq\">Income Tax Department FAST-DS FAQs</a> · <a href=\"https://www.incometax.gov.in/iec/foportal/help/all-topics/e-filing-services/income-tax-returns\">Department return FAQs</a> · <a href=\"https://www.incometax.gov.in/iec/foportal/help/all-topics/e-filing-services/file-itr-2-online\">ITR-2 and revised-return fees</a></p>"
         "<p><small>This update was drafted with AI assistance for Bharat Quantum Prospera.</small></p>"),
        ("/ Step 1", "Check what the AIS entry represents",
         "<ol>"
         "<li>Sign in to the Income Tax e-filing portal, open AIS and save the entry or report. Record the country, institution, "
         "reference, currency, reported period and whether the figure is a balance, gross proceeds or income.</li>"
         "<li>Match the entry to bank or broker statements and prior ITRs. Confirm whether you are the owner, joint holder, beneficiary "
         "or only a signatory. An account balance or transfer between your own accounts may explain a reported figure. "
         "Compute taxable income separately from the underlying records.</li>"
         "<li>Determine your Indian tax residence for each affected year. For AY 2026-27, Schedule FA uses the calendar year ended "
         "31 December 2025. Check taxable income separately for FY 2025-26, from April 2025 to March 2026. "
         "Schedule FA generally applies to residents and ordinarily residents. For non-residents and residents but not ordinarily resident "
         "(RNOR), check the separate rules for taxing income.</li>"
         "<li>If the entry is incorrect or duplicated, submit feedback where the portal offers it and retain the acknowledgement. "
         "Correct an actual ITR omission separately. If you received a formal notice, record its response deadline.</li></ol>"
         '<p><a href="https://www.incometax.gov.in/iec/foportal/ais-faq">Income Tax Department AIS FAQs</a> · '
         '<a href="https://www.incometax.gov.in/iec/foportal/sites/default/files/2026-04/Notification%20No.46_2026.pdf">Notified ITR-2 for AY 2026-27</a></p>'),
        ("/ Step 2", "When to revise the ITR",
         "<p>If you filed an original or belated return for AY 2026-27 and missed a reportable foreign asset or taxable foreign income, "
         "check whether you can revise under section 139(5). Use the ITR form applicable to your income. Add the asset to Schedule FA "
         "where required, include any taxable income under the appropriate head, and complete Schedule FSI for foreign-source income "
         "and Schedule TR and Form 67 where a foreign tax credit is claimed and available. Recompute tax and interest, and verify the return after filing.</p>"
         "<p>The window runs to <strong>31 March 2027 or completion of the assessment, whichever is earlier</strong>. "
         "The additional revised-return fee under section 234-I applies from 1 January 2027. If you never filed for AY 2026-27, "
         "check the belated-return route, generally available through 31 December 2026 or completion of assessment, if earlier.</p>"
         "<p>CBDT’s supplementary FAQ 68 describes a returning resident with an overseas bank account funded from taxed income and "
         "with interest omitted in FY 2025-26. On those facts, CBDT says revising the return to add the reportable account and taxable "
         "interest is sufficient under the Black Money Act. Review each earlier year separately if it also contains an omission.</p>"
         '<p><a href="https://www.incometax.gov.in/iec/foportal/help/all-topics/e-filing-services/income-tax-returns">Official return deadlines</a> · '
         '<a href="https://www.incometax.gov.in/iec/foportal/help/all-topics/e-filing-services/file-itr-2-online">ITR-2 and revised-return fee</a> · '
         '<a href="https://www.incometaxindia.gov.in/documents/d/guest/supplementary-faqs-fast-ds-pdf#page=5">CBDT supplementary FAQ 68</a> · <a href="https://www.incometax.gov.in/iec/foportal/help/all-topics/e-filing-services/file-itr-2-online/itr-2-UM">Official guide to Schedules FA, FSI and TR</a></p>'),
        ("/ Step 3", "When to check FAST-DS or ITR-U",
         "<p>Check FAST-DS if earlier years are affected, the source of the funds is unclear, or taxable foreign income was left out. "
         "The scheme has separate categories for undisclosed assets or taxable foreign income, and for qualifying assets funded from "
         "income already taxed in India or qualifying foreign income earned while non-resident. Check residence, source of funds, limits and "
         "statutory exclusions before filing Form 1. The declaration deadline is <strong>31 December 2026</strong>. "
         "The protection under the Black Money Act depends on a valid declaration, payment and compliance with the scheme.</p>"
         "<p>An updated return (ITR-U) may be available to report additional taxable income for an eligible year. Check statutory "
         "restrictions first. For example, ITR-U can be barred if information for that year received under a qualifying "
         "tax-information agreement has already been communicated to you. ITR-U itself gives no FAST-DS protection.</p>"
         '<p><a href="https://www.incometax.gov.in/iec/foportal/newdownloads/form1/of%20fast-ds-faq">Official FAST-DS Form 1 FAQs</a> · '
         '<a href="https://www.incometaxindia.gov.in/documents/20117/11892059/Section%2B-%2B139_en_65b2b2.pdf/0b9e8572-ce06-62ba-34fa-765b0f1aa255#page=6">Section 139(8A) restrictions</a></p>'),
        ("/ Document checklist", "What to gather before deciding",
         ul("<strong>AIS and communications.</strong> Save the relevant AIS entries, the feedback acknowledgement if any, e-campaign messages, "
            "and notices or orders with their response dates.",
            "<strong>Indian filings and residence.</strong> Gather ITR acknowledgements and full filed returns for every affected year, "
            "tax computations and e-verification records. Prepare an India travel timeline from passport or immigration records and collect "
            "supporting overseas employment or residence documents.",
            "<strong>Asset and account records.</strong> Gather bank, broker or custodian statements; account opening and closing dates; "
            "ownership or beneficial-interest records; peak and closing balances where the return asks for them; and purchase, sale or transfer records. "
            "For employee equity, include grant, vesting, exercise and payroll records.",
            "<strong>Income, source of funds and foreign tax.</strong> Gather interest, dividend, rental and sale statements, remittance "
            "records tracing how each asset was funded, foreign assessments or withholding evidence, and any Form 67 already filed.",
            "<strong>FAST-DS valuation evidence.</strong> If Form 1 is relevant, collect acquisition and income records and the documents "
            "needed to support the prescribed 31 March 2026 value where applicable. Obtain a valuation report where required.")
         + "<p>Keep original records. Use a secure channel for documents and keep portal passwords and OTPs private.</p>"),
    ],
    faqs=[
        ("Does a foreign asset appearing in AIS mean I must file FAST-DS?",
         "An AIS entry calls for reconciliation. Match it to your statements, ownership, residential status and filed ITRs. "
         "Then check whether an ITR correction or a FAST-DS declaration applies to the affected year."),
        ("Can I revise my AY 2026-27 return after 31 December 2026?",
         "Yes, if you are eligible. The last date is 31 March 2027 or completion of assessment, whichever is earlier. "
         "The additional fee under section 234-I applies from 1 January 2027. The FAST-DS declaration deadline is 31 December 2026."),
        ("Which period does Schedule FA use for AY 2026-27?",
         "Schedule FA uses the calendar year ending 31 December 2025. Check taxable foreign income separately for the April 2025 to March 2026 financial year."),
        ("What if I missed an asset or income in earlier years?",
         "Review each affected year and check the applicable filing and disclosure routes. A revised AY 2026-27 return only corrects that year. "
         "Check whether a communication or notice affects ITR-U or FAST-DS eligibility."),
        ("Can I file a new FAST-DS Form 1 after 31 December 2026?",
         "Under the current rules, the FAST-DS declaration deadline is 31 December 2026. If you filed Form 1 on time, continue with the payment and forms process. If you missed it, check the ordinary return options and any notices separately for each affected year."),
    ],
    related=[
        ("income-tax-email-foreign-assets-fast-ds-what-to-do.html", "What the foreign-assets email means"),
        ("fast-ds-2026-eligibility-checker.html", "FAST-DS eligibility checker"),
        ("revised-itr-section-139-5-deadline-31-december-2026-india.html", "AY 2026-27 revised-return deadlines"),
    ],
    cta_h="Review your foreign assets and tax returns",
    cta_b="Bharat Quantum Prospera can review the affected years, your residential status and your records to assess the filing options.",
    keywords="foreign assets in AIS, FAST-DS 2026, Schedule FA, revise ITR foreign assets, ITR-U foreign income",
    desc="What happens after FAST-DS closes on 31 December 2026? Check the next forms, AY 2026-27 revision deadline, ITR-U eligibility and records to gather.",
    howto=None))

# 6. If you do not declare
PAGES.append(dict(
    slug="fast-ds-what-happens-if-i-do-not-declare-black-money-act",
    title="What Happens If I Do Not Declare Foreign Assets Under FAST-DS? Black Money Act Exposure",
    em="tax, penalty and prosecution risk.",
    kicker="/ FAST-DS 2026 &middot; Risk &middot; Updated 2026-11-04",
    lead="If undisclosed foreign assets or income are found later, the Black Money Act applies: tax at 30% on the value of the undisclosed asset or income, a penalty equal to three times that tax, a separate penalty of INR 10 lakh for failing to disclose a foreign asset in the return (for assets other than immovable property, only where the aggregate value exceeds INR 20 lakh), and possible prosecution. The Department already receives foreign account data and has been emailing taxpayers. FAST-DS 2026 costs 60% or INR 1 lakh and gives immunity. " + DEADLINE,
    sections=[("/ Compare", "Declare now or risk later.",
               "<table><thead><tr><th></th><th>FAST-DS 2026</th><th>If found later (Black Money Act)</th></tr></thead><tbody>"
               "<tr><td>Untaxed foreign asset</td><td>60% of value (Category 1, up to INR 1 crore)</td><td>30% tax + penalty of three times the tax, and possible prosecution</td></tr>"
               "<tr><td>Asset from taxed income, not in the schedule</td><td>INR 1 lakh (Category 2, up to INR 5 crore)</td><td>Penalty of INR 10 lakh for non-disclosure in the return, where the INR 20 lakh threshold is crossed</td></tr></tbody></table>"
               + cta_box("Received the Department's foreign assets email?")),
              ("/ Notes", "Read before deciding.",
               ul("Penalties under the Black Money Act are imposed by order and can be contested; tribunals have taken different views on the INR 10 lakh penalty for genuine omissions.",
                  "The INR 20 lakh threshold for the non-disclosure penalty applies from 1 October 2024 and excludes immovable property.",
                  "FAST-DS immunity covers declared items for years up to 2025-26 only; anything not declared stays exposed.") + SRC_LAW +
               '<p>See also: <a href="income-tax-email-foreign-assets-fast-ds-what-to-do.html">what the Department\'s FAST-DS email means</a>.</p>')],
    faqs=[("What if I ignore FAST-DS?", "Undisclosed foreign assets or income found later can attract 30% tax, a penalty of three times that tax and possible prosecution under the Black Money Act; non-disclosure in the return can attract a separate INR 10 lakh penalty where the threshold is crossed."),
          ("Is there a penalty for small foreign accounts?", "The INR 10 lakh non-disclosure penalty does not apply where the aggregate value of foreign assets, other than immovable property, is INR 20 lakh or less (from 1 October 2024). Tax on undisclosed income still applies."),
        ("What happens if I miss the FAST-DS deadline of 31 December 2026?", "No declaration can be filed after 31 December 2026. Foreign assets or income left undeclared then stay exposed under the Black Money Act if they are found: 30% tax, a penalty of three times that tax and possible prosecution. Correcting a return later, where the law allows, does not give FAST-DS immunity; see FAST-DS vs revised vs updated return."),
        ("Is paying 60% under FAST-DS cheaper than the Black Money Act?", "Usually, yes. Under FAST-DS Category 1 you pay 60% of the asset value and get immunity. If the same asset is found later, the Black Money Act charges 30% tax plus a penalty of three times that tax, that is 120% of the value, and prosecution is possible. Category 2 costs a flat INR 1 lakh against a possible INR 10 lakh non-disclosure penalty."),
        ("Will the Income Tax Department find out about my foreign account?", "It may already know. India receives foreign financial account information automatically under the Common Reporting Standard and, for US accounts, FATCA, and shows it in the Annual Information Statement. The department has been emailing taxpayers whose foreign assets are missing from their returns."),
          ("Can BQP advise whether to declare?", "Yes. " + CONTACT)],
    related=[("income-tax-email-foreign-assets-fast-ds-what-to-do.html", "FAST-DS email: what to do"), ("fast-ds-2026-filing-help-chartered-accountant.html", "FAST-DS filing help")],
    cta_h="Decide before 31 December 2026", cta_b=CONTACT,
    keywords="what if I do not declare FAST-DS, Black Money Act penalty foreign assets, 10 lakh penalty Schedule FA, undisclosed foreign assets penalty India, FAST-DS not filed consequences",
    desc="Not declaring under FAST-DS 2026: if found later, the Black Money Act applies (30% tax, penalty of three times the tax, INR 10 lakh non-disclosure penalty above the INR 20 lakh threshold, prosecution). FAST-DS costs 60% or INR 1 lakh with immunity.",
    howto=None))

for p in PAGES:
    html = page(slug=p["slug"], title=p["title"], description=p["desc"], keywords=p["keywords"],
                hero_kicker=p["kicker"], hero_title_html=f'{p["title"]}, <em>{p["em"]}</em>' if p["em"] else p["title"],
                hero_lead=p["lead"], sections=p["sections"], faqs=p["faqs"],
                related=[(h, "Related", t) for h, t in p["related"]],
                cta_headline=p["cta_h"], cta_body=p["cta_b"], howto=p["howto"])
    write_page(p["slug"], html)
print(f"Batch AZ complete: {len(PAGES)} FAST-DS pages")
