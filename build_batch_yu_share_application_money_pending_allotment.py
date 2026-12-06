# -*- coding: utf-8 -*-
"""Batch YU (6 Dec 2026): share application money pending allotment - demand sweep ac355 (6 Dec) found 'share application money pending allotment
(meaning, time limit, in balance sheet)', 'share application money received journal entry', 'share application money account' in all 7 markets;
site's private placement page mentions the 60-day rule but not the accounting or deposit consequences.
Verified (2+ sources): section 42(6) Companies Act 2013 - allot within 60 days of receiving application money, otherwise repay within 15 days
after the 60 days, failing which interest at 12% a year from the 60th day (TaxGuru; ClearTax; Taxmann; Treelife; ICSI material; iPleaders gives
16 days - outlier, not stated); money not allotted or refunded on time is treated as a deposit under the deposit rules - sources word this
differently - stated as commonly treated (IndiaFilings; TaxGuru); penalty under section 42 on the company, promoters and directors - amount NOT
stated; Schedule III - non-refundable share application money up to the issued capital shown as a separate line 'share application money pending
allotment' within equity; refundable portion under other current liabilities with interest; notes disclose terms, number of shares, period pending
and reasons for delay (ca2013 Schedule III; Taxmann; ICAI Navi Mumbai; ICAI EAC opinion that it is not interchangeable with interest-free
advances); Ind AS presentation under other equity / other financial liabilities (Taxmann Ind AS checklist). Foreign subscribers: allot within 60
days of receipt under FEMA, FC-GPR within 30 days of allotment (site pages). No fees."""
import advisory_lib as A
from advisory_lib import ul, table, call_box, sources
from build_lib import page, write_page

A.UPDATED = "Last updated: 6 December 2026."
SLUG = "share-application-money-pending-allotment-2026-60-days-section-42-refund-15-days-12-percent-interest-deposit-balance-sheet-schedule-iii-journal-entry"

P = {
    "pp": "private-placement-shares-section-42-pas-4-pas-3-60-days-allotment-200-persons-startup-fundraise-2026.html",
    "fcgpr": "form-fc-gpr-filing-checklist-india-2026.html",
    "loan": "loan-from-family-relatives-taxable-india-section-68-69-69a-unexplained-cash-credit-269ss-gift-vs-loan-2026.html",
    "hub": "company-corporate-actions-hub-india-2026-share-capital-sh-7-allotment-pas-3-share-transfer-directors-name-change-registered-office-conversion.html",
}
def L(k, t):
    return f'<a href="{P[k]}">{t}</a>'

C = ("WhatsApp +91 78018 87130 or email info@bharatquantumprospera.com with how much application money is held, when it was received, from whom "
     "(founders, investors, foreign subscribers) and why allotment is pending. Or book a call directly.")
