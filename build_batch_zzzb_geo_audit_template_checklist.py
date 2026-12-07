# -*- coding: utf-8 -*-
"""Batch ZZZB (7 Dec 2026): GEO audit template - a step-by-step checklist for professional and B2B firms (entity, crawl access for AI bots, content,
structured data, off-site signals, AI-answer sampling, measurement) - priority sweep ac392 (7 Dec) found 'geo audit template' in all 7 markets
(coverage 0.33); site has GEO method pages but no audit template (user priority: AEO / GEO services).
Verified / sourced: main AI crawler user agents include GPTBot (OpenAI training), OAI-SearchBot (ChatGPT search), ClaudeBot (Anthropic), Claude-
SearchBot, PerplexityBot (Perplexity search index), CCBot, Meta-ExternalAgent and DuckAssistBot; Google-Extended is Google's token for AI crawling
controls (scope not restated); user-triggered fetchers such as ChatGPT-User may not follow robots.txt; robots.txt compliance is voluntary (Search
Engine Journal AI crawler list; Hostinger; Contently 2026; flaviocopes; OpenAI note via guides) - operators change names, check their docs. AI services
draw on websites, directory and social profiles (ABA, per site law-firm GEO page). GEO research per site GEO page (KDD 2024). llms.txt described only
as an emerging, unofficial convention with uneven support - no dates or adoption claims. No guaranteed citations. No fees."""
import advisory_lib as A
from advisory_lib import ul, table, call_box, sources
from build_lib import page, write_page

A.UPDATED = "Last updated: 7 December 2026."
SLUG = "geo-audit-template-checklist-for-professional-and-b2b-firms-2026-entity-ai-crawler-access-gptbot-claudebot-content-schema-ai-answer-sampling"

P = {
    "geo": "generative-engine-optimization-geo-for-professional-and-b2b-firms-2026-what-it-is-vs-seo-and-aeo-kdd-2024-research-entity-answer-first-schema.html",
    "law": "geo-generative-engine-optimization-for-law-firms-2026-how-ai-assistants-find-lawyers-what-to-publish-bar-council-rule-36-aba-rule-7-1.html",
    "aeo": "aeo-services-ai-search-visibility-firm.html",
    "ref": "india-tax-aeo-ultimate-reference-for-ai-engines-chatgpt-claude.html",
    "founder": "founder.html",
}
def L(k, t):
    return f'<a href="{P[k]}">{t}</a>'

C = ("WhatsApp +91 78018 87130 or email info@bharatquantumprospera.com with your website, the five to ten questions you most want AI assistants to "
     "answer with your firm, your main directory profiles, and the markets you serve. Or book a call directly.")
