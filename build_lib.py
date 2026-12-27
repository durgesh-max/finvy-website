# -*- coding: utf-8 -*-
"""Shared helpers for BQP SEO page builders.

Provides: DOMAIN, HEADER, FOOTER, PAGE_STYLE, page(), write_page(), schema helpers."""
import os, json

ROOT = os.path.dirname(os.path.abspath(__file__))
DOMAIN = "https://bharatquantumprospera.com"

NAV_ACTIONS = """  <div class="nav-right">
    <a href="https://wa.me/917801887130?text=Hi%20Durgesh%2C%20I%20would%20like%20to%20book%20a%20call.%20My%20question%3A%20" class="nav-call" target="_blank" rel="noopener">Book a call</a>
    <a href="get-a-quote.html" class="nav-cta">Get a quote</a>
  </div>"""
HEADER = """<header class="site-header" id="siteHeader">
  <a href="index.html" class="logo-mark" aria-label="Bharat Quantum Prospera"><svg class="bqp-mark" width="52" height="34" viewBox="0 0 110 64" aria-hidden="true"><text x="2" y="48" font-family="Inter,system-ui,sans-serif" font-size="46" font-weight="700" letter-spacing="-3" fill="currentColor">bqp<tspan fill="#C2312A" dx="-1">.</tspan></text></svg></a>
  <nav class="nav-pills" id="navPills">
    <a href="services.html" class="nav-pill">Services</a>
    <a href="industries.html" class="nav-pill">Industries</a>
    <a href="about.html" class="nav-pill">About</a>
    <a href="insights.html" class="nav-pill">Insights</a>
  </nav>
""" + NAV_ACTIONS + """
  <button class="nav-toggle" id="navToggle" aria-expanded="false" aria-controls="navPills" aria-label="Menu">Menu</button>
</header>"""

FOOTER = """<footer class="footer">
  <div class="footer-card">
    <div class="footer-inner">
      <div class="footer-top">
        <div class="footer-brand">
          <h3>Bharat Quantum<br/>Prospera</h3>
          <p>A chartered advisory built for founders who think beyond borders.</p>
        </div>
        <div class="footer-col">
          <h5>Services</h5>
          <ul>
            <li><a href="services.html">All Services</a></li>
            <li><a href="us-incorporation.html">US Incorporation</a></li>
            <li><a href="capital-advisory.html">Capital Advisory</a></li>
            <li><a href="fund-raising.html">Fund Raising</a></li>
            <li><a href="ma-transactions.html">M&amp;A Transactions</a></li>
            <li><a href="sme-ipo.html">IPO Services</a></li>
            <li><a href="startup-registration.html">Startup Registration</a></li>
            <li><a href="transfer-pricing.html">Transfer Pricing</a></li>
          </ul>
        </div>
        <div class="footer-col">
          <h5>Firm</h5>
          <ul>
            <li><a href="industries.html">Industries</a></li>
            <li><a href="about.html">About</a></li>
            <li><a href="insights.html">Insights</a></li>
            <li><a href="careers.html">Careers</a></li>
            <li><a href="contact.html">Contact</a></li>
            <li><a href="founder.html">Founder</a></li>
            <li><a href="for-foreign-clients.html">Clients worldwide</a></li>
          </ul>
        </div>
        <div class="footer-col">
          <h5>Reach</h5>
          <ul>
            <li><a href="tel:+917801887130">+91 78018 87130</a></li>
            <li><a href="mailto:info@bharatquantumprospera.com">info@bharatquantumprospera.com</a></li>
            <li>Ahmedabad &middot; Mumbai</li>
            <li>Bengaluru &middot; Rajkot</li>
            <li>Dubai, UAE</li>
          </ul>
        </div>
      </div>
      <div class="footer-bottom">
        <span>&copy; 2026 Bharat Quantum Prospera. All rights reserved.</span>
        <span>Ahmedabad &middot; Est. in Practice</span>
      <span><a href="all-guides.html" style="color:inherit;text-decoration:underline">All guides</a> &middot; <a href="privacy.html" style="color:inherit;text-decoration:underline">Privacy and cookies</a></span></div>
    </div>
  </div>
</footer>"""

