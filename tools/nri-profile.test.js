// Run after editing durgesh.html. The old founder URL remains usable for existing links.
const assert = require('node:assert/strict');
const fs = require('node:fs');
const path = require('node:path');
const read = file => fs.readFileSync(path.join(__dirname, '..', file), 'utf8');
const profile = read('durgesh.html');
const canonical = 'https://bharatquantumprospera.com/durgesh.html';
assert.equal(read('founder.html') === profile, true, 'Sync founder.html with durgesh.html');
assert(profile.includes('id="contact"'));
assert(profile.includes('rel="canonical" href="' + canonical + '"'));
assert(!read('sitemap.xml').includes('/founder.html</loc>'));
assert(read('sitemap.xml').includes(canonical + '</loc>'));
const schemas = markup => Array.from(
  markup.matchAll(/<script type="application\/ld\+json">([\s\S]*?)<\/script>/g),
  m => JSON.parse(m[1])
);
const page = schemas(profile).find(s => s['@type'] === 'ProfilePage');
assert.match(page.dateModified, /^\d{4}-\d{2}-\d{2}T\d{2}:\d{2}:\d{2}(?:Z|[+-]\d{2}:\d{2})$/);
assert(Number.isFinite(Date.parse(page.dateModified)));
assert.equal(page.mainEntity['@type'], 'Person');
assert.equal(page.mainEntity.url, canonical);
assert.equal(page.mainEntity.worksFor['@id'], page.publisher['@id']);
assert.equal(page.mainEntity.name, 'Durgesh Chavda');
assert.doesNotMatch(profile, /speciali[sz]|best ca|elite|testimonial/i);
const href = profile.match(/href="(ca-for-nri-in-india-[^"]+\.html)"/)[1];
const guide = read(href);
assert(guide.includes('href="durgesh.html"'));
assert.equal(schemas(guide).find(s => s['@type'] === 'Article').author.name, 'Bharat Quantum Prospera');
assert(read('nri-taxation-india-complete-guide.html').includes('href="' + href + '"'));
assert(read('insights.html').includes('href="' + href + '"'));
for (const file of [profile, guide]) assert(file.includes('AI assistance'));
for (const slug of [
  'best-ca-for-nri-tax-return-filing-india-2026',
  'which-ca-is-best-for-nri-tax-filing-india'
]) {
  const article = read(slug + '.html');
  assert.doesNotMatch(article, /speciali[sz]|best ca|generalist|superior|testimonial|wa\.me|firm quote/i);
  assert(article.includes('href="durgesh.html"'));
  assert(article.includes('AI assistance'));
  assert.equal(schemas(article).find(s => s['@type'] === 'Article').author.name, 'Bharat Quantum Prospera');
  assert(read('insights.html').includes('href="' + slug + '.html"'));
}
console.log('Passed profile, canonical URL, guide links, authorship and disclosure checks');
