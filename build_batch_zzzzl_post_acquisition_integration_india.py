# -*- coding: utf-8 -*-
"""Batch ZZZZL (8 Dec 2026): Post-acquisition integration checklist for an Indian company - the first 100 days of finance, tax, company law
and FEMA integration after buying (or a foreign group buying) an Indian business.
Priority sweep ac408 (8 Dec) found 'post acquisition integration' (+ plan / checklist / template / framework / meaning) in all 7 markets
(coverage 0.20-0.33); site only mentions it in corporate-strategy.html and ma-transactions.html (user priority: due diligence).
Sourced: FC-TRS for resident / non-resident share transfers within 60 days of receipt of consideration per RBI circular, onus on the resident
party; practitioner guides count from the earlier of transfer or receipt / remittance of funds (Treelife, Global Law Experts) - attributed;
filed on FIRMS; late submission fee possible (not quantified). DIR-12 within 30 days of director appointment / cessation (Razorpay, Treelife,
Equitylist, Kanakkupillai; Companies Act section 170(2)); late fee figures differ between sources - not stated. Significant beneficial owner:
BEN-1 declaration to the company within 30 days of acquiring SBO or change; company files BEN-2 within 30 days of receipt (SBO Rules 2018;
ICSI, iPleaders, TaxGuru). Losses: section 119 of the Income-tax Act, 2025 corresponds to old section 79 of the 1961 Act - closely held
companies keep carried-forward losses only if 51% voting power continuity is met, with exceptions (incometaxindia.gov.in section 119 text;
Taxmann; Bloomberg Tax notes 'persons' -> 'the person' drafting change). No fees."""
import advisory_lib as A
from advisory_lib import ul, table, call_box, sources
from build_lib import page, write_page

A.UPDATED = "Last updated: 8 December 2026."
SLUG = "post-acquisition-integration-checklist-india-2026-first-100-days-finance-tax-gst-company-law-fema-fc-trs-dir-12-ben-2-loss-carry-forward-section-119"

P = {
    "ma": "ma-transactions.html",
    "cs": "corporate-strategy.html",
    "fctrs": "form-fc-trs-filing-checklist-india-2026.html",
    "qoe": "quality-of-earnings-report-2026-what-it-looks-like-example-structure-adjusted-ebitda-proof-of-cash-net-working-capital-sba-3-million-rule-indian-target.html",
    "buy": "due-diligence-checklist-for-buying-a-business-india-2026-small-business-private-company-financial-tax-gst-legal-hr-share-vs-business-purchase.html",
    "fbuyer": "due-diligence-indian-company-foreign-buyer.html",
    "txn": "transaction-due-diligence-india-for-global-buyers.html",
    "dbg": "doing-business-in-india-2026-guide-for-foreign-companies-entity-tax-fdi-compliance-repatriation.html",
}
def L(k, t):
    return f'<a href="{P[k]}">{t}</a>'

C = ("WhatsApp +91 78018 87130 or email info@bharatquantumprospera.com with the target company, the completion date, whether the buyer is Indian or "
     "foreign, and whether it was a share or business purchase. Or book a call directly.")
