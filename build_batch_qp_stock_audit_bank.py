# -*- coding: utf-8 -*-
"""Batch QP (30 Nov 2026): Stock audit for bank loans in India - banks appoint a CA firm to audit borrowers with cash credit / working
capital limits against stock and book debts; the borrower submits periodic stock statements (stock, debtors, creditors) and drawing power
is computed from them after the margins and eligibility rules in the sanction letter; the stock auditor checks physical existence and
valuation of stock, debtors ageing from the ledger, ineligible items (obsolete, slow-moving, unpaid / creditor-funded, uninsured, stock at
locations not disclosed to the bank, debtors beyond the age limit), insurance adequacy, hypothecation boards, and recomputes drawing power;
under RBI's long-standing asset classification norms drawing power should be based on current stock statements - outstanding based on
statements older than three months is treated as irregular, and a cash credit account that stays out of order (outstanding above
sanctioned limit / drawing power) continuously for 90 days becomes an NPA; RBI does not prescribe a report format - banks use their own,
often based on ICAI illustrative formats; scope (locations, statement date, book debts, format) comes from the bank's appointment letter.
Mandatory-audit thresholds vary by bank policy and RBI directions - not quoted (sources unverified).
Demand: gap list from ac326 (30 Nov 2026) - 'stock audit'; no site page mentions stock audit, stock statement or drawing power. MSME
borrowers preparing for a bank stock audit and companies needing stock statement certification need a CA. User steer 26 Nov 2026.
Facts (verified by web search 30 Nov 2026 - ICMAI handbook on stock and book debts audit, Taxguru beginner's guide to stock and receivables
audit, CAclubindia articles on stock audit of bank borrowers and arriving at drawing power, TMB stock audit policy, Patron Accounting notes
on RBI stock audit and report format, Taxmann FAQs on bank audit and NPA identification). No prices or fees; no thresholds quoted; no
portal menu paths. ICAI-safe: the firm does not claim bank panel empanelment. advisory_lib.contact() is not used."""
import advisory_lib as A
from advisory_lib import ul, table, call_box, sources
from build_lib import page, write_page

A.UPDATED = "Last updated: 30 November 2026."
SLUG = "stock-audit-for-bank-loan-india-drawing-power-calculation-stock-statement-cash-credit-ineligible-stock-debtors-ageing-npa-90-days-2026"

C = ("WhatsApp +91 78018 87130 or email info@bharatquantumprospera.com with your sanction letter (limits, margins, eligibility terms), "
     "the last few stock statements, stock registers and valuation basis, debtors and creditors ageing, insurance policies, and any "
     "stock audit report or bank letter you have received. Or book a call directly.")
