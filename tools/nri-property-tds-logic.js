// Cash-flow illustration only. Neither rate is inferred from tax or sale data.
function nriPropertyTds({amount, baseRate, mode, limit, used, lowerRate}) {
  const rupees = n => Number.isSafeInteger(n) && n >= 0 && n <= 999999999999;
  const rate = n => Number.isFinite(n) && n >= 0 && n <= 100 &&
    Math.abs(n * 10000 - Math.round(n * 10000)) < 1e-7;
  if (!rupees(amount) || !amount)
    return {error: 'Enter a positive payment in whole rupees, up to 12 digits.'};
  if (!rate(baseRate) || baseRate === 0)
    return {error: 'Enter a positive comparison rate up to 100%, with up to four decimal places.'};
  if (!['none', 'covered'].includes(mode))
    return {error: 'Choose a certificate scenario.'};
  const active = mode === 'covered';
  if (active && (!rupees(limit) || !limit || !rupees(used) || used > limit))
    return {error: 'Enter the positive certificate limit and prior payments in whole rupees, up to 12 digits. Prior use cannot exceed the limit.'};
  if (active && (!rate(lowerRate) || lowerRate > baseRate))
    return {error: 'Enter a rate between zero and the comparison rate, with up to four decimal places.'};
  const remaining = active ? limit - used : 0;
  const covered = Math.min(amount, remaining);
  const uncovered = amount - covered;
  // Both inputs are percentages. Round only the combined amount to a whole rupee.
  const units = n => BigInt(Math.round(n * 10000));
  const round = n => Number((n + 500000n) / 1000000n);
  const reference = round(BigInt(amount) * units(baseRate));
  const withheld = round(BigInt(covered) * units(active ? lowerRate : 0) +
                         BigInt(uncovered) * units(baseRate));
  return {covered, uncovered, unused: remaining - covered, reference, withheld,
          net: amount - withheld, difference: reference - withheld};
}

if (typeof module !== 'undefined' && module.exports) module.exports = {nriPropertyTds};
if (typeof document !== 'undefined') {
  const root = document.getElementById('tds-example');
  const get = key => root.querySelector('#tds-' + key);
  const money = x => '₹' + x.toLocaleString('en-IN');
  const render = () => {
    const mode = get('mode').value;
    get('terms').hidden = mode !== 'covered';
    const input = {mode};
    for (const k of ['amount','baseRate','limit','used','lowerRate']) input[k] = get(k).valueAsNumber;
    const result = nriPropertyTds(input);
    get('values').hidden = !!result.error;
    get('status').textContent = result.error || 'Illustrative TDS is ' + money(result.withheld) + '.';
    if (result.error) return;
    for (const k of Object.keys(result)) get(k).textContent = money(result[k]);
    get('warning').textContent = mode !== 'covered' ? 'No certificate reduction applied.' :
      !result.covered ? 'The example limit has been used up.' :
      result.uncovered ? 'The remaining limit covers only part of this payment.' :
      'The example limit covers the whole payment.';
  };
  root.addEventListener('input', render);
  root.addEventListener('change', render);
  get('reset').addEventListener('click', () => {
    for (const el of root.querySelectorAll('input')) el.value = el.defaultValue;
    get('mode').value = 'covered';
    render();
  });
  render();
}
