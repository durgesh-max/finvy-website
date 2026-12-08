# -*- coding: utf-8 -*-
"""Batch ZZZZG (8 Dec 2026): SEO for chartered accountants and CA firms - what works in Google, Google Business Profile and AI search,
within ICAI website and advertising rules.
Priority sweep ac407 (8 Dec) found 'seo for chartered accountants' (coverage 0.33) and 'how to do seo for google my business' (0.33) in all 7
markets; site has GEO, LLM SEO, Perplexity SEO and AI Overview pages for professional firms but none for CA firms (user priority: AEO / GEO /
SEO services).
Verified / sourced: Google 'How to improve your local ranking on Google' - local results based mainly on relevance, distance and prominence;
complete business information helps relevance; prominence uses information from across the web (links, articles, directories) and review
count and rating; no way to pay for better local ranking (Google support; Search Engine Journal; BrightLocal). ICAI: clauses (6) and (7) of
Part I of the First Schedule to the Chartered Accountants Act, 1949 restrict solicitation and advertisement; ICAI website guidelines and an
October 2020 advisory list prohibited website contents and features; ICAI revised advertisement guidelines / Code of Ethics in 2025-26 -
final position to be checked by each member (ICAI advisory page; abcaus; TaxGuru; ThePrint). Google AI Overviews: indexed and snippet-eligible
pages (existing site page). Specific prohibited items not itemised (secondary sources only). No fees, no rankings."""
import advisory_lib as A
from advisory_lib import ul, table, call_box, sources
from build_lib import page, write_page

A.UPDATED = "Last updated: 8 December 2026."
SLUG = "seo-for-chartered-accountants-and-ca-firms-2026-google-business-profile-relevance-distance-prominence-ai-search-answer-first-pages-icai-website-advertising-rules"

P = {
    "geo": "generative-engine-optimization-geo-for-professional-and-b2b-firms-2026-what-it-is-vs-seo-and-aeo-kdd-2024-research-entity-answer-first-schema.html",
    "aio": "google-ai-overview-optimization-for-professional-and-b2b-firms-2026-how-to-get-cited-in-ai-overviews-and-ai-mode-what-google-says-indexed-snippet-eligible-search-console.html",
    "llm": "llm-seo-services-what-an-llm-seo-agency-does-vs-seo-aeo-geo-questions-to-ask-red-flags-scaled-content-abuse-for-professional-b2b-firms-2026.html",
    "pplx": "perplexity-seo-for-professional-and-b2b-firms-2026-how-perplexity-cites-sources-perplexitybot-vs-perplexity-user-robots-txt-what-helps-how-to-measure.html",
    "aeo": "aeo-services-ai-search-visibility-firm.html",
    "audit": "geo-audit-template-checklist-for-professional-and-b2b-firms-2026-entity-ai-crawler-access-gptbot-claudebot-content-schema-ai-answer-sampling.html",
}
def L(k, t):
    return f'<a href="{P[k]}">{t}</a>'

C = ("WhatsApp +91 78018 87130 or email info@bharatquantumprospera.com with your firm website, city, the services you want to be found for "
     "and the country you practise in. Or book a call directly.")
