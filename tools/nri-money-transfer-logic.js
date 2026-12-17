// Sending money between India and the UK, US, Canada, Australia or Europe: what applies (rules as at November 2026).
// India side: FEMA (LRS USD 250,000 per financial year; eligible assets USD 1 million per financial year), Form 15CA/15CB
// (Form 145/146 under the Income-tax Act, 2025), TCS on LRS from 1 April 2026, gift rules for the receiver.
// Country side: the main reporting or tax point for someone living there. General information, not advice.
// Inputs:
//   dir: "toIndia" | "fromIndia"
//   country: "UK" | "US" | "CA" | "AU" | "EU"
//   toIndia:   fund: "bank" | "cash"   credit: "ownNRE" | "ownNRO" | "relative" | "nonRelative"
//              amountINR: number       otherGiftsINR: number (other gifts from non-relatives this financial year)
//   fromIndia: who: "nri" | "resident"
//              nri:      source: "NRE" | "FCNR" | "NRO" (mixed) | "current" | "asset" | "property"
//                        amountUSD and nroSoFarUSD only for the asset facility (including earlier transfers to NRE)
//              resident: purpose: "eduLoan" | "eduSelf" | "medical" | "tour" | "gift" | "investment"
//                        amountINR: number   lrsSoFarINR: number (LRS remittances already made this year)   rate: number (INR per USD)
var LRS_CAP_USD = 250000, NRO_CAP_USD = 1000000, TCS_THRESHOLD = 1000000, GIFT_LIMIT = 50000;

function tcsOnLrs(purpose, amount, soFar) {
  if (purpose === "eduLoan") return { tcs: 0, rule: "Education funded by a loan from a financial institution: no TCS." };
  if (purpose === "tour") return { tcs: Math.round(amount * 0.02), rule: "Overseas tour package: flat 2% on the whole amount, no threshold (from 1 April 2026)." };
  var excess = Math.max(0, soFar + amount - TCS_THRESHOLD) - Math.max(0, soFar - TCS_THRESHOLD);
  if (purpose === "eduSelf" || purpose === "medical")
    return { tcs: Math.round(excess * 0.02), rule: "Education (self-funded) or medical treatment: 2% on the part of your LRS remittances above INR 10 lakh in the financial year (from 1 April 2026)." };
  return { tcs: Math.round(excess * 0.20), rule: "Gift, maintenance, investment or other purposes: 20% on the part of your LRS remittances above INR 10 lakh in the financial year." };
}

// Keep own-account reporting, gifts and outbound funding checks independent.
var COUNTRY_IN = {
  US: ["US persons should check FBAR when aggregate reportable foreign accounts exceed USD 10,000 at any point in the calendar year. Form 8938 has different tests. Review Indian interest separately."],
  UK: ["The UK remittance basis ended on 6 April 2025. Check pre-2025 funds, foreign income and gains relief and the year each amount arose."],
  CA: ["Check T1135 if specified foreign property cost more than CAD 100,000 in total at any time in the year. Review exclusions and foreign income separately."],
  AU: ["Check foreign interest, rent and gains under Australian residence rules. Keep tax and currency records and check any temporary resident exception."],
  EU: ["Check account reporting, income and treaty relief in the country of tax residence."]
};
var GIFT_IN = {
  US: ["For a US person, check Form 3520 for gifts or bequests exceeding USD 100,000 in a year from a nonresident alien or foreign estate. Combine related donors where required."],
  UK: ["Keep evidence of the donor and source. Check inheritance tax rules and any later income separately."],
  CA: ["Keep evidence of a genuine gift and check income later earned on the funds separately."],
  AU: ["Keep evidence of the donor and source. A loan, trust distribution or payment for services requires separate review."],
  EU: ["Check the recipient country’s gift reporting rules and any relationship-based exemptions."]
};
var COUNTRY_OUT = {
  US: ["For US gifts, check the 2026 annual exclusion of USD 19,000 per recipient, any exceptions and Form 709 separately."],
  UK: ["Check any UK inheritance tax implications and gift exemptions."],
  CA: ["Keep the donor’s source records and check any Canadian attribution issues."],
  AU: ["Keep evidence of the transfer and check any effect on means-tested benefits."],
  EU: ["Check local gift tax and reporting rules in the sender’s country."]
};

