// Run with node tools/bqp-track.test.js. No network requests or form delivery.
const assert = require('node:assert/strict');
const fs = require('node:fs');
const vm = require('node:vm');
const {linkKind, parseChoice} = require('../bqp-track.js');
const loader = fs.readFileSync('bqp-track.js', 'utf8');
const key = 'bqp_consent';
const accepted = '{"version":2,"v":"granted"}';
const declined = '{"v":"denied"}';
const marker = 'synthetic-query-marker';

function fixture({url = 'https://example.org/page.html', saved, referrer = '', blocked = false} = {}) {
  const local = new Map([['bqp_attr', marker], [key, saved]]);
  const nodes = new Map(), handlers = {}, tags = [], bodyAttrs = {};
  function append(node) {
    if (node.src) {
      assert.equal(bodyAttrs['data-clarity-mask'], 'true');
      assert.equal(win.clarity.q[0][0], 'consentv2');
      tags.push(node.src);
    }
    if (node.id) nodes.set(node.id, node);
    node.parentNode = {removeChild: child => nodes.delete(child.id)};
  }
  const doc = {
    body: {appendChild: append, setAttribute: (k, v) => {bodyAttrs[k] = v;}},
    head: {appendChild: append}, referrer,
    getElementById: id => nodes.get(id), querySelector: () => null,
    createElement: () => ({setAttribute() {}, addEventListener(k, cb) {this[k] = cb;}}),
    addEventListener(k, cb) {handlers[k] = cb;}
  };
  const win = {
    document: doc, location: new URL(url),
    localStorage: {
      getItem(k) {if (blocked) throw Error(); assert.equal(k, key); return local.get(k);},
      setItem(k, v) {if (blocked) throw Error(); assert.equal(k, key); local.set(k, v);},
      removeItem(k) {if (blocked) throw Error(); local.delete(k);}
    },
    addEventListener(k, cb) {handlers[k] = cb;}
  };
  vm.runInNewContext(loader, {window: win, URL});
  return {
    win, local, tags, handlers,
    state: win.bqpConsent.state,
    banner: () => nodes.has('bqp-consent'),
    choose(value) {
      win.bqpConsent.open();
      nodes.get('bqp-consent').click({target: {getAttribute: () => value}});
    },
    click(href) {
      // A read-only anchor ensures that our listener cannot silently edit the link.
      handlers.click({target: {closest: () => ({getAttribute: () => href})}});
    }
  };
}
for (const [href, kind] of [
  ['mailto:test@example.org','email'], ['tel:123','phone'], ['https://wa.me/123','whatsapp'],
  ['get-a-quote.html','quote_link'], ['book-a-call.html','book_call_link'], ['about.html','']
]) assert.equal(linkKind(href),kind);
for (const saved of [undefined, 'null', 'bad json', '{"v":"granted"}', '{"v":"other"}']) {
  assert.equal(parseChoice(saved), null);
  const f = fixture({saved});
  assert.ok(f.banner());
  assert.equal(f.local.has('bqp_attr'),false);
  f.click('https://wa.me/123');
  assert.equal(f.win.clarity, undefined);
  f.choose('denied');
  assert.equal(f.tags.length, 0);
  assert.equal(parseChoice(f.local.get(key)), 'denied');
  assert.equal(f.banner(), false);
}
assert.equal(fixture({saved:declined}).banner(),false);
const f = fixture({saved:declined});
f.choose('granted');
f.choose('granted');
assert.equal(f.tags.length,1);
assert.equal(parseChoice(f.local.get(key)), 'granted');
assert.equal(f.state().tracking,true);
f.click('https://wa.me/123?text=' + marker);
f.click('mailto:test@example.org');
const calls = () => Array.from(f.win.clarity.q, args => Array.from(args));
assert.deepEqual(calls().map(args => args[0]),['consentv2','event','event']);
assert.equal(calls()[0][1].ad_Storage,'denied');
assert.equal(calls()[0][1].analytics_Storage,'granted');
assert.equal(calls()[1][1],'lead_whatsapp');
assert.equal(calls()[2][1],'lead_email');
assert.ok(!JSON.stringify(calls()).includes(marker));
f.choose('denied');
assert.equal(f.state().tracking,false);
assert.equal(calls()[3][1].analytics_Storage,'denied');
assert.equal(calls()[4][0],'stop');
f.click('mailto:test@example.org');
assert.equal(calls().length,5);
for (const event of ['storage','pageshow']) {
  const other = fixture({saved:accepted});
  assert.ok(other.state().tracking);
  other.local.delete(key);
  other.handlers[event]({key:null,persisted:true});
  assert.equal(other.state().tracking,false);
  assert.ok(other.banner());
}
for (const url of ['file:///test.html','http://localhost/','http://127.0.0.1/',
  'https://example.org/client-portal.html','https://example.org/client-portal-dashboard.html',
  'https://example.org/us-incorporation-intake.html','https://example.org/?q='+marker,
  'https://example.org/#email='+marker]) {
  assert.equal(fixture({saved:accepted,url}).tags.length,0,url);
}
const referred = fixture({saved:accepted,referrer:'https://example.net/?q='+marker});
referred.click('mailto:test@example.org');
assert.equal(referred.tags.length,0);
assert.equal(referred.win.bqpRef,undefined);
const blocked = fixture({blocked:true});
assert.equal(blocked.tags.length,0);
blocked.choose('denied');
assert.equal(blocked.tags.length,0);

// Exercise the actual draft builders with synthetic text and in-memory output only.
for (const [file, name] of [['book-a-call.html','requestCall'],['get-a-quote.html','submitQuote']]) {
  const html = fs.readFileSync(file,'utf8');
  const code = [...html.matchAll(/<script>([\s\S]+?)<\/script>/g)].map(m=>m[1]).find(x=>x.includes('function '+name+'('));
  for (const tracking of [false,true]) {
    const events = [];
    let url = '';
    const location = {search:'?from='+marker};
    const ctx = {
      document:{getElementById:id=>({value:id==='q_from'?marker:'sample',style:{}})},
      window:{location, bqpRef:()=>marker, open:s=>{url=s;}, bqpConsent:{state:()=>({tracking})}},
      location, URLSearchParams, clarity:(...args)=>events.push(args)
    };
    vm.runInNewContext(code,ctx);
    ctx[name]('wa');
    ctx[name]('email');
    for (const draft of [url,location.href]) {
      assert.match(decodeURIComponent(draft),/Name: sample/);
      assert.ok(!draft.includes(marker));
    }
    assert.equal(events.length,tracking?2:0);
    assert.ok(events.every(([kind,value])=>kind==='event' && !value.includes('sample')));
  }
}
console.log('Passed opt-in, masking order, revocation, private pages, link clicks and four draft scenarios');
