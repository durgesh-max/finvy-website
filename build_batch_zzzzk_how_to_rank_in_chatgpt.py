# -*- coding: utf-8 -*-
"""Batch ZZZZK (8 Dec 2026): How to rank in ChatGPT (appear and get cited in ChatGPT search answers) - what OpenAI documents
(OAI-SearchBot access, GPTBot vs OAI-SearchBot vs ChatGPT-User, robots.txt pick-up time, utm_source=chatgpt.com referral tracking) and the
content and entity work that helps professional and B2B firms.
Priority sweep ac408 (8 Dec) found 'how to rank in chatgpt' (+ 2026 / answers / results / higher / website) in all 7 markets (coverage
0.33-0.40); site has GEO, AI Overviews, Perplexity, GEO audit and LLM SEO pages but no ChatGPT how-to (user priority: AEO / GEO services).
Sourced: OpenAI Overview of OpenAI Crawlers (developers.openai.com/api/docs/bots) - OAI-SearchBot surfaces websites in ChatGPT search
features; sites opted out of OAI-SearchBot do not appear in ChatGPT search answers but can still appear as navigational links; robots.txt
changes can take about 24 hours to take effect for search; GPTBot is the training crawler and can be disallowed separately; ChatGPT-User
(user-initiated actions) is not used to decide whether content appears in search. OpenAI Publishers and Developers FAQ - make sure
OAI-SearchBot is not blocked; ChatGPT adds utm_source=chatgpt.com to referral URLs so traffic can be tracked in analytics.
Corroborated: Search Engine Roundtable, Oncrawl. No claim about Bing index use or paid placement (not verified). No 'rank first' promises.
No fees."""
import advisory_lib as A
from advisory_lib import ul, table, call_box, sources
from build_lib import page, write_page

A.UPDATED = "Last updated: 8 December 2026."
SLUG = "how-to-rank-in-chatgpt-2026-get-your-firm-cited-in-chatgpt-search-answers-oai-searchbot-vs-gptbot-robots-txt-utm-source-chatgpt-entity-answer-first-pages"

P = {
    "aeo": "aeo-services-ai-search-visibility-firm.html",
    "geo": "generative-engine-optimization-geo-for-professional-and-b2b-firms-2026-what-it-is-vs-seo-and-aeo-kdd-2024-research-entity-answer-first-schema.html",
    "audit": "geo-audit-template-checklist-for-professional-and-b2b-firms-2026-entity-ai-crawler-access-gptbot-claudebot-content-schema-ai-answer-sampling.html",
    "pplx": "perplexity-seo-for-professional-and-b2b-firms-2026-how-perplexity-cites-sources-perplexitybot-vs-perplexity-user-robots-txt-what-helps-how-to-measure.html",
    "aio": "google-ai-overview-optimization-for-professional-and-b2b-firms-2026-how-to-get-cited-in-ai-overviews-and-ai-mode-what-google-says-indexed-snippet-eligible-search-console.html",
    "llm": "llm-seo-services-what-an-llm-seo-agency-does-vs-seo-aeo-geo-questions-to-ask-red-flags-scaled-content-abuse-for-professional-b2b-firms-2026.html",
    "ca": "seo-for-chartered-accountants-and-ca-firms-2026-google-business-profile-relevance-distance-prominence-ai-search-answer-first-pages-icai-website-advertising-rules.html",
}
def L(k, t):
    return f'<a href="{P[k]}">{t}</a>'

C = ("WhatsApp +91 78018 87130 or email info@bharatquantumprospera.com with your website, the services you want to be found for, the markets you serve "
     "and two or three questions you want ChatGPT to answer with your firm. Or book a call directly.")