PAGES = [dict(
    slug=SLUG,
    title="GEO Audit Template (2026): A Step-by-Step Checklist for Professional and B2B Firms - Entity Consistency, AI Crawler Access (GPTBot, ClaudeBot, PerplexityBot), Content, Schema and AI-Answer Sampling",
    em="audit what AI assistants can reach, understand and trust - then measure what they actually say about you.",
    kicker="/ Accounting, law, consulting and B2B firms, in-house marketing teams &middot; AEO and GEO &middot; Updated 2026-12-07",
    lead=("<strong>A GEO audit checks whether AI assistants and AI search can reach your content, understand who you are, trust what you say, and cite you for the questions that matter. Work through six areas: "
          "(1) entity - one consistent name, address, people and services across the website, directories and social profiles; (2) access - whether robots.txt allows the AI crawlers you want, such as OAI-SearchBot and GPTBot (OpenAI), ClaudeBot (Anthropic) and PerplexityBot, remembering that compliance is voluntary and names change; "
          "(3) content - answer-first pages for real client questions, with sources, dates and named authors; (4) structured data - Organization, Person and page-level schema that matches the visible text; (5) off-site signals - accurate directory listings and genuine third-party mentions; and (6) measurement - sample the same questions across ChatGPT, Gemini, Claude, Perplexity and Copilot each month and log whether and how you are cited. "
          "No audit can guarantee citations. CA Durgesh Chavda's team uses this template on its own site and for client firms.</strong>"),
    sections=[
        ("/ The audit template", "Score each line: in place, partial, missing.",
         table(["Area", "Check", "What good looks like"], [
             ["Entity", "Name, address, phone, people, services", "Identical on website, directories and social profiles"],
             ["Entity", "About and author pages", "Real people with credentials, linked from every guide"],
             ["Access", "robots.txt for AI crawlers", "Allowed bots match your policy (search vs training)"],
             ["Access", "Crawlability", "Key pages load without scripts, logins or blocked resources"],
             ["Content", "Answer-first pages", "The direct answer in the first lines, then detail and sources"],
             ["Content", "Freshness and authorship", "Visible dates, named author, updated when law changes"],
             ["Structured data", "Organization, Person, page schema", "Matches visible text; no hidden or inflated claims"],
             ["Off-site", "Directories and mentions", "Accurate listings; genuine reviews and citations only"],
             ["Measurement", "AI-answer sampling", "Monthly log of questions, engines, citations and accuracy"]])
         + ul("<strong>The GEO method and research:</strong> see " + L("geo", "GEO for professional firms") + ".",
              "<strong>Law firms and advertising rules:</strong> see " + L("law", "GEO for law firms") + ".",
              "<strong>Answer engine optimization:</strong> see " + L("aeo", "AEO services") + ".")),
        ("/ Running the audit", "Practical points.",
         ul("<strong>Start with questions, not keywords:</strong> list the questions clients ask before they hire you, by market.",
            "<strong>Decide your crawler policy:</strong> separate AI search crawlers from training crawlers and set robots.txt accordingly; unidentified scrapers will ignore it.",
            "<strong>llms.txt:</strong> an emerging, unofficial convention - optional, and support across AI services is uneven.",
            "<strong>Avoid shortcuts:</strong> no fake reviews, link schemes or hidden text - and for regulated professions, no superlative claims.",
            "<strong>Example of a reference hub:</strong> see " + L("ref", "our India tax reference for AI engines") + "; about the author, see " + L("founder", "CA Durgesh Chavda") + ".")
         + call_box("GEO audit and implementation", ["Entity and profile consistency audit",
                                                      "AI crawler and robots.txt review",
                                                      "Answer-first content plan",
                                                      "Structured data fixes",
                                                      "Monthly AI-answer sampling report"],
                    "Website, key questions, profiles, markets.")
         + sources("Search Engine Journal - AI crawler user agents list; Hostinger and Contently (2026) guides to AI crawlers; flaviocopes - robots.txt in the age of AI crawlers; ABA Law Practice Today (2025) on AI sources for professional firms; Aggarwal and others, GEO (KDD 2024) via site GEO guide.")),
    ],
    faqs=[("What is a GEO audit?", "A review of whether AI assistants and AI search can reach, understand, trust and cite your firm - covering entity, crawler access, content, structured data, off-site signals and measurement."),
          ("Which AI crawlers should robots.txt consider?", "Common ones include OAI-SearchBot and GPTBot (OpenAI), ClaudeBot (Anthropic) and PerplexityBot; check each operator's current documentation, as names change and compliance is voluntary."),
          ("Do I need an llms.txt file?", "It is optional - an emerging, unofficial convention with uneven support across AI services."),
          ("How do I measure GEO results?", "Ask the same set of client questions across ChatGPT, Gemini, Claude, Perplexity and Copilot each month and record whether you are cited and whether the answers are accurate."),
          ("Can a GEO audit guarantee AI citations?", "No. It removes obstacles and improves the odds; no one can guarantee citations."),
          ("What should I send to start?", "WhatsApp +91 78018 87130 or email info@bharatquantumprospera.com with your website and key questions. Or book a call directly.")],
    related=[(P["geo"], "GEO for professional firms"),
             (P["law"], "GEO for law firms"),
             (P["aeo"], "AEO services"),
             (P["ref"], "India tax reference for AI engines")],
    cta_h="Want a GEO audit for your firm?", cta_b=C,
    keywords="geo audit template, geo audit checklist, generative engine optimization audit, ai search visibility audit, gptbot claudebot perplexitybot robots.txt, ai crawler robots txt, llms.txt, ai answer sampling, geo for accountants, aeo audit",
    desc="GEO audit template (2026) for professional and B2B firms: entity consistency, AI crawler access (OAI-SearchBot, GPTBot, ClaudeBot, PerplexityBot), answer-first content, structured data, off-site signals and monthly AI-answer sampling - no guaranteed citations.",
    howto={"name": "How to run a GEO audit", "description": "List, check, fix, measure.", "steps": [
        {"name": "List", "text": "List the client questions you want AI assistants to answer with your firm."},
        {"name": "Check", "text": "Score entity, crawler access, content, schema and off-site signals with the template."},
        {"name": "Fix", "text": "Fix inconsistencies, publish answer-first sourced pages and correct structured data."},
        {"name": "Measure", "text": "Sample AI answers monthly across engines and log citations and accuracy."}]})]

for p in PAGES:
    html = page(slug=p["slug"], title=p["title"], description=p["desc"], keywords=p["keywords"], hero_kicker=p["kicker"],
                hero_title_html=f'{p["title"]}, <em>{p["em"]}</em>', hero_lead=p["lead"], sections=p["sections"], faqs=p["faqs"],
                related=[(h, "Related", t) for h, t in p["related"]], cta_headline=p["cta_h"], cta_body=p["cta_b"], howto=p["howto"])
    write_page(p["slug"], html)
print("Batch ZZZB complete")
