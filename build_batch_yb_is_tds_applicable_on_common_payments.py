# -*- coding: utf-8 -*-
"""Batch YB (6 Dec 2026): 'Is TDS applicable on ...' quick answers - demand sweep ac346 (6 Dec) found 'is tds applicable on freight charges /
transportation charges / electricity charges / hotel room rent / insurance premium / partners remuneration / subscription charges / travelling
expenses' in 6-7 markets; site had a TDS rate chart and topic pages but no question-led applicability page.
Verified: freight / transport = payment to a contractor; no TDS where the transporter owns ten or fewer goods carriages at any time in the year
and gives a declaration with PAN (Taxmann on section 393; Bhatt & Joshi; CAclubindia; Tally); hotel accommodation taken on a regular basis by
persons other than individuals / HUFs is rent for TDS, occasional bookings and rate contracts outside (CBDT Circular 5/2002; Delhi HC via
Taxscan; CAclubindia); reimbursement of actual expenses billed separately with no mark-up generally outside TDS, mark-up or service element can
bring it in (ITAT via TaxGuru; ClearTax; TaxBuddy); electricity passed through at actual cost generally no TDS (TaxGuru; CAclubindia) - fact
dependent; insurance premium to an insurer generally not TDS (forum / commentary - stated as 'generally', not as a CBDT rule). Rates from site
TDS chart (contractors 1% / 2%, rent 10% / 2%, partner payments 10%) - section 393 of the Income-tax Act 2025 from 1 April 2026, no other
section numbers invented. No fees."""
import advisory_lib as A
from advisory_lib import ul, table, call_box, sources
from build_lib import page, write_page

A.UPDATED = "Last updated: 6 December 2026."
SLUG = "is-tds-applicable-on-freight-transport-hotel-room-rent-electricity-insurance-premium-reimbursement-partner-remuneration-section-393-2026"

P = {
    "chart": "tds-rate-chart-fy-2026-27-section-393-income-tax-act-2025-old-sections-194c-194j-194i-thresholds.html",
    "partner": "section-194t-tds-partnership-firm-partners-india.html",
    "rent": "tds-on-rent-limit-fy-2026-27-section-393-194ib-194i-194ia-property-purchase-1-percent-nri-landlord.html",
    "return": "tds-return-filing-fy-2026-27-due-dates-form-138-140-144-143-process-late-fee.html",
    "default": "tds-default-notice-traces-default-summary-password-how-to-clear-short-payment-interest-late-fee-2026.html",
}
def L(k, t):
    return f'<a href="{P[k]}">{t}</a>'

C = ("WhatsApp +91 78018 87130 or email info@bharatquantumprospera.com with the payment type, who you pay, whether you are a company, firm or "
     "individual, and any TDS default notice. Or book a call directly.")
