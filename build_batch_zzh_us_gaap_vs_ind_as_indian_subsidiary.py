# -*- coding: utf-8 -*-
"""Batch ZZH (7 Dec 2026): US GAAP vs Ind AS - key differences for Indian subsidiaries of US companies - priority sweep ac383 (7 Dec) found 'major
difference between us gaap and ind as', 'us gaap vs ind as vs ifrs' in all 7 markets; site has an Ind AS vs IFRS page but no US GAAP comparison
(user priority: US accounting).
Verified / sourced: Ind AS is converged with IFRS with India-specific carve-outs (site Ind AS vs IFRS page); IFRS vs US GAAP differences - research
expensed and development capitalised when criteria are met under IFRS while US GAAP generally expenses R&D with exceptions such as some software
(Shopify / KPMG handbook summary in search); inventory costing differs - LIFO permitted under US GAAP, prohibited under IAS 2; revaluation model for
PPE allowed under IAS 16, not US GAAP; impairment reversals (other than goodwill) allowed under IAS 36, prohibited under US GAAP; inventory write-down
reversals allowed under IAS 2, generally not under US GAAP; IFRS 16 single lessee model vs ASC 842 finance / operating split; revenue largely
converged (IFRS 15 / ASC 606) - drawn from KPMG 'IFRS compared to US GAAP' handbook (2026), Deloitte roadmap, PwC 'IFRS and US GAAP: similarities and
differences', EY comparison - stated as general differences, with Ind AS carve-outs to be checked case by case. Ind AS applicability thresholds
linked to site page, not restated. No fees."""
import advisory_lib as A
from advisory_lib import ul, table, call_box, sources
from build_lib import page, write_page

A.UPDATED = "Last updated: 7 December 2026."
SLUG = "us-gaap-vs-ind-as-key-differences-for-indian-subsidiaries-of-us-companies-2026-lifo-rnd-impairment-reversal-leases-reporting-packs-conversion"

P = {
    "indas": "ind-as-vs-ifrs-differences-carve-outs-applicability-indian-subsidiary-foreign-parent-group-reporting-2026.html",
    "dbg": "doing-business-in-india-2026-guide-for-foreign-companies-entity-tax-fdi-compliance-repatriation.html",
    "books": "us-bookkeeping-accounting-tax-compliance-for-indian-founders-2026-us-llc-c-corp-form-1120-5472-delaware-franchise-tax-quickbooks-month-end.html",
    "tp": "transfer-pricing.html",
    "audit": "company-audit-applicability-checklist-india-caro-2020-internal-audit-secretarial-audit-cost-audit-thresholds-private-company-2026.html",
    "dd": "due-diligence-indian-company-foreign-buyer.html",
}
def L(k, t):
    return f'<a href="{P[k]}">{t}</a>'

C = ("WhatsApp +91 78018 87130 or email info@bharatquantumprospera.com with the Indian entity's framework today (Ind AS or Indian GAAP), the parent's "
     "reporting framework and calendar, the reporting pack format and the main balance sheet items. Or book a call directly.")
