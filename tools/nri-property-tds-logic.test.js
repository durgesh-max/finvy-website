const assert = require('node:assert/strict');
const {nriPropertyTds} = require('./nri-property-tds-logic.js');
const example = {amount:2000000, baseRate:13, mode:'covered', limit:3000000, used:1800000, lowerRate:4};
const run = patch => nriPropertyTds({...example,...patch});
assert.deepEqual(run({}),{covered:1200000, uncovered:800000, unused:0, reference:260000,
  withheld:152000, net:1848000, difference:108000});
assert.equal(run({mode:'none',used:NaN,lowerRate:0}).withheld,260000);
assert.equal(run({used:3000000}).difference,0);
assert.equal(run({used:0}).unused,1000000);
assert.equal(run({used:0,lowerRate:0}).net,2000000);
assert.equal(run({lowerRate:0}).withheld,104000);
assert.equal(run({lowerRate:13}).difference,0);
assert.equal(run({amount:1,baseRate:50,mode:'none'}).withheld,1);
assert.equal(run({amount:1000000,lowerRate:1.2345}).withheld,12345);
assert.equal(run({mode:'none',amount:999999999999,baseRate:100}).net,0);
for (const invalid of [{amount:0},{amount:1e12},{amount:-1},{amount:NaN},{amount:0.05},
  {baseRate:Infinity},{baseRate:0},{baseRate:100.01},{baseRate:1.23456},{mode:'pending'},
  {lowerRate:-1},{lowerRate:14},{lowerRate:NaN},{limit:0},{limit:-2},{used:-1},
  {used:3000001},{used:NaN},{limit:1000000.5}]) assert.ok(run(invalid).error);
for (const amount of [1,199,1200000,1200001,3000000]) {
  const r = run({amount});
  assert.equal(r.covered+r.uncovered,amount);
  assert.equal(r.net+r.withheld,amount);
  assert.equal(r.unused+r.covered,1200000);
}
console.log('NRI property TDS checks passed');