PAGES = [dict(
    slug=SLUG,
    title="Post-Acquisition Integration Checklist for an Indian Company (2026): The First 100 Days",
    em="Closing transfers the shares; integration makes the books, filings and controls yours.",
    kicker="/ Indian and foreign acquirers, private equity and group CFOs &middot; Due diligence and M&amp;A advisory &middot; Updated 2026-12-08",
    lead=("<strong>Post-acquisition integration is the work after completion that brings the acquired business under the buyer's control: finance and reporting, tax and GST, company law records, people, systems and - for foreign buyers - FEMA reporting. "
          "In India several deadlines start at completion: Form FC-TRS for a share transfer between a resident and a non-resident (within 60 days of receipt of consideration under the RBI circular; some practitioners count from the earlier of transfer or payment), Form DIR-12 within 30 days of director changes, and a BEN-2 return within 30 days of the company receiving a significant beneficial owner declaration (BEN-1). "
          "Tax matters too: under section 119 of the Income-tax Act, 2025 (old section 79), a closely held company can lose carried-forward losses if 51% voting power continuity breaks, subject to exceptions. "
          "CA Durgesh Chavda's team runs the finance, tax and compliance side of integration for acquirers of Indian businesses, linked to the due diligence findings.</strong>"),
    sections=[
        ("/ The first 100 days - finance, tax and compliance", "A practical checklist; order and timing depend on the deal.",
         table(["Area", "What to do", "When"], [
             ["FEMA (foreign buyer)", "Form FC-TRS on FIRMS for resident / non-resident transfers", "Within 60 days per RBI circular"],
             ["Board and directors", "Appoint or remove directors, file DIR-12, update signatories", "DIR-12 within 30 days"],
             ["Beneficial ownership", "Collect BEN-1 from new SBOs, file BEN-2", "BEN-2 within 30 days of receipt"],
             ["Registers and records", "Register of members, share certificates or demat credit", "At completion"],
             ["Tax and GST", "Update PAN / TAN records, GST registration details, bank mandates", "First weeks"],
             ["Losses and tax position", "Test section 119 (old section 79) continuity; plan for open demands", "Before and after completion"]])
         + ul("<strong>Due diligence findings:</strong> turn every issue found into an owner and a date - see the " + L("buy", "checklist for buying a business") + " and " + L("qoe", "the quality of earnings report") + ".",
              "<strong>FC-TRS detail:</strong> see " + L("fctrs", "the FC-TRS filing checklist") + ".",
              "<strong>Working-capital and completion accounts:</strong> agree the final price adjustment with the seller.",
              "<strong>Foreign groups:</strong> see " + L("dbg", "doing business in India") + " for the wider compliance calendar.")),
        ("/ Integrating finance and controls", "Where acquisitions most often lose value after closing.",
         ul("<strong>Chart of accounts and reporting:</strong> map the target's books to group reporting; set the monthly close timetable.",
            "<strong>Accounting:</strong> purchase price allocation in the acquirer's consolidated accounts under the applicable standard.",
            "<strong>Controls:</strong> bank signatories, payment approvals, delegation of authority and related-party rules.",
            "<strong>Tax calendar:</strong> TDS, GST returns, advance tax and transfer pricing for new intra-group transactions.",
            "<strong>People and payroll:</strong> employment terms, PF and gratuity records, and key-person retention.",
            "<strong>Deal context:</strong> see " + L("ma", "M&amp;A transactions") + ", " + L("cs", "corporate strategy") + " and " + L("fbuyer", "due diligence for a foreign buyer") + ".")
         + call_box("Post-acquisition integration help", ["FC-TRS, DIR-12 and BEN-2 filings",
                                                         "Completion accounts and price adjustment",
                                                         "Group reporting and monthly close",
                                                         "Tax, GST and loss carry-forward review",
                                                         "Controls and signatory set-up"],
                    "Target, completion date, buyer type.")
         + sources("RBI circular on Form FC-TRS; Treelife and Global Law Experts on FC-TRS timing; Companies Act, 2013 section 170(2) and practitioner guides on Form DIR-12; Companies (Significant Beneficial Owners) Rules, 2018 (ICSI, iPleaders, TaxGuru); Income Tax Department - section 119 of the Income-tax Act, 2025; Taxmann and Bloomberg Tax on section 79 vs section 119.")),
    ],
    faqs=[("What is post-acquisition integration?", "The work after completion that brings the acquired business under the buyer's control - finance and reporting, tax, company law records, people, systems and regulatory filings."),
          ("What filings follow the acquisition of an Indian company?", "Commonly Form FC-TRS for resident / non-resident share transfers, Form DIR-12 for director changes and Form BEN-2 after significant beneficial owner declarations, plus updates to tax, GST and bank records."),
          ("When is Form FC-TRS due?", "Within 60 days of receipt of consideration under the RBI circular; some practitioner guides count from the earlier of the transfer or the payment, so the earlier date is the safer one to calendar."),
          ("Can the target lose its tax losses after an acquisition?", "Yes. Under section 119 of the Income-tax Act, 2025 (old section 79), a closely held company keeps carried-forward losses only if 51% voting power continuity is met, subject to exceptions."),
          ("When is Form BEN-2 due?", "Within 30 days of the company receiving the BEN-1 declaration from a significant beneficial owner."),
          ("What should I send to start?", "WhatsApp +91 78018 87130 or email info@bharatquantumprospera.com with the target, completion date and buyer type. Or book a call directly.")],
    related=[(P["ma"], "M&amp;A transactions"),
             (P["qoe"], "Quality of earnings report"),
             (P["fctrs"], "FC-TRS filing checklist"),
             (P["txn"], "Transaction due diligence for global buyers")],
    cta_h="Just completed an acquisition in India?", cta_b=C,
    keywords="post acquisition integration, post acquisition integration checklist, post acquisition integration plan, post merger integration india, first 100 days after acquisition, fc-trs 60 days, dir-12 30 days, ben-2 significant beneficial owner, section 119 income-tax act 2025 losses, section 79 change in shareholding, acquiring indian company",
    desc="Post-acquisition integration checklist for an Indian company (2026): first 100 days of finance, tax, GST and company law, FC-TRS within 60 days, DIR-12 and BEN-2 within 30 days, and loss carry-forward under section 119 (old 79).",
    howto={"name": "How to integrate an acquired Indian company", "description": "File, record, align, control.", "steps": [
        {"name": "File", "text": "Complete FC-TRS (if a non-resident is involved), DIR-12 and BEN-2 within their deadlines."},
        {"name": "Record", "text": "Update the register of members, share records, PAN / TAN, GST and bank mandates."},
        {"name": "Align", "text": "Map the books to group reporting, settle completion accounts and set the close timetable."},
        {"name": "Control", "text": "Reset signatories, approvals and related-party rules, and review the tax position including losses."}]})]

for p in PAGES:
    html = page(slug=p["slug"], title=p["title"], description=p["desc"], keywords=p["keywords"], hero_kicker=p["kicker"],
                hero_title_html=f'{p["title"]}, <em>{p["em"]}</em>', hero_lead=p["lead"], sections=p["sections"], faqs=p["faqs"],
                related=[(h, "Related", t) for h, t in p["related"]], cta_headline=p["cta_h"], cta_body=p["cta_b"], howto=p["howto"])
    write_page(p["slug"], html)
print("Batch ZZZZL complete")
