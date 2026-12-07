# -*- coding: utf-8 -*-
"""Batch ZZZZD (8 Dec 2026): Technical due diligence for startups - what investors and acquirers check, how it fits with financial, tax and
legal due diligence, and how founders prepare (India focus).
Priority sweep ac405 (8 Dec) found 'technical due diligence startup' in all 7 markets (coverage 0.50); no site page on technical due diligence
(user priority: due diligence, startup advisory).
Sourced: no industry-standard checklist - scope varies by investor and deal (N-iX); common areas are technology stack and architecture,
scalability, code quality and development practices, security (code and dependency vulnerabilities, secrets, access control), infrastructure,
technical debt, open-source licence compliance and software inventory, and key-person risk (TechCrunch prep checklist; Codacy; Mend; Sphere;
N-iX; CircleCI guide). Specific test-coverage thresholds in vendor blogs are opinion - not stated. India-side links (IP assignment to the
company, DPDP Act data obligations, capitalised development cost, ESOPs) are general practice. The team does not claim to review code itself -
it coordinates technical specialists and covers financial, tax and legal-structure items. No fees."""
import advisory_lib as A
from advisory_lib import ul, table, call_box, sources
from build_lib import page, write_page

A.UPDATED = "Last updated: 8 December 2026."
SLUG = "technical-due-diligence-for-startups-2026-what-investors-check-architecture-code-security-open-source-tech-debt-key-person-risk-how-it-fits-financial-tax-legal-dd-india"

P = {
    "types": "types-of-due-diligence-india-financial-tax-legal-hr-commercial-forensic-esg-2026.html",
    "txn": "transaction-due-diligence-india-for-global-buyers.html",
    "sell": "sell-side-due-diligence-india-selling-indian-company-to-foreign-buyer-2026.html",
    "dpdp": "dpdp-act-india-foreign-company-compliance-2026.html",
    "saas": "ca-for-ai-saas-dpdp-compliance-india.html",
}
def L(k, t):
    return f'<a href="{P[k]}">{t}</a>'

C = ("WhatsApp +91 78018 87130 or email info@bharatquantumprospera.com with the deal type (fundraise or acquisition), the investor's request "
     "list, the product and tech stack in a line, and the timeline. Or book a call directly.")
