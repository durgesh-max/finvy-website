# -*- coding: utf-8 -*-
"""Batch ZZZZP (8 Dec 2026): Accounting and bookkeeping for Amazon FBA sellers in the US - including Indian-owned US LLCs selling on
Amazon.com: settlement reports vs bank deposits, gross sales vs fees, inventory and COGS, sales tax under marketplace facilitator laws,
Form 1099-K thresholds, and Form 5472 for foreign-owned single-member LLCs.
Priority sweep ac411 (8 Dec) found 'accounting for amazon fba sellers', 'bookkeeping software for amazon sellers' and 'best bookkeeping
software for amazon sellers' in all 7 markets (coverage 0.40-0.50); site has no Amazon seller accounting page (user priority: US accounting
and bookkeeping).
Sourced: IRS FAQs (Oct 2025) - One, Big, Beautiful Bill retroactively reinstated the Form 1099-K threshold: a third-party settlement
organisation files only if payments exceed USD 20,000 and transactions exceed 200 in the calendar year; thresholds do not change whether
income is taxable (IRS; RSM; Kiplinger). Marketplace facilitator laws: Amazon calculates, collects and remits sales tax on third-party
seller orders to states with such laws (Amazon Seller Central help); TaxJar says all states with a state sales tax have them, Avalara says
nearly all - attributed; sales made outside the marketplace remain the seller's responsibility (Avalara); inventory stored in a state
through a fulfilment network can create physical-presence nexus (Stripe) - registration may still be needed; state rules vary. Form 5472
USD 25,000 penalty already verified on site. Income tax treatment for a foreign owner with US-stored inventory not stated as a conclusion -
flagged for advice. No software named or ranked; no fees."""
import advisory_lib as A
from advisory_lib import ul, table, call_box, sources
from build_lib import page, write_page

A.UPDATED = "Last updated: 8 December 2026."
SLUG = "accounting-for-amazon-fba-sellers-us-2026-bookkeeping-settlement-reports-cogs-inventory-sales-tax-marketplace-facilitator-1099-k-20000-indian-owned-llc-form-5472"

P = {
    "clean": "quickbooks-cleanup-and-catch-up-bookkeeping-for-us-businesses-2026-checklist-reconciliation-uncategorized-undeposited-funds-opening-balance-equity-before-form-1120-5472.html",
    "usbk": "us-bookkeeping-accounting-tax-compliance-for-indian-founders-2026-us-llc-c-corp-form-1120-5472-delaware-franchise-tax-quickbooks-month-end.html",
    "d2c": "us-incorporation-for-d2c.html",
    "acct": "do-i-need-an-accountant-for-my-us-llc-2026-indian-non-resident-owner-form-5472-pro-forma-1120-25000-penalty-form-1065-bookkeeping-when-diy-works.html",
    "5472": "form-5472-part-by-part-guide-for-indian-owned-us-llc-2026-part-iv-v-vi-vii-reportable-transactions-foreign-owned-de-nonmonetary-less-than-full-consideration.html",
    "llc": "how-to-register-llc-company-in-usa-from-india-odi-ein-form-5472-tax-2026.html",
    "india": "ecommerce-seller-tax-tds-194o-0-1-percent-gst-tcs-section-52-0-5-percent-gstr-8-claim-credit-2026.html",
}
def L(k, t):
    return f'<a href="{P[k]}">{t}</a>'

C = ("WhatsApp +91 78018 87130 or email info@bharatquantumprospera.com with the store name, the entity (US LLC, C-corp or Indian company), "
     "the marketplaces you sell on, the months of books that exist and where inventory is stored. Or book a call directly.")
