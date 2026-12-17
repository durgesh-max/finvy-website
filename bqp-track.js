/* Optional Microsoft Clarity analytics. Navigation and contact links work without analytics. */
(function (root) {
  'use strict';
  var CLARITY_ID = 'zgq0b04kz1';
  var CONSENT_KEY = 'bqp_consent';

  // Legacy "OK" could acknowledge an opt-out notice. Only the current opt-in grants consent.
  function parseChoice(raw) {
    try {
      var saved = JSON.parse(raw);
      if (saved && saved.v === 'denied') return 'denied';
      if (saved && saved.version === 2 && saved.v === 'granted') return 'granted';
    } catch (e) {}
    return null;
  }

  function linkKind(href) {
    if (/wa\.me\/|api\.whatsapp\.com/i.test(href)) return 'whatsapp';
    if (/^mailto:/i.test(href)) return 'email';
    if (/^tel:/i.test(href)) return 'phone';
    if (/book-a-call\.html/i.test(href)) return 'book_call_link';
    if (/topmate\.io\//i.test(href)) return 'topmate_call';
    if (/get-a-quote\.html/i.test(href)) return 'quote_link';
    return '';
  }

  if (typeof module !== 'undefined' && module.exports) {
    module.exports = { parseChoice: parseChoice, linkKind: linkKind };
    return;
  }

  var w = root, d = w.document, loc = w.location;
  if (!d || !loc) return;

  // Older generated pages include this deferred script but omit the menu script.
  // Load only the same site's UI code, independently of consent or analytics.
  if (d.currentScript && d.currentScript.src && d.getElementById('navToggle') &&
      !d.querySelector('script[src="bqp.js"],script[src$="/bqp.js"]')) {
    var ui = d.createElement('script');
    ui.src = new URL('bqp.js', d.currentScript.src).href;
    d.head.appendChild(ui);
  }

  var live = !!CLARITY_ID && loc.protocol !== 'file:' && !/^(localhost|127\.0\.0\.1|\[::1\])$/.test(loc.hostname);
  function read(k) { try { return w.localStorage.getItem(k); } catch (e) { return null; } }
  function store(k, v) { try { if (v === null) w.localStorage.removeItem(k); else w.localStorage.setItem(k, v); } catch (e) {} }

  // Discard legacy referral records, including any stored query, without reading them.
  store('bqp_attr', null);
  var choice = parseChoice(read(CONSENT_KEY));
  var loaded = false, stopped = false;
  // Keep the portal and intake outside analytics. Avoid passing query strings in page or referrer URLs.
  var eligible = live && !/(^|\/)(client-portal(-dashboard)?|us-incorporation-intake)(\.html)?\/?$/i.test(loc.pathname) &&
    !loc.search && !/[?#]/.test(d.referrer || '') && !/[?=&]/.test(loc.hash || '');
  function cl() { if (w.clarity) { try { w.clarity.apply(null, arguments); } catch (e) {} } }

  function start() {
    if (choice !== 'granted' || !eligible || !d.body || loaded || stopped) return;
    // Mask the entire subtree before inserting the tag, including dynamically updated calculator outputs.
    d.body.setAttribute('data-clarity-mask', 'true');
    loaded = true;
    w.clarity = w.clarity || function () { (w.clarity.q = w.clarity.q || []).push(arguments); };
    cl('consentv2', { ad_Storage: 'denied', analytics_Storage: 'granted' });
    var tag = d.createElement('script');
    tag.async = true;
    tag.referrerPolicy = 'no-referrer';
    tag.src = 'https://www.clarity.ms/tag/' + CLARITY_ID;
    d.head.appendChild(tag);
    if (/\/book-a-call\.html$/.test(loc.pathname)) cl('event', 'view_book_a_call');
    if (/\/get-a-quote\.html$/.test(loc.pathname)) cl('event', 'view_get_a_quote');
  }

  function tracking() { return choice === 'granted' && loaded && !stopped; }
  function stop() {
    if (!loaded || stopped) return;
    stopped = true;
    cl('consentv2', { ad_Storage: 'denied', analytics_Storage: 'denied' });
    cl('stop');
  }

  function displayChoice() {
    var status = d.getElementById('bqp-choice-status');
    if (status && status.nodeType === 1) {
      status.textContent = choice === 'granted' ? 'You accepted optional analytics.' :
        choice === 'denied' ? 'You declined optional analytics.' : 'Optional analytics are off until you accept.';
    }
  }
  function hideBanner() {
    var el = d.getElementById('bqp-consent');
    if (el && el.parentNode) el.parentNode.removeChild(el);
  }
  function applyChoice(value) {
    choice = value;
    displayChoice();
    if (choice === 'granted') start();
    else stop();
    if (choice === null) showBanner();
    else hideBanner();
  }
  function setChoice(value) {
    if (value !== 'granted' && value !== 'denied') return;
    store(CONSENT_KEY, JSON.stringify({ version: 2, v: value }));
    applyChoice(value);
  }
  function showBanner() {
    if (!d.body || d.getElementById('bqp-consent')) return;
    if (!d.getElementById('bqp-consent-css')) {
      var st = d.createElement('style'); st.id = 'bqp-consent-css';
      st.textContent = '#bqp-consent{position:fixed;left:14px;bottom:14px;z-index:90;max-width:400px;background:#0E1116;color:#fff;padding:14px 16px;border-radius:10px;box-shadow:0 12px 34px rgba(14,17,22,.28);font:400 13px/1.5 Inter,system-ui,sans-serif}' +
        '#bqp-consent p{margin:0 0 10px;color:#fff}#bqp-consent a{color:#fff;text-decoration:underline}' +
        '#bqp-consent .bqp-consent-row{display:flex;gap:8px}' +
        '#bqp-consent button{flex:1;min-height:44px;padding:8px 14px;border-radius:6px;border:1px solid #fff;background:#fff;color:#0E1116;font:600 13px/1 Inter,system-ui,sans-serif;cursor:pointer}' +
        '#bqp-consent button:focus-visible{outline:2px solid #fff;outline-offset:2px}' +
        '@media (max-width:640px){#bqp-consent{left:10px;right:10px;bottom:86px;max-width:none}}' +
        '@media (max-height:440px){#bqp-consent{bottom:6px;max-height:48vh;overflow:auto}}' +
        '@media print{#bqp-consent{display:none}}';
      d.head.appendChild(st);
    }
    var el = d.createElement('div');
    el.id = 'bqp-consent';
    el.setAttribute('role', 'region');
    el.setAttribute('aria-label', 'Cookie choice');
    el.innerHTML = '<p>Allow Microsoft Clarity cookies and session recording to measure page visits, clicks and scrolling? ' +
      '<a href="privacy.html">Privacy and cookies</a></p>' +
      '<div class="bqp-consent-row"><button type="button" data-bqp-consent="granted">Accept</button>' +
      '<button type="button" data-bqp-consent="denied">Decline</button></div>';
    el.addEventListener('click', function (e) {
      var v = e.target && e.target.getAttribute ? e.target.getAttribute('data-bqp-consent') : null;
      if (v) setChoice(v);
    });
    d.body.appendChild(el);
  }
  w.bqpConsent = {
    open: function () {
      showBanner();
      var first = d.querySelector('#bqp-consent button');
      if (first) first.focus();
    },
    state: function () { return { choice: choice, optIn: true, clarityLoaded: loaded, tracking: tracking() }; }
  };
  function refreshChoice() { applyChoice(parseChoice(read(CONSENT_KEY))); }
  if (w.addEventListener) {
    w.addEventListener('storage', function (e) {
      if (e.key === CONSENT_KEY || e.key === null) refreshChoice();
    });
    w.addEventListener('pageshow', function (e) { if (e.persisted) refreshChoice(); });
  }
  displayChoice();
  if (choice === null) showBanner();
  else start();

  // Count the channel only. Never alter the visitor's contact link or draft.
  d.addEventListener('click', function (e) {
    if (!tracking()) return;
    var a = e.target && e.target.closest ? e.target.closest('a[href]') : null;
    var kind = a && linkKind(a.getAttribute('href') || '');
    if (kind) cl('event', 'lead_' + kind);
  }, true);
})(typeof window !== 'undefined' ? window : this);
