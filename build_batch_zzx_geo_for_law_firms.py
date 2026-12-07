# -*- coding: utf-8 -*-
"""Batch ZZX (7 Dec 2026): GEO (generative engine optimization) for law firms - how AI assistants find lawyers, what to publish, and how advertising
rules (Bar Council of India Rule 36, ABA Model Rule 7.1) shape it - priority sweep ac391 (7 Dec) found 'geo services for law firms' in all 7 markets
(coverage 0.50); site has a general GEO-for-firms page but nothing law-specific (user priority: AEO / GEO services).
Verified / sourced: AI services mainly use law firm websites, lawyer and firm directory profiles, business directory profiles and social profiles as
sources about lawyers (ABA Law Practice Today, August 2025); law firms are shifting attention from SEO to GEO (ABA Journal 2025); no established
benchmarks yet for 'good' AI impressions (Legal Futures, UK firm data). ABA Model Rule 7.1: a lawyer shall not make a false or misleading communication
about the lawyer or the lawyer's services; truthful statements can mislead by omission; unsubstantiated comparisons are misleading; state versions
vary (ABA; state bar texts). Bar Council of India Rule 36 prohibits advertising and solicitation, directly or indirectly; a 2008 amendment allows
websites to show limited particulars (name, address, phone, email, enrolment number and date, and similar approved details), with anything beyond
approved particulars treated as a violation; enforcement against directories as touting (Parliament answer; iPleaders; Bar and Bench; King Stubb and
Kasiva) - stated generally, firms to check current rules. GEO research per site GEO page (KDD 2024). No guaranteed citations. No fees."""
import advisory_lib as A
from advisory_lib import ul, table, call_box, sources
from build_lib import page, write_page

A.UPDATED = "Last updated: 7 December 2026."
SLUG = "geo-generative-engine-optimization-for-law-firms-2026-how-ai-assistants-find-lawyers-what-to-publish-bar-council-rule-36-aba-rule-7-1"

P = {
    "geo": "generative-engine-optimization-geo-for-professional-and-b2b-firms-2026-what-it-is-vs-seo-and-aeo-kdd-2024-research-entity-answer-first-schema.html",
    "aeo": "aeo-services-ai-search-visibility-firm.html",
    "founder": "founder.html",
    "dd": "types-of-due-diligence-india-financial-tax-legal-hr-commercial-forensic-esg-2026.html",
}
def L(k, t):
    return f'<a href="{P[k]}">{t}</a>'

C = ("WhatsApp +91 78018 87130 or email info@bharatquantumprospera.com with your firm website, practice areas, jurisdictions, the questions clients "
     "ask most, and the professional rules your firm follows. Or book a call directly.")
