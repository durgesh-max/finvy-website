# -*- coding: utf-8 -*-
"""Batch ZA3 (8 Dec 2026): SEO, AEO and GEO for financial advisors and planners - how clients now find advisers (Google, AI Overviews,
ChatGPT / Perplexity / Gemini), what to publish (answer-first pages, local profile, entity signals, schema), keyword themes, and the
advertising rules that shape the copy: SEC Marketing Rule 206(4)-1 for US investment advisers, FINRA communications rules for
broker-dealers, and the SEBI advertisement code for Indian investment advisers (superlatives barred).
Priority sweep ac417 (8 Dec) found 'seo keywords for financial advisors' (coverage 0.25), 'seo for financial advisors' (0.33), 'seo for
financial planners' (0.33) and 'seo services for financial advisors' (0.50) in all 7 markets; site has GEO pages for professional firms
and law firms and SEO for CA firms, but none for financial advisers (user priority: AEO / GEO / SEO services).
Sourced: SEC small business compliance guide and eCFR 17 CFR 275.206(4)-1 (marketing rule; compliance from 4 November 2022; testimonials
and endorsements allowed subject to disclosures and conditions); Troutman, Kitces and Alston (December 2025 SEC risk alert focused on
testimonials, endorsements and third-party ratings; disclosure gaps common). SEBI advertisement code for investment advisers and research
analysts (circular 5 April 2023 - Business Standard, Taxmann: bars terms such as best, No. 1, top and leading; misleading testimonials
barred); SEBI Common Advertisement Code - June 2026 consultation, final status reported inconsistently (attributed, not stated as settled).
FINRA kept generic (rule number not separately verified). No fees, no guaranteed rankings."""
import advisory_lib as A
from advisory_lib import ul, table, call_box, sources
from build_lib import page, write_page

A.UPDATED = "Last updated: 8 December 2026."
SLUG = "seo-aeo-geo-for-financial-advisors-and-planners-2026-keywords-ai-search-answer-first-pages-sec-marketing-rule-testimonials-sebi-advertisement-code"

P = {
    "geo": "generative-engine-optimization-geo-for-professional-and-b2b-firms-2026-what-it-is-vs-seo-and-aeo-kdd-2024-research-entity-answer-first-schema.html",
    "law": "geo-generative-engine-optimization-for-law-firms-2026-how-ai-assistants-find-lawyers-what-to-publish-bar-council-rule-36-aba-rule-7-1.html",
    "ca": "seo-for-chartered-accountants-and-ca-firms-2026-google-business-profile-relevance-distance-prominence-ai-search-answer-first-pages-icai-website-advertising-rules.html",
    "audit": "geo-audit-template-checklist-for-professional-and-b2b-firms-2026-entity-ai-crawler-access-gptbot-claudebot-content-schema-ai-answer-sampling.html",
    "llm": "llm-seo-services-what-an-llm-seo-agency-does-vs-seo-aeo-geo-questions-to-ask-red-flags-scaled-content-abuse-for-professional-b2b-firms-2026.html",
    "pplx": "perplexity-seo-for-professional-and-b2b-firms-2026-how-perplexity-cites-sources-perplexitybot-vs-perplexity-user-robots-txt-what-helps-how-to-measure.html",
    "aeo": "aeo-services-ai-search-visibility-firm.html",
}
def L(k, t):
    return f'<a href="{P[k]}">{t}</a>'

C = ("WhatsApp +91 78018 87130 or email info@bharatquantumprospera.com with your firm's website, where you are registered (SEC, state, FINRA or SEBI), "
     "the services and locations you want to be found for, and the questions clients ask most. Or book a call directly.")