PAGES = [dict(
    slug=SLUG,
    title="Is TDS Applicable On Freight, Transport, Hotel Room Rent, Electricity, Insurance Premium, Reimbursements and Partner Remuneration? Quick Answers for 2026-27",
    em="the payments accounts teams ask about most - and where the answer depends on the facts.",
    kicker="/ Accounts teams, founders, firms and small businesses deducting TDS &middot; TDS &middot; Updated 2026-12-06",
    lead=("<strong>From 1 April 2026 TDS sits in section 393 of the Income-tax Act, 2025, but the questions are the same. "
          "Freight and transport are contractor payments - no TDS where the transporter owns ten or fewer goods carriages at any time in the year and gives a declaration with PAN; otherwise 1% or 2%. "
          "Hotel rooms taken on a regular basis by businesses are treated as rent; occasional bookings are not. "
          "Reimbursements of actual cost billed separately, electricity passed through at cost and insurance premium paid to an insurer are generally outside TDS, while payments to partners carry 10% TDS. "
          "Where a mark-up, a bundled bill or an unclear contract is involved, the answer turns on the facts - and a wrong call means interest, a default notice and possible disallowance of the expense.</strong>"),
    sections=[
        ("/ Quick answers", "As commonly applied - check the facts of each payment.",
         table(["Payment", "TDS?"], [
             ["Freight / transport charges", "Contractor payment: 1% (individual / HUF) or 2% (others); nil if the transporter owns ten or fewer goods carriages and gives a declaration with PAN"],
             ["Hotel room rent", "Rent if rooms are taken on a regular basis by a business; not for occasional bookings or rate contracts"],
             ["Office or property rent", "Rent: 10% on land or buildings, 2% on machinery, above the threshold"],
             ["Partner salary, remuneration, interest", "10% on payments to partners above the threshold"],
             ["Reimbursement of actual expenses", "Generally no, if billed separately at cost with supporting bills; a mark-up can bring it in"],
             ["Electricity charges", "Generally no where passed through at actual cost; facts matter where bundled or marked up"],
             ["Insurance premium to an insurer", "Generally no - premium is not a contract or professional fee"],
             ["Software subscriptions, foreign vendors", "Depends on the nature of the payment and the vendor - get advice"]])
         + ul("<strong>All rates and thresholds:</strong> see the " + L("chart", "TDS rate chart for FY 2026-27") + ".",
              "<strong>Rent in detail:</strong> see " + L("rent", "TDS on rent limits") + ".",
              "<strong>Paying partners:</strong> see " + L("partner", "TDS on payments to partners") + ".")),
        ("/ Getting it right", "Practical points.",
         ul("<strong>Keep transporter declarations:</strong> the signed declaration with PAN stays on your file for the year.",
            "<strong>Ask for separate bills:</strong> professional fees and reimbursements on separate invoices make the position clear.",
            "<strong>Define regular hotel use:</strong> long-term or block bookings are where hotel rent TDS usually arises.",
            "<strong>Check PAN:</strong> without a valid PAN the rate is generally higher.",
            "<strong>Deposit and file on time:</strong> see " + L("return", "TDS return due dates and process") + ".",
            "<strong>Already got a default notice?</strong> see " + L("default", "how to clear a TDS default") + ".")
         + call_box("TDS questions", ["Payment-by-payment TDS review",
                                      "Transporter declarations and records",
                                      "Quarterly TDS returns and challans",
                                      "Default notices and corrections",
                                      "Foreign vendor and software payments"],
                    "Payment type, payee, your entity type.")
         + sources("Income-tax Act 2025 section 393 (from 1 April 2026); CBDT Circular 5/2002 on hotel accommodation; Delhi High Court on hotel room charges as rent; Taxmann; Bhatt &amp; Joshi Associates; CAclubindia; TaxGuru; ClearTax; TaxBuddy; Tally.")),
    ],
    faqs=[("Is TDS applicable on freight charges?", "Yes, as a contractor payment at 1% or 2% - unless the transporter owns ten or fewer goods carriages at any time in the year and gives a declaration with PAN."),
          ("Is TDS applicable on hotel room rent?", "Where a business takes hotel rooms on a regular basis it is treated as rent for TDS; occasional bookings and rate contracts are outside."),
          ("Is TDS applicable on reimbursement of expenses?", "Generally not, if the actual cost is billed separately with supporting bills and no mark-up; a profit or service element can bring it into TDS."),
          ("Is TDS applicable on electricity charges?", "Generally not where the electricity bill is passed through at actual cost; bundled or marked-up charges need a closer look."),
          ("Is TDS applicable on partners remuneration?", "Yes - payments to partners such as salary, remuneration, commission, bonus or interest carry 10% TDS above the threshold."),
          ("What should I send to start?", "WhatsApp +91 78018 87130 or email info@bharatquantumprospera.com with the payment type and payee. Or book a call directly.")],
    related=[(P["chart"], "TDS rate chart FY 2026-27"),
             (P["rent"], "TDS on rent limits"),
             (P["partner"], "TDS on payments to partners"),
             (P["default"], "Clearing a TDS default notice")],
    cta_h="Not sure whether to deduct TDS?", cta_b=C,
    keywords="is tds applicable on freight charges, is tds applicable on transportation charges, is tds applicable on hotel room rent, is tds applicable on electricity charges, is tds applicable on insurance premium, is tds applicable on reimbursement of expenses, is tds applicable on partners remuneration, tds on transporter 10 goods carriages declaration, tds section 393 2026, tds applicability list india",
    desc="Is TDS applicable on freight, hotel room rent, electricity, insurance premium, reimbursements and partner remuneration in 2026-27? Freight 1% / 2% unless the transporter owns ten or fewer goods carriages; regular hotel use is rent; cost-only reimbursements generally outside; partners 10%.",
    howto={"name": "How to decide whether TDS applies to a payment", "description": "Nature, payee, threshold, documents.", "steps": [
        {"name": "Nature", "text": "Identify what the payment is for - contract, rent, professional fee, reimbursement."},
        {"name": "Payee", "text": "Check the payee's status, PAN and any declaration such as the transporter declaration."},
        {"name": "Threshold", "text": "Check the threshold and rate in the TDS chart under section 393."},
        {"name": "Documents", "text": "Keep separate bills and declarations on file, then deposit and report the TDS on time."}]})]

for p in PAGES:
    html = page(slug=p["slug"], title=p["title"], description=p["desc"], keywords=p["keywords"], hero_kicker=p["kicker"],
                hero_title_html=f'{p["title"]}, <em>{p["em"]}</em>', hero_lead=p["lead"], sections=p["sections"], faqs=p["faqs"],
                related=[(h, "Related", t) for h, t in p["related"]], cta_headline=p["cta_h"], cta_body=p["cta_b"], howto=p["howto"])
    write_page(p["slug"], html)
print("Batch YB complete")
