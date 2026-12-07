# -*- coding: utf-8 -*-
"""Batch ZZZZF (8 Dec 2026): Angel investing due diligence in India - what an angel should check before investing in a startup (and what
founders should have ready).
Priority sweep ac406 (8 Dec) found 'angel investing due diligence' in all 7 markets (coverage 0.50); site has angel vs VC, seed funding, term
sheet and angel tax pages but no angel due diligence checklist (user priority: due diligence, startup advisory).
Sourced: investor due diligence covers legal title to shares, governance, tax and regulatory compliance, IP ownership, key contracts and
financial health; Register of Members reconciled with MCA annual return; spreadsheet-only cap tables not relied on; missing founder /
employee / contractor IP assignments, cap table discrepancies, director disqualification, unresolved tax demands and ESOP pools without
shareholder approval are common findings; angel-stage legal DD often about 1-2 weeks (Treelife investor due diligence and legal DD checklists;
Incorpx; Taxaj; Kanakkupillai). Private placement: Form PAS-4 offer letter, PAS-5 record, return of allotment PAS-3 within 15 days of allotment
(MCA PAS-3 instruction kit; Treelife; Equitylist); FC-GPR within 30 days of allotment for foreign investment via FIRMS (Treelife; RBI). The
60-day allotment window was not confirmed in this round - not stated; PAS-3 late fee figure not stated. Angel tax and Rule 9B demat linked to
existing site pages. No fees."""
import advisory_lib as A
from advisory_lib import ul, table, call_box, sources
from build_lib import page, write_page

A.UPDATED = "Last updated: 8 December 2026."
SLUG = "angel-investing-due-diligence-india-2026-checklist-before-investing-in-a-startup-cap-table-mca-filings-ip-assignment-financials-pas-3-fc-gpr-red-flags"

P = {
    "avc": "angel-vs-vc-funding.html",
    "seed": "how-to-raise-seed-funding-india-startup.html",
    "ts": "vc-term-sheet-india-key-terms.html",
    "angeltax": "angel-tax-abolished-effective-date-which-year-startups-section-56-2-viib-2026.html",
    "demat": "dematerialisation-unlisted-shares-india-mandatory.html",
    "fcgpr": "form-fc-trs-filing-checklist-india-2026.html",
    "types": "types-of-due-diligence-india-financial-tax-legal-hr-commercial-forensic-esg-2026.html",
    "tech": "technical-due-diligence-for-startups-2026-what-investors-check-architecture-code-security-open-source-tech-debt-key-person-risk-how-it-fits-financial-tax-legal-dd-india.html",
}
def L(k, t):
    return f'<a href="{P[k]}">{t}</a>'

C = ("WhatsApp +91 78018 87130 or email info@bharatquantumprospera.com with the startup name, the round size and instrument, whether you are "
     "investing from India or abroad, and the documents already shared. Or book a call directly.")