PAGE_STYLE = """<style>
  .svc-hero{padding:140px 5vw 72px;max-width:1400px;margin:0 auto}
  .svc-hero .back{display:inline-block;margin-bottom:22px;padding:6px 14px;border:1px solid var(--line-strong);border-radius:4px;font-size:12px;font-weight:500;text-transform:uppercase;letter-spacing:.04em;color:var(--ink-2);text-decoration:none}
  .svc-hero .kicker{font-size:12px;font-weight:600;text-transform:uppercase;letter-spacing:.1em;color:var(--red);margin-bottom:12px}
  .svc-hero h1{font-weight:400;text-transform:uppercase;line-height:1.05;letter-spacing:-.02em;font-size:clamp(32px,4.4vw,58px);color:var(--ink);margin-bottom:22px;max-width:1100px}
  .svc-hero h1 em{font-style:normal;color:var(--red)}
  .svc-hero .lead{font-size:17px;line-height:1.6;color:var(--ink-2);max-width:860px;margin-bottom:28px}
  .svc-hero .cta-row{display:flex;flex-wrap:wrap;gap:12px}
  .svc-hero .cta-row a{display:inline-flex;align-items:center;padding:12px 24px;font-size:14px;font-weight:600;letter-spacing:-.01em;text-decoration:none;border-radius:4px}
  .svc-hero .cta-row .primary{background:var(--red);color:#fff}
  .svc-hero .cta-row .ghost{background:transparent;color:var(--ink);border:1px solid var(--line-strong)}

  .section{padding:0 5vw 20px;max-width:1400px;margin:0 auto}
  .section:first-of-type{padding-top:0}
  .card{background:#fff;border:1px solid var(--border);border-radius:8px;padding:clamp(28px,4vw,48px);margin-bottom:20px}
  .card-label{font-size:12px;font-weight:600;text-transform:uppercase;letter-spacing:.1em;color:var(--red);margin-bottom:14px}
  .card-h2{font-size:clamp(22px,2.8vw,36px);font-weight:400;text-transform:uppercase;letter-spacing:-.02em;line-height:1.1;color:var(--ink);margin-bottom:22px;max-width:1000px}
  .card-h2 em{font-style:normal;color:var(--red)}
  .card-body{font-size:15px;line-height:1.7;color:var(--ink);max-width:900px}
  .card-body p{margin-bottom:1em}
  .card-body strong{font-weight:600}
  .card-body code{background:var(--cream);padding:2px 8px;border-radius:3px;font-size:13px;font-family:'SF Mono',Menlo,monospace}
  .card-body ol,.card-body ul{margin:1em 0 1em 1.4em}
  .card-body li{margin-bottom:.55em}
  .card-body a{color:var(--red);text-decoration:underline;text-underline-offset:3px}

  .faq-item{padding:20px 0;border-bottom:1px solid var(--border)}
  .faq-item:last-child{border-bottom:0}
  .faq-q{font-size:15px;font-weight:600;color:var(--ink);margin-bottom:10px;letter-spacing:-.01em}
  .faq-a{font-size:14px;line-height:1.65;color:var(--ink-2)}

  .cta-card{background:var(--red);color:#fff;padding:clamp(32px,4vw,56px);border-radius:8px;margin-bottom:20px}
  .cta-card .card-label{color:rgba(255,255,255,.78)}
  .cta-card .card-h2{color:#fff}
  .cta-card .card-body{color:rgba(255,255,255,.92)}
  .cta-card .btn-row{margin-top:22px;display:flex;flex-wrap:wrap;gap:10px}
  .cta-card .btn-row a{display:inline-flex;align-items:center;padding:12px 22px;font-size:13px;font-weight:600;letter-spacing:-.01em;text-decoration:none;border-radius:4px}
  .cta-card .btn-row .solid{background:#fff;color:var(--ink)}
  .cta-card .btn-row .outline{background:transparent;color:#fff;border:1px solid rgba(255,255,255,.6)}

  .related-grid{display:grid;grid-template-columns:repeat(auto-fit,minmax(220px,1fr));gap:14px;margin-top:14px}
  .related-item{display:block;padding:22px 20px;background:var(--cream);border:1px solid var(--border);border-radius:6px;text-decoration:none;color:var(--ink)}
  .related-item:hover{border-color:var(--red)}
  .related-item .rl{font-size:11px;text-transform:uppercase;letter-spacing:.08em;color:var(--red);margin-bottom:6px;font-weight:600}
  .related-item .rt{font-size:15px;font-weight:600;color:var(--ink);line-height:1.3}
</style>"""


