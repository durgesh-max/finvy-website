# -*- coding: utf-8 -*-
"""Batch ZC (6 Dec 2026): venture debt in India - demand sweep ac362 (6 Dec) found 'venture debt firms india terms', 'venture debt india' and
'how does revenue based financing work' in all 7 markets; site had ECB, OCD and loan-to-equity pages but no venture debt page.
Verified (2+ sources): venture debt in India has no single regulator - providers are typically SEBI-registered Category II AIFs or RBI-regulated
NBFCs; a foreign lender makes it an external commercial borrowing (ECB) (Global Law Experts; KSandK; Inc42; Nishith Desai); Indian startups raised
about USD 1.3 billion of venture debt in 2025 across 187 deals per one report (Business Standard) - attributed; the revised ECB framework effective
16 February 2026 removed the special startup carve-outs of the earlier master directions (Chambers; HSF Kramer; law.asia; Mondaq) and sets the
general limits noted on the site ECB page (USD 1 billion / 300% of net worth, 3-year average maturity); warrants or equity kickers are common
(Treelife; Nishith Desai); revenue-based financing - repayments linked to revenue - no dedicated framework found; NOT stated as regulated. Interest
deductibility and TDS on interest per site pages. No fees, no rates."""
import advisory_lib as A
from advisory_lib import ul, table, call_box, sources
from build_lib import page, write_page

A.UPDATED = "Last updated: 6 December 2026."
SLUG = "venture-debt-india-2026-how-it-works-nbfc-aif-lenders-warrants-covenants-ecb-for-foreign-lenders-revenue-based-financing-vs-equity"

P = {
    "ecb": "loan-from-nri-director-shareholder-to-indian-company-ecb-2026-rules.html",
    "ocd": "optionally-convertible-debentures-ocd-india-meaning-taxation-section-47-x-49-2a-50aa-fema-ecb-vs-ccd-2026.html",
    "conv": "convert-loan-into-equity-shares-section-62-3-director-loan-foreign-parent-ecb-conversion-pas-3-2026.html",
    "liq": "liquidation-preference-and-anti-dilution-india-2026-meaning-1x-non-participating-waterfall-broad-based-weighted-average-full-ratchet-ccps-fema-floor.html",
    "cma": "cma-report-for-bank-loan-india-cma-data-format-mpbf-dscr-project-report-dpr-msme-loan-documents-list-ca-certified-2026.html",
}
def L(k, t):
    return f'<a href="{P[k]}">{t}</a>'

C = ("WhatsApp +91 78018 87130 or email info@bharatquantumprospera.com with your last equity round, monthly revenue band, cash runway, the "
     "amount band you want to borrow and whether any lender is outside India. Or book a call directly.")
