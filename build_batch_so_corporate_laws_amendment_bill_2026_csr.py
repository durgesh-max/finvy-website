# -*- coding: utf-8 -*-
"""Batch SO (1 Dec 2026): Corporate Laws (Amendment) Bill, 2026 - proposed CSR and company law changes (NOT yet law). Introduced in Lok
Sabha on 23 March 2026 (Bill No. 85 of 2026) amending the Companies Act, 2013 and LLP Act, 2008; referred to a Joint Parliamentary
Committee; JPC report presented 3 August 2026 (PRS, Chambers, Legal 500 via Mondaq, Cyril Amarchand-style alerts, Substack explainer);
not passed in the Monsoon Session (ended 13 August 2026); no passage or assent recorded as of 2 November 2026 (two sources) - page says
'confirm current status'. CSR (section 135) per Chambers, PRS, Legal 500, Kotak: net profit trigger raised from 5 crore to 10 crore (or
such sum as prescribed); net worth (500 crore) and turnover (1,000 crore) tests unchanged (Chambers); unspent CSR transfer window 30 ->
90 days (Chambers, Legal 500); small-CSR (no committee) threshold 50 lakh -> 1 crore (Chambers); new power to exempt prescribed classes
(Chambers). JPC (PRS): remove power to revise the net-profit threshold; negative list - contributions to restricted entities not CSR;
examine CSR in kind. Earlier Companies (Amendment) Bill, 2025 (Rajya Sabha, 5 December 2025) proposed lower thresholds (100 / 500 / 3
crore) and a CSR-experienced director (Mondaq, Taxmann) - opposite direction; Kotak's 'lowering' wording contradicted by its own body.
Other changes reported by 2+ sources: small company thresholds paid-up 20 crore / turnover 200 crore (Kotak, Legal 500); physical AGM once
every three years (Kotak, Legal 500); fast-track merger approval to majority holding 75% (PRS, Legal 500); decriminalisation via in-house
adjudication (Legal 500, Chambers). Prospectus penalty change single-source - not asserted. No fees."""
import advisory_lib as A
from advisory_lib import ul, table, call_box, sources
from build_lib import page, write_page

A.UPDATED = "Last updated: 1 December 2026."
SLUG = "corporate-laws-amendment-bill-2026-csr-changes-net-profit-10-crore-unspent-90-days-small-company-20-crore-jpc-report-status"

C = ("WhatsApp +91 78018 87130 or email info@bharatquantumprospera.com with your company's net worth, turnover and net profit for the "
     "last three years, current CSR position and unspent amounts, and paid-up capital. Or book a call directly.")
