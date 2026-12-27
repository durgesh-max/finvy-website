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
  for (const a of links) assert.ok(fs.existsSync(a.href.split("#")[0]));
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

// Legacy templates share one static note. Independently updated articles have their own links.
const filing = fs.readFileSync('fast-ds-2026-filing-help-chartered-accountant.html', 'utf8');
assert.match(filing, /31 December 2026 is the deadline for the Form 1 declaration/);
assert.match(filing, /31 March 2027/);
assert.match(filing, /31 May 2027/);
assert.doesNotMatch(filing, /Payment Before 31 December|wa\.me\//i);
const notes = new Set();
for (const file of fs.readdirSync('.').filter(f => f.includes('fast-ds') && f.endsWith('.html'))) {
  const source = fs.readFileSync(file, 'utf8');
  assert.doesNotMatch(source, /id="fdsOffer"|bqp-fastds-offer|FAST-DS Self-Check Kit/i, file);
  const matches = [...source.matchAll(/<p [^>]*data-update="fastds-dates"[^>]*>(.*?)<\/p>/gs)];
  assert.ok(matches.length <= 1, file);
  if (!matches.length) continue;
  const note = matches[0][1];
  assert.match(note, /Form 2 order/);
  assert.doesNotMatch(note, /wa\.me|<script|48 hours/i);
  const links = [...note.matchAll(/href="([^"]+)"/g)].map(m => m[1]);
  assert.equal(links.length, 2);
  assert.match(links[0], /^fast-ds-payment-/);
  assert.match(links[1], /^fast-ds-2026-faq-/);
  for (const link of links) assert.ok(fs.existsSync(link), link);
  notes.add(note);
}
assert.ok(notes.size <= 1, 'Shared FAST-DS filing notes disagree');
console.log('Passed FAST-DS filing guide and shared date note checks');