PAGES = [dict(
    slug=SLUG,
    title="Venture Debt in India (2026): How It Works, NBFC and AIF Lenders, Warrants and Covenants, ECB Rules for Foreign Lenders, and Revenue-Based Financing vs Equity",
    em="debt that extends runway without a new priced round - if the covenants and paperwork fit.",
    kicker="/ VC-backed startups, CFOs, founders comparing debt and equity &middot; Fundraising &middot; Updated 2026-12-06",
    lead=("<strong>Venture debt is a loan to a startup that already has equity backing, used to extend runway or fund growth between rounds with less dilution than a new equity round. "
          "In India it comes mainly from RBI-regulated NBFCs and SEBI-registered Category II alternative investment funds; there is no single regulator for the product itself. "
          "Lenders usually ask for warrants or an equity kicker, covenants on cash and reporting, and security over assets or receivables. "
          "If the lender is outside India, the loan is an external commercial borrowing, and the revised ECB framework in force from 16 February 2026 removed the special startup carve-outs of the earlier rules. "
          "Revenue-based financing - repayments that rise and fall with revenue - is a separate option with no dedicated framework, so contracts and tax treatment need care.</strong>"),
    sections=[
        ("/ Venture debt at a glance", "Common features - terms vary by lender.",
         table(["Point", "Typical position"], [
             ["Who lends", "NBFCs and Category II AIFs in India; foreign lenders via ECB"],
             ["Who borrows", "Startups with institutional equity backing"],
             ["Use", "Runway extension, capex, working capital, bridge to next round"],
             ["Equity element", "Warrants or equity kicker are common"],
             ["Security and covenants", "Charge over assets or receivables, cash and reporting covenants"],
             ["Foreign lender", "ECB rules from 16 February 2026 - no separate startup route"],
             ["Revenue-based financing", "Repayment linked to revenue; no dedicated framework"]])
         + ul("<strong>ECB limits and filings:</strong> see " + L("ecb", "loans from foreign lenders under the 2026 ECB rules") + ".",
              "<strong>Debt that can convert:</strong> see " + L("ocd", "optionally convertible debentures") + " and " + L("conv", "converting a loan into equity") + ".",
              "<strong>Equity terms by comparison:</strong> see " + L("liq", "liquidation preference and anti-dilution") + ".")),
        ("/ Before you sign", "What CFOs and founders should check.",
         ul("<strong>Total cost:</strong> interest, fees and the value of warrants together - not the headline rate alone.",
            "<strong>Covenants:</strong> minimum cash, revenue or equity-raise milestones, and what counts as default.",
            "<strong>Warrants:</strong> how they convert, at what price, and the FEMA position if the lender is foreign.",
            "<strong>Security:</strong> charges must be registered with the Registrar; check existing lenders' consent.",
            "<strong>Tax:</strong> interest deductibility and TDS on interest, especially for non-resident lenders.",
            "<strong>Bank lending instead?</strong> traditional loans need CMA data - see " + L("cma", "CMA report for bank loans") + ".")
         + call_box("debt fundraising", ["Debt vs equity modelling",
                                         "Term sheet and covenant review with counsel",
                                         "ECB compliance for foreign lenders",
                                         "Charge registration and board approvals",
                                         "Interest TDS and tax computation"],
                    "Last round, revenue band, runway, lender location.")
         + sources("Global Law Experts; KSandK on venture debt funds; Inc42 on the regulatory landscape; Nishith Desai; Treelife; Business Standard (2025 venture debt report); RBI revised ECB framework effective 16 February 2026 (Chambers, HSF Kramer, law.asia, Mondaq); site ECB guide.")),
    ],
    faqs=[("What is venture debt?", "A loan to an equity-backed startup to extend runway or fund growth between rounds, usually with warrants and covenants."),
          ("Who provides venture debt in India?", "Mainly RBI-regulated NBFCs and SEBI-registered Category II AIFs; foreign lenders lend through the ECB route."),
          ("Is venture debt regulated in India?", "The lenders are regulated (NBFCs by the RBI, AIFs by SEBI), but there is no single regulatory framework for venture debt itself."),
          ("Is there still a startup ECB route?", "The revised ECB framework from 16 February 2026 removed the earlier special startup carve-outs; general ECB rules apply."),
          ("How does revenue-based financing work?", "Repayments rise and fall with revenue until a fixed amount is repaid; there is no dedicated framework, so contracts and tax treatment need care."),
          ("What should I send to start?", "WhatsApp +91 78018 87130 or email info@bharatquantumprospera.com with your last round, revenue band and runway. Or book a call directly.")],
    related=[(P["ecb"], "Loans from foreign lenders - 2026 ECB rules"),
             (P["ocd"], "Optionally convertible debentures"),
             (P["liq"], "Liquidation preference and anti-dilution"),
             (P["cma"], "CMA report for bank loans")],
    cta_h="Weighing venture debt against a new round?", cta_b=C,
    keywords="venture debt india, venture debt firms india terms, how venture debt works, venture debt warrants, venture debt nbfc aif, ecb for startups 2026, revenue based financing india, how does revenue based financing work, venture debt vs equity, startup debt funding india",
    desc="Venture debt in India (2026): loans to equity-backed startups from NBFCs and Category II AIFs, usually with warrants and covenants; foreign lenders via ECB, where the 16 February 2026 framework removed startup carve-outs; revenue-based financing has no dedicated framework.",
    howto={"name": "How to evaluate a venture debt offer", "description": "Cost, covenants, warrants, compliance.", "steps": [
        {"name": "Cost", "text": "Add interest, fees and warrant value into one total cost."},
        {"name": "Covenants", "text": "Check cash, milestone and default covenants against your plan."},
        {"name": "Warrants", "text": "Confirm conversion terms and FEMA treatment for foreign lenders."},
        {"name": "Compliance", "text": "Register charges, get board approvals and handle ECB filings and TDS on interest."}]})]

for p in PAGES:
    html = page(slug=p["slug"], title=p["title"], description=p["desc"], keywords=p["keywords"], hero_kicker=p["kicker"],
                hero_title_html=f'{p["title"]}, <em>{p["em"]}</em>', hero_lead=p["lead"], sections=p["sections"], faqs=p["faqs"],
                related=[(h, "Related", t) for h, t in p["related"]], cta_headline=p["cta_h"], cta_body=p["cta_b"], howto=p["howto"])
    write_page(p["slug"], html)
print("Batch ZC complete")