def ld(obj):
    return '<script type="application/ld+json">' + json.dumps(obj, separators=(',', ':'), ensure_ascii=False) + '</script>'


def breadcrumb(slug, title):
    return ld({
        "@context": "https://schema.org", "@type": "BreadcrumbList",
        "itemListElement": [
            {"@type": "ListItem", "position": 1, "name": "Home", "item": DOMAIN},
            {"@type": "ListItem", "position": 2, "name": "Insights", "item": f"{DOMAIN}/insights.html"},
            {"@type": "ListItem", "position": 3, "name": title, "item": f"{DOMAIN}/{slug}.html"},
        ]
    })


def faq_schema(faqs):
    return ld({
        "@context": "https://schema.org", "@type": "FAQPage",
        "mainEntity": [{"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": a}} for q, a in faqs]
    })


def article_schema(slug, title, desc, *, firm_authored=False):
    return ld({
        "@context": "https://schema.org", "@type": "Article",
        "headline": title, "description": desc, "url": f"{DOMAIN}/{slug}.html",
        "mainEntityOfPage": {"@type": "WebPage", "@id": f"{DOMAIN}/{slug}.html"},
        "image": f"{DOMAIN}/og-cover.png",
        "datePublished": "2026-10-06",
        "dateModified": "2026-10-06",
        "author": {"@type": "Organization", "name": "Bharat Quantum Prospera", "url": DOMAIN} if firm_authored else {
            "@type": "Person",
            "@id": f"{DOMAIN}/#durgesh",
            "name": "CA Durgesh Chavda",
            "url": f"{DOMAIN}/durgesh.html",
            "jobTitle": "Founder & Managing Partner, Bharat Quantum Prospera",
            "hasCredential": [{
                "@type": "EducationalOccupationalCredential",
                "credentialCategory": "Professional Qualification",
                "name": "Chartered Accountant (ICAI, India)"
            }],
            "worksFor": {"@type": "AccountingService", "name": "Bharat Quantum Prospera", "url": DOMAIN},
            "sameAs": ["https://www.linkedin.com/in/ca-durgesh-chavda-bb08a6b0/", "https://www.durgeshchavda.com/"],
            "knowsAbout": ["NRI taxation", "US incorporation", "Delaware C-Corp", "Transaction due diligence", "Forensic audit", "Answer engine optimization (AEO)", "India-US DTAA", "FEMA ODI", "Cross-border tax", "Transfer pricing", "SME IPO"]
        },
        "publisher": {
            "@type": "AccountingService",
            "@id": f"{DOMAIN}/#organization",
            "name": "Bharat Quantum Prospera",
            "url": DOMAIN,
            "logo": {"@type": "ImageObject", "url": f"{DOMAIN}/og-cover.png"}
        },
        "inLanguage": "en"
    })


BYLINE = """<section class="section">
  <div style="max-width:900px;margin:0 auto;padding:16px 0 0;display:flex;gap:16px;align-items:center;border-bottom:1px solid #e5dfd4;padding-bottom:20px">
    <div style="width:48px;height:48px;border-radius:50%;background:#C2312A;color:#fff;display:flex;align-items:center;justify-content:center;font-weight:700;font-size:18px;flex-shrink:0">DC</div>
    <div style="flex:1">
      <p style="font:600 14px Inter,system-ui,sans-serif;color:#1a1613;margin:0;line-height:1.3">Written by <a href="founder.html" style="color:#C2312A;text-decoration:none">CA Durgesh Chavda</a></p>
      <p style="font:400 12px Inter,system-ui,sans-serif;color:#857968;margin:4px 0 0;line-height:1.4">Chartered Accountant (ICAI) &middot; Founder, Bharat Quantum Prospera &middot; NRI taxation, US incorporation, transaction due diligence, forensic audit, AEO, cross-border tax &middot; <a href="https://www.linkedin.com/in/ca-durgesh-chavda-bb08a6b0/" target="_blank" rel="noopener" style="color:#857968;text-decoration:underline">LinkedIn</a></p>
    </div>
  </div>
</section>"""