PAGES = [dict(
    slug=SLUG,
    title="US GAAP vs Ind AS (2026): Key Differences for Indian Subsidiaries of US Companies - LIFO, R&D, Impairment Reversals, Revaluation, Leases, and Reporting Packs",
    em="the Indian books follow Indian standards - the US parent needs the same numbers in US GAAP.",
    kicker="/ Finance teams of Indian subsidiaries of US groups, US founders with Indian entities, auditors and acquirers &middot; Accounting &middot; Updated 2026-12-07",
    lead=("<strong>An Indian subsidiary of a US company keeps its statutory books under Indian standards - Ind AS (largely converged with IFRS, with India-specific carve-outs) or Indian GAAP, depending on size and group status - while the US parent consolidates in US GAAP. The two frameworks agree on much (revenue recognition is largely aligned), but key differences change the numbers. "
          "US GAAP permits LIFO for inventory; IFRS-based Ind AS does not. Development costs that meet the criteria are capitalised under IFRS-based standards but generally expensed under US GAAP. "
          "Ind AS allows reversing impairment losses (except goodwill), reversing inventory write-downs and revaluing property, plant and equipment; US GAAP generally does not. Lessees use a single lease model under Ind AS 116, while US GAAP keeps finance and operating leases. "
          "These adjustments are made in the group reporting pack each period. CA Durgesh Chavda's team prepares Ind AS books and the US GAAP reporting pack from the same ledger.</strong>"),
    sections=[
        ("/ Key differences at a glance", "As commonly described - check Ind AS carve-outs case by case.",
         table(["Area", "Ind AS (IFRS-based)", "US GAAP"], [
             ["Inventory cost formula", "FIFO or weighted average - LIFO not allowed", "LIFO permitted"],
             ["Inventory write-down reversal", "Allowed when value recovers", "Generally not allowed"],
             ["Development costs", "Capitalised when recognition criteria are met", "Generally expensed (some software exceptions)"],
             ["Impairment reversal (non-goodwill)", "Allowed", "Not allowed"],
             ["Property, plant and equipment", "Cost or revaluation model", "Cost model only"],
             ["Lessee accounting", "Single model (Ind AS 116)", "Finance and operating leases (ASC 842)"],
             ["Revenue", "Ind AS 115", "ASC 606 - largely converged"]])
         + ul("<strong>Ind AS vs IFRS carve-outs and applicability:</strong> see " + L("indas", "Ind AS vs IFRS") + ".",
              "<strong>Running an Indian subsidiary:</strong> see the " + L("dbg", "doing business in India guide") + ".",
              "<strong>Audits required in India:</strong> see " + L("audit", "company audit applicability") + ".")),
        ("/ Working between the two", "Practical points.",
         ul("<strong>One ledger, two outputs:</strong> keep Indian statutory books and map adjustments to a US GAAP reporting pack each month or quarter.",
            "<strong>Track adjustments:</strong> maintain a schedule for leases, impairments, capitalised development and inventory differences.",
            "<strong>Year-ends differ:</strong> Indian statutory year ends on 31 March; many US parents use 31 December - align cut-offs.",
            "<strong>Intercompany charges:</strong> services and royalties to the parent also need arm length pricing - see " + L("tp", "transfer pricing") + ".",
            "<strong>US entities:</strong> for a US company's own books see " + L("books", "US bookkeeping and tax compliance") + ".",
            "<strong>Acquisitions:</strong> GAAP differences matter in buyer diligence - see " + L("dd", "due diligence for foreign buyers") + ".")
         + call_box("US GAAP and Ind AS reporting", ["Ind AS or Indian GAAP statutory books",
                                                      "US GAAP reporting pack for the parent",
                                                      "GAAP difference schedules",
                                                      "Year-end alignment and cut-offs",
                                                      "Audit support in India"],
                    "Frameworks, calendar, pack format, key items.")
         + sources("KPMG 'IFRS compared to US GAAP' handbook (2026); Deloitte roadmap - IFRS and US GAAP comparison; PwC 'IFRS and US GAAP: similarities and differences'; EY IFRS / US GAAP comparison; site guide on Ind AS vs IFRS carve-outs and applicability.")),
    ],
    faqs=[("What is the main difference between US GAAP and Ind AS?", "Ind AS is IFRS-based and principles-based, while US GAAP is more rules-based; key differences include LIFO, development costs, impairment and write-down reversals, revaluation and lease accounting."),
          ("Is LIFO allowed under Ind AS?", "No. Ind AS (like IFRS) permits FIFO or weighted average cost; US GAAP permits LIFO."),
          ("Can impairment losses be reversed?", "Under Ind AS, impairment losses on assets other than goodwill can be reversed when value recovers; US GAAP does not allow reversals."),
          ("How is lease accounting different?", "Ind AS 116 uses a single lessee model; US GAAP ASC 842 keeps a finance versus operating lease distinction for lessees."),
          ("Does an Indian subsidiary need to keep two sets of books?", "Usually one ledger under Indian standards, with a US GAAP reporting pack and an adjustment schedule for the parent."),
          ("What should I send to start?", "WhatsApp +91 78018 87130 or email info@bharatquantumprospera.com with both frameworks and your reporting calendar. Or book a call directly.")],
    related=[(P["indas"], "Ind AS vs IFRS"),
             (P["dbg"], "Doing business in India guide"),
             (P["tp"], "Transfer pricing"),
             (P["books"], "US bookkeeping and tax compliance")],
    cta_h="Reporting to a US parent?", cta_b=C,
    keywords="us gaap vs ind as, major difference between us gaap and ind as, us gaap vs ind as vs ifrs, ind as vs us gaap lease accounting, lifo ind as us gaap, impairment reversal ind as us gaap, indian subsidiary us gaap reporting pack, us gaap conversion india, ind as 116 vs asc 842, us gaap accounting services india",
    desc="US GAAP vs Ind AS (2026): key differences for Indian subsidiaries of US companies - LIFO allowed only under US GAAP, development costs capitalised under Ind AS, impairment and write-down reversals and revaluation only under Ind AS, single vs dual lessee model - and how reporting packs bridge them.",
    howto={"name": "How an Indian subsidiary reports to a US parent", "description": "Book, map, adjust, reconcile.", "steps": [
        {"name": "Book", "text": "Keep statutory books under Ind AS or Indian GAAP as applicable."},
        {"name": "Map", "text": "Map the chart of accounts to the parent's US GAAP reporting pack."},
        {"name": "Adjust", "text": "Post GAAP adjustments for leases, impairment, development costs and inventory."},
        {"name": "Reconcile", "text": "Reconcile statutory and US GAAP results and align year-end cut-offs."}]})]

for p in PAGES:
    html = page(slug=p["slug"], title=p["title"], description=p["desc"], keywords=p["keywords"], hero_kicker=p["kicker"],
                hero_title_html=f'{p["title"]}, <em>{p["em"]}</em>', hero_lead=p["lead"], sections=p["sections"], faqs=p["faqs"],
                related=[(h, "Related", t) for h, t in p["related"]], cta_headline=p["cta_h"], cta_body=p["cta_b"], howto=p["howto"])
    write_page(p["slug"], html)
print("Batch ZZH complete")