PAGES = [dict(
    slug=SLUG,
    title="SEO for Chartered Accountants and CA Firms (2026): Google Business Profile, Answer-First Service Pages and AI Search - Within ICAI Rules",
    em="Be findable for the exact questions clients ask, with accurate firm details - and keep every word inside your institute's rules.",
    kicker="/ Chartered accountants, CA firms and accounting practices &middot; SEO, AEO and GEO for professional firms &middot; Updated 2026-12-08",
    lead=("<strong>SEO for a chartered accountancy firm means being found when people search for the specific help they need - GST notices, NRI tax, company incorporation, US or UK filings - in Google results, in the local map pack and in AI answers. Google says local results depend mainly on relevance, distance and prominence: complete and accurate business details improve relevance, prominence draws on what is known about the firm across the web (links, articles, directories, reviews), and there is no way to pay for a better local ranking. "
          "For AI search, Google's AI Overviews draw on indexed pages that are eligible for snippets, so clear answer-first service pages, consistent firm details and helpful articles matter more than tricks. "
          "In India, clauses (6) and (7) of Part I of the First Schedule to the Chartered Accountants Act, 1949 restrict solicitation and advertisement, and ICAI's website and advertisement guidelines (revised in recent years) govern what a member's website may show - so content should be factual, without comparative, ranking or superiority claims. Members should check the current ICAI guidelines before publishing. "
          "CA Durgesh Chavda's team builds SEO, AEO and GEO programmes for professional and B2B firms, applying the same ICAI-safe approach used on this site.</strong>"),
    sections=[
        ("/ What moves the needle for a CA firm", "Google's local factors plus answer-first content.",
         table(["Lever", "What to do", "Why"], [
             ["Google Business Profile", "Correct name, category, address, hours, services", "Relevance in local results"],
             ["Service pages", "One page per service, answer first", "Matches specific searches"],
             ["Helpful articles", "Explain rules, deadlines and process", "Earns links and AI citations"],
             ["Consistent firm details", "Same details on site, profile and directories", "Prominence and entity clarity"],
             ["Technical basics", "Indexable, fast, mobile, structured data", "Eligibility for snippets and AI Overviews"],
             ["Measurement", "Search Console queries, calls, enquiries", "Shows what actually brings clients"]])
         + ul("<strong>AI Overviews:</strong> see " + L("aio", "Google AI Overview optimisation") + "; Perplexity in " + L("pplx", "Perplexity SEO") + ".",
              "<strong>Beyond Google:</strong> see " + L("geo", "generative engine optimisation (GEO)") + " and " + L("llm", "what an LLM SEO agency does") + ".",
              "<strong>Check where you stand:</strong> use " + L("audit", "the GEO audit checklist") + ".")),
        ("/ Staying within ICAI rules", "Practical guardrails for Indian CA firms - check the current guidelines.",
         ul("<strong>Factual, not promotional:</strong> describe services and explain law; avoid comparative, ranking or superiority wording about the firm.",
            "<strong>Website guidelines:</strong> ICAI issued website guidelines and an October 2020 advisory listing prohibited contents and features - review them before launch and after each revision.",
            "<strong>Reviews and testimonials:</strong> reviews feed Google prominence, but soliciting them or displaying testimonials may raise ICAI issues - check the current position first.",
            "<strong>Directories and rankings:</strong> ICAI has asked members not to share firm details for ranking or comparison purposes.",
            "<strong>Firms outside India:</strong> chartered accountants in the UK, Australia, Canada and elsewhere follow their own institute's rules.",
            "<strong>Done for you:</strong> see " + L("aeo", "AEO and AI search visibility services") + ".")
         + call_box("SEO / AEO for CA firms", ["Google Business Profile clean-up",
                                               "Answer-first service pages",
                                               "AI search visibility audit",
                                               "Structured data and technical fixes",
                                               "Search Console reporting"],
                    "Website, city, services.")
         + sources("Google Business Profile Help - How to improve your local ranking on Google; Search Engine Journal and BrightLocal on relevance, distance and prominence; ICAI - advisory on website guidelines and Ethical Standards Board announcements; abcaus and TaxGuru summaries of ICAI website guidelines; ThePrint on the ICAI ethics code overhaul; site guides on AI Overviews, GEO and Perplexity.")),
    ],
    faqs=[("How does SEO work for chartered accountants?", "By making the firm findable for specific client questions through accurate Google Business Profile details, answer-first service pages, helpful articles and sound technical basics."),
          ("What does Google use to rank local CA firms?", "Google says local results depend mainly on relevance, distance and prominence, and that you cannot pay for a better local ranking."),
          ("Can Indian CA firms do SEO under ICAI rules?", "Yes, within limits: the CA Act restricts solicitation and advertisement, and ICAI website and advertisement guidelines govern website content. Keep content factual and check the current guidelines."),
          ("How do CA firms appear in AI answers?", "Through indexed, snippet-eligible pages with clear answers, consistent firm details and helpful content that AI systems can cite."),
          ("Should a CA firm ask clients for Google reviews?", "Reviews help prominence, but Indian CAs should check ICAI's current position on solicitation and testimonials before asking."),
          ("What should I send to start?", "WhatsApp +91 78018 87130 or email info@bharatquantumprospera.com with your website, city and services. Or book a call directly.")],
    related=[(P["aio"], "Google AI Overview optimisation"),
             (P["geo"], "Generative engine optimisation (GEO)"),
             (P["audit"], "GEO audit checklist"),
             (P["aeo"], "AEO and AI search visibility services")],
    cta_h="Want your firm found for the right questions?", cta_b=C,
    keywords="seo for chartered accountants, seo for ca firms, ca firm website seo, how to do seo for google my business, google business profile for accountants, local seo accountants, icai website guidelines seo, ai search for ca firms, aeo for accountants, seo for accounting firms india",
    desc="SEO for chartered accountants and CA firms (2026): Google local ranking (relevance, distance, prominence), answer-first service pages, AI search, and staying within ICAI website and advertising rules.",
    howto={"name": "How a CA firm improves search visibility", "description": "Profile, pages, content, measure.", "steps": [
        {"name": "Profile", "text": "Complete and correct the Google Business Profile and keep firm details consistent everywhere."},
        {"name": "Pages", "text": "Publish one answer-first page per service, within ICAI guidelines."},
        {"name": "Content", "text": "Write factual articles on rules, deadlines and processes clients ask about."},
        {"name": "Measure", "text": "Track Search Console queries, calls and enquiries, and refine."}]})]

for p in PAGES:
    html = page(slug=p["slug"], title=p["title"], description=p["desc"], keywords=p["keywords"], hero_kicker=p["kicker"],
                hero_title_html=f'{p["title"]}, <em>{p["em"]}</em>', hero_lead=p["lead"], sections=p["sections"], faqs=p["faqs"],
                related=[(h, "Related", t) for h, t in p["related"]], cta_headline=p["cta_h"], cta_body=p["cta_b"], howto=p["howto"])
    write_page(p["slug"], html)
print("Batch ZZZZG complete")