PAGES = [dict(
    slug=SLUG,
    title="Stock Audit for Bank Loans in India (2026): Drawing Power Calculation, Stock Statements, Ineligible Stock, Debtors Ageing and the 90-Day NPA Rule",
    em="the check that decides how much of your cash credit you can actually draw.",
    kicker="/ MSME borrowers, CFOs, promoters with cash credit limits &middot; Working capital &middot; Updated 2026-11-30",
    lead=("<strong>Banks appoint a CA firm to audit borrowers whose cash credit or working capital limits are backed by stock and book debts. "
          "The auditor checks that the stock exists and is valued correctly, ages the debtors, strips out ineligible items and recomputes drawing power using the margins in your sanction letter. "
          "Under RBI's asset classification norms, outstanding based on stock statements older than three months is irregular, and a cash credit account out of order for 90 days becomes an NPA - so clean stock statements matter.</strong>"),
    sections=[
        ("/ What the stock auditor checks", "From stock statement to drawing power.",
         table(["Area", "What is checked"], [
             ["Stock statement", "Matches books, registers and GST returns for the statement date"],
             ["Physical stock", "Existence and condition at each location disclosed to the bank"],
             ["Valuation", "Lower of cost and net realisable value, consistent basis"],
             ["Ineligible stock", "Obsolete, slow-moving, creditor-funded, uninsured or at undisclosed locations"],
             ["Debtors", "Ageing from the ledger; debtors beyond the sanctioned age limit excluded"],
             ["Drawing power", "Eligible stock and debtors less creditors and margins per sanction terms"],
             ["Insurance and hypothecation", "Cover adequacy, bank clause, hypothecation boards"]])
         + ul("<strong>RBI norms:</strong> drawing power should rest on current stock statements; outstanding based on statements older than three months is treated as irregular, and an account out of order continuously for 90 days is an NPA.",
              "<strong>Format and scope:</strong> RBI does not prescribe a stock audit report format - banks use their own, often based on ICAI formats, and set the scope in the appointment letter.")),
        ("/ Practical points", "Prepare before the auditor arrives.",
         ul("<strong>Reconcile first:</strong> stock statement, books, GST returns and the provisional balance sheet should tell the same story.",
            "<strong>Clean the ageing:</strong> follow up or provide for old debtors - they cut drawing power.",
            "<strong>Disclose every location:</strong> stock at godowns, job workers or branches not told to the bank is excluded.",
            "<strong>Insurance:</strong> keep cover above stock value with the bank clause and correct locations.",
            "<strong>Respond to findings:</strong> answer the auditor's observations in writing; persistent gaps can lead to penal interest or limit cuts under bank policy.",
            "<strong>Avoid overdrawing:</strong> keep the outstanding within drawing power to stay clear of the 90-day NPA rule.")
         + call_box("Stock audit help", ["Stock statement preparation and reconciliation",
                                         "Pre-audit readiness review",
                                         "Drawing power computation",
                                         "Replies to stock audit observations",
                                         "CMA data and limit renewal support"],
                    "Sanction letter, stock statements, registers, ageing, insurance.")
         + sources("RBI prudential norms on income recognition, asset classification and provisioning; ICMAI handbook on stock and book debts audit; Taxguru guide to stock and receivables audit; CAclubindia articles on stock audit of bank borrowers and drawing power; bank stock audit policy documents; Taxmann FAQs on bank audit; site CMA report, turnover certificate and company audit pages.")),
    ],
    faqs=[("What is a stock audit by a bank?", "A review by a CA firm appointed by the bank to verify a borrower's stock and book debts, check valuation and eligibility, and recompute drawing power for cash credit or working capital limits."),
          ("How is drawing power calculated?", "From the stock statement: eligible stock and debtors, less creditors where required, less the margins in the sanction letter. Ineligible items such as obsolete stock and old debtors are excluded."),
          ("What happens if stock statements are not submitted on time?", "Under RBI norms, outstanding based on stock statements older than three months is treated as irregular, which can push the account towards NPA classification."),
          ("When does a cash credit account become an NPA?", "When it stays out of order - outstanding above the sanctioned limit or drawing power - continuously for 90 days, among other conditions under RBI norms."),
          ("Can the borrower choose the stock auditor?", "No. The bank appoints the stock auditor and sets the scope. The borrower can engage its own CA to prepare statements and get ready for the audit."),
          ("What should I send to start?", "WhatsApp +91 78018 87130 or email info@bharatquantumprospera.com with your sanction letter, stock statements, registers, ageing and insurance details. Or book a call directly.")],
    related=[("cma-report-for-bank-loan-india-cma-data-format-mpbf-dscr-project-report-dpr-msme-loan-documents-list-ca-certified-2026.html", "CMA report for bank loans"),
             ("turnover-certificate-by-ca-for-gem-tender-provisional-balance-sheet-signed-by-ca-udin-compilation-gst-reconciliation-india-2026.html", "Turnover certificate and provisional balance sheet"),
             ("net-worth-certificate-by-ca-india-format-for-individual-visa-tender-bank-loan-udin-icai-guidance-note-valuation-basis-2026.html", "Net worth certificate by a CA"),
             ("company-audit-applicability-checklist-india-caro-2020-internal-audit-secretarial-audit-cost-audit-thresholds-private-company-2026.html", "Company audit applicability checklist")],
    cta_h="Stock audit coming up?", cta_b=C,
    keywords="stock audit, stock audit for bank, bank stock audit india, drawing power calculation, stock statement for bank, cash credit stock statement, stock and book debts audit, ineligible stock drawing power, debtors ageing drawing power, cash credit npa 90 days",
    desc="Stock audit for bank loans: bank-appointed CA verifies stock and book debts, valuation, ineligible items and debtors ageing and recomputes drawing power per sanction margins; RBI norms - stock statements older than three months make outstanding irregular, account out of order 90 days becomes NPA; how borrowers prepare.",
    howto={"name": "How to prepare for a bank stock audit", "description": "Reconcile, clean, disclose, respond.", "steps": [
        {"name": "Reconcile statements", "text": "Match the stock statement with books, registers and GST returns."},
        {"name": "Clean ageing and stock", "text": "Identify old debtors and obsolete stock before the auditor does."},
        {"name": "Disclose locations and insure", "text": "Tell the bank every stock location; keep insurance adequate."},
        {"name": "Respond to findings", "text": "Reply to observations and keep outstanding within drawing power."}]})]

for p in PAGES:
    html = page(slug=p["slug"], title=p["title"], description=p["desc"], keywords=p["keywords"], hero_kicker=p["kicker"],
                hero_title_html=f'{p["title"]}, <em>{p["em"]}</em>', hero_lead=p["lead"], sections=p["sections"], faqs=p["faqs"],
                related=[(h, "Related", t) for h, t in p["related"]], cta_headline=p["cta_h"], cta_body=p["cta_b"], howto=p["howto"])
    write_page(p["slug"], html)
print("Batch QP complete")
