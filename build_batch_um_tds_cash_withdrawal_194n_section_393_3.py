# -*- coding: utf-8 -*-
"""Batch UM (1 Dec 2026): TDS on cash withdrawal - old section 194N, now section 393(3) of the Income-tax Act, 2025. Verified from 2+
sources: 194N moved into section 393(3) table from 1 April 2026 (IndusInd Bank; AU Small Finance Bank; taxmann; caclubindia; TDSMAN; ebizfiling);
threshold INR 1 crore a year from a bank, co-operative bank or post office, INR 3 crore for co-operative societies; rate 2% (AU Bank, IndusInd,
caclubindia, Motilal Oswal, Angel One). CONFLICTS attributed, not resolved: (1) base - entire withdrawal once threshold crossed (caclubindia
2026, AU Bank FAQ, IndusInd) vs only the excess (Motilal Oswal, taxmann, Bajaj, TDSMAN example, taxheal argument from return forms); (2)
non-filer lower INR 20 lakh threshold - carried over per taxmann / Angel One, but AU Bank FAQ says 2% irrespective of ITR filing status.
5% non-filer rate NOT stated (not confirmed). TDS is credited against tax in the return. No fees."""
import advisory_lib as A
from advisory_lib import ul, table, call_box, sources
from build_lib import page, write_page

A.UPDATED = "Last updated: 1 December 2026."
SLUG = "tds-on-cash-withdrawal-india-2026-section-194n-now-section-393-3-1-crore-limit-2-percent-co-operative-3-crore-entire-amount-or-excess"

P = {
    "tds": "tds-rate-chart-fy-2026-27-section-393-income-tax-act-2025-old-sections-194c-194j-194i-thresholds.html",
    "cash": "cash-transaction-limit-income-tax-india-2026-2-lakh-receipt-section-269st-now-186-loan-20000-269ss-269t-now-185-188-cash-expense-10000-40a-3-penalty.html",
    "dep": "income-tax-notice-for-cash-deposit-reply-sft-10-lakh-limit-ais-compliance-portal-section-69a-2026.html",
    "biz": "business-owner-professional-tax-hub-india-2026-presumptive-44ad-44ada-44ae-books-44aa-tax-audit-form-26-doctors-lawyers-shop-owners.html",
    "ais": "form-26as-vs-ais-vs-tis-india-2026.html",
}
def L(k, t):
    return f'<a href="{P[k]}">{t}</a>'

C = ("WhatsApp +91 78018 87130 or email info@bharatquantumprospera.com with your bank statements showing cash withdrawals, the TDS shown in "
     "Form 26AS / AIS and your return filing history. Or book a call directly.")
