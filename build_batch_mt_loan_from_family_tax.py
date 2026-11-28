# -*- coding: utf-8 -*-
"""Batch MT (29 Nov 2026): Loan from family or relatives in India - is it taxable, how the tax department tests it (section 68
cash credits, sections 69 / 69A / 69C unexplained investments, money and expenditure), the 115BBE rate on unexplained income, the
cash limits on taking and repaying loans (269SS / 269T), gift vs loan, interest, and documents.
Demand: sweep ac285 (29 Nov 2026), all 7 markets: 'is loan from family taxable', 'do i have to pay taxes on a loan from a family
member' (coverage 0.33), 'loan from family tax implications', 'loan from family member tax', 'personal loan from family tax'
(0.50), 'unexplained investment section 69 / 69a / 69c' (0.50). No page on the site (cash deposit and property notice pages touch
section 69A). Families funding property purchases and businesses, and people facing notices, need documentation and reply help.
User steer 26 Nov 2026: more call bookings.
Facts (Income-tax Act, 1961): a genuine loan is a capital receipt, not income, so receiving or repaying principal is not taxed;
section 68 taxes a sum credited in the books where the nature and source are not satisfactorily explained (identity,
creditworthiness and genuineness of the lender are examined); sections 69, 69A and 69C tax unexplained investments, money / assets
and expenditure; income under sections 68 to 69D is taxed at a flat 60% plus surcharge and cess under section 115BBE, with no
deductions; section 269SS bars accepting a loan or deposit of INR 20,000 or more otherwise than by account payee cheque / draft /
electronic bank transfer, and section 269T applies the same to repayment, with penalties under sections 271D and 271E equal to the
amount; a gift from a relative is exempt under section 56(2)(x) but is not a loan; interest received is taxable for the lender,
and interest paid is deductible only if the loan is used for business or house property. The same rules continue in the
Income-tax Act, 2025 under new section numbers. No fees, no portal menu paths. advisory_lib.contact() is not used."""
import advisory_lib as A
from advisory_lib import ul, table, call_box, sources
from build_lib import page, write_page

A.UPDATED = "Last updated: 29 November 2026."
SLUG = "loan-from-family-relatives-taxable-india-section-68-69-69a-unexplained-cash-credit-269ss-gift-vs-loan-2026"

C = ("WhatsApp +91 78018 87130 or email info@bharatquantumprospera.com with who lent the money and your relationship, the "
     "amounts and dates, how it was paid (bank transfer, cheque, cash), whether there is a loan agreement and interest, what the "
     "money was used for, and any notice received. Or book a call directly.")
