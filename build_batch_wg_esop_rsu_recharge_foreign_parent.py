# -*- coding: utf-8 -*-
"""Batch WG (1 Dec 2026): ESOP / RSU recharge by a foreign parent to its Indian subsidiary. Verified: CBIC Circular 213/7/2024-GST dated
26 June 2024 - where the foreign holding company issues ESOP / ESPP / RSU to employees of the Indian subsidiary and the subsidiary
reimburses the cost on a cost-to-cost basis (market value of the securities, no fee, mark-up or commission), there is no supply of service
and no GST; any fee, mark-up or commission takes it outside the clarification (GST Council circular PDF; EY; Taxmann; LiveLaw); the Indian
employer computes the perquisite on parent-company shares and deducts tax from salary (Deloitte; Chambers practice guide); deductibility of
the recharge - tribunal rulings have largely allowed it as a business expense while the revenue has at times argued it is capital in
nature (ITAT Chennai via TaxGuru; ITAT Delhi Axis Risk Consulting; International Tax Review; Trilegal) - attributed; transfer pricing -
documented recharge agreement advised; where there is no recharge or cash outflow, rulings have excluded ESOP cost from the operating cost
base (Trilegal; Deloitte) - attributed; remittance of the reimbursement - commonly treated as reimbursement without withholding, as reported
(Deloitte) - attributed; Form 145 / 146 (old 15CA / 15CB) per site section map. No case citations beyond names, no fees."""
import advisory_lib as A
from advisory_lib import ul, table, call_box, sources
from build_lib import page, write_page

A.UPDATED = "Last updated: 1 December 2026."
SLUG = "esop-rsu-recharge-foreign-parent-to-indian-subsidiary-2026-gst-circular-213-cost-to-cost-no-gst-tds-on-perquisite-deductibility-transfer-pricing-remittance"

P = {
    "esop": "esop-taxation-india-2026-perquisite-at-exercise-capital-gains-startup-deferral-foreign-esop-rsu.html",
    "mgmt": "management-fees-paid-by-indian-subsidiary-to-foreign-parent-tds-section-393-fts-make-available-dtaa-transfer-pricing-benefit-test-gst-reverse-charge-2026.html",
    "tp": "transfer-pricing-safe-harbour-vs-apa-india-2026-15-5-percent-it-services-form-49-advance-pricing-agreement.html",
    "dbg": "doing-business-in-india-2026-guide-for-foreign-companies-entity-tax-fdi-compliance-repatriation.html",
}
def L(k, t):
    return f'<a href="{P[k]}">{t}</a>'

C = ("WhatsApp +91 78018 87130 or email info@bharatquantumprospera.com with the plan rules, the recharge agreement or debit notes from the "
     "parent, how the cost is computed and how the Indian payroll handles the perquisite. Or book a call directly.")
