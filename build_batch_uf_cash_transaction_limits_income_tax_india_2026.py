# -*- coding: utf-8 -*-
"""Batch UF (1 Dec 2026): Cash transaction limits under income tax in India (2026). Verified from 2+ sources: cash receipt of INR 2 lakh or
more from a person in a day, for a single transaction or for one event / occasion barred (old section 269ST; Income Tax Department section
text and cash-limit page; Business Today; taxguru); loans, deposits or specified sums of INR 20,000 or more cannot be accepted (269SS) or
repaid (269T) in cash (Income Tax Department mode of receipts and payments page; Tata AIG; taxguru); penalty equal to the amount (271DA,
271D, 271E) per the Income Tax Department summary; section 273B reasonable cause (tribunal ruling, ITD); business cash expense above INR
10,000 per person per day disallowed (old 40A(3)), INR 35,000 for goods transporters (taxguru, ClearTax, Groww, teachoo). Income-tax Act,
2025 mapping: 269SS -> 185, 269ST -> 186, 269SU -> 187, 269T -> 188 (TaxClue; TaxGuru chart; ITD section pages). New penalty section
numbers and the new number for 40A(3) are NOT stated (not verified). Cash donation over INR 2,000 not deductible per site 80G page. No fees."""
import advisory_lib as A
from advisory_lib import ul, table, call_box, sources
from build_lib import page, write_page

A.UPDATED = "Last updated: 1 December 2026."
SLUG = "cash-transaction-limit-income-tax-india-2026-2-lakh-receipt-section-269st-now-186-loan-20000-269ss-269t-now-185-188-cash-expense-10000-40a-3-penalty"

P = {
    "dep": "income-tax-notice-for-cash-deposit-reply-sft-10-lakh-limit-ais-compliance-portal-section-69a-2026.html",
    "80g": "section-80g-donation-deduction-now-section-133-income-tax-act-2025-new-regime-not-allowed-cash-2000-limit-50-100-percent-form-10be-2026.html",
    "biz": "business-owner-professional-tax-hub-india-2026-presumptive-44ad-44ada-44ae-books-44aa-tax-audit-form-26-doctors-lawyers-shop-owners.html",
    "gift": "are-gifts-taxable-in-india-2026-50000-rule-gift-from-relatives-exempt-marriage-will-inheritance-section-56-2-x-section-92-2-m.html",
    "msme": "section-43b-h-year-2-impact-buyers-mse-india.html",
    "ita": "income-tax-act-2025-guides-hub-what-changed-old-vs-new-sections-tds-393-itr-u-263-faceless-273-appeals-356-357-362-interest-423-2026.html",
}
def L(k, t):
    return f'<a href="{P[k]}">{t}</a>'

C = ("WhatsApp +91 78018 87130 or email info@bharatquantumprospera.com with details of the cash transaction, any notice received, and your "
     "books or bank statements for the period. Or book a call directly.")