PAGES = [dict(
    slug=SLUG,
    title="SEO, AEO and GEO for Financial Advisors and Planners (2026): Keywords, AI Search and the Advertising Rules",
    em="clients now ask an AI assistant before they ask a friend - be the answer it can cite, within the rules.",
    kicker="/ RIAs, financial planners, wealth managers, SEBI-registered advisers &middot; AEO / GEO / SEO services &middot; Updated 2026-12-08",
    lead=("<strong>SEO for financial advisors now means being findable in three places: Google's results and local map pack, Google's AI Overviews, and AI assistants such as ChatGPT, Perplexity, Gemini and Claude that summarise and cite sources. "
          "What works is the same across all three: answer-first pages for the questions clients actually ask (fee-only vs commission, retirement income, cross-border and NRI planning, tax-aware investing), a complete local profile, clear entity signals about the firm and its advisers, structured data, and pages AI crawlers are allowed to read. "
          "The copy has to fit the rules: US investment advisers follow the SEC Marketing Rule (Rule 206(4)-1), which allows testimonials and endorsements only with the required disclosures and conditions; broker-dealers follow FINRA's communications rules; and SEBI-registered investment advisers in India follow SEBI's advertisement code, which bars terms such as best, No. 1, top and leading. "
          "CA Durgesh Chavda's team runs AEO, GEO and SEO programmes for professional and financial firms - research, answer-first content, entity and schema work - with compliance review built into the process.</strong>"),
    sections=[
        ("/ What to publish and fix", "The work that moves visibility in search and AI answers.",
         table(["Area", "What to do", "Why it matters"], [
             ["Keyword and question research", "Map client questions by life stage and service (retirement, tax, estate, business owners, NRI / cross-border)", "AI assistants answer questions, not keywords"],
             ["Answer-first service pages", "Lead each page with a direct 2-4 sentence answer, then detail, examples and an FAQ", "Easy for Google snippets and AI engines to quote"],
             ["Local presence", "Complete Google Business Profile, consistent name, address and phone, office pages per location", "Drives the local map pack for 'financial advisor near me'"],
             ["Entity signals", "Adviser bio pages with credentials and registration numbers, consistent firm name, sameAs links", "Helps engines connect the firm, its people and its regulator records"],
             ["Structured data", "Organization, Person, FAQPage and Article schema that matches visible content", "Clarifies who you are and what each page answers"],
             ["AI crawler access", "Check robots.txt for GPTBot, ClaudeBot, PerplexityBot and Google-Extended choices", "Pages that cannot be read cannot be cited - see " + L("pplx", "Perplexity SEO")]])
         + ul("<strong>Measure beyond rankings:</strong> sample AI answers for your core questions monthly and track whether the firm is mentioned or cited - see " + L("audit", "GEO audit template") + ".",
              "<strong>Avoid scaled filler:</strong> thin, mass-produced pages can hurt more than help - see " + L("llm", "LLM SEO services: what to ask and red flags") + ".",
              "<strong>Background:</strong> " + L("geo", "what generative engine optimization is") + " and " + L("aeo", "AEO services for AI search visibility") + ".")),
        ("/ The advertising rules that shape the copy", "Write for search engines and regulators at the same time.",
         ul("<strong>SEC Marketing Rule (US investment advisers):</strong> in force since 4 November 2022; testimonials, endorsements and third-party ratings are allowed only with the required disclosures and conditions. A December 2025 SEC examinations risk alert focused on exactly these areas.",
            "<strong>Performance and claims:</strong> keep performance figures, hypothetical results and ratings out of SEO copy unless compliance has reviewed them against the rule.",
            "<strong>FINRA (broker-dealers):</strong> public communications, including websites and social posts, follow FINRA's communications rules and the firm's approval process.",
            "<strong>SEBI (Indian investment advisers and research analysts):</strong> the 2023 advertisement code bars superlatives such as best, No. 1, top and leading and misleading testimonials; SEBI consulted on a common advertisement code in June 2026 and reports differ on its final status - check the current SEBI text.",
            "<strong>Same discipline as other professions:</strong> see " + L("law", "GEO for law firms") + " and " + L("ca", "SEO for CA firms") + " for how bar and ICAI rules shape professional websites.")
         + call_box("AEO, GEO and SEO for financial firms", ["Client question and keyword research",
                                                            "Answer-first service and FAQ pages",
                                                            "Entity, schema and AI crawler set-up",
                                                            "AI answer sampling and reporting",
                                                            "Copy built for compliance review"],
                    "Website, regulator, services, locations.")
         + sources("SEC, Investment adviser marketing - small business compliance guide; eCFR, 17 CFR 275.206(4)-1; Troutman, Kitces and Alston on testimonials, endorsements and the December 2025 SEC risk alert; SEBI advertisement code for investment advisers and research analysts (April 2023) as reported by Business Standard and Taxmann; SEBI common advertisement code consultation (June 2026); site guides on GEO, Perplexity SEO and GEO audits.")),
    ],
    faqs=[("How do financial advisors get found in AI search?", "By publishing clear, answer-first pages for the questions clients ask, keeping a complete local profile, making the firm and adviser entities easy to identify, adding matching structured data and allowing AI crawlers to read the pages."),
          ("What are good SEO keywords for financial advisors?", "Service and question phrases clients use - for example fee-only financial advisor near me, retirement income planning, financial planner for business owners, NRI or cross-border financial planning - grouped by life stage and location."),
          ("Can financial advisors use client testimonials on their website?", "In the US, the SEC Marketing Rule allows testimonials and endorsements for investment advisers only with the required disclosures and conditions. SEBI's code restricts misleading testimonials for Indian advisers. Check with compliance before publishing."),
          ("Can an advisor call itself the best in its city?", "Avoid it. SEBI's advertisement code bars terms such as best, No. 1, top and leading, and unsupported superlatives create risk under US rules too."),
          ("How long does SEO take for a financial advisory firm?", "It varies with competition, site history and content. Track AI answer mentions and qualified enquiries, not only rankings; no one can honestly guarantee a position."),
          ("What should I send to start?", "WhatsApp +91 78018 87130 or email info@bharatquantumprospera.com with your website, regulator and target services. Or book a call directly.")],
    related=[(P["geo"], "Generative engine optimization (GEO)"),
             (P["law"], "GEO for law firms"),
             (P["ca"], "SEO for CA firms"),
             (P["audit"], "GEO audit template")],
    cta_h="Want clients to find your advisory firm in AI answers?", cta_b=C,
    keywords="seo for financial advisors, seo keywords for financial advisors, seo for financial planners, seo services for financial advisors, aeo for financial advisors, geo for financial advisors, ai search for wealth managers, financial advisor marketing rule testimonials, sec marketing rule website, sebi advertisement code investment adviser, local seo financial advisor near me, chatgpt visibility financial advisor",
    desc="SEO, AEO and GEO for financial advisors and planners (2026): keyword and question research, answer-first pages, local profile, entity and schema signals, AI crawler access, and the rules that shape the copy - SEC Marketing Rule testimonials, FINRA communications and the SEBI advertisement code.",
    howto={"name": "How to improve a financial advisory firm's search and AI visibility", "description": "Research, publish, signal, measure.", "steps": [
        {"name": "Research", "text": "List the questions clients ask by service, life stage and location, and check which ones AI assistants answer today."},
        {"name": "Publish", "text": "Create answer-first service and FAQ pages, reviewed by compliance against the SEC, FINRA or SEBI rules that apply."},
        {"name": "Signal", "text": "Complete the local profile, adviser bios, structured data and AI crawler settings so engines can identify and read the firm."},
        {"name": "Measure", "text": "Sample AI answers monthly, track mentions, citations and qualified enquiries, and update pages as rules and questions change."}]})]

for p in PAGES:
    html = page(slug=p["slug"], title=p["title"], description=p["desc"], keywords=p["keywords"], hero_kicker=p["kicker"],
                hero_title_html=f'{p["title"]}, <em>{p["em"]}</em>', hero_lead=p["lead"], sections=p["sections"], faqs=p["faqs"],
                related=[(h, "Related", t) for h, t in p["related"]], cta_headline=p["cta_h"], cta_body=p["cta_b"], howto=p["howto"])
    write_page(p["slug"], html)
print("Batch ZA3 complete")
