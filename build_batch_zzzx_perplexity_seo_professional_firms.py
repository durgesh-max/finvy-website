# -*- coding: utf-8 -*-
"""Batch ZZZX (8 Dec 2026): Perplexity SEO for professional and B2B firms - how Perplexity finds and cites sources, PerplexityBot vs
Perplexity-User and robots.txt, what helps a firm get cited, the crawler-compliance dispute, and how to measure - priority sweep ac401 (8 Dec) found
'perplexity seo', 'perplexity seo tool', 'perplexity computer seo' in all 7 markets (coverage 0.33-0.50); site GEO / AEO pages mention Perplexity
only in passing (user priority: AEO / GEO / SEO services).
Verified / sourced: Perplexity docs (Perplexity crawlers; PerplexityBot) and Perplexity Help Center technical FAQ - PerplexityBot is the crawler
used to surface and link websites in Perplexity search results; sites should allow it in robots.txt (and its published IP ranges in firewalls) to
appear; a site that disallows PerplexityBot will not have its text indexed by it; Perplexity says it does not build foundation models, so content
is not used for AI model pre-training. Perplexity-User fetches pages when a user asks; Perplexity's docs say it generally ignores robots.txt because
the fetch is user-requested (third-party guides differ - attributed to Perplexity). Cloudflare (blog) alleged undeclared crawling that evaded
no-crawl directives; Perplexity disputed it - stated as a reported dispute. Perplexity answers show linked source citations (product behaviour).
No tool rankings, no prices."""
import advisory_lib as A
from advisory_lib import ul, table, call_box, sources
from build_lib import page, write_page

A.UPDATED = "Last updated: 8 December 2026."
SLUG = "perplexity-seo-for-professional-and-b2b-firms-2026-how-perplexity-cites-sources-perplexitybot-vs-perplexity-user-robots-txt-what-helps-how-to-measure"

P = {
    "geo": "generative-engine-optimization-geo-for-professional-and-b2b-firms-2026-what-it-is-vs-seo-and-aeo-kdd-2024-research-entity-answer-first-schema.html",
    "aeo": "aeo-services-ai-search-visibility-firm.html",
    "aio": "google-ai-overview-optimization-for-professional-and-b2b-firms-2026-how-to-get-cited-in-ai-overviews-and-ai-mode-what-google-says-indexed-snippet-eligible-search-console.html",
    "audit": "geo-audit-template-checklist-for-professional-and-b2b-firms-2026-entity-ai-crawler-access-gptbot-claudebot-content-schema-ai-answer-sampling.html",
    "track": "ai-visibility-tracking-what-to-measure-manual-method-and-how-to-choose-an-ai-visibility-monitoring-tool-for-professional-b2b-firms-2026.html",
    "llm": "llm-seo-services-what-an-llm-seo-agency-does-vs-seo-aeo-geo-questions-to-ask-red-flags-scaled-content-abuse-for-professional-b2b-firms-2026.html",
}
def L(k, t):
    return f'<a href="{P[k]}">{t}</a>'

C = ("WhatsApp +91 78018 87130 or email info@bharatquantumprospera.com with your website, the questions clients ask before hiring you, and "
     "your current robots.txt. Or book a call directly.")