def _h1_class(html):
    """Smaller hero heading for long titles (rules in bqp.css) so the lead and call button stay on the first screen."""
    import re as _re
    n = len(_re.sub(r'&[a-zA-Z#0-9]+;', 'x', _re.sub(r'<[^>]+>', '', html)))
    return ' class="h1-xlong"' if n > 150 else ' class="h1-long"' if n > 90 else ''


def page(slug, title, description, keywords, hero_kicker, hero_title_html, hero_lead,
         sections, faqs, related, cta_headline, cta_body, howto=None, *, educational=False):
    schemas = [breadcrumb(slug, title.split(' | ')[0]), faq_schema(faqs), article_schema(slug, title, description, firm_authored=educational)]
    if howto:
        schemas.append(ld({
            "@context": "https://schema.org", "@type": "HowTo",
            "name": howto["name"], "description": howto["description"],
            "step": [{"@type": "HowToStep", "position": i + 1, "name": s["name"], "text": s["text"]} for i, s in enumerate(howto["steps"])]
        }))

    sect_html = "\n".join(
        f'<section class="section"><div class="card"><p class="card-label">{lbl}</p><h2 class="card-h2">{h2}</h2><div class="card-body">{body}</div></div></section>'
        for lbl, h2, body in sections
    )

    faq_items = "\n".join(f'<div class="faq-item"><div class="faq-q">{q}</div><div class="faq-a">{a}</div></div>' for q, a in faqs)
    faq_html = f'<section class="section"><div class="card"><p class="card-label">FAQ</p><h2 class="card-h2">Common questions, <em>answered.</em></h2><div class="card-body">{faq_items}</div></div></section>'

    related_items = "\n".join(f'<a href="{h}" class="related-item"><div class="rl">{lbl}</div><div class="rt">{t}</div></a>' for h, lbl, t in related)
    related_html = f'<section class="section"><div class="card"><p class="card-label">Related reading</p><h2 class="card-h2">Keep <em>going.</em></h2><div class="card-body"><div class="related-grid">{related_items}</div></div></div></section>'

    cta_html = f'''<section class="section"><div class="cta-card">
      <p class="card-label">/ Ready when you are</p>
      <h2 class="card-h2">{cta_headline}</h2>
      <div class="card-body"><p>{cta_body}</p></div>
      <div class="btn-row">
        <a href="get-a-quote.html" class="solid">Get a firm quote &rarr;</a>
        <a href="https://wa.me/917801887130" target="_blank" rel="noopener" class="outline">WhatsApp Durgesh</a>
      </div>
    </div></section>'''

    from urllib.parse import quote as _q
    _topic = title.split(' | ')[0][:90]
    fab_wa = "https://wa.me/917801887130?text=" + _q(f"Hi Durgesh, I read your page on {_topic} (bharatquantumprospera.com) and need help with: ")
    fab_em = "mailto:info@bharatquantumprospera.com?subject=" + _q("Enquiry: " + _topic) + "&body=" + _q("Hi Durgesh," + chr(10) * 2 + "I read your page on " + _topic + " and need help with:" + chr(10) * 2 + "My country / city:" + chr(10) + "Deadline:" + chr(10) * 2 + "Thanks")
    hero_actions = '''  <div class="cta-row">
    <a href="https://wa.me/917801887130?text=Hi%20Durgesh%2C%20I%20would%20like%20to%20book%20a%20call.%20My%20question%3A%20" class="primary" target="_blank" rel="noopener">Book a call &rarr;</a>
    <a href="https://wa.me/917801887130" target="_blank" rel="noopener" class="ghost">WhatsApp</a>
    <a href="get-a-quote.html" class="ghost">Get a firm quote</a>
  </div>'''
    floating_contacts = f'''<div class="bqp-cta-fab" role="complementary" aria-label="Contact Bharat Quantum Prospera">
  <a class="bqp-cta-fab__hint" href="https://wa.me/917801887130?text=Hi%20Durgesh%2C%20I%20would%20like%20to%20book%20a%20call.%20My%20question%3A%20" target="_blank" rel="noopener">Talk to a CA →</a>
  <a class="bqp-cta-fab__pill bqp-cta-fab__wa" href="{fab_wa}" target="_blank" rel="noopener" aria-label="WhatsApp Bharat Quantum Prospera">
    <svg viewBox="0 0 24 24" fill="currentColor" aria-hidden="true"><path d="M.057 24l1.687-6.163a11.867 11.867 0 0 1-1.587-5.946C.16 5.335 5.495 0 12.05 0a11.817 11.817 0 0 1 8.413 3.488 11.824 11.824 0 0 1 3.48 8.414c-.003 6.557-5.339 11.892-11.893 11.892a11.9 11.9 0 0 1-5.688-1.448L.057 24zm6.597-3.807c1.676.995 3.276 1.591 5.392 1.592 5.448 0 9.886-4.434 9.889-9.885.002-5.462-4.415-9.89-9.881-9.892-5.452 0-9.887 4.434-9.889 9.884a9.86 9.86 0 0 0 1.51 5.26l-.999 3.648 3.978-1.041zm11.387-5.464c-.074-.124-.272-.198-.57-.347-.296-.149-1.758-.868-2.031-.967-.272-.099-.47-.149-.669.149-.198.297-.768.967-.941 1.165-.173.198-.347.223-.644.074-.297-.149-1.255-.462-2.39-1.475-.883-.788-1.48-1.761-1.653-2.059-.173-.297-.018-.458.13-.606.134-.133.297-.347.446-.521.149-.174.198-.298.298-.497.099-.198.05-.371-.025-.52-.075-.149-.669-1.611-.916-2.207-.242-.579-.487-.5-.669-.51l-.57-.01c-.198 0-.52.074-.792.372-.272.297-1.04 1.016-1.04 2.479 0 1.462 1.065 2.875 1.213 3.074.149.198 2.095 3.2 5.076 4.487.709.306 1.263.489 1.694.626.712.226 1.36.194 1.872.118.571-.085 1.758-.719 2.006-1.413.248-.694.248-1.289.173-1.413z"/></svg>
    WhatsApp
  </a>
  <a class="bqp-cta-fab__pill bqp-cta-fab__email" href="{fab_em}" aria-label="Email Bharat Quantum Prospera">
    <svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" aria-hidden="true"><rect x="2" y="4" width="20" height="16" rx="2"/><path d="m22 7-10 6L2 7"/></svg>
    Email
  </a>
</div>'''
    header, footer, byline = HEADER, FOOTER, BYLINE
    author = "CA Durgesh Chavda, Bharat Quantum Prospera"
    if educational:
        # Firm publications with no promotional panels or individual authorship claim.
        author = "Bharat Quantum Prospera"
        byline = ""
        hero_actions = '<p class="card-body">Bharat Quantum Prospera &middot; Prepared with AI assistance for general information.</p>'
        cta_html = floating_contacts = ""
        header = HEADER.replace(NAV_ACTIONS, '  <div class="nav-right"><a href="contact.html" class="nav-pill">Contact</a></div>')
        footer = FOOTER.replace("A chartered advisory built for founders who think beyond borders.", "Tax and business guides")
    footer += '\n<script src="bqp.js" defer></script>'
    return f"""<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="UTF-8"/>
<meta name="viewport" content="width=device-width, initial-scale=1.0"/>
<link rel="icon" type="image/svg+xml" href="favicon.svg"/>
<title>{title}</title>
<meta name="description" content="{description}"/>
<meta name="keywords" content="{keywords}"/>
<meta name="robots" content="index, follow, max-snippet:-1, max-image-preview:large, max-video-preview:-1"/>
<meta name="author" content="{author}"/>
<link rel="canonical" href="{DOMAIN}/{slug}.html"/>
<link rel="alternate" hreflang="en" href="{DOMAIN}/{slug}.html"/>
<link rel="alternate" hreflang="x-default" href="{DOMAIN}/{slug}.html"/>
<meta property="og:type" content="article"/>
<meta property="og:site_name" content="Bharat Quantum Prospera"/>
<meta property="og:title" content="{title}"/>
<meta property="og:description" content="{description}"/>
<meta property="og:url" content="{DOMAIN}/{slug}.html"/>
<meta property="og:image" content="{DOMAIN}/og-cover.png"/>
<meta name="twitter:card" content="summary_large_image"/>
<meta name="twitter:title" content="{title}"/>
<meta name="twitter:description" content="{description}"/>
<meta name="twitter:image" content="{DOMAIN}/og-cover.png"/>
<link rel="preconnect" href="https://fonts.googleapis.com"/>
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin/>
<link rel="preload" as="style" href="https://fonts.googleapis.com/css2?family=Inter:wght@400;500;600;700&display=swap" onload="this.onload=null;this.rel='stylesheet'"/><noscript><link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Inter:wght@400;500;600;700&display=swap"/></noscript>
<link rel="stylesheet" href="bqp.css"/>
{PAGE_STYLE}
{chr(10).join(schemas)}
<script src="bqp-track.js" defer></script>
</head>
<body>
{header}
<main>
<section class="svc-hero">
  <a href="insights.html" class="back">&larr; All guides</a>
  <p class="kicker">{hero_kicker}</p>
  <h1{_h1_class(hero_title_html)}>{hero_title_html}</h1>
  <p class="lead">{hero_lead}</p>
{hero_actions}
</section>
{byline}
{sect_html}
{cta_html}
{faq_html}
{related_html}
</main>
{footer}
{floating_contacts}
</body>
</html>
"""