PAGES = [dict(
    slug=SLUG,
    title="Cash Transaction Limits under Income Tax in India (2026): INR 2 Lakh Receipt Rule (269ST, Now Section 186), INR 20,000 Cash Loans (269SS / 269T, Now 185 / 188), INR 10,000 Cash Expenses and Penalties",
    em="take INR 2 lakh in cash and the penalty can equal the whole amount.",
    kicker="/ Business owners, shopkeepers, property buyers and sellers, families &middot; Income tax &middot; Updated 2026-12-01",
    lead=("<strong>Indian income tax law caps several cash transactions. No one may receive INR 2 lakh or more in cash from a person in a day, for a single transaction or for one event (old section 269ST, now section 186 of the Income-tax Act, 2025). "
          "Loans, deposits and specified sums of INR 20,000 or more cannot be taken or repaid in cash (old sections 269SS and 269T, now sections 185 and 188). "
          "The penalty is equal to the amount involved, and business expenses paid in cash above INR 10,000 a day to one person are disallowed (INR 35,000 for goods transporters).</strong>"),
    sections=[
        ("/ The limits at a glance", "What is barred in cash.",
         table(["Transaction", "Limit (as reported)", "Old section / 2025 Act", "Consequence"], [
             ["Receiving cash", "INR 2 lakh or more from a person in a day, per transaction or per event", "269ST / 186", "Penalty equal to amount received (old 271DA)"],
             ["Taking a loan, deposit or specified sum", "INR 20,000 or more", "269SS / 185", "Penalty equal to amount (old 271D)"],
             ["Repaying a loan or deposit", "INR 20,000 or more", "269T / 188", "Penalty equal to amount (old 271E)"],
             ["Business expense paid in cash", "Above INR 10,000 per person per day (INR 35,000 for goods transporters)", "40A(3)", "Expense disallowed"],
             ["Donation in cash", "Above INR 2,000", "See " + L("80g", "donation deduction"), "No deduction"]])
         + ul("<strong>Who is hit:</strong> the penalty for receiving cash falls on the person who receives it, not the payer.",
              "<strong>Reasonable cause:</strong> the law allows no penalty where good reason is shown (old section 273B) - document it.",
              "<strong>Exemptions:</strong> transactions with government, banks and co-operative banks are among those excluded - check the Act for your case.",
              "<strong>New penalty sections:</strong> the corresponding penalty provisions in the 2025 Act are not quoted here - check the " + L("ita", "Income-tax Act 2025 guides hub") + ".")),
        ("/ Staying compliant", "Practical points.",
         ul("<strong>Property deals:</strong> never accept or pay INR 2 lakh or more in cash for a sale, booking or advance.",
            "<strong>Weddings and events:</strong> the limit applies per event, even across several payments.",
            "<strong>Family loans:</strong> route loans of INR 20,000 or more through the bank, both ways; gifts have their own rules - see " + L("gift", "gift tax") + ".",
            "<strong>Shops and businesses:</strong> track daily cash payments to each supplier - see the " + L("biz", "business owner tax hub") + ".",
            "<strong>Cash deposits:</strong> large deposits trigger reporting and notices - see " + L("dep", "cash deposit notices") + ".",
            "<strong>Got a notice?</strong> respond with evidence of the source and reason - do not ignore it.")
         + call_box("cash transaction compliance", ["Cash limit review for your business",
                                                    "Penalty notice reply",
                                                    "Reasonable cause submission",
                                                    "Books and bank reconciliation",
                                                    "Property and event payment planning"],
                    "Transaction details, notice, books, bank statements.")
         + sources("Income-tax Act, 1961 sections 40A(3), 269SS, 269ST, 269T, 271D, 271DA, 271E and 273B; Income-tax Act, 2025 sections 185, 186, 187 and 188 (mapping per TaxClue and TaxGuru); Income Tax Department section pages and limit-on-cash-transactions page; Business Today, taxguru, ClearTax, Groww, Tata AIG.")),
    ],
    faqs=[("What is the cash receipt limit under income tax?", "Less than INR 2 lakh from a person in a day, per transaction or per event (old 269ST, now section 186)."),
          ("What is the penalty for receiving INR 2 lakh or more in cash?", "A penalty equal to the amount received, levied on the receiver."),
          ("Can I take a loan in cash from a relative?", "Not INR 20,000 or more - loans and deposits of that size must go through banking channels (old 269SS, now section 185)."),
          ("Can I repay a loan in cash?", "Not INR 20,000 or more (old 269T, now section 188); the penalty equals the amount repaid."),
          ("What is the cash expense limit for businesses?", "Expenses paid in cash above INR 10,000 a day to one person are disallowed; INR 35,000 for goods transporters."),
          ("What should I send to start?", "WhatsApp +91 78018 87130 or email info@bharatquantumprospera.com with the transaction details and any notice. Or book a call directly.")],
    related=[(P["dep"], "Income tax notice for cash deposit"),
             (P["biz"], "Business owner tax hub"),
             (P["gift"], "Are gifts taxable in India?"),
             (P["80g"], "Section 80G donation deduction")],
    cta_h="Dealing in cash?", cta_b=C,
    keywords="cash transaction limit income tax, 2 lakh cash limit section 269st, section 186 income tax act 2025, cash loan 20000 269ss, 269t cash repayment, cash payment limit 10000 40a(3), penalty for cash receipt, cash limit property deal, cash wedding expense limit, income tax cash rules 2026",
    desc="Cash transaction limits under income tax: no cash receipt of INR 2 lakh or more (269ST, now section 186); no cash loans or repayments of INR 20,000 or more (269SS / 269T, now 185 / 188); penalty equal to amount; business cash expenses over INR 10,000 a day disallowed.",
    howto={"name": "How to stay within income tax cash limits", "description": "Check, route, record, respond.", "steps": [
        {"name": "Check", "text": "Is the cash receipt INR 2 lakh or more, or the loan INR 20,000 or more?"},
        {"name": "Route", "text": "Use bank transfer, cheque or draft instead."},
        {"name": "Record", "text": "Keep evidence of reasonable cause where cash was unavoidable."},
        {"name": "Respond", "text": "Reply to any penalty notice with documents."}]})]

for p in PAGES:
    html = page(slug=p["slug"], title=p["title"], description=p["desc"], keywords=p["keywords"], hero_kicker=p["kicker"],
                hero_title_html=f'{p["title"]}, <em>{p["em"]}</em>', hero_lead=p["lead"], sections=p["sections"], faqs=p["faqs"],
                related=[(h, "Related", t) for h, t in p["related"]], cta_headline=p["cta_h"], cta_body=p["cta_b"], howto=p["howto"])
    write_page(p["slug"], html)
print("Batch UF complete")