PAGES = [dict(
    slug=SLUG,
    title="TDS on Cash Withdrawal in India (2026): Section 194N, Now Section 393(3) - INR 1 Crore Limit, 2% TDS, INR 3 Crore for Co-operative Societies and the Entire-Amount vs Excess Question",
    em="banks now read the rule differently - check how yours is deducting.",
    kicker="/ Traders, shop owners, cash-heavy businesses and co-operative societies &middot; Income tax &middot; Updated 2026-12-01",
    lead=("<strong>Banks, co-operative banks and post offices deduct 2% TDS on cash withdrawals once a customer's withdrawals in a year cross INR 1 crore (INR 3 crore for co-operative societies). "
          "The rule moved from section 194N to section 393(3) of the Income-tax Act, 2025 from 1 April 2026. "
          "Sources now disagree on the base: several banks and commentators say TDS applies to the entire withdrawal once the limit is crossed, while others still describe TDS only on the excess. The TDS is not a final cost - it is credited against your tax when you file.</strong>"),
    sections=[
        ("/ The rule at a glance", "What applies.",
         table(["Point", "Position (as reported)"], [
             ["Law", "Old section 194N; section 393(3) of the Income-tax Act, 2025 from 1 April 2026"],
             ["Who deducts", "Bank, co-operative bank or post office paying the cash"],
             ["Threshold", "INR 1 crore a year; INR 3 crore for co-operative societies"],
             ["Rate", "2%"],
             ["Base - view 1", "Entire withdrawal once threshold crossed (caclubindia, AU Bank, IndusInd)"],
             ["Base - view 2", "Only the amount above the threshold (Motilal Oswal, taxmann, Bajaj)"],
             ["Non-filers", "Lower INR 20 lakh threshold per some sources; one bank says filing status no longer matters"]])
         + ul("<strong>Not an extra tax:</strong> TDS deducted shows in Form 26AS / AIS and is adjusted against your tax - see " + L("ais", "26AS vs AIS") + ".",
              "<strong>Check your bank:</strong> ask how it is computing TDS for the year, especially near the threshold.",
              "<strong>Rates by section:</strong> see the " + L("tds", "TDS rate chart") + ".")),
        ("/ Managing cash withdrawals", "Practical points.",
         ul("<strong>Track the total:</strong> the limit is per bank for the year - large cash businesses should monitor monthly.",
            "<strong>File returns on time:</strong> some sources say non-filers face a lower threshold.",
            "<strong>Claim the credit:</strong> report TDS in your return to get it adjusted or refunded.",
            "<strong>Cash receipts and payments:</strong> other cash limits apply - see " + L("cash", "cash transaction limits") + ".",
            "<strong>Cash deposits:</strong> large deposits can trigger notices - see " + L("dep", "cash deposit notices") + ".",
            "<strong>Businesses:</strong> see the " + L("biz", "business owner tax hub") + ".")
         + call_box("TDS on cash withdrawals", ["TDS computation check with the bank",
                                                "26AS / AIS reconciliation",
                                                "Credit and refund in the return",
                                                "Cash management review",
                                                "Notice response"],
                    "Bank statements, 26AS / AIS, filing history.")
         + sources("Income-tax Act, 1961 section 194N; Income-tax Act, 2025 section 393(3); Income Tax Department section 194N tutorial and TDS FAQs; IndusInd Bank, AU Small Finance Bank, caclubindia, taxmann, Motilal Oswal, Bajaj Finserv, Angel One, TDSMAN, taxheal, ebizfiling.")),
    ],
    faqs=[("What is the TDS limit on cash withdrawal?", "INR 1 crore a year from a bank, co-operative bank or post office; INR 3 crore for co-operative societies."),
          ("What is the TDS rate on cash withdrawal?", "2% once the threshold is crossed."),
          ("Which section covers TDS on cash withdrawal now?", "Section 393(3) of the Income-tax Act, 2025, replacing section 194N from 1 April 2026."),
          ("Is TDS on the whole withdrawal or only the excess?", "Sources differ: several banks apply it to the entire amount under the new Act, while others describe only the excess. Check with your bank."),
          ("Can I get TDS on cash withdrawal back?", "Yes. It is credited against your tax liability, and any excess is refunded through your return."),
          ("What should I send to start?", "WhatsApp +91 78018 87130 or email info@bharatquantumprospera.com with bank statements and Form 26AS. Or book a call directly.")],
    related=[(P["tds"], "TDS rate chart FY 2026-27"),
             (P["cash"], "Cash transaction limits"),
             (P["dep"], "Cash deposit notices"),
             (P["biz"], "Business owner tax hub")],
    cta_h="Withdrawing large amounts of cash?", cta_b=C,
    keywords="tds on cash withdrawal, section 194n, section 393(3) income tax act 2025, cash withdrawal limit 1 crore tds, 2 percent tds cash withdrawal, co-operative society 3 crore cash withdrawal, tds on entire cash withdrawal, cash withdrawal tds non filer 20 lakh, cash withdrawal tds refund, bank tds cash 2026",
    desc="TDS on cash withdrawal: old section 194N, now section 393(3) of the Income-tax Act 2025 - 2% once withdrawals cross INR 1 crore a year (INR 3 crore for co-operative societies); sources differ on whether TDS is on the entire amount or only the excess; credit claimable in the return.",
    howto={"name": "How to handle TDS on cash withdrawals", "description": "Track, check, reconcile, claim.", "steps": [
        {"name": "Track", "text": "Total cash withdrawn from each bank in the year."},
        {"name": "Check", "text": "Ask the bank how TDS is computed."},
        {"name": "Reconcile", "text": "Match TDS in Form 26AS / AIS."},
        {"name": "Claim", "text": "Claim the credit or refund in your return."}]})]

for p in PAGES:
    html = page(slug=p["slug"], title=p["title"], description=p["desc"], keywords=p["keywords"], hero_kicker=p["kicker"],
                hero_title_html=f'{p["title"]}, <em>{p["em"]}</em>', hero_lead=p["lead"], sections=p["sections"], faqs=p["faqs"],
                related=[(h, "Related", t) for h, t in p["related"]], cta_headline=p["cta_h"], cta_body=p["cta_b"], howto=p["howto"])
    write_page(p["slug"], html)
print("Batch UM complete")