PAGES = [dict(
    slug=SLUG,
    title="Is a Loan From Family Taxable in India? (2026) Loans From Relatives, Section 68 Cash Credits, Unexplained Investments Under Sections 69 and 69A, Cash Limits and Gift vs Loan",
    em="a genuine loan is not income - if you can prove it.",
    kicker="/ Individuals and businesses borrowing from parents, siblings and relatives &middot; Loans, gifts and unexplained income &middot; Updated 2026-11-29",
    lead=("<strong>A genuine loan from a family member is not income, so you pay no tax on receiving or repaying it. "
          "The risk is proof: if you cannot show who lent the money, that they could afford it and that the loan is real, the tax department can treat it as unexplained income under section 68 or sections 69 and 69A - taxed at a flat 60% plus surcharge and cess. "
          "Take and repay loans of INR 20,000 or more only through the bank.</strong>"),
    sections=[
        ("/ How a family loan is tested", "Sections 68, 69, 69A and 115BBE.",
         table(["Point", "Position"], [
             ["Genuine loan", "Not income - receiving or repaying the principal is not taxed"],
             ["Section 68 (cash credits in books)", "Taxed as income if the nature and source are not satisfactorily explained"],
             ["What is examined", "Identity of the lender, the lender's capacity to lend, and genuineness of the transaction"],
             ["Sections 69, 69A, 69C", "Unexplained investments, money or assets, and expenditure taxed as income"],
             ["Rate on unexplained income", "Flat 60% plus surcharge and cess under section 115BBE, no deductions"],
             ["Cash loans (269SS / 269T)", "Loans or repayments of INR 20,000 or more must go through the bank; penalty equal to the amount otherwise"]])
         + ul("<strong>Gift vs loan:</strong> a gift from a relative is tax-free under section 56(2)(x), but a gift is not repaid - label and document the transaction correctly.",
              "<strong>New Act:</strong> the same rules continue in the Income-tax Act, 2025 under new section numbers.")),
        ("/ Documents and interest", "Make the loan defensible.",
         ul("<strong>Paper trail:</strong> a simple loan agreement or acknowledgement, bank transfers both ways, and a repayment schedule.",
            "<strong>Lender's capacity:</strong> keep the lender's bank statement or income tax return showing where the money came from.",
            "<strong>Interest:</strong> interest received is taxable for the lender; interest paid is deductible only if the loan is used for business or a house property.",
            "<strong>Property purchases:</strong> loans from family used to buy property are commonly questioned - keep the evidence ready before the purchase.",
            "<strong>Notices:</strong> reply with the lender's identity, capacity and the bank trail; avoid explanations that cannot be proved.")
         + call_box("family loans and unexplained income notices", ["Loan vs gift structuring",
                                                                    "Documentation for family loans",
                                                                    "Section 68 and 69 notice replies",
                                                                    "Cash loan penalty exposure",
                                                                    "Property purchase source-of-funds files"],
                    "Lender and relationship, amounts and dates, payment mode, agreement and interest, use of funds, any notice.")
         + sources("Income-tax Act, 1961 (sections 56(2)(x), 68, 69, 69A, 69C, 115BBE, 269SS, 269T, 271D and 271E) and the corresponding provisions of the Income-tax Act, 2025; site cash deposit notice, property purchase notice, gift tax and clubbing pages.")),
    ],
    faqs=[("Is a loan from family taxable in India?", "No, a genuine loan is not income, so receiving or repaying the principal is not taxed. It must be documented - who lent it, that they could afford it and that it is a real loan - or the tax department can treat it as unexplained income."),
          ("What happens if I cannot explain a loan or cash credit?", "It can be taxed as income under section 68 (credits in books) or sections 69 and 69A (unexplained investments or money), at a flat 60% plus surcharge and cess under section 115BBE, with no deductions."),
          ("Can I take a loan from a relative in cash?", "Not for INR 20,000 or more. Section 269SS requires such loans to be taken through the bank, and section 269T applies the same to repayment; otherwise a penalty equal to the amount can apply."),
          ("Is it better to take a gift or a loan from parents?", "A gift from a relative is tax-free and not repaid; a loan is repaid and may carry interest. Choose based on intention, document it correctly, and remember that income from gifted assets can be clubbed in some family relationships."),
          ("Is interest on a family loan taxable?", "Yes, interest received is taxable for the lender. The borrower can deduct it only if the money is used for business or a house property."),
          ("What should I send to start?", "WhatsApp +91 78018 87130 or email info@bharatquantumprospera.com with the lender and relationship, amounts and dates, payment mode, agreement and interest, use of funds and any notice. Or book a call directly.")],
    related=[("income-tax-notice-for-cash-deposit-reply-sft-10-lakh-limit-ais-compliance-portal-section-69a-2026.html", "Income tax notice for cash deposit"),
             ("income-tax-notice-for-property-land-purchase-why-you-got-it-how-to-reply-source-of-funds-2026.html", "Notice for property purchase"),
             ("section-56-2-x-gift-tax-india-2026.html", "Gift tax under section 56(2)(x)"),
             ("clubbing-of-income-india-spouse-minor-child-section-64-gift-to-wife-1500-exemption-huf-2026.html", "Clubbing of income")],
    cta_h="Borrowed from family or received a notice about it?", cta_b=C,
    keywords="is loan from family taxable, loan from family member tax, loan from relatives tax india, personal loan from family tax, section 68 cash credit, unexplained investment section 69, section 69a, section 115bbe 60 percent, 269ss cash loan limit, gift vs loan from parents",
    desc="Is a loan from family taxable in India? A genuine loan is not income, but unexplained credits and investments are taxed under sections 68, 69 and 69A at 60% plus surcharge and cess (115BBE); loans of INR 20,000+ only via bank (269SS / 269T); gift vs loan, interest and documents.",
    howto={"name": "How to document a loan from family", "description": "Bank, paper, capacity, repay.", "steps": [
        {"name": "Use the bank", "text": "Transfer and repay through bank accounts - never INR 20,000 or more in cash."},
        {"name": "Put it in writing", "text": "Loan agreement or acknowledgement, with any interest and repayment terms."},
        {"name": "Show capacity", "text": "Keep the lender's bank statement or return showing the source."},
        {"name": "Repay as agreed", "text": "Keep the repayment trail; report interest where applicable."}]})]

for p in PAGES:
    html = page(slug=p["slug"], title=p["title"], description=p["desc"], keywords=p["keywords"], hero_kicker=p["kicker"],
                hero_title_html=f'{p["title"]}, <em>{p["em"]}</em>', hero_lead=p["lead"], sections=p["sections"], faqs=p["faqs"],
                related=[(h, "Related", t) for h, t in p["related"]], cta_headline=p["cta_h"], cta_body=p["cta_b"], howto=p["howto"])
    write_page(p["slug"], html)
print("Batch MT complete")
