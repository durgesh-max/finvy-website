const assert = require('node:assert/strict');
const calculate = require('./advance-tax');
const run = (payments, tax=80000, schedule='standard', months=1) =>
  calculate({payments, tax, schedule, months});
const old = run([12000,24000,0,44000,0]);
assert.deepEqual(old.periods[2], {target:60000,gap:24000,interest:720});
assert.equal(old.total,720);
const late = run([12000,24000,0,24000,20000]);
assert.equal(late.annual,80000);
assert.equal(late.i424,0);
assert.equal(late.i425,920);
assert.equal(late.periods[3].interest,200);
assert.equal(run([12000,24000,0,24000,0]).i424,200);
assert.equal(run([12000,24000,0,24000,12000]).i424,0);
assert.equal(run([12000,24000,0,24000,11999]).i424,80);
assert.equal(run([9600,19200,31200,20000,0]).i425,0);
assert.equal(run([9599,19200,31201,20000,0]).i425,288);
assert.equal(run([0,0,0,80000,0],80000,'single').i425,0);
assert.equal(run([0,0,0,0,80000],80000,'single').i425,800);
assert.equal(run([0,0,0,0,0],9999).applies,false);
assert.equal(run([0,0,0,0,0],10000).applies,true);
assert.equal(run([0,0,0,0,0],10000,'exempt').total,0);
assert.equal(run([0,0,0,0,0],10000,'single',4).i424,400);
assert.equal(run([0,0,0,0,0],10000,'single',0).i424,0);
assert.equal(run([80001,0,0,0,0]).total,0);
assert.equal(run([12000,24000,23901,20099,0]).total,0);
assert.equal(run([12000,24000,23900,20100,0]).total,3);
for (const value of [-1,NaN,0.5,Infinity,1e12]) {
  assert.throws(()=>run([0,0,0,0,value]),RangeError);
  assert.throws(()=>run([0,0,0,0,0],value),RangeError);
}
assert.throws(()=>run([0,0,0,0,0],80000,'single',121),RangeError);
assert.throws(()=>run([0,0,0,0]),RangeError);
assert.throws(()=>run([0,0,0,0,0],80000,'other'),RangeError);
console.log('Advance tax scenarios passed');