PAGES = [dict(
    slug=SLUG,
    title="Share Application Money Pending Allotment (2026): The 60-Day Rule, Refund Within 15 Days With 12% Interest, Deposit Risk, and Balance Sheet Presentation",
    em="money in for shares not yet issued has a clock on it - and a specific place in the balance sheet.",
    kicker="/ Private companies, startups raising from founders or investors, accountants closing the books &middot; Company law and accounting &middot; Updated 2026-12-06",
    lead=("<strong>When a company receives money for shares it has not yet allotted, section 42 of the Companies Act 2013 gives it 60 days to allot. "
          "If it cannot, it must repay within 15 days after those 60 days, and late refunds carry interest at 12% a year from the 60th day; money that is neither allotted nor refunded in time is commonly treated as a deposit under the deposit rules, with penalties for the company and directors. "
          "In the balance sheet, non-refundable application money up to the issued capital is shown as a separate line - share application money pending allotment - within equity, while any refundable amount and interest sit under other current liabilities, with notes on the terms, the shares to be issued and how long it has been pending. "
          "Foreign subscribers add FEMA timelines on top.</strong>"),
    sections=[
        ("/ The rules and the accounting", "Section 42 and Schedule III, as commonly applied.",
         table(["Point", "Position"], [
             ["Time to allot", "60 days from receipt of application money"],
             ["If not allotted", "Repay within 15 days after the 60 days"],
             ["Late refund", "Interest at 12% a year from the 60th day"],
             ["Neither allotted nor refunded", "Commonly treated as a deposit; penalties under section 42"],
             ["Balance sheet - non-refundable", "Separate line in equity: share application money pending allotment"],
             ["Balance sheet - refundable", "Other current liabilities, with interest due"],
             ["Notes", "Terms, number of shares, period pending, reasons for delay"],
             ["Ind AS companies", "Other equity / other financial liabilities"]])
         + ul("<strong>Private placement process:</strong> see " + L("pp", "private placement under section 42") + ".",
              "<strong>Foreign subscribers:</strong> allot within 60 days and file FC-GPR within 30 days of allotment - see " + L("fcgpr", "Form FC-GPR checklist") + ".",
              "<strong>Allotment filings:</strong> see " + L("hub", "the corporate actions hub") + ".")),
        ("/ Journal entries and practical points", "What accountants usually record.",
         ul("<strong>On receipt:</strong> bank account debited, share application money account credited.",
            "<strong>On allotment:</strong> share application money transferred to share capital (and securities premium, if any).",
            "<strong>On refund:</strong> share application money account debited, bank credited - with interest if late.",
            "<strong>Do not park it as an advance:</strong> ICAI has said share application money and interest-free advances are not interchangeable.",
            "<strong>Source of funds:</strong> large receipts can be questioned in income-tax scrutiny - see " + L("loan", "unexplained credits and loans from family") + ".",
            "<strong>Year-end:</strong> allot or refund before closing where possible so the balance sheet stays clean.")
         + call_box("share application money", ["Allotment timeline and PAS-3 filing",
                                                "Refund and interest computation",
                                                "Balance sheet presentation and notes",
                                                "FEMA and FC-GPR for foreign money",
                                                "Deposit rule exposure review"],
                    "Amount, date received, subscribers, reason pending.")
         + sources("Companies Act 2013 section 42 and the Companies (Acceptance of Deposits) Rules; Schedule III (Division I and II); ICAI Expert Advisory Committee opinion; TaxGuru; ClearTax; Taxmann; Treelife; ICAI Navi Mumbai branch; ca2013; IndiaFilings; ICSI material.")),
    ],
    faqs=[("What is the time limit for share application money pending allotment?", "Shares must be allotted within 60 days of receiving the application money; otherwise the money is repaid within the next 15 days."),
          ("What if the refund is late?", "Interest at 12% a year is payable from the 60th day, and money neither allotted nor refunded is commonly treated as a deposit."),
          ("Where is share application money shown in the balance sheet?", "Non-refundable money up to the issued capital is a separate line in equity; refundable money and interest go under other current liabilities."),
          ("What is the journal entry for share application money received?", "Debit bank, credit share application money account; on allotment transfer it to share capital and any premium."),
          ("Does FEMA add anything for foreign subscribers?", "Yes - allot within 60 days of receiving the money and file FC-GPR within 30 days of allotment."),
          ("What should I send to start?", "WhatsApp +91 78018 87130 or email info@bharatquantumprospera.com with the amount, date received and subscribers. Or book a call directly.")],
    related=[(P["pp"], "Private placement under section 42"),
             (P["fcgpr"], "Form FC-GPR checklist"),
             (P["hub"], "Corporate actions hub"),
             (P["loan"], "Unexplained credits and loans from family")],
    cta_h="Holding share application money?", cta_b=C,
    keywords="share application money pending allotment, share application money time limit, share application money 60 days, share application money in balance sheet, share application money journal entry, share application money refund 12 percent interest, share application money deposit rules, schedule iii share application money, share application money account, share application money meaning",
    desc="Share application money pending allotment (2026): allot within 60 days (section 42) or refund within 15 days, else 12% interest and deposit treatment; non-refundable amount shown in equity, refundable in other current liabilities; FEMA 60 days and FC-GPR for foreign subscribers.",
    howto={"name": "How to handle share application money", "description": "Record, allot or refund, present, report.", "steps": [
        {"name": "Record", "text": "Credit the share application money account when money is received."},
        {"name": "Allot or refund", "text": "Allot within 60 days or refund within the next 15 days, with interest if late."},
        {"name": "Present", "text": "Show non-refundable money in equity and refundable money under other current liabilities, with notes."},
        {"name": "Report", "text": "File PAS-3 on allotment and FC-GPR for foreign subscribers."}]})]

for p in PAGES:
    html = page(slug=p["slug"], title=p["title"], description=p["desc"], keywords=p["keywords"], hero_kicker=p["kicker"],
                hero_title_html=f'{p["title"]}, <em>{p["em"]}</em>', hero_lead=p["lead"], sections=p["sections"], faqs=p["faqs"],
                related=[(h, "Related", t) for h, t in p["related"]], cta_headline=p["cta_h"], cta_body=p["cta_b"], howto=p["howto"])
    write_page(p["slug"], html)
print("Batch YU complete")
