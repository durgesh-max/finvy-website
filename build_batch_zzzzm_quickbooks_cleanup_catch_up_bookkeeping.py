# -*- coding: utf-8 -*-
"""Batch ZZZZM (8 Dec 2026): QuickBooks cleanup and catch-up bookkeeping for US businesses (including Indian-owned US LLCs and C-corps) -
what a cleanup covers, a checklist, catch-up vs cleanup, why it matters before the US return (Form 1120 / 5472 / 1065), and records to keep.
Priority sweep ac409 (8 Dec) found 'quickbooks cleanup services', 'quickbooks online cleanup services', 'quickbooks clean up checklist' and
'catch up bookkeeping services / meaning' in all 7 markets (coverage 0.33-0.50); site has US bookkeeping pages but no cleanup / catch-up page
(user priority: US accounting and bookkeeping).
Sourced: Intuit QuickBooks help - reconcile from matching opening / beginning balances; opening balance mismatches from missing or wrong opening
balances or unrecorded earlier transactions; undeposited funds used to group payments into the bank deposit as the bank combined them;
obvious duplicates can be deleted (community warns this can disturb reconciled / opening balances - check after); Fit Small Business
QuickBooks Online cleanup checklist and bookkeeping clean-up checklist - uncategorized income / expense on the P&L signals imported but
unreviewed transactions; opening balance equity is meant to be temporary and should be cleared to the right equity accounts. IRS 'How long
should I keep records' / Topic 305 - generally 3 years from filing for assessment; employment tax records at least 4 years; property records
until the limitation period for the year of disposal expires; no limitation period if no return or a fraudulent return; 6- and 7-year cases
not stated (secondary only). Form 5472 USD 25,000 penalty already verified on site (PR #1416). No fees or price ranges (user rule)."""
import advisory_lib as A
from advisory_lib import ul, table, call_box, sources
from build_lib import page, write_page

A.UPDATED = "Last updated: 8 December 2026."
SLUG = "quickbooks-cleanup-and-catch-up-bookkeeping-for-us-businesses-2026-checklist-reconciliation-uncategorized-undeposited-funds-opening-balance-equity-before-form-1120-5472"

P = {
    "usbk": "us-bookkeeping-accounting-tax-compliance-for-indian-founders-2026-us-llc-c-corp-form-1120-5472-delaware-franchise-tax-quickbooks-month-end.html",
    "acct": "do-i-need-an-accountant-for-my-us-llc-2026-indian-non-resident-owner-form-5472-pro-forma-1120-25000-penalty-form-1065-bookkeeping-when-diy-works.html",
    "7004": "irs-form-7004-extension-for-indian-owned-us-llc-and-c-corporation-2026-6-months-form-1120-5472-foreign-owned-de-fax-mail-does-not-extend-payment.html",
    "abate": "irs-penalty-abatement-for-indian-owned-us-companies-and-nris-2026-first-time-abate-automatic-exemption-from-penalty-aep-2027-reasonable-cause-form-843-letter.html",
    "5472p": "form-5472-penalty-abatement-reasonable-cause-form-843-foreign-owned-us-llc-2026.html",
    "cpa": "outsourced-tax-preparation-accounting-for-us-cpa-firms-india.html",
    "close": "close-us-llc-or-c-corp-from-india-2026-delaware-certificate-of-cancellation-dissolution-final-return-form-5472-close-ein-irs-odi-closure.html",
}
def L(k, t):
    return f'<a href="{P[k]}">{t}</a>'

C = ("WhatsApp +91 78018 87130 or email info@bharatquantumprospera.com with the business name, entity type (LLC or C-corp), the months or years "
     "behind, the software used and the bank and card accounts involved. Or book a call directly.")