function moneyTransfer(i) {
  var e = [];
  if (i.dir !== "toIndia" && i.dir !== "fromIndia") e.push("Choose the direction");
  if (!Object.prototype.hasOwnProperty.call(COUNTRY_IN, i.country)) e.push("Choose your country");
  var nri = i.dir === "fromIndia" && i.who === "nri";
  if (i.dir === "fromIndia" && !nri && i.who !== "resident") e.push("Choose who is sending");
  if (nri && ["NRE", "FCNR", "NRO", "current", "asset", "property"].indexOf(i.source) < 0) e.push("Choose the source");
  var asset = nri && i.source === "asset";
  var amt = nri ? i.amountUSD : i.amountINR;
  if ((!nri || asset) && (typeof amt !== "number" || !isFinite(amt) || amt <= 0)) e.push("Enter the amount (more than zero)");
  var earlier = asset ? "nroSoFarUSD" : (i.dir === "toIndia" && i.credit === "nonRelative" ? "otherGiftsINR" :
      (i.dir === "fromIndia" && !nri ? "lrsSoFarINR" : null));
  if (earlier && i[earlier] !== undefined && (!Number.isFinite(i[earlier]) || i[earlier] < 0)) e.push("Amounts already sent must be zero or more");
  if (i.dir === "fromIndia" && i.who === "resident" && i.purpose !== "eduLoan" && (typeof i.rate !== "number" || !(i.rate > 0))) e.push("Enter the exchange rate (INR per USD)");
  if (e.length) return { ok: false, errors: e };

  var india = [], forms = [], limits = [], tax = [], flags = [], tcs = null, verdict;
  if (i.dir === "toIndia") {
    verdict = "Money coming into India: no Indian tax on the transfer itself";
    if (i.credit === "ownNRE") {
      india.push("NRE accounts accept eligible foreign remittances and certain Indian credits. The bank checks the source.");
      tax.push("NRE interest is tax-free in India when the exemption conditions are met. Check residence under FEMA and account eligibility after a move.");
    } else if (i.credit === "ownNRO") {
      india.push("An NRO account can take foreign remittances as well as Indian income.");
      tax.push("NRO interest is generally taxable in India. Check treaty eligibility and required documentation separately.");
      limits.push("For later remittances abroad, distinguish current income from eligible balances under the USD 1 million annual asset facility.");
    } else if (i.credit === "relative") {
      tax.push("A genuine gift to a qualifying relative is generally not taxable for them in India. Confirm the statutory relationship.");
      india.push("Keep the bank credit advice and records of the source and relationship.");
    } else {
      var total = i.amountINR + (i.otherGiftsINR || 0);
      if (total > GIFT_LIMIT) {
        tax.push("Money gifts from non-relatives above the annual INR 50,000 threshold can be taxable in full. Check exceptions such as marriage. The example totals INR " + total.toLocaleString("en-IN") + ".");
        verdict = "Money gift example above the annual threshold";
      } else {
        tax.push("Gifts from people who are not relatives are tax-free for the receiver while the year's total stays within INR 50,000 (this brings it to INR " + total.toLocaleString("en-IN") + ").");
      }
    }
    flags = i.credit === "relative" || i.credit === "nonRelative" ? COUNTRY_OUT[i.country].slice() :
      ["Match the overseas debit to the Indian credit and retain the original source record."];
    if (i.country === "US" && i.fund === "cash") flags.unshift("Estimated 1% US remittance tax on this transfer (about INR " + Math.round(i.amountINR * 0.01).toLocaleString("en-IN") + ") for covered cash or similar funding.");
    if (i.country === "US" && i.fund === "bank") flags.push("The 1% US remittance tax generally does not apply to qualifying US bank-account or US-issued card funding.");
  } else if (i.who === "nri") {
    if (i.source === "NRE" || i.source === "FCNR") {
      verdict = "Freely repatriable balances";
      india.push("Eligible NRE and FCNR balances are generally repatriable separately from the USD 1 million asset facility. Confirm the account status with the bank.");
    } else {
      if (asset) {
        var used = (i.nroSoFarUSD || 0) + i.amountUSD;
        if (!Number.isFinite(used)) return {ok:false, errors:["Check the amounts"]};
        verdict = "Asset facility example • " + (used > NRO_CAP_USD ? "above" : used === NRO_CAP_USD ? "at" : "below") + " USD 1 million";
        limits.push("Combined total for April to March is USD " + used.toLocaleString("en-US", {maximumFractionDigits:2}) + ". Include earlier transfers under this facility across banks, including transfers to NRE. This calculation does not establish eligibility.");
        if (used > NRO_CAP_USD) limits.push("Confirm the route and any RBI approval requirement with the authorised dealer before proceeding.");
      } else if (i.source === "current") {
        verdict = "Current income sent abroad";
        limits.push("Documented current income can be remitted abroad separately from the USD 1 million asset facility. Confirm classification of any accumulated amounts with the bank.");
        india.push("Match rent, dividends, pension or interest to the bank credits and income records.");
      } else if (i.source === "property") {
        verdict = "Check the property funding records first";
        limits.push("The route depends on the original funding and how the property was acquired. Keep purchase and sale deeds, funding records and tax evidence. Only include amounts the bank counts under the asset facility.");
        india.push("Identify inherited property and any purchase funded through foreign exchange, NRE or FCNR funds.");
      } else {
        verdict = "Separate current income and asset balances";
        limits.push("Ask the bank to classify each credit. Current income remitted abroad is separate from eligible balances using the USD 1 million annual facility. Do not count a mixed balance as one transfer under that facility.");
        india.push("List the date, source and tax records for each amount, including accumulated savings.");
      }
      forms.push("Check rule 220 and the bank checklist separately. Form 146 supports Part C of Form 145. An NRO account alone does not require that certificate.");
      tax.push("Keep the evidence of tax deducted, paid or provided for on the underlying income or gain, as applicable.");
    }
    flags = COUNTRY_IN[i.country].slice();
  } else {
    var t = tcsOnLrs(i.purpose, i.amountINR, i.lrsSoFarINR || 0);
    tcs = t.tcs;
    india.push("Resident individuals send money abroad under the Liberalised Remittance Scheme (LRS), with PAN and Form A2 at the bank.");
    limits.push("LRS limit: USD 250,000 per person per financial year, for all purposes together.");
    if (i.purpose !== "eduLoan") {
      var usd = Math.round((i.amountINR + (i.lrsSoFarINR || 0)) / i.rate);
      if (usd > LRS_CAP_USD) limits.push("At INR " + i.rate + " per USD, this takes your LRS total to about USD " + usd.toLocaleString("en-US") + ", above the USD 250,000 limit.");
    }
    tax.push(t.rule + (tcs ? " TCS on this remittance: INR " + tcs.toLocaleString("en-IN") + ". Reconcile TCS with tax credits. Any refund depends on the final tax liability." : " TCS on this remittance: nil."));
    if (i.purpose === "gift") tax.push("For a family gift, check the statutory relationship. Maintenance and gifts may have different documentation.");
    verdict = tcs ? "LRS example with estimated TCS of INR " + tcs.toLocaleString("en-IN") : "LRS example with no TCS on this remittance";
    flags = i.purpose === "gift" ? GIFT_IN[i.country].slice() : ["Keep the payment purpose, bank receipt and evidence of the recipient."];
  }
  return { ok: true, verdict: verdict, india: india, forms: forms, limits: limits, tax: tax, country: flags, tcs: tcs };
}
if (typeof module !== "undefined") module.exports = { moneyTransfer: moneyTransfer, tcsOnLrs: tcsOnLrs };