PAGES = [dict(
    slug=SLUG,
    title="Technical Due Diligence for Startups (2026): What Investors Check and How It Fits With Financial, Tax and Legal Due Diligence",
    em="There is no single standard checklist - but architecture, code, security, open source, tech debt and people come up in almost every review.",
    kicker="/ Founders raising capital, acquirers and investors &middot; Due diligence and startup advisory &middot; Updated 2026-12-08",
    lead=("<strong>Technical due diligence is the review an investor or acquirer runs on a startup's technology before committing money: the technology stack and architecture, whether the product can scale without a rewrite, code quality and development practices, security (code and dependency vulnerabilities, secrets, access control), infrastructure, technical debt, open-source licence compliance and key-person risk in the tech team. There is no industry-standard checklist, so the scope depends on the investor, the stage and the deal. "
          "It runs alongside financial, tax and legal due diligence, and the findings often meet in the middle - who owns the code and IP, whether personal data handling meets India's DPDP Act, how development spend is accounted for, and whether key engineers are tied in through contracts and ESOPs. "
          "CA Durgesh Chavda's team prepares startups for the full diligence process - financial, tax, legal-structure and data room - and works alongside the technical reviewers so their findings match the numbers and the contracts.</strong>"),
    sections=[
        ("/ What technical due diligence usually covers", "Common areas across investor checklists (TechCrunch, Codacy, Mend, N-iX).",
         table(["Area", "Typical questions", "Where it meets financial / legal DD"], [
             ["Architecture and scale", "Can it handle growth without a rewrite?", "Future capex and cloud cost trend"],
             ["Code quality and process", "Reviews, tests, release practice", "Cost of fixing in the valuation"],
             ["Security", "Vulnerabilities, secrets, access control", "Breach history, DPDP obligations"],
             ["Open source", "Licence compliance, software inventory", "IP ownership and warranties"],
             ["Technical debt", "Legacy code, outdated libraries", "Post-deal budget"],
             ["Team and key people", "Who knows the system?", "Employment terms, IP assignment, ESOPs"]])
         + ul("<strong>Other diligence streams:</strong> see " + L("types", "types of due diligence in India") + ".",
              "<strong>Acquisitions by foreign buyers:</strong> see " + L("txn", "transaction due diligence for global buyers") + ".",
              "<strong>Selling the company:</strong> see " + L("sell", "sell-side due diligence") + ".")),
        ("/ How founders prepare", "Fix the cross-over items before the investor finds them.",
         ul("<strong>IP in the company name:</strong> founders, employees and freelancers who wrote code should have signed IP assignment terms in favour of the company.",
            "<strong>Software inventory:</strong> keep a current list of third-party and open-source components and their licences.",
            "<strong>Data protection:</strong> map personal data and DPDP Act obligations - see " + L("dpdp", "DPDP Act compliance") + " and " + L("saas", "DPDP for AI and SaaS companies") + ".",
            "<strong>Accounts that match the story:</strong> development spend, cloud costs and any capitalised software should tie to the books and the tech roadmap.",
            "<strong>Key-person cover:</strong> documentation, access handover and ESOP or retention terms for core engineers.",
            "<strong>One data room:</strong> technical documents sit next to financials, cap table, contracts and compliance records.")
         + call_box("Due diligence help", ["Diligence readiness review",
                                           "Financial and tax due diligence",
                                           "IP assignment and contract checks",
                                           "Data room set-up",
                                           "Coordination with technical reviewers"],
                    "Deal type, request list, timeline.")
         + sources("TechCrunch - prep checklist for startups about to undergo technical due diligence; N-iX - technical due diligence checklist; Codacy, Mend, Sphere and CircleCI guides on technical due diligence; site guides on types of due diligence and DPDP Act compliance.")),
    ],
    faqs=[("What is technical due diligence for a startup?", "A review of the startup's technology before investment or acquisition - architecture, scalability, code quality, security, infrastructure, technical debt, open-source licences and key-person risk."),
          ("Is there a standard technical due diligence checklist?", "No. Scope varies by investor, stage and deal, though the same core areas appear in most checklists."),
          ("How is technical due diligence different from financial due diligence?", "Technical DD tests the product and engineering; financial DD tests the numbers. They overlap on IP ownership, data protection, development spend and key-person terms."),
          ("What do investors ask about open source?", "They usually ask for a software inventory and evidence of compliance with the licences of third-party and open-source components."),
          ("How should an Indian startup prepare?", "Secure IP assignments, keep a software inventory, map DPDP Act obligations, align tech spend with the books and organise one data room."),
          ("What should I send to start?", "WhatsApp +91 78018 87130 or email info@bharatquantumprospera.com with the deal type, the investor's request list and the timeline. Or book a call directly.")],
    related=[(P["types"], "Types of due diligence in India"),
             (P["txn"], "Transaction due diligence for global buyers"),
             (P["sell"], "Sell-side due diligence"),
             (P["dpdp"], "DPDP Act compliance")],
    cta_h="Investor asking for technical due diligence?", cta_b=C,
    keywords="technical due diligence startup, tech due diligence checklist, technical due diligence for investors, software due diligence, startup due diligence india, open source licence due diligence, tech debt due diligence, key person risk startup, due diligence data room, financial and technical due diligence",
    desc="Technical due diligence for startups (2026): architecture, scale, code, security, open source, tech debt and key-person risk - and how it meets financial, tax and legal DD (IP, DPDP, dev spend, ESOPs).",
    howto={"name": "How a startup prepares for technical due diligence", "description": "Inventory, secure, align, organise.", "steps": [
        {"name": "Inventory", "text": "List the tech stack, third-party and open-source components and their licences."},
        {"name": "Secure", "text": "Confirm IP assignments, access controls and DPDP Act data handling."},
        {"name": "Align", "text": "Tie development spend, cloud costs and roadmap to the accounts."},
        {"name": "Organise", "text": "Put technical, financial, legal and compliance documents in one data room."}]})]

for p in PAGES:
    html = page(slug=p["slug"], title=p["title"], description=p["desc"], keywords=p["keywords"], hero_kicker=p["kicker"],
                hero_title_html=f'{p["title"]}, <em>{p["em"]}</em>', hero_lead=p["lead"], sections=p["sections"], faqs=p["faqs"],
                related=[(h, "Related", t) for h, t in p["related"]], cta_headline=p["cta_h"], cta_body=p["cta_b"], howto=p["howto"])
    write_page(p["slug"], html)
print("Batch ZZZZD complete")