PAGES = [dict(
    slug=SLUG,
    title="GEO for Law Firms (2026): How AI Assistants Find Lawyers, What to Publish to Be Cited, and How Bar Council of India Rule 36 and ABA Model Rule 7.1 Shape It",
    em="AI assistants answer legal questions from what firms publish - accurate, rule-compliant explanations are what get cited.",
    kicker="/ Law firms, solo practitioners and in-house teams in India, the US and the UK &middot; AEO and GEO &middot; Updated 2026-12-07",
    lead=("<strong>Generative engine optimization (GEO) for law firms means making a firm's public information easy for AI assistants and AI search to understand, trust and cite. ABA research reports that AI services draw mainly on firm websites, lawyer and firm directory profiles, business directory profiles and social profiles, so those sources need to be accurate, consistent and written as clear answers to the questions clients actually ask. "
          "Professional rules set the limits. In the US, ABA Model Rule 7.1 (adopted in varying forms by the states) bars false or misleading communications about a lawyer's services, including truthful statements that mislead by omission and unsubstantiated comparisons. In India, Bar Council of India Rule 36 prohibits advertising and solicitation; a 2008 amendment lets advocates' websites carry only approved particulars, so Indian firms should focus on factual informational content within those limits. "
          "No firm can guarantee to be cited. CA Durgesh Chavda's team applies the same answer-first, sourced and rule-aware method to professional firms' content that it uses for its own guides.</strong>"),
    sections=[
        ("/ What AI assistants read about law firms", "As reported by the ABA and legal-industry sources.",
         table(["Source", "What to check"], [
             ["Firm website", "Practice pages that answer real questions, with author and jurisdiction clear"],
             ["Lawyer and firm directories", "Same name, address, practice areas and credentials everywhere"],
             ["Business directory profiles", "Consistent firm details and categories"],
             ["Social profiles", "Accurate bios that match the website"],
             ["Published insights", "Dated, sourced explanations of law and procedure"]])
         + ul("<strong>GEO basics and the research:</strong> see " + L("geo", "GEO for professional firms") + ".",
              "<strong>Answer engine optimization:</strong> see " + L("aeo", "AEO services") + ".")),
        ("/ Staying within professional rules", "General position - each firm should check its own regulator's current text.",
         ul("<strong>US - ABA Model Rule 7.1:</strong> no false or misleading statements, no misleading omissions, and no comparisons that cannot be substantiated; some states add rules such as a bar on guarantees of results.",
            "<strong>India - BCI Rule 36:</strong> no advertising or solicitation, directly or indirectly; websites limited to approved particulars - informational content must not become solicitation.",
            "<strong>Avoid superlatives:</strong> 'best', 'top' or 'No. 1' claims are risky under most professional rules - accountants in India face similar ICAI limits.",
            "<strong>Keep content factual:</strong> explain the law and procedure, cite sources, date every page and name the author.",
            "<strong>Transactions and diligence content:</strong> for how we structure explanatory guides, see " + L("dd", "types of due diligence") + "; about the author, see " + L("founder", "CA Durgesh Chavda") + ".")
         + call_box("GEO and AEO for professional firms", ["Audit of website, directories and profiles",
                                                           "Answer-first, sourced practice content",
                                                           "Structured data and entity consistency",
                                                           "Rule-aware review of claims",
                                                           "AI-answer monitoring for key questions"],
                    "Website, practice areas, jurisdictions, rules.")
         + sources("ABA Law Practice Today (August 2025) - law firm visibility in generative AI; ABA Journal (2025) - GEO for law firms; Legal Futures on law firm AI search data; ABA Model Rule 7.1 and state versions; Bar Council of India Rule 36 and 2008 amendment as reported by iPleaders, Bar and Bench, King Stubb and Kasiva and a Lok Sabha answer; site guide on GEO for professional firms.")),
    ],
    faqs=[("What is GEO for law firms?", "Making a firm's public information easy for AI assistants and AI search to understand, trust and cite, so the firm's explanations appear in AI answers."),
          ("Where do AI assistants get information about lawyers?", "ABA research reports they mainly use firm websites, lawyer and firm directory profiles, business directory profiles and social profiles."),
          ("Can Indian law firms do GEO under Bar Council rules?", "Rule 36 prohibits advertising and solicitation, and websites are limited to approved particulars - so any content must stay factual and informational; check the current rules."),
          ("What does ABA Model Rule 7.1 require?", "No false or misleading communications about a lawyer's services, including misleading omissions and unsubstantiated comparisons; states adopt their own versions."),
          ("Can GEO guarantee that AI will cite my firm?", "No. It improves the odds through accurate, consistent and well-sourced content, but no citation can be guaranteed."),
          ("What should I send to start?", "WhatsApp +91 78018 87130 or email info@bharatquantumprospera.com with your website and practice areas. Or book a call directly.")],
    related=[(P["geo"], "GEO for professional firms"),
             (P["aeo"], "AEO services"),
             (P["founder"], "About CA Durgesh Chavda"),
             (P["dd"], "Types of due diligence")],
    cta_h="Want AI assistants to understand your firm?", cta_b=C,
    keywords="geo services for law firms, generative engine optimization law firms, ai search visibility law firm, geo for lawyers, law firm chatgpt visibility, bar council of india rule 36 website, aba model rule 7.1 advertising, law firm aeo, ai answers legal marketing, law firm directory profiles ai",
    desc="GEO for law firms (2026): how AI assistants find lawyers (websites, directories, profiles), what to publish to be cited, and how ABA Model Rule 7.1 and Bar Council of India Rule 36 limit claims and solicitation - no guaranteed citations.",
    howto={"name": "How a law firm approaches GEO", "description": "Audit, align, publish, review.", "steps": [
        {"name": "Audit", "text": "Check the website, directory listings and profiles AI assistants rely on."},
        {"name": "Align", "text": "Make names, practice areas and credentials consistent everywhere."},
        {"name": "Publish", "text": "Publish dated, sourced answers to the questions clients ask, with author and jurisdiction."},
        {"name": "Review", "text": "Check every claim against your professional rules and monitor AI answers over time."}]})]

for p in PAGES:
    html = page(slug=p["slug"], title=p["title"], description=p["desc"], keywords=p["keywords"], hero_kicker=p["kicker"],
                hero_title_html=f'{p["title"]}, <em>{p["em"]}</em>', hero_lead=p["lead"], sections=p["sections"], faqs=p["faqs"],
                related=[(h, "Related", t) for h, t in p["related"]], cta_headline=p["cta_h"], cta_body=p["cta_b"], howto=p["howto"])
    write_page(p["slug"], html)
print("Batch ZZX complete")