def write_page(slug, html, *, newline="\r\n", modified=None):
    from retired_pages import RETIRED, REVIEWED
    if slug in RETIRED:
        print("skipped retired page:", slug)
        return
    if slug in REVIEWED and modified is None:
        print("skipped reviewed page:", slug)
        return
    # Rebuilding templates does not establish a new editorial revision.
    # Supply the verified UTC date for a substantial change at release.
    import datetime, re as _re
    path = os.path.join(ROOT, slug + ".html")
    today = datetime.datetime.now(datetime.timezone.utc).date().isoformat()
    published = today
    previous = None
    if os.path.exists(path):
        with open(path, encoding="utf-8") as source:
            old = source.read()
        for field in ("datePublished", "dateModified"):
            match = _re.search(r'"' + field + r'":\s*"(\d{4}-\d{2}-\d{2})', old)
            if match and field == "datePublished":
                published = match[1]
            elif match:
                previous = match[1]
    if modified is not None:
        if datetime.date.fromisoformat(modified).isoformat() != modified or not published <= modified <= today:
            raise ValueError("Revision must be between publication and today in UTC")
    revision = modified or previous or published
    html = _re.sub(r'("datePublished":\s*")2026-10-06(")', r"\g<1>" + published + r"\2", html)
    html = _re.sub(r'("dateModified":\s*")2026-10-06(")', r"\g<1>" + revision + r"\2", html)
    from return_deadline_note import add_date_note
    html = add_date_note(slug, html)
    from review_strip import add_reviews
    html = add_reviews(html, slug)
    from retired_pages import fix_links
    html = fix_links(html, slug)
    from mobile_whatsapp import add_whatsapp
    html = add_whatsapp(html)
    from compliance_wording import clean as icai_wording  # ICAI 3.1.3B: no "best CA" style claims
    html = icai_wording(html, slug)
    if "fast-ds" in slug:
        from fastds_offer import apply as add_fastds_offer
        html = add_fastds_offer(html)
    with open(path, "w", encoding="utf-8", newline=newline) as f:
        f.write(html)
