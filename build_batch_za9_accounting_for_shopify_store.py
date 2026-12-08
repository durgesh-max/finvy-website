# -*- coding: utf-8 -*-
"""Batch ZA9 (8 Dec 2026): Accounting for a Shopify store (US LLC / C-corp, including Indian founders) - recording payouts gross
(sales, discounts, refunds, Shopify and payment fees, chargebacks), clearing accounts, sales tax (the merchant registers and remits for its
own storefront unless enrolled in Shopify-managed filing; own store is not a marketplace sale), inventory and COGS (Shopify tracks
quantities; cost accounting needs the books), Form 1099-K (USD 20,000 and 200 transactions), month-end close, foreign-owned LLC Form 5472.
Priority sweep ac419 (8 Dec) found 'accounting software for shopify store' (0.25), 'does shopify have an inventory system' (0.25),
'accounting for shopify store' (0.33) in all 7 markets; the site has an Amazon FBA accounting page and a D2C incorporation page but no
Shopify accounting page (Glob shopify returned nothing). User priority: US accounting and bookkeeping.
Sourced: Shopify Help Center 'US sales tax' (Shopify does not remit unless US sales tax is managed by Shopify / automated filing) and
'Form 1099-K tax reporting with Shopify Payments' (federal threshold more than USD 20,000 and more than 200 transactions; states can
differ); runfutureproof and QuickBooks on own-storefront vs marketplace-facilitator sales; IRS / OBBB 1099-K threshold already verified
on site. Older blog posts citing USD 600 are outdated and not used. No software prices; no fees."""
import advisory_lib as A
from advisory_lib import ul, table, call_box, sources
from build_lib import page, write_page

A.UPDATED = "Last updated: 8 December 2026."
SLUG = "accounting-for-shopify-store-2026-us-llc-bookkeeping-payouts-fees-refunds-sales-tax-inventory-cogs-1099-k-20000-indian-founders-form-5472"

P = {
    "fba": "accounting-for-amazon-fba-sellers-us-2026-bookkeeping-settlement-reports-cogs-inventory-sales-tax-marketplace-facilitator-1099-k-20000-indian-owned-llc-form-5472.html",
    "nexus": "us-sales-tax-nexus-for-indian-saas-and-d2c-sellers-2026-wayfair-economic-nexus-100000-thresholds-saas-taxable-states-marketplace-registration.html",
    "d2c": "us-incorporation-for-d2c.html",
    "coa": "chart-of-accounts-for-llc-2026-sample-numbering-major-components-single-member-vs-multi-member-capital-accounts-foreign-owned-llc-form-5472-related-party-quickbooks.html",
    "month": "monthly-bookkeeping-checklist-us-small-business-2026-month-end-close-template-bank-reconciliation-accruals-payroll-tax-deposit-15th-sales-tax-1099-indian-owned-llc.html",
    "qbo": "quickbooks-cleanup-and-catch-up-bookkeeping-for-us-businesses-2026-checklist-reconciliation-uncategorized-undeposited-funds-opening-balance-equity-before-form-1120-5472.html",
    "f5472": "file-form-5472-foreign-owned-us-llc.html",
    "usbk": "us-bookkeeping-accounting-tax-compliance-for-indian-founders-2026-us-llc-c-corp-form-1120-5472-delaware-franchise-tax-quickbooks-month-end.html",
}
def L(k, t):
    return f'<a href="{P[k]}">{t}</a>'

C = ("WhatsApp +91 78018 87130 or email info@bharatquantumprospera.com with your entity type and state, the payment gateways you use, "
     "the states where you collect sales tax, and whether you hold inventory. Or book a call directly.")
