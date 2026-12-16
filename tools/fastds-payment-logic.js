// FAST-DS 2026 payment timeline (Finance Act 2026, s.135):
// order (Form 2) within one month from the end of the month of declaration;
// pay within two months from the end of the month in which the order is received;
// or within a further two months with simple interest of 1% for every month or part of a month.
function ymd(s) {
  if (!s) return null;
  var m = /^(\d{4})-(\d{2})-(\d{2})$/.exec(s);
  if (!m) return null;
  var d = new Date(Date.UTC(+m[1], +m[2] - 1, +m[3]));
  return iso(d) === s ? d : null;
}
function endOfMonthAfter(d, k) { return new Date(Date.UTC(d.getUTCFullYear(), d.getUTCMonth() + k + 1, 0)); }
function iso(d) { return d.toISOString().slice(0, 10); }
function monthsOrPart(from, to) {
  // whole months or part of a month from `from` (exclusive) to `to` (inclusive); from is a month-end
  // because `from` is always a month-end, every day of the next calendar month is "one month or part"
  var m = (to.getUTCFullYear() - from.getUTCFullYear()) * 12 + (to.getUTCMonth() - from.getUTCMonth());
  return Math.max(1, m);
}
function fastdsPayment(i) {
  var errors = [];
  var decl = ymd(i.declarationDate), issue = ymd(i.issueDate);
  var order = ymd(i.orderDate), pay = ymd(i.paymentDate);
  var amount = Number(i.amount);
  var opening = ymd("2026-08-16");
  if (!decl && !order && !issue) errors.push("Enter the Form 1 date or both Form 2 dates.");
  if (i.declarationDate && !decl) errors.push("Invalid Form 1 date.");
  if (i.issueDate && !issue) errors.push("Invalid Form 2 issue date.");
  if (i.orderDate && !order) errors.push("Invalid Form 2 receipt date.");
  if (i.paymentDate && !pay) errors.push("Invalid payment date.");
  if (decl && (decl < opening || decl > ymd("2026-12-31"))) errors.push("Form 1 must be within 16 August to 31 December 2026.");
  if (issue && issue < (decl || opening)) errors.push("Form 2 cannot precede Form 1 or the opening date.");
  if (order && order < (issue || decl || opening)) errors.push("Receipt cannot precede issue, declaration or the opening date.");
  if (pay && order && pay < order) errors.push("Payment cannot precede receipt of Form 2.");
  if (i.amount != null && i.amount !== "" && (!Number.isSafeInteger(amount) || amount <= 0))
    errors.push("Use a positive amount in whole rupees.");
  if (errors.length) return { ok: false, errors: errors };
  var r = { ok: true };
  if (decl) r.orderBy = iso(endOfMonthAfter(decl, 1));
  // Do not present an assumed order date as a payment deadline.
  if (!issue || !order) {
    r.status = "awaiting dates";
    return r;
  }
  // Section 135(2) uses receipt. FAQ 44 and the Form 3 table use issue.
  if (iso(issue).slice(0, 7) !== iso(order).slice(0, 7)) {
    r.status = "different months";
    return r;
  }
  var base = order;
  r.dueDate = iso(endOfMonthAfter(base, 2));
  r.extendedDate = iso(endOfMonthAfter(base, 4));
  if (!pay || !amount) return r;
  r.interest = 0; r.months = 0; r.total = amount;
  if (pay) {
    var due = endOfMonthAfter(base, 2), ext = endOfMonthAfter(base, 4);
    if (pay <= due) r.status = "on time";
    else if (pay <= ext) {
      r.months = monthsOrPart(due, pay);
      r.interest = Math.round(amount * r.months / 100);
      r.total = amount + r.interest;
      r.status = "late, within the extended period";
    } else {
      r.status = "after the extended period";
      delete r.total;
      delete r.interest;
    }
  }
  return r;
}
if (typeof module !== "undefined") module.exports = { fastdsPayment: fastdsPayment, endOfMonthAfter: endOfMonthAfter };
