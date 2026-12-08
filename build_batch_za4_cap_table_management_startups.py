# -*- coding: utf-8 -*-
"""Batch ZA4 (8 Dec 2026): Cap table management for startups - what a cap table holds (shareholders, share classes, ESOP pool, SAFEs,
convertible notes, CCDs / CCPS), fully diluted view, the legal records it must match in India (register of members, PAS-3 return of
allotment, FC-GPR for foreign investment, demat under Rule 9B) and for a Delaware C-corp (stock ledger, board consents, 409A), when to move
from a spreadsheet to software, and common errors before a round or due diligence.
Priority sweep ac417 (8 Dec) found 'cap table management software', 'cap table management for startups', 'cap table management meaning',
'cap table management software india' and 'cap table management carta' in all 7 markets (coverage 0.50); site mentions cap tables in DD
and fundraising pages but has no dedicated page (user priority: startup advisory).
Sourced: MCA Instruction Kit PAS-3 and Taxguru / Quicko - PAS-3 under section 39(4) and 42(9) read with Rules 12 and 14; private placement
allotments within 15 days, other allotments within 30 days. FC-GPR, Rule 9B demat, ESOP, SAFE, CCD / CCPS and 409A details are already
covered on linked site pages and not restated with new figures. Delaware stock ledger described generally (section number not restated).
No vendor prices; software named only as categories. No fees."""
import advisory_lib as A
from advisory_lib import ul, table, call_box, sources
from build_lib import page, write_page

A.UPDATED = "Last updated: 8 December 2026."
SLUG = "cap-table-management-for-startups-2026-what-it-holds-esop-pool-safe-ccd-ccps-fully-diluted-india-pas-3-fc-gpr-demat-delaware-stock-ledger-spreadsheet-vs-software"

P = {
    "safe": "safe-vs-convertible-note-india-founder.html",
    "conv": "convertible-instruments-india-ccd-ccps.html",
    "esop": "esop-taxation-india-2026-perquisite-at-exercise-capital-gains-startup-deferral-foreign-esop-rsu.html",
    "fcgpr": "form-fc-gpr-filing-checklist-india-2026.html",
    "raise": "raise-money-from-foreign-or-nri-investor-india-startup-issue-shares-non-resident-fema-valuation-fc-gpr-2026.html",
    "demat": "rule-9b-dematerialisation-2-year-anniversary-october-2026.html",
    "409a": "what-is-409a-valuation.html",
    "liq": "liquidation-preference-and-anti-dilution-india-2026-meaning-1x-non-participating-waterfall-broad-based-weighted-average-full-ratchet-ccps-fema-floor.html",
    "angel": "angel-investing-due-diligence-india-2026-checklist-before-investing-in-a-startup-cap-table-mca-filings-ip-assignment-financials-pas-3-fc-gpr-red-flags.html",
}
def L(k, t):
    return f'<a href="{P[k]}">{t}</a>'

C = ("WhatsApp +91 78018 87130 or email info@bharatquantumprospera.com with your current cap table (spreadsheet or platform export), the company's "
     "country and entity type, past rounds and instruments issued, and the next round or event you are preparing for. Or book a call directly.")