PAGES = [dict(
    slug=SLUG,
    title="Accounting for a Shopify Store (2026): Payouts, Fees, Sales Tax, Inventory and 1099-K for US Sellers and Indian Founders",
    em="a Shopify payout is a net figure - the books have to show the sales, fees and refunds behind it.",
    kicker="/ Shopify store owners, D2C founders and Indian-owned US LLCs &middot; US accounting and bookkeeping &middot; Updated 2026-12-08",
    lead=("<strong>Accounting for a Shopify store means recording each payout at gross: the sales, shipping and tax collected, less discounts, refunds, chargebacks, Shopify subscription and app charges, and payment processing fees - not just the net deposit that reaches the bank. "
          "Shopify tracks inventory quantities, but cost of goods sold, landed cost and inventory valuation still have to be kept in the accounting system. "
          "Sales tax on your own Shopify storefront is your responsibility: Shopify can calculate and collect it, but it does not file or remit for you unless your US sales tax is managed through Shopify's automated filing, and you must register in each state where you have nexus. "
          "Shopify Payments issues Form 1099-K when federal reporting thresholds are met - more than USD 20,000 and more than 200 transactions - and some states use lower thresholds, so reconcile the 1099-K to gross sales. "
          "CA Durgesh Chavda's team keeps the books for Shopify sellers, including Indian-owned US LLCs and C-corporations, through month-end close, sales tax, Form 1120 or 5472 and Indian-side reporting.</strong>"),
    sections=[
        ("/ How to record Shopify activity", "Gross up every payout and clear it to zero.",
         table(["Item", "Where it goes", "Why it matters"], [
             ["Gross sales and shipping charged", "Revenue accounts", "Matches Form 1099-K and sales tax returns"],
             ["Sales tax collected", "Sales tax payable (liability), by state", "It is not income; it is owed to the state"],
             ["Discounts and refunds", "Contra-revenue", "Keeps net sales accurate"],
             ["Payment processing and Shopify fees, apps", "Expense accounts", "Deductible; hidden if only net payouts are booked"],
             ["Chargebacks and reserves", "Clearing account until resolved", "Explains gaps between payouts and sales"],
             ["Payout to bank", "Clear the Shopify clearing account", "The clearing account should net to zero"]])
         + ul("<strong>Use a clearing account</strong> per gateway (Shopify Payments, PayPal, others) so every payout reconciles to the order data - see " + L("coa", "chart of accounts for an LLC") + ".",
              "<strong>Accounting software:</strong> any mainstream ledger works if sales are summarised daily or per payout with fees and tax split out; posting every order often clutters the books.",
              "<strong>Inventory:</strong> Shopify counts units; the books need cost per unit, freight-in and duties, write-offs and periodic counts to give a true cost of goods sold.",
              "<strong>Marketplaces are different:</strong> sales through Amazon follow marketplace facilitator rules and settlement reports - see " + L("fba", "accounting for Amazon FBA sellers") + ".")),
        ("/ Sales tax, 1099-K, close and founders abroad", "The compliance layer most stores miss.",
         ul("<strong>Sales tax:</strong> register where you have physical or economic nexus, collect at checkout, file on each state's schedule and keep tax collected in a liability account - see " + L("nexus", "US sales tax nexus for D2C sellers") + ".",
            "<strong>Form 1099-K:</strong> the federal threshold is more than USD 20,000 and more than 200 transactions; some states report at lower amounts. The form shows gross amounts before fees and refunds, so reconcile it rather than reporting it as profit.",
            "<strong>Month-end:</strong> reconcile bank and clearing accounts, inventory, sales tax payable and credit cards each month - see " + L("month", "monthly bookkeeping checklist") + "; behind on books? see " + L("qbo", "QuickBooks clean-up and catch-up") + ".",
            "<strong>Indian founders:</strong> a foreign-owned single-member LLC files pro forma Form 1120 with Form 5472 for related-party transactions such as founder funding - see " + L("f5472", "Form 5472 for foreign-owned LLCs") + " and " + L("usbk", "US bookkeeping for Indian founders") + ".",
            "<strong>Starting out:</strong> entity and bank set-up for a US D2C brand - see " + L("d2c", "US incorporation for D2C") + ".")
         + call_box("Shopify store accounting", ["Payout gross-up and clearing accounts", "Inventory and cost of goods sold", "Sales tax registrations and filings", "1099-K reconciliation", "Form 1120 / 5472 and Indian-side reporting"],
                    "Shopify payout reports, gateway statements, bank statements, inventory purchase invoices and state sales tax registrations.")
         + sources("Shopify Help Center - US sales tax (Shopify does not remit sales tax unless US sales tax is managed by Shopify or the store is enrolled in automated filing) and Form 1099-K tax reporting with Shopify Payments (federal threshold more than USD 20,000 and more than 200 transactions; state thresholds can differ); runfutureproof and QuickBooks on own-storefront sales vs marketplace facilitator sales; IRS Form 1099-K threshold as restored by the One Big Beautiful Bill Act (verified earlier on this site).")),
    ],
    faqs=[
        ("How do I do accounting for a Shopify store?", "Record each payout at gross - sales, shipping and sales tax collected, less discounts, refunds, chargebacks and fees - through a clearing account, then reconcile the clearing account to zero against the bank deposit each period."),
        ("Does Shopify have an inventory system?", "Shopify tracks inventory quantities by product and location. Cost of goods sold, landed cost and inventory valuation still need to be kept in the accounting system."),
        ("Does Shopify pay my sales tax?", "Shopify can calculate and collect sales tax at checkout, but for your own storefront it does not file or remit unless your US sales tax is managed through Shopify's automated filing. You must register in each state where you have nexus."),
        ("When will I get a Form 1099-K from Shopify?", "Shopify Payments issues Form 1099-K when the federal threshold of more than USD 20,000 and more than 200 transactions is met, or a lower state threshold applies. It shows gross amounts, so reconcile it to your books."),
        ("I am an Indian founder with a US LLC selling on Shopify. What else applies?", "A foreign-owned single-member LLC usually files pro forma Form 1120 with Form 5472, and income may also be reportable in India. Founder funding and withdrawals are related-party transactions to record carefully."),
        ("How do I start?", C),
    ],
    related=[(P["fba"], "Accounting for Amazon FBA sellers"), (P["nexus"], "US sales tax nexus for D2C sellers"), (P["month"], "Monthly bookkeeping checklist"), (P["usbk"], "US bookkeeping for Indian founders")],
    cta_h="Books that match your Shopify payouts",
    cta_b="CA Durgesh Chavda's team keeps Shopify books, sales tax and US filings in order for US sellers and Indian-owned US companies.",
    keywords="accounting for shopify store, shopify bookkeeping, accounting software for shopify store, does shopify have an inventory system, shopify sales tax, shopify 1099-k, shopify payouts accounting, indian founder us llc shopify, ca durgesh chavda",
    desc="Accounting for a Shopify store 2026: gross-up payouts, fees and refunds, clearing accounts, inventory and COGS, sales tax you must file, Form 1099-K (USD 20,000 and 200 transactions) and Form 5472 for Indian-owned LLCs.",
    howto={"name": "How to keep the books for a Shopify store", "description": "Set up, record, reconcile, comply.", "steps": [
        {"name": "Set up", "text": "Create revenue, contra-revenue, fee, sales tax payable and clearing accounts for each payment gateway."},
        {"name": "Record", "text": "Post each payout or daily summary at gross, splitting sales, tax, discounts, refunds and fees."},
        {"name": "Reconcile", "text": "Clear each gateway account to zero against bank deposits and reconcile inventory and cost of goods sold."},
        {"name": "Comply", "text": "File sales tax in nexus states, reconcile Form 1099-K and prepare Form 1120 or 5472 at year end."}]},
)]

for p in PAGES:
    html = page(slug=p["slug"], title=p["title"], description=p["desc"], keywords=p["keywords"], hero_kicker=p["kicker"],
                hero_title_html=f'{p["title"]}, <em>{p["em"]}</em>', hero_lead=p["lead"], sections=p["sections"], faqs=p["faqs"],
                related=[(h, "Related", t) for h, t in p["related"]], cta_headline=p["cta_h"], cta_body=p["cta_b"], howto=p["howto"])
    write_page(p["slug"], html)
print("Batch ZA9 complete")