PAGES = [dict(
    slug=SLUG,
    title="Accounting for Amazon FBA Sellers (2026): Bookkeeping, Sales Tax and US Filings - Including Indian-Owned US LLCs",
    em="Amazon pays you a net figure; your books need the gross sales, every fee, the inventory and the tax behind it.",
    kicker="/ Amazon FBA and marketplace sellers, Indian founders with US LLCs &middot; US accounting and bookkeeping &middot; Updated 2026-12-08",
    lead=("<strong>Accounting for an Amazon FBA business starts with the settlement report, not the bank statement: Amazon deposits a net amount after referral fees, FBA fulfilment and storage fees, advertising, refunds and reimbursements, so good books record gross sales and each fee separately and reconcile every settlement to the deposit. Inventory is the other big item - purchases, freight and duties go into inventory and reach cost of goods sold only when units sell. "
          "On sales tax, Amazon collects and remits on marketplace orders to states with marketplace facilitator laws (TaxJar says all states with a state sales tax have them; Avalara says nearly all), but sales outside Amazon stay your responsibility and inventory stored in a state can create a physical-presence connection there. For income reporting, the IRS says Form 1099-K is issued only when payments exceed USD 20,000 and transactions exceed 200 in a year - and income is taxable either way. "
          "An Indian-owned single-member US LLC also files Form 5472 with a pro forma Form 1120 every year, with a USD 25,000 penalty for missing it. CA Durgesh Chavda's team keeps books for Amazon and marketplace sellers, reconciles settlements and inventory, and prepares the US filings.</strong>"),
    sections=[
        ("/ Bookkeeping for an Amazon FBA business", "What to record - and the usual mistakes.",
         table(["Item", "How to record it", "Common mistake"], [
             ["Settlements", "Gross sales, each fee and refund, reconciled to each deposit", "Booking only the net deposit as income"],
             ["Amazon fees", "Referral, FBA fulfilment, storage, advertising as separate expenses", "Lumping all fees together"],
             ["Inventory", "Purchases, freight and duties into inventory; COGS when units sell", "Expensing all stock on purchase"],
             ["Reimbursements", "Lost or damaged inventory credits matched to the inventory", "Treating them as unexplained income"],
             ["Sales tax", "Marketplace-collected tax kept out of revenue", "Counting collected tax as sales"],
             ["Owner money", "Contributions and drawings recorded separately", "Missing items needed for Form 5472"]])
         + ul("<strong>Close monthly:</strong> reconcile settlements, bank and cards, count or roll forward inventory, then review margins by product.",
              "<strong>Messy or behind already?</strong> see " + L("clean", "QuickBooks cleanup and catch-up bookkeeping") + ".",
              "<strong>Wider routine:</strong> see " + L("usbk", "US bookkeeping and tax compliance for Indian founders") + ".")),
        ("/ Sales tax, 1099-K and the US return", "What changes when the seller or owner is outside the US.",
         ul("<strong>Marketplace sales:</strong> Amazon calculates, collects and remits sales tax on orders to states with marketplace facilitator laws.",
            "<strong>Other channels:</strong> your own website or other platforms may need their own sales tax registration and returns.",
            "<strong>Inventory location:</strong> FBA stock stored in a state can create a physical-presence connection there - check each state's rules.",
            "<strong>Form 1099-K:</strong> issued only above USD 20,000 and 200 transactions (IRS); all sales are reportable regardless.",
            "<strong>Indian-owned LLC:</strong> Form 5472 and pro forma Form 1120 every year - see " + L("5472", "Form 5472 part by part") + " and " + L("acct", "do I need an accountant for my US LLC") + ". Whether US-stored inventory affects the owner's US income tax position depends on the facts - take advice.",
            "<strong>Setting up:</strong> see " + L("llc", "registering a US LLC from India") + " and " + L("d2c", "US incorporation for D2C brands") + "; selling in India instead? see " + L("india", "e-commerce seller tax in India") + ".")
         + call_box("Amazon seller accounting help", ["Settlement-to-bank reconciliation",
                                                     "Inventory and COGS tracking",
                                                     "Sales tax review by channel and state",
                                                     "Form 5472 and pro forma 1120",
                                                     "Monthly close and product margins"],
                    "Store, entity, inventory location.")
         + sources("IRS - FAQs on the Form 1099-K threshold under the One, Big, Beautiful Bill; Amazon Seller Central - marketplace tax collection; TaxJar, Avalara and Stripe on marketplace facilitator laws and nexus; site guides on Form 5472, US LLC bookkeeping and QuickBooks cleanup.")),
    ],
    faqs=[("How do you do accounting for an Amazon FBA business?", "Record gross sales and each Amazon fee from the settlement report, reconcile each settlement to the bank deposit, track inventory and cost of goods sold, and keep marketplace-collected sales tax out of revenue."),
          ("Does Amazon collect sales tax for FBA sellers?", "On marketplace orders to states with marketplace facilitator laws, yes - Amazon calculates, collects and remits. Sales outside Amazon remain the seller's responsibility, and stored inventory can create a connection to a state."),
          ("Will I get a Form 1099-K from Amazon?", "The IRS says a 1099-K is required only when payments exceed USD 20,000 and transactions exceed 200 in the year. All sales income is reportable either way."),
          ("Should inventory be expensed when bought?", "Generally purchases, freight and duties are tracked as inventory and become cost of goods sold when units sell; the right method depends on the business and tax rules."),
          ("Does an Indian-owned US LLC selling on Amazon file Form 5472?", "Yes. A foreign-owned single-member LLC files Form 5472 with a pro forma Form 1120 every year; missing it carries a USD 25,000 penalty."),
          ("What should I send to start?", "WhatsApp +91 78018 87130 or email info@bharatquantumprospera.com with the store, entity and where inventory is stored. Or book a call directly.")],
    related=[(P["clean"], "QuickBooks cleanup and catch-up bookkeeping"),
             (P["usbk"], "US bookkeeping for Indian founders"),
             (P["5472"], "Form 5472 part by part"),
             (P["d2c"], "US incorporation for D2C brands")],
    cta_h="Selling on Amazon US?", cta_b=C,
    keywords="accounting for amazon fba sellers, amazon fba bookkeeping, bookkeeping for amazon sellers, amazon settlement report reconciliation, amazon seller cogs inventory accounting, amazon sales tax marketplace facilitator, amazon 1099-k threshold 20000, indian amazon seller us llc, foreign owned llc amazon form 5472, amazon seller accountant",
    desc="Accounting for Amazon FBA sellers (2026): settlement reports vs deposits, fees, inventory and COGS, sales tax under marketplace facilitator laws, Form 1099-K over USD 20,000 and 200 transactions, and Form 5472 for Indian-owned US LLCs.",
    howto={"name": "How to keep books for an Amazon FBA business", "description": "Import, split, track, file.", "steps": [
        {"name": "Import", "text": "Download each settlement report and match it to the bank deposit."},
        {"name": "Split", "text": "Record gross sales, each fee, refunds, reimbursements and marketplace-collected tax separately."},
        {"name": "Track", "text": "Keep inventory, freight and duties on the balance sheet and post COGS as units sell."},
        {"name": "File", "text": "Review sales tax by channel and state, then prepare the US return and Form 5472 if foreign-owned."}]})]

for p in PAGES:
    html = page(slug=p["slug"], title=p["title"], description=p["desc"], keywords=p["keywords"], hero_kicker=p["kicker"],
                hero_title_html=f'{p["title"]}, <em>{p["em"]}</em>', hero_lead=p["lead"], sections=p["sections"], faqs=p["faqs"],
                related=[(h, "Related", t) for h, t in p["related"]], cta_headline=p["cta_h"], cta_body=p["cta_b"], howto=p["howto"])
    write_page(p["slug"], html)
print("Batch ZZZZP complete")