PAGES = [dict(
    slug=SLUG,
    title="Perplexity SEO for Professional and B2B Firms (2026): How Perplexity Finds and Cites Sources, PerplexityBot vs Perplexity-User and robots.txt, What Helps You Get Cited, and How to Measure It",
    em="Perplexity answers with linked citations - if PerplexityBot cannot reach your pages, it cannot cite them.",
    kicker="/ CA, law, consulting and B2B firms that want to be cited in Perplexity answers &middot; AEO / GEO / SEO services &middot; Updated 2026-12-08",
    lead=("<strong>Perplexity answers questions by searching the web and showing the sources it used as linked citations, so a firm's chance of being cited starts with being crawlable and indexable by Perplexity. Its documentation says PerplexityBot is the crawler that surfaces and links websites in Perplexity search results, that sites should allow it in robots.txt (and its published IP ranges in any firewall) to appear, and that it will not index text from a site that disallows it. "
          "A second agent, Perplexity-User, fetches pages when a user asks about them; Perplexity's documentation says it generally ignores robots.txt because the fetch is user-requested. Perplexity also says it does not build foundation models, so crawled content is not used for model pre-training. Cloudflare has publicly alleged undeclared crawling by Perplexity, which Perplexity disputes - a reason to check your own server logs. "
          "Beyond access, what helps is what helps any AI answer engine: a direct answer near the top of the page, accurate and current facts with sources, a named expert author, and a consistent firm identity across the web. "
          "CA Durgesh Chavda's team sets up crawler access, rewrites key pages answer-first and tracks citations for professional and B2B firms - without shortcuts.</strong>"),
    sections=[
        ("/ Perplexity's two agents and your robots.txt", "As described in Perplexity's documentation.",
         table(["Agent", "What it does", "robots.txt", "What to do"], [
             ["PerplexityBot", "Crawls to surface and link sites in Perplexity results", "Respects it, per Perplexity", "Allow it if you want to be cited; allow its IP ranges in firewalls"],
             ["Perplexity-User", "Fetches a page when a user asks", "Generally ignored, per Perplexity (user-requested)", "Expect visits; monitor logs"],
             ["Model training", "Perplexity says it does not build foundation models", "Not applicable", "Separate from other AI crawler decisions"],
             ["Compliance dispute", "Cloudflare alleged undeclared crawling; Perplexity disputes", "Contested", "Check your own logs and firewall rules"]])
         + ul("<strong>Other AI crawlers and access checks:</strong> see " + L("audit", "the GEO audit checklist") + ".",
              "<strong>Google's AI answers work differently:</strong> see " + L("aio", "Google AI Overview optimization") + ".")),
        ("/ What helps a professional firm get cited", "Access first, then answers, then trust signals.",
         ul("<strong>Allow access:</strong> confirm robots.txt and firewall or CDN bot settings do not block PerplexityBot.",
            "<strong>Answer the real questions:</strong> one page per client question, with the answer in the first lines.",
            "<strong>Cite and date:</strong> link primary sources and keep figures current - stale facts lose citations.",
            "<strong>Show the expert:</strong> named author, credentials and matching profiles elsewhere.",
            "<strong>Avoid shortcuts:</strong> mass thin pages and paid placement schemes are risky - see " + L("llm", "LLM SEO red flags") + ".",
            "<strong>Measure:</strong> sample your key questions in Perplexity monthly and log citations - see " + L("track", "AI visibility tracking") + ".")
         + call_box("Perplexity readiness", ["robots.txt and firewall bot check",
                                              "Client-question map",
                                              "Answer-first page rewrites",
                                              "Author and entity clean-up",
                                              "Monthly citation sampling"],
                    "Website, client questions, robots.txt.")
         + sources("Perplexity documentation - Perplexity crawlers and PerplexityBot; Perplexity Help Center - How does Perplexity follow robots.txt; Cloudflare blog on undeclared crawling (and Perplexity's response); site guides on GEO, AEO and AI visibility.")),
    ],
    faqs=[("How do I get my firm cited by Perplexity?", "Make sure PerplexityBot can crawl your site, then publish clear, accurate, answer-first pages with sources and a named expert author on the questions clients actually ask."),
          ("Should I allow PerplexityBot in robots.txt?", "If you want to appear and be cited in Perplexity results, yes - Perplexity says it will not index text from sites that disallow PerplexityBot."),
          ("What is Perplexity-User?", "The agent Perplexity uses to fetch a page when a user asks about it; Perplexity's documentation says it generally ignores robots.txt because the fetch is user-requested."),
          ("Does Perplexity train AI models on my content?", "Perplexity says it does not build foundation models, so content is not used for model pre-training."),
          ("How do I measure Perplexity visibility?", "Run your key client questions in Perplexity regularly, record whether and how your pages are cited, and watch server logs and enquiries."),
          ("What should I send to start?", "WhatsApp +91 78018 87130 or email info@bharatquantumprospera.com with your website and client questions. Or book a call directly.")],
    related=[(P["geo"], "Generative engine optimization (GEO)"),
             (P["aio"], "Google AI Overview optimization"),
             (P["audit"], "GEO audit checklist"),
             (P["aeo"], "AEO services")],
    cta_h="Want your firm cited in Perplexity?", cta_b=C,
    keywords="perplexity seo, perplexity seo for professional firms, how to get cited by perplexity, perplexitybot robots.txt, perplexity-user robots.txt, perplexity ai search optimization, perplexity seo for accountants, perplexity seo for law firms, geo services perplexity, aeo perplexity citations",
    desc="Perplexity SEO for professional and B2B firms (2026): how Perplexity cites sources, PerplexityBot vs Perplexity-User and robots.txt (per Perplexity docs), the Cloudflare crawling dispute, what helps a firm get cited, and how to measure it.",
    howto={"name": "How to prepare a professional firm for Perplexity", "description": "Allow, answer, prove, measure.", "steps": [
        {"name": "Allow", "text": "Check robots.txt and firewall settings so PerplexityBot can crawl your key pages."},
        {"name": "Answer", "text": "Write one answer-first page per client question with sources."},
        {"name": "Prove", "text": "Add a named expert author and keep firm details consistent across the web."},
        {"name": "Measure", "text": "Sample key questions in Perplexity monthly and log citations and enquiries."}]})]

for p in PAGES:
    html = page(slug=p["slug"], title=p["title"], description=p["desc"], keywords=p["keywords"], hero_kicker=p["kicker"],
                hero_title_html=f'{p["title"]}, <em>{p["em"]}</em>', hero_lead=p["lead"], sections=p["sections"], faqs=p["faqs"],
                related=[(h, "Related", t) for h, t in p["related"]], cta_headline=p["cta_h"], cta_body=p["cta_b"], howto=p["howto"])
    write_page(p["slug"], html)
print("Batch ZZZX complete")