PAGES = [dict(
    slug=SLUG,
    title="Angel Investing Due Diligence in India (2026): What to Check Before You Invest in a Startup",
    em="Check that the shares you are buying exist on paper, the company owns its product, and the filings match the pitch.",
    kicker="/ Angel investors, NRI and foreign angels, and founders raising seed rounds &middot; Due diligence and startup advisory &middot; Updated 2026-12-08",
    lead=("<strong>Angel due diligence checks, before money moves, that the startup is what the pitch says: the founders and team, the cap table reconciled to the Register of Members and the annual return filed with the MCA, the shareholders' agreement and earlier investor rights, IP actually owned by the company through founder, employee and contractor assignments, books, burn and tax compliance (GST, TDS, income tax), key contracts and customers, and any litigation or tax demands. "
          "Practitioner checklists list missing IP assignments, cap table mismatches, director disqualification, unresolved tax demands and ESOP pools without shareholder approval as common findings; angel-stage legal checks often take about one to two weeks. "
          "After you invest, the company has its own filings: a private placement offer letter (Form PAS-4), a return of allotment (Form PAS-3) within 15 days of allotment and, where the investor is foreign, Form FC-GPR within 30 days of allotment. "
          "CA Durgesh Chavda's team runs financial, tax and compliance due diligence for angel investors - including NRI and foreign angels investing under FEMA - and prepares founders for it.</strong>"),
    sections=[
        ("/ The angel due diligence checklist", "Common areas from Indian investor and legal due diligence checklists.",
         table(["Area", "What to check", "Red flag"], [
             ["Shares and cap table", "Register of Members vs MCA annual return; past allotments", "Spreadsheet-only cap table"],
             ["Shareholders' agreement", "Earlier investor rights, liquidation preference, anti-dilution", "Rights that override new investors"],
             ["IP ownership", "Assignments from founders, staff and freelancers", "Product built personally, never assigned"],
             ["Financials and tax", "Books, burn, GST / TDS / income tax filings", "Unresolved tax demands"],
             ["Company law", "ROC filings, director KYC, board and shareholder approvals", "Disqualified director; ESOP pool not approved"],
             ["Contracts and disputes", "Key customers, vendors, litigation search", "Concentration or undisclosed claims"]])
         + ul("<strong>Before the term sheet:</strong> see " + L("ts", "key term sheet terms") + " and " + L("avc", "angel vs VC funding") + ".",
              "<strong>Angel tax:</strong> see " + L("angeltax", "angel tax abolition and its effective date") + ".",
              "<strong>Tech-heavy startups:</strong> add " + L("tech", "technical due diligence") + "; other streams in " + L("types", "types of due diligence") + ".")),
        ("/ After you invest: filings to confirm", "Ask for proof - these protect your shareholding.",
         ul("<strong>Offer and allotment:</strong> Form PAS-4 offer letter, Form PAS-5 record of offers, and Form PAS-3 return of allotment within 15 days of allotment.",
            "<strong>Demat:</strong> where Rule 9B applies, shares must be issued in demat form - see " + L("demat", "dematerialisation of unlisted shares") + ".",
            "<strong>Foreign and NRI angels:</strong> FEMA pricing and Form FC-GPR within 30 days of allotment on the FIRMS portal; transfers later need FC-TRS - see " + L("fcgpr", "the FC-TRS checklist") + ".",
            "<strong>Share certificate or demat credit:</strong> confirm your holding is recorded, not just promised.",
            "<strong>Information rights:</strong> agree what reports you receive and how often.",
            "<strong>Founders:</strong> keep a data room ready - see " + L("seed", "raising seed funding in India") + ".")
         + call_box("Angel due diligence help", ["Financial and tax due diligence",
                                                 "Cap table and MCA filing reconciliation",
                                                 "FEMA review for NRI and foreign angels",
                                                 "Post-allotment filing checks",
                                                 "Founder data room preparation"],
                    "Startup, round, investor location.")
         + sources("Treelife - investor due diligence readiness checklist and legal due diligence checklist for Indian startups; Incorpx, Taxaj and Kanakkupillai startup due diligence checklists; MCA - Form PAS-3 instruction kit; Equitylist on private placement; Treelife on FC-GPR; site guides on angel tax, demat and FEMA reporting.")),
    ],
    faqs=[("What should an angel investor check before investing in an Indian startup?", "The team, the cap table against the Register of Members and MCA filings, the shareholders' agreement, IP assignments, books and tax compliance, key contracts and any litigation or tax demands."),
          ("What are common red flags in angel due diligence?", "Missing IP assignments, cap table mismatches, director disqualification, unresolved tax demands and ESOP pools without shareholder approval."),
          ("How long does angel due diligence take?", "Practitioner guides suggest angel-stage legal checks often take about one to two weeks, depending on how organised the startup is."),
          ("What filings should the startup make after I invest?", "Form PAS-4 offer letter before investment, Form PAS-3 return of allotment within 15 days of allotment and, for foreign investors, Form FC-GPR within 30 days."),
          ("Can NRI or foreign angels invest in Indian startups?", "Yes, subject to FEMA rules on pricing, sector conditions and reporting such as Form FC-GPR."),
          ("What should I send to start?", "WhatsApp +91 78018 87130 or email info@bharatquantumprospera.com with the startup name, round details and where you invest from. Or book a call directly.")],
    related=[(P["avc"], "Angel vs VC funding"),
             (P["ts"], "Term sheet key terms"),
             (P["angeltax"], "Angel tax abolished - effective date"),
             (P["tech"], "Technical due diligence for startups")],
    cta_h="Investing in a startup soon?", cta_b=C,
    keywords="angel investing due diligence, angel investor due diligence checklist india, due diligence before investing in startup, startup due diligence india, cap table due diligence, ip assignment startup, pas-3 return of allotment 15 days, fc-gpr 30 days, nri angel investment india, foreign angel investor fema",
    desc="Angel investing due diligence in India (2026): cap table vs MCA filings, shareholders agreement, IP assignments, financials and tax, red flags, and post-investment filings (PAS-3 in 15 days, FC-GPR in 30 days).",
    howto={"name": "How an angel investor runs due diligence on an Indian startup", "description": "Request, reconcile, test, confirm.", "steps": [
        {"name": "Request", "text": "Ask for the cap table, Register of Members, MCA filings, shareholders' agreement, IP assignments and financials."},
        {"name": "Reconcile", "text": "Match the cap table to the Register of Members and annual return."},
        {"name": "Test", "text": "Review books, tax filings, key contracts, director status and litigation."},
        {"name": "Confirm", "text": "After investing, check Form PAS-3, demat credit and, if foreign, Form FC-GPR."}]})]

for p in PAGES:
    html = page(slug=p["slug"], title=p["title"], description=p["desc"], keywords=p["keywords"], hero_kicker=p["kicker"],
                hero_title_html=f'{p["title"]}, <em>{p["em"]}</em>', hero_lead=p["lead"], sections=p["sections"], faqs=p["faqs"],
                related=[(h, "Related", t) for h, t in p["related"]], cta_headline=p["cta_h"], cta_body=p["cta_b"], howto=p["howto"])
    write_page(p["slug"], html)
print("Batch ZZZZF complete")