PAGES = [dict(
    slug=SLUG,
    title="QuickBooks Cleanup and Catch-Up Bookkeeping (2026): Checklist for US Businesses and Indian-Owned US Companies",
    em="Catch-up records the months you missed; cleanup fixes what was recorded wrongly - most behind books need both.",
    kicker="/ US LLCs and C-corps, founders abroad and US CPA firms &middot; US accounting and bookkeeping &middot; Updated 2026-12-08",
    lead=("<strong>Catch-up bookkeeping records transactions for months or years that were never booked; a QuickBooks cleanup corrects books that exist but are wrong. A typical cleanup reconciles every bank and card account to its statements, starting from opening balances that match; clears Uncategorized Income and Uncategorized Expense, which usually means imported transactions were never reviewed; empties old Undeposited Funds balances; moves Opening Balance Equity, which is meant to be temporary, to the correct equity accounts; and removes duplicates - checking reconciled balances afterwards. "
          "Clean books matter before the US return: a foreign-owned single-member LLC files Form 5472 with a pro forma Form 1120 every year, and the penalty for a missing or incomplete Form 5472 is USD 25,000. The IRS generally expects records to be kept for 3 years from filing, and there is no time limit to assess tax if no return is filed. "
          "CA Durgesh Chavda's team does QuickBooks cleanup and catch-up bookkeeping for US businesses, Indian-owned US companies and US CPA firms, and prepares the Form 1120, 5472 or 1065 that follows.</strong>"),
    sections=[
        ("/ QuickBooks cleanup checklist", "Work through it in this order - reconciliation first, reports last.",
         table(["Area", "What to check", "What it usually means"], [
             ["Bank and card reconciliation", "Opening balance matches the statement; every month reconciled", "Missing or wrong opening balance, unrecorded items"],
             ["Uncategorized Income / Expense", "Balances on the Profit and Loss report", "Imported transactions never reviewed"],
             ["Undeposited Funds", "Old balances still sitting in the account", "Payments not grouped into bank deposits"],
             ["Opening Balance Equity", "Any balance left in it", "Set-up entries never moved to real equity"],
             ["Duplicates", "Same amount, date and payee twice", "Bank feed plus manual entry; recheck reconciliations after deleting"],
             ["Owner and related-party items", "Contributions, distributions, loans to and from the owner", "Needed for Form 5472 reportable transactions"]])
         + ul("<strong>Then review:</strong> accounts receivable and payable ageing, loan balances, payroll liabilities and the balance sheet against statements.",
              "<strong>Lock the period:</strong> set a closing date once a year is clean so it is not changed by accident.",
              "<strong>Monthly routine after:</strong> see " + L("usbk", "US bookkeeping and tax compliance for Indian founders") + ".")),
        ("/ Catch-up bookkeeping and the US return", "Why behind books become a tax problem, and what to keep.",
         ul("<strong>Foreign-owned LLCs:</strong> Form 5472 and pro forma Form 1120 are due every year even with little activity - see " + L("acct", "do I need an accountant for my US LLC") + ".",
            "<strong>Running late:</strong> Form 7004 extends the filing time, not the time to pay - see " + L("7004", "the Form 7004 guide") + ".",
            "<strong>Already penalised:</strong> see " + L("abate", "IRS penalty abatement") + " and " + L("5472p", "Form 5472 penalty relief") + ".",
            "<strong>Records to keep:</strong> generally 3 years from filing; employment tax records at least 4 years; property records until the limitation period ends for the year of disposal.",
            "<strong>Closing the company:</strong> final books are needed for the final return - see " + L("close", "closing a US LLC or C-corp") + ".",
            "<strong>CPA firms:</strong> catch-up and cleanup can be outsourced - see " + L("cpa", "outsourced accounting for US CPA firms") + ".")
         + call_box("QuickBooks cleanup and catch-up help", ["Bank and card reconciliations",
                                                            "Catch-up bookkeeping for missed months or years",
                                                            "Uncategorized, undeposited and equity clean-up",
                                                            "Form 5472 owner transaction schedule",
                                                            "Form 1120, 5472 or 1065 preparation"],
                    "Entity, months behind, software.")
         + sources("Intuit QuickBooks Help - fixing opening balances, reconciliation and undeposited funds; Fit Small Business - QuickBooks Online cleanup checklist and bookkeeping clean-up checklist; IRS - How long should I keep records and Topic 305 Recordkeeping; site guides on Form 5472, Form 7004 and penalty abatement.")),
    ],
    faqs=[("What is a QuickBooks cleanup?", "Correcting books that exist but are wrong: reconciling every bank and card account, clearing uncategorized and undeposited balances, fixing opening balance equity and removing duplicates."),
          ("What is catch-up bookkeeping?", "Recording transactions for months or years that were never booked, usually from bank and card statements, so the business has complete books."),
          ("What should a QuickBooks cleanup checklist include?", "Bank and card reconciliations, Uncategorized Income and Expense, Undeposited Funds, Opening Balance Equity, duplicates, owner and related-party transactions, then receivables, payables and loans."),
          ("Why does clean bookkeeping matter for a foreign-owned US LLC?", "Its Form 5472 and pro forma Form 1120 report transactions with the foreign owner every year, and a missing or incomplete Form 5472 carries a USD 25,000 penalty."),
          ("How long should US business records be kept?", "The IRS says generally 3 years from filing, at least 4 years for employment tax records, and longer for property; there is no limit if no return is filed."),
          ("What should I send to start?", "WhatsApp +91 78018 87130 or email info@bharatquantumprospera.com with the entity, months behind and software used. Or book a call directly.")],
    related=[(P["usbk"], "US bookkeeping for Indian founders"),
             (P["acct"], "Do I need an accountant for my US LLC?"),
             (P["7004"], "IRS Form 7004 extension"),
             (P["cpa"], "Outsourced accounting for US CPA firms")],
    cta_h="Books behind or messy before tax season?", cta_b=C,
    keywords="quickbooks cleanup services, quickbooks online cleanup services, quickbooks clean up checklist, catch up bookkeeping services, catch up bookkeeping meaning, bookkeeping cleanup, reconcile quickbooks, uncategorized expense quickbooks, undeposited funds cleanup, opening balance equity, us llc bookkeeping catch up, form 5472 bookkeeping",
    desc="QuickBooks cleanup and catch-up bookkeeping (2026): checklist for reconciliations, uncategorized income and expense, undeposited funds, opening balance equity and duplicates, and why clean books matter for Form 1120 and 5472.",
    howto={"name": "How to clean up QuickBooks and catch up bookkeeping", "description": "Gather, reconcile, clear, close.", "steps": [
        {"name": "Gather", "text": "Collect every bank, card and loan statement for the missing or messy period."},
        {"name": "Reconcile", "text": "Fix opening balances and reconcile each account month by month."},
        {"name": "Clear", "text": "Clear uncategorized, undeposited and opening balance equity balances and remove duplicates."},
        {"name": "Close", "text": "Review the balance sheet, set a closing date and prepare the US return."}]})]

for p in PAGES:
    html = page(slug=p["slug"], title=p["title"], description=p["desc"], keywords=p["keywords"], hero_kicker=p["kicker"],
                hero_title_html=f'{p["title"]}, <em>{p["em"]}</em>', hero_lead=p["lead"], sections=p["sections"], faqs=p["faqs"],
                related=[(h, "Related", t) for h, t in p["related"]], cta_headline=p["cta_h"], cta_body=p["cta_b"], howto=p["howto"])
    write_page(p["slug"], html)
print("Batch ZZZZM complete")