PAGES = [dict(
    slug=SLUG,
    title="ESOP and RSU Recharge by a Foreign Parent to Its Indian Subsidiary (2026): GST Circular 213/7/2024 on Cost-to-Cost Reimbursement, TDS on the Perquisite, Deductibility, Transfer Pricing and Remitting the Recharge",
    em="the recharge invoice touches GST, payroll, transfer pricing and FEMA at once.",
    kicker="/ Foreign-owned Indian subsidiaries, HR and finance teams &middot; Cross-border employee equity &middot; Updated 2026-12-01",
    lead=("<strong>When a foreign parent grants ESOPs, ESPP or RSUs in its own shares to employees of its Indian subsidiary and recharges the cost, four questions follow. "
          "On GST, CBIC Circular 213/7/2024-GST of 26 June 2024 says a cost-to-cost reimbursement at the market value of the securities, with no fee, mark-up or commission, is not a supply, so no GST applies; any mark-up takes it outside that clarification. "
          "On payroll, the Indian employer computes the perquisite and deducts tax from salary. On income tax, tribunals have largely allowed the recharge as a business expense, though the revenue has at times argued it is capital. "
          "On transfer pricing and the remittance itself, a documented recharge agreement matters most.</strong>"),
    sections=[
        ("/ The recharge at a glance", "Each angle and the current position.",
         table(["Angle", "Position"], [
             ["GST", "Cost-to-cost reimbursement at market value with no fee, mark-up or commission: no supply, no GST (Circular 213/7/2024-GST)"],
             ["GST with a mark-up", "Falls outside the circular - examine as a supply"],
             ["Employee tax", "Indian employer computes the perquisite on parent shares and deducts tax from salary"],
             ["Deduction for the subsidiary", "Tribunals have largely allowed it; revenue has at times argued capital nature"],
             ["Transfer pricing", "Documented recharge agreement advised; treatment of ESOP cost in the cost base has been litigated"],
             ["Remittance", "Commonly treated as reimbursement without withholding, as reported - document it and check Form 145 / 146 needs"]])
         + ul("<strong>Employee side:</strong> see " + L("esop", "ESOP taxation in India") + ".",
              "<strong>Other parent charges:</strong> see " + L("mgmt", "management fees to a foreign parent") + ".",
              "<strong>Pricing method:</strong> see " + L("tp", "safe harbour vs APA") + ".")),
        ("/ What subsidiaries should put in place", "Practical points.",
         ul("<strong>Recharge agreement:</strong> sign it before the first debit note, setting out the cost basis and timing.",
            "<strong>No mark-up:</strong> keep the recharge at cost if you want to rely on the GST circular.",
            "<strong>Payroll trail:</strong> match the perquisite reported in Form 130 with the plan records and the recharge.",
            "<strong>Accounting:</strong> align the share-based payment charge in the books with the recharge invoices.",
            "<strong>Transfer pricing file:</strong> explain how the ESOP cost is treated in the margin analysis.",
            "<strong>Group view:</strong> see the " + L("dbg", "doing-business guide") + ".")
         + call_box("ESOP and RSU recharges", ["Recharge agreement review",
                                               "GST position check",
                                               "Payroll perquisite and TDS",
                                               "Deductibility and transfer pricing",
                                               "Remittance documentation"],
                    "Plan rules, recharge agreement, debit notes, payroll data.")
         + sources("CBIC Circular 213/7/2024-GST dated 26 June 2024 (GST Council); EY and BDO alerts on 53rd GST Council circulars; Taxmann; LiveLaw; Deloitte presentation on ESOPs; Chambers Employee Incentives 2025 (India); ITAT rulings (Chennai, Delhi); International Tax Review; Trilegal.")),
    ],
    faqs=[("Is GST payable on ESOP recharge by a foreign parent?", "Not where the subsidiary reimburses on a cost-to-cost basis at market value with no fee, mark-up or commission - CBIC Circular 213/7/2024-GST treats that as no supply."),
          ("What if the parent adds a mark-up to the recharge?", "The arrangement falls outside the circular and needs to be examined as a supply of service."),
          ("Who deducts tax on ESOPs of a foreign parent?", "The Indian employer computes the perquisite and deducts tax from the employee salary."),
          ("Can the Indian subsidiary deduct the ESOP recharge?", "Tribunals have largely allowed it as a business expense, though the revenue has at times argued it is capital in nature - the facts and documents matter."),
          ("Do we need a recharge agreement?", "It is strongly advisable for GST, transfer pricing and the remittance trail."),
          ("What should I send to start?", "WhatsApp +91 78018 87130 or email info@bharatquantumprospera.com with the plan rules and recharge documents. Or book a call directly.")],
    related=[(P["esop"], "ESOP taxation in India"),
             (P["mgmt"], "Management fees to a foreign parent"),
             (P["tp"], "Transfer pricing safe harbour vs APA"),
             (P["dbg"], "Doing business in India guide")],
    cta_h="Getting ESOP recharges from your parent?", cta_b=C,
    keywords="esop recharge foreign parent india, rsu recharge indian subsidiary, circular 213/7/2024 gst esop, gst on esop reimbursement, esop cost reimbursement holding company, esop recharge deductibility india, esop transfer pricing india, rsu tds indian employer, esop recharge remittance, espp reimbursement gst",
    desc="ESOP / RSU recharge by a foreign parent to an Indian subsidiary 2026: CBIC Circular 213/7/2024-GST - cost-to-cost reimbursement at market value with no mark-up is not a supply, no GST; Indian employer deducts tax on the perquisite; tribunals largely allow the deduction; transfer pricing and remittance need a recharge agreement.",
    howto={"name": "How to set up an ESOP recharge", "description": "Agree, price, document, remit.", "steps": [
        {"name": "Agree", "text": "Sign a recharge agreement with the parent."},
        {"name": "Price", "text": "Recharge at cost with no fee or mark-up."},
        {"name": "Document", "text": "Match payroll perquisites, books and debit notes."},
        {"name": "Remit", "text": "Remit with the right documentation and bank forms."}]})]

for p in PAGES:
    html = page(slug=p["slug"], title=p["title"], description=p["desc"], keywords=p["keywords"], hero_kicker=p["kicker"],
                hero_title_html=f'{p["title"]}, <em>{p["em"]}</em>', hero_lead=p["lead"], sections=p["sections"], faqs=p["faqs"],
                related=[(h, "Related", t) for h, t in p["related"]], cta_headline=p["cta_h"], cta_body=p["cta_b"], howto=p["howto"])
    write_page(p["slug"], html)
print("Batch WG complete")
