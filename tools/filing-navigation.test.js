// Run with node tools/filing-navigation.test.js from the website root.
const assert = require("node:assert/strict");
const fs = require("node:fs");
const vm = require("node:vm");

const home = fs.readFileSync("index.html", "utf8");
const [script] = [...home.matchAll(/<script>([\s\S]*?)<\/script>/g)]
  .map(m => m[1]).filter(s => s.includes("itrDue"));
const fallback = [...home.matchAll(/<span id="itrDue">([\s\S]*?)<\/span>/g)][0][1];
function notice(instant) {
  const links = [...fallback.matchAll(/href="([^"]+)"[^>]*>([^<]+)/g)]
    .map(m => ({href: m[1], textContent: m[2]}));
  vm.runInNewContext(script, {
    Date: {now: () => Date.parse(instant), parse: Date.parse},
    document: {getElementById: () => ({querySelectorAll: () => links})}
  });
  for (const a of links) assert.ok(fs.existsSync(a.href));
  return links;
}
assert.match(notice("2026-12-31T18:29:59Z")[0].textContent, /Belated ITR/);
for (const time of ["2026-12-31T18:30:00Z", "2027-03-31T18:29:59Z"]) {
  const links = notice(time);
  assert.match(links[0].textContent, /Revised ITR/);
  assert.match(links[1].href, /^fast-ds-payment-/);
}
assert.doesNotMatch(notice("2027-03-31T18:30:00Z")[0].textContent, /Revised ITR/);

// Check that older templates can load the menu without enabling analytics.
const loader = fs.readFileSync("bqp-track.js", "utf8");
for (const [toggle, present] of [[true, false], [true, true], [false, false]]) {
  const added = [];
  const document = {
    currentScript: {src: "https://example.org/site/bqp-track.js"},
    getElementById: () => toggle, querySelector: () => present,
    createElement: () => ({}), head: {appendChild: node => added.push(node.src)},
    addEventListener() {}
  };
  const window = {document, location: new URL("https://example.org/"),
    localStorage: {getItem: () => '{"v":"denied"}'}};
  vm.runInNewContext(loader, {window, URL});
  assert.deepEqual(added, toggle && !present ? ["https://example.org/site/bqp.js"] : []);
  assert.equal(window.bqpConsent.state().clarityLoaded, false);
}
console.log("Passed four IST date checks and three menu loading checks");