PAGES = [dict(
    slug=SLUG,
    title="Cap Table Management for Startups (2026): What It Holds, the Filings It Must Match, and Spreadsheet vs Software",
    em="a cap table is only as good as the allotments, filings and board approvals behind each line.",
    kicker="/ Founders, CFOs and company secretaries &middot; Startup advisory &middot; Updated 2026-12-08",
    lead=("<strong>Cap table management means keeping an accurate, current record of who owns the company and who has a right to own part of it: founders and investors by share class, the ESOP pool and grants, and instruments that will convert, such as SAFEs, convertible notes, CCDs and CCPS - shown both as issued and fully diluted. "
          "The cap table is not the legal record itself. In India it must match the register of members, the PAS-3 returns of allotment filed with the MCA (within 15 days for a private placement and 30 days for other allotments), the FC-GPR filings for foreign investment and the demat records; for a Delaware C-corporation it must match the stock ledger, board consents and 409A valuations. "
          "A spreadsheet works for a founder-only company; once there are several investors, an ESOP and convertibles, a dedicated cap table platform reduces errors. Investors and buyers test the cap table early in due diligence, and mismatches can delay a round. "
          "CA Durgesh Chavda's team reconciles cap tables to statutory records, models rounds and conversions, and handles PAS-3, FEMA and ESOP compliance for Indian and Delaware startups.</strong>"),
    sections=[
        ("/ What a startup cap table should hold", "Lines, columns and the record each one ties to.",
         table(["Item", "What to record", "Ties to"], [
             ["Shareholders and share classes", "Name, class (equity, preference), number, issue date and price", "Register of members / stock ledger"],
             ["Allotments and transfers", "Each issue or transfer with date and consideration", "PAS-3 (India), board consents, share certificates or demat"],
             ["ESOP pool and grants", "Pool size, grants, vesting, exercises, lapses", "ESOP scheme, board and shareholder approvals - see " + L("esop", "ESOP taxation in India")],
             ["Convertible instruments", "SAFEs, convertible notes, CCDs, CCPS with conversion terms", "Instrument documents - see " + L("conv", "CCDs and CCPS") + " and " + L("safe", "SAFE vs convertible note")],
             ["Foreign investors", "Non-resident holders, pricing basis, reporting dates", "FC-GPR and related FEMA filings - see " + L("fcgpr", "FC-GPR checklist")],
             ["Fully diluted view", "Ownership if all options, warrants and convertibles convert", "Round modelling and investor term sheets"]])
         + ul("<strong>Rights matter too:</strong> liquidation preference, anti-dilution and conversion terms change what each holder receives in an exit - see " + L("liq", "liquidation preference and anti-dilution") + ".",
              "<strong>Demat status:</strong> private company shares may need to be in demat form under Rule 9B before further allotments or transfers - see " + L("demat", "Rule 9B dematerialisation") + ".",
              "<strong>Delaware companies:</strong> keep the stock ledger, board consents and 409A valuations aligned with option grants - see " + L("409a", "what is a 409A valuation") + ".")),
        ("/ Spreadsheet or software, and the errors to fix before a round", "Clean it before an investor finds the gaps.",
         ul("<strong>Spreadsheet is fine</strong> for founders only or a single simple round, if one person owns it and every change is backed by a board approval and filing.",
            "<strong>Move to a platform</strong> once there are multiple investors, an ESOP with vesting, convertibles or foreign shareholders - the value is in audit trails, vesting schedules and conversion modelling, not the software itself.",
            "<strong>Common errors to test for:</strong> allotments without PAS-3 or filed late, ESOP grants beyond the approved pool, convertibles left out of the fully diluted count, foreign allotments without FC-GPR, transfers not reflected in the register, and rounding differences across rounds.",
            "<strong>Before a round or sale:</strong> reconcile the cap table to the MCA master data, register of members and FEMA filings, and keep a reconciliation note for the investor - see " + L("angel", "angel investing due diligence") + ".",
            "<strong>Foreign or NRI investment coming in?</strong> see " + L("raise", "raising money from a foreign or NRI investor") + ".")
         + call_box("Cap table clean-up and round readiness", ["Cap table reconciliation to statutory records",
                                                              "Round and conversion modelling",
                                                              "PAS-3, SH-7 and register updates",
                                                              "FC-GPR and FEMA compliance",
                                                              "ESOP pool and grant records"],
                    "Cap table, entity, past rounds, next event.")
         + sources("MCA, Instruction Kit for e-form PAS-3 (section 39(4) and 42(9), Rules 12 and 14 of the Companies (Prospectus and Allotment of Securities) Rules, 2014); Taxguru and Quicko on PAS-3 time limits (15 days for private placement, 30 days otherwise); site guides on FC-GPR, Rule 9B demat, ESOP taxation, CCDs and CCPS, SAFEs and 409A valuation.")),
    ],
    faqs=[("What is cap table management?", "Keeping an accurate record of company ownership - shareholders by class, the ESOP pool and grants, and convertible instruments - in both issued and fully diluted form, and keeping it in line with the legal records."),
          ("What should a startup cap table include?", "Shareholders and share classes, every allotment and transfer, ESOP pool and grants, SAFEs, convertible notes, CCDs and CCPS with their terms, foreign investor details and a fully diluted view."),
          ("Is the cap table a legal document?", "No. The legal records are the register of members, allotment filings, share certificates or demat records in India, and the stock ledger and board consents for a Delaware company. The cap table must match them."),
          ("When should a startup move from a spreadsheet to cap table software?", "Usually once there are several investors, an ESOP with vesting, convertible instruments or foreign shareholders, where audit trails and conversion modelling reduce errors."),
          ("How soon must PAS-3 be filed after allotting shares?", "Within 15 days of allotment for a private placement, and within 30 days for other allotments, under section 39(4) and 42(9) read with the allotment rules."),
          ("What should I send to start?", "WhatsApp +91 78018 87130 or email info@bharatquantumprospera.com with your current cap table, entity details, past rounds and the next event. Or book a call directly.")],
    related=[(P["conv"], "CCDs and CCPS in India"),
             (P["safe"], "SAFE vs convertible note"),
             (P["fcgpr"], "FC-GPR filing checklist"),
             (P["liq"], "Liquidation preference and anti-dilution")],
    cta_h="Getting your cap table ready for a round?", cta_b=C,
    keywords="cap table management, cap table management for startups, cap table management software, cap table management software india, cap table management meaning, startup cap table template, fully diluted cap table, esop pool cap table, safe ccd ccps cap table, cap table reconciliation pas-3 fc-gpr, delaware stock ledger cap table, cap table due diligence",
    desc="Cap table management for startups (2026): what a cap table holds (share classes, ESOP pool, SAFEs, CCDs, CCPS, fully diluted view), the records it must match - register of members, PAS-3 (15 / 30 days), FC-GPR, demat, Delaware stock ledger - spreadsheet vs software and errors to fix before a round.",
    howto={"name": "How to manage a startup cap table", "description": "Record, reconcile, model, maintain.", "steps": [
        {"name": "Record", "text": "List every shareholder, class, allotment, transfer, ESOP grant and convertible instrument with dates and terms."},
        {"name": "Reconcile", "text": "Match the cap table to the register of members, PAS-3 and FC-GPR filings, demat records or the Delaware stock ledger."},
        {"name": "Model", "text": "Build the fully diluted view and model the next round, conversions and ESOP top-ups."},
        {"name": "Maintain", "text": "Update it with every board approval and filing, and move to a platform once complexity grows."}]})]

for p in PAGES:
    html = page(slug=p["slug"], title=p["title"], description=p["desc"], keywords=p["keywords"], hero_kicker=p["kicker"],
                hero_title_html=f'{p["title"]}, <em>{p["em"]}</em>', hero_lead=p["lead"], sections=p["sections"], faqs=p["faqs"],
                related=[(h, "Related", t) for h, t in p["related"]], cta_headline=p["cta_h"], cta_body=p["cta_b"], howto=p["howto"])
    write_page(p["slug"], html)
print("Batch ZA4 complete")