PAGES = [dict(
    slug=SLUG,
    title="How to Rank in ChatGPT (2026): Getting Your Firm Cited in ChatGPT Search Answers",
    em="There is no ranking button - let OAI-SearchBot in, then publish the clearest answer with your name on it.",
    kicker="/ Professional, advisory and B2B firms &middot; AEO, GEO and AI search visibility &middot; Updated 2026-12-08",
    lead=("<strong>No one can guarantee a ChatGPT citation, and there is no ranking button. To be cited in ChatGPT search answers, OpenAI's documentation says your site must not block OAI-SearchBot, the crawler that surfaces websites in ChatGPT search; sites that opt out do not appear in search answers, though they can still show as navigational links. GPTBot is a separate crawler for model training, so you can block GPTBot and still allow OAI-SearchBot. Robots.txt changes can take about 24 hours to take effect for search, and ChatGPT adds utm_source=chatgpt.com to referral links so you can measure the traffic. "
          "Beyond access, what helps is the same work behind answer engine and generative engine optimisation: answer-first pages that state the answer in the first lines, a clear entity (who you are, where, what you do, consistent across the web), specific facts with sources, and structured data. "
          "CA Durgesh Chavda's team runs AEO and GEO programmes for professional and B2B firms - crawler access, entity work, answer-first pages and monthly AI answer sampling.</strong>"),
    sections=[
        ("/ OpenAI's crawlers - what each one controls", "From OpenAI's crawler documentation.",
         table(["User agent", "What it does", "Effect of blocking it"], [
             ["OAI-SearchBot", "Surfaces websites in ChatGPT search features", "No ChatGPT search answers - navigational links only"],
             ["GPTBot", "Crawls content that may be used to train models", "Content kept out of training; search not affected"],
             ["ChatGPT-User", "Fetches pages for user-initiated actions", "Not used to decide search appearance"]])
         + ul("<strong>Check robots.txt first:</strong> a blanket block, or a firewall or CDN rule that blocks bots, can keep you out of ChatGPT search.",
              "<strong>Allow time:</strong> OpenAI says robots.txt changes can take about 24 hours to apply for search.",
              "<strong>Measure:</strong> filter analytics for utm_source=chatgpt.com referrals.",
              "<strong>Full crawler and entity check:</strong> see the " + L("audit", "GEO audit checklist") + ".")),
        ("/ What helps your firm get cited", "Work that answer engines can actually use - no shortcuts.",
         ul("<strong>Answer-first pages:</strong> one question per page, the direct answer in the first two or three sentences, then detail, sources and FAQs - see " + L("geo", "generative engine optimisation") + ".",
            "<strong>Entity clarity:</strong> the same firm name, people, address and services on your site, profiles and directories, with Organization and Person structured data.",
            "<strong>Specific, sourced facts:</strong> dates, thresholds and rules with the source named, updated when they change.",
            "<strong>Other engines:</strong> see " + L("aio", "Google AI Overviews") + " and " + L("pplx", "Perplexity SEO") + ".",
            "<strong>Avoid:</strong> mass-produced thin pages, fake reviews and link schemes - see the red flags in " + L("llm", "LLM SEO services") + ".",
            "<strong>Regulated professions:</strong> stay within your professional body's advertising rules - see " + L("ca", "SEO for chartered accountants") + ".")
         + call_box("ChatGPT and AI search visibility", ["Crawler and robots.txt check",
                                                        "Entity and structured data work",
                                                        "Answer-first service pages",
                                                        "Monthly AI answer sampling",
                                                        "ChatGPT referral tracking set-up"],
                    "Website, services, markets.")
         + sources("OpenAI - Overview of OpenAI Crawlers (OAI-SearchBot, GPTBot, ChatGPT-User); OpenAI Help Center - Publishers and Developers FAQ; Search Engine Roundtable and Oncrawl on OpenAI crawlers; site guides on GEO, AI Overviews, Perplexity and the GEO audit.")),
    ],
    faqs=[("How do I rank in ChatGPT?", "Make sure OAI-SearchBot is not blocked, then publish answer-first pages with clear entity information and specific, sourced facts. No one can guarantee a citation."),
          ("Which OpenAI crawler controls ChatGPT search?", "OAI-SearchBot. OpenAI says sites that opt out of it do not appear in ChatGPT search answers, though they can still appear as navigational links."),
          ("If I block GPTBot, will I disappear from ChatGPT search?", "No. GPTBot is the training crawler. Search appearance depends on OAI-SearchBot, which can be allowed separately."),
          ("How long does a robots.txt change take to work?", "OpenAI says about 24 hours for search."),
          ("How can I see traffic from ChatGPT?", "ChatGPT adds utm_source=chatgpt.com to referral links, so you can filter for it in your analytics."),
          ("What should I send to start?", "WhatsApp +91 78018 87130 or email info@bharatquantumprospera.com with your website, services and markets. Or book a call directly.")],
    related=[(P["aeo"], "AEO services for AI search visibility"),
             (P["geo"], "Generative engine optimisation (GEO)"),
             (P["pplx"], "Perplexity SEO"),
             (P["aio"], "Google AI Overview optimisation")],
    cta_h="Want ChatGPT to cite your firm?", cta_b=C,
    keywords="how to rank in chatgpt, how to rank in chatgpt 2026, how to rank higher in chatgpt, how to rank website in chatgpt, how to rank in chatgpt answers, chatgpt search seo, oai-searchbot, gptbot vs oai-searchbot, chatgpt-user, utm_source=chatgpt.com, get cited by chatgpt, aeo services, geo services",
    desc="How to rank in ChatGPT (2026): allow OAI-SearchBot (not GPTBot) for ChatGPT search, robots.txt takes about 24 hours, track utm_source=chatgpt.com, and the answer-first, entity and sourcing work that gets firms cited.",
    howto={"name": "How to get your website cited in ChatGPT search", "description": "Open, answer, clarify, measure.", "steps": [
        {"name": "Open", "text": "Check robots.txt and firewall rules so OAI-SearchBot can crawl your site."},
        {"name": "Answer", "text": "Publish answer-first pages for the questions clients ask, with sources and FAQs."},
        {"name": "Clarify", "text": "Keep your firm, people and services consistent across your site and profiles, with structured data."},
        {"name": "Measure", "text": "Track utm_source=chatgpt.com referrals and sample ChatGPT answers each month."}]})]

for p in PAGES:
    html = page(slug=p["slug"], title=p["title"], description=p["desc"], keywords=p["keywords"], hero_kicker=p["kicker"],
                hero_title_html=f'{p["title"]}, <em>{p["em"]}</em>', hero_lead=p["lead"], sections=p["sections"], faqs=p["faqs"],
                related=[(h, "Related", t) for h, t in p["related"]], cta_headline=p["cta_h"], cta_body=p["cta_b"], howto=p["howto"])
    write_page(p["slug"], html)
print("Batch ZZZZK complete")