PAGES = [dict(
    slug=SLUG,
    title="Corporate Laws (Amendment) Bill 2026: Proposed CSR Changes (Net Profit 10 Crore, Unspent 90 Days), Small Company 20 Crore, JPC Report and Status",
    em="a proposal, not yet law - but worth planning around.",
    kicker="/ Companies, boards, CFOs and foreign-owned subsidiaries in India &middot; Company law updates &middot; Updated 2026-12-01",
    lead=("<strong>The Corporate Laws (Amendment) Bill, 2026, introduced in the Lok Sabha on 23 March 2026, would raise the CSR net profit trigger from 5 crore to 10 crore, give companies 90 days instead of 30 to move unspent CSR funds, and lift the small company limits to 20 crore paid-up capital and 200 crore turnover. "
          "A Joint Parliamentary Committee reported on 3 August 2026, and sources record no passage as of early November 2026. "
          "Until it becomes law, the current CSR thresholds - 500 crore net worth, 1,000 crore turnover or 5 crore net profit - still apply.</strong>"),
    sections=[
        ("/ CSR changes proposed", "Section 135 - current law vs the Bill.",
         table(["Point", "Current law", "Bill (as reported)"], [
             ["Net worth trigger", "500 crore", "No change"],
             ["Turnover trigger", "1,000 crore", "No change"],
             ["Net profit trigger", "5 crore", "10 crore (or as prescribed)"],
             ["Unspent CSR transfer", "Within 30 days of year end", "Within 90 days"],
             ["No CSR committee needed up to", "50 lakh CSR obligation", "1 crore"],
             ["Exemptions", "-", "Power to exempt prescribed classes of companies"]])
         + ul("<strong>JPC on CSR:</strong> recommended removing the government's power to revise the net-profit threshold, a negative list of entities whose receipts will not count as CSR, and examining CSR in kind.",
              "<strong>Earlier proposal:</strong> the Companies (Amendment) Bill, 2025 had proposed lower thresholds and a CSR-experienced director - the 2026 Bill moves the other way on net profit.",
              "<strong>Status:</strong> introduced 23 March 2026; JPC report 3 August 2026; no passage recorded as of early November 2026 - confirm before relying on it.")),
        ("/ Other headline changes", "Beyond CSR.",
         ul("<strong>Small companies:</strong> paid-up capital up to 20 crore and turnover up to 200 crore (from 10 crore and 100 crore).",
            "<strong>AGMs:</strong> virtual or hybrid allowed, with a physical AGM at least once every three years.",
            "<strong>Fast-track mergers:</strong> approval by a majority holding at least 75%, instead of 90%; JPC suggested an exit right for dissenters.",
            "<strong>Decriminalisation:</strong> more procedural defaults move to civil penalties through in-house adjudication.",
            "<strong>LLPs:</strong> the Bill also amends the LLP Act, 2008.",
            "<strong>Plan now:</strong> model whether your company falls in or out of CSR, and whether small company status would apply.")
         + call_box("the Corporate Laws (Amendment) Bill, 2026", ["CSR applicability modelling",
                                                                  "Unspent CSR planning",
                                                                  "Small company status review",
                                                                  "Board and AGM planning",
                                                                  "Tracking enactment and rules"],
                    "Net worth, turnover, profit history, CSR position, paid-up capital.")
         + sources("Corporate Laws (Amendment) Bill, 2026 (Bill No. 85 of 2026); PRS Legislative Research - Bill and JPC report summaries; Chambers and Partners (23 April 2026); Legal 500 / Mondaq (Maheshwari &amp; Co); Kotak Neo; Cyril Amarchand Mangaldas client alert (March 2026); status explainers (Substack, AskSolique); Companies (Amendment) Bill, 2025 commentary (Mondaq, Taxmann); site CSR section 135 page.")),
    ],
    faqs=[("Has the Corporate Laws (Amendment) Bill, 2026 been passed?", "Sources record no passage or assent as of early November 2026, after the JPC report of 3 August 2026; confirm the current status."),
          ("What CSR changes does the 2026 Bill propose?", "Raising the net profit trigger from 5 crore to 10 crore, 90 days to transfer unspent CSR, and no CSR committee needed up to a 1 crore obligation."),
          ("Do the CSR net worth and turnover tests change?", "No. The Bill keeps 500 crore net worth and 1,000 crore turnover."),
          ("What are the current CSR thresholds?", "Net worth of 500 crore, turnover of 1,000 crore or net profit of 5 crore in the preceding financial year."),
          ("What changes for small companies?", "The Bill proposes paid-up capital up to 20 crore and turnover up to 200 crore."),
          ("What should I send to start?", "WhatsApp +91 78018 87130 or email info@bharatquantumprospera.com with net worth, turnover, profit history and CSR position. Or book a call directly.")],
    related=[("best-ca-csr-section-135-companies-act-india-2026.html", "CSR under section 135"),
             ("company-annual-filing-india-2026-aoc-4-mgt-7-due-date-fee-waiver-circular-05-2026-ccfs-status-check.html", "Company annual filing"),
             ("company-audit-applicability-checklist-india-caro-2020-internal-audit-secretarial-audit-cost-audit-thresholds-private-company-2026.html", "Company audit applicability"),
             ("company-secretarial-services-india-remote.html", "Company secretarial services")],
    cta_h="Will the 2026 Bill change your CSR or company status?", cta_b=C,
    keywords="corporate laws amendment bill 2026, csr net profit 10 crore, csr threshold change 2026, unspent csr 90 days, small company 20 crore 200 crore, jpc report corporate laws bill 2026, companies act amendment 2026 status, section 135 amendment bill, physical agm every three years, fast track merger 75 percent",
    desc="Corporate Laws (Amendment) Bill 2026: proposed CSR changes - net profit trigger 5 crore to 10 crore, unspent CSR in 90 days, committee exemption up to 1 crore; small company 20 crore / 200 crore; JPC report 3 August 2026; no passage recorded as of early November 2026.",
    howto={"name": "How to prepare for the Corporate Laws (Amendment) Bill, 2026", "description": "Model, plan, track, act.", "steps": [
        {"name": "Model CSR", "text": "Test net worth, turnover and net profit against current and proposed triggers."},
        {"name": "Plan unspent CSR", "text": "Keep to the current 30-day rule until the change is law."},
        {"name": "Check small company status", "text": "Compare paid-up capital and turnover with the proposed limits."},
        {"name": "Track enactment", "text": "Watch for passage, notification and rules."}]})]

for p in PAGES:
    html = page(slug=p["slug"], title=p["title"], description=p["desc"], keywords=p["keywords"], hero_kicker=p["kicker"],
                hero_title_html=f'{p["title"]}, <em>{p["em"]}</em>', hero_lead=p["lead"], sections=p["sections"], faqs=p["faqs"],
                related=[(h, "Related", t) for h, t in p["related"]], cta_headline=p["cta_h"], cta_body=p["cta_b"], howto=p["howto"])
    write_page(p["slug"], html)
print("Batch SO complete")
