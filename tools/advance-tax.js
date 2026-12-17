// Tax year 2026-27. Inputs are whole rupees per period, never cumulative amounts.
// Use hundredths of a rupee for percentage tests, then truncate each interest
// base to complete hundreds of rupees under rule 269(c).
function advanceTax({tax, schedule, payments, months}) {
  const valid = x => Number.isSafeInteger(x) && x >= 0 && x <= 999999999999;
  if (!valid(tax) || !Array.isArray(payments) || payments.length !== 5 ||
      !payments.every(valid) || !valid(months) || months > 120 ||
      !['standard', 'single', 'exempt'].includes(schedule)) {
    throw new RangeError('Check the amounts, schedule and month count.');
  }
  const applies = schedule !== 'exempt' && tax >= 10000;
  const targets = !applies ? [0,0,0,0] :
    schedule === 'single' ? [0,0,0,100] : [15,45,75,100];
  const thresholds = [12,36,75,100];
  let paid = 0;
  const periods = targets.map((pct, i) => {
    paid += payments[i];
    const gap = Math.max(0, tax * pct - paid * 100);
    const interest = paid * 100 >= tax * thresholds[i] ? 0 :
      Math.floor(gap / 10000) * (i === 3 ? 1 : 3);
    return {target: tax * pct / 100, gap: gap / 100, interest};
  });
  // 16–31 March counts for the annual payment test only.
  const annual = paid + payments[4];
  const i424 = applies && annual * 100 < tax * 90 ?
    Math.floor((tax - annual) / 100) * months : 0;
  const i425 = periods.reduce((sum, p) => sum + p.interest, 0);
  return {applies, periods, annual, i425, i424, total: i424 + i425};
}

if (typeof module !== 'undefined' && module.exports) module.exports = advanceTax;
if (typeof document !== 'undefined') {
  const box = document.getElementById('advance-example');
  const field = id => box.querySelector('#' + id);
  const read = id => field(id).valueAsNumber;
  const money = x => '₹' + x.toLocaleString('en-IN', {maximumFractionDigits: 2});
  function refresh() {
    const note = field('adv-status');
    const result = field('adv-result');
    let r;
    try {
      r = advanceTax({tax: read('aTax'), schedule: field('aPres').value,
        payments: [1,2,3,4,5].map(n => read('aP' + n)), months: read('aLate')});
    } catch (err) {
      if (!(err instanceof RangeError)) throw err;
      result.hidden = true;
      note.textContent = 'Use whole rupees from 0 to 9,99,99,99,99,999 and 0 to 120 months. Enter 0 for no payment.';
      return;
    }
    note.textContent = !r.applies ? 'Outside the advance-tax calculation under these assumptions.' :
      'Estimated interest for this scenario is ' + money(r.total) + '.';
    result.hidden = !r.applies;
    r.periods.forEach((p, i) => {
      field('period' + i).textContent = [p.target, p.gap, p.interest].map(money).join(' / ');
    });
    for (const key of ['annual','i425','i424']) field(key).textContent = money(r[key]);
  }
  box.addEventListener('input', refresh);
  box.addEventListener('change', refresh);
  refresh();
}
