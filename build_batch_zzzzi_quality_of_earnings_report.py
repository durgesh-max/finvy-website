# -*- coding: utf-8 -*-
"""Batch ZZZZI (8 Dec 2026): Quality of earnings (QoE) report - what it is, what it looks like (structure), common adjustments,
how it differs from an audit, the SBA QoE rule for US acquisition loans, and what a QoE on an Indian target adds.
Priority sweep ac408 (8 Dec) found 'quality of earnings report' (+ example / template / what it looks like / pdf / sba) in all 7 markets
(coverage 0.20-0.33); site mentions QoE inside due diligence pages but has no dedicated page (user priority: due diligence).
Sourced: QoE core = adjusted (normalised) EBITDA, proof of cash tying revenue / expenses to bank statements, normalised net working capital
and a working-capital target (peg) for price negotiation; often net debt, customer / vendor concentration and capex (Warren Averett,
Baker Tilly, BPM, Lutz, CFA Institute blog). Adjusted EBITDA is not a cash-flow proxy (excludes tax, interest, capex). SBA SOP 50 10 8.1
(issued Aug 2026, effective 1 Oct 2026): for initial acquisition and business expansion change-of-ownership loans with a business purchase
price of USD 3 million or more, the lender must obtain a QoE in addition to the valuation; applies to applications receiving an SBA loan
number on or after 1 October 2026; QoE conducted for the benefit of the lender; QoE earnings used in DSC (CLA, CBIZ, CohnReznick, BPM, Weaver).
Sources differ on whether the base is purchase price excl. real estate or enterprise value - attributed as 'purchase price' per most and
pointed to the SOP. No statutory QoE requirement in India - stated as practice only. No fees."""
import advisory_lib as A
from advisory_lib import ul, table, call_box, sources
from build_lib import page, write_page

A.UPDATED = "Last updated: 8 December 2026."
SLUG = "quality-of-earnings-report-2026-what-it-looks-like-example-structure-adjusted-ebitda-proof-of-cash-net-working-capital-sba-3-million-rule-indian-target"

P = {
    "fbuyer": "due-diligence-indian-company-foreign-buyer.html",
    "txn": "transaction-due-diligence-india-for-global-buyers.html",
    "types": "types-of-due-diligence-india-financial-tax-legal-hr-commercial-forensic-esg-2026.html",
    "buy": "due-diligence-checklist-for-buying-a-business-india-2026-small-business-private-company-financial-tax-gst-legal-hr-share-vs-business-purchase.html",
    "sell": "sell-side-due-diligence-india-selling-indian-company-to-foreign-buyer-2026.html",
    "vdd": "vendor-due-diligence.html",
    "ma": "ma-transactions.html",
    "val": "fema-valuation-report-india-foreign-investment-fair-value-validity-90-days-2026.html",
}
def L(k, t):
    return f'<a href="{P[k]}">{t}</a>'

C = ("WhatsApp +91 78018 87130 or email info@bharatquantumprospera.com with the target or business name, whether you are buying or selling, "
     "the financial years available and the expected signing date. Or book a call directly.")
PAGES = [dict(
    slug=SLUG,
    title="Quality of Earnings Report (2026): What It Looks Like, What It Covers and When You Need One",
    em="A QoE tests whether the earnings a deal is priced on are real, recurring and backed by cash.",
    kicker="/ Buyers, sellers, lenders and private equity &middot; Due diligence and M&amp;A advisory &middot; Updated 2026-12-08",
    lead=("<strong>A quality of earnings (QoE) report is a due diligence analysis of how sustainable and accurate a business's earnings are. It is not an audit opinion. Practitioner guides agree on three core parts: adjusted (normalised) EBITDA, which removes one-off, non-operating and owner-related items; a proof of cash that ties reported revenue and expenses to bank statements; and normalised net working capital, used to set the working-capital target (peg) in the purchase price. Many reports also cover net debt, customer and vendor concentration and capital expenditure. "
          "In the US, SBA SOP 50 10 8.1 requires lenders to obtain a QoE for initial acquisition and business expansion loans with a business purchase price of USD 3 million or more, for applications receiving an SBA loan number on or after 1 October 2026. "
          "India has no statutory QoE requirement, but foreign buyers, private equity funds and lenders routinely ask for one on Indian targets. "
          "CA Durgesh Chavda's team prepares buy-side and sell-side QoE work on Indian businesses, with the tax, GST and FEMA checks a foreign buyer needs alongside it.</strong>"),
    sections=[
        ("/ What a QoE report looks like", "A typical structure - the order varies by provider and deal.",
         table(["Section", "What it shows", "Why it matters"], [
             ["Executive summary", "Reported vs adjusted EBITDA, key findings", "Headline for price and terms"],
             ["EBITDA adjustments", "Each normalisation with reason and amount", "Earnings the price multiple applies to"],
             ["Proof of cash", "Revenue and expenses tied to bank statements", "Tests that reported figures are real"],
             ["Net working capital", "Monthly trend and a normalised level", "Basis for the working-capital peg"],
             ["Net debt and debt-like items", "Borrowings, unpaid taxes, deferred items", "Reduces equity value"],
             ["Revenue and cost analysis", "Customer / vendor concentration, margins", "Shows dependence and risk"]])
         + ul("<strong>Common adjustments:</strong> one-off legal or restructuring costs, owner or promoter salary at market level, personal expenses run through the business, related-party transactions at non-market rates, and non-recurring income.",
              "<strong>Not a cash-flow figure:</strong> adjusted EBITDA leaves out tax, interest and capital expenditure, so it is read with the cash and working-capital sections.",
              "<strong>QoE vs audit:</strong> an audit opines on whether financial statements are fairly presented; a QoE asks whether the earnings will repeat for a buyer.",
              "<strong>Wider due diligence:</strong> see " + L("types", "types of due diligence") + " and the " + L("buy", "checklist for buying a business in India") + ".")),
        ("/ When you need one - and the Indian target add-ons", "Who asks for it, and what changes when the business is in India.",
         ul("<strong>Buyers and private equity:</strong> before signing, to support the price and the working-capital peg - see " + L("txn", "transaction due diligence for global buyers") + ".",
            "<strong>Sellers:</strong> a sell-side QoE finds issues before the buyer does - see " + L("sell", "sell-side due diligence") + " and " + L("vdd", "vendor due diligence") + ".",
            "<strong>SBA lenders (US):</strong> under SOP 50 10 8.1 the QoE is obtained for the lender's benefit and its earnings feed the debt service coverage test; sources differ on whether the USD 3 million test is purchase price or enterprise value, so check the SOP and your lender.",
            "<strong>Indian target add-ons:</strong> GST return reconciliation with books, TDS compliance, cash and related-party transactions, promoter expenses and income-tax demands or notices.",
            "<strong>Foreign buyer:</strong> FEMA pricing needs a separate valuation - see " + L("val", "the FEMA valuation report") + " and " + L("fbuyer", "due diligence for a foreign buyer") + ".",
            "<strong>Deal support:</strong> see " + L("ma", "M&amp;A transactions") + ".")
         + call_box("Quality of earnings help", ["Buy-side QoE on Indian businesses",
                                                 "Sell-side QoE before a sale process",
                                                 "Working-capital peg and net debt review",
                                                 "GST, TDS and income-tax checks",
                                                 "FEMA review for foreign buyers"],
                    "Target, buy or sell side, years available.")
         + sources("Warren Averett, Baker Tilly, BPM, Lutz and CFA Institute Enterprising Investor on quality of earnings reports; CLA, CBIZ, CohnReznick, BPM and Weaver on the SBA QoE requirement in SOP 50 10 8.1 (effective 1 October 2026); site guides on due diligence, FEMA valuation and M&amp;A.")),
    ],
    faqs=[("What is a quality of earnings report?", "A due diligence analysis of whether a business's earnings are accurate, recurring and backed by cash, centred on adjusted EBITDA, proof of cash and net working capital. It is not an audit opinion."),
          ("What does a quality of earnings report look like?", "Usually an executive summary, a schedule of EBITDA adjustments, a proof of cash, a net working capital analysis, net debt and debt-like items, and revenue and cost analysis."),
          ("Is a QoE the same as an audit?", "No. An audit opines on whether financial statements are fairly presented; a QoE assesses whether earnings are sustainable for a buyer or lender."),
          ("Does the SBA require a quality of earnings report?", "Under SOP 50 10 8.1, lenders must obtain a QoE for initial acquisition and business expansion loans with a business purchase price of USD 3 million or more, for applications receiving an SBA loan number on or after 1 October 2026."),
          ("Is a QoE required for buying a company in India?", "There is no statutory requirement, but foreign buyers, private equity funds and lenders commonly ask for one alongside tax, legal and FEMA checks."),
          ("What should I send to start?", "WhatsApp +91 78018 87130 or email info@bharatquantumprospera.com with the target, buy or sell side and the years available. Or book a call directly.")],
    related=[(P["txn"], "Transaction due diligence for global buyers"),
             (P["sell"], "Sell-side due diligence in India"),
             (P["types"], "Types of due diligence"),
             (P["fbuyer"], "Due diligence for a foreign buyer")],
    cta_h="Buying or selling a business?", cta_b=C,
    keywords="quality of earnings report, quality of earnings report example, what does a quality of earnings report look like, qoe report, quality of earnings template, adjusted ebitda, proof of cash, net working capital peg, sba quality of earnings requirement, sop 50 10 8.1, quality of earnings india, qoe indian company",
    desc="Quality of earnings (QoE) report explained (2026): what it looks like, adjusted EBITDA, proof of cash, net working capital peg, QoE vs audit, the SBA USD 3 million rule from 1 October 2026, and QoE on Indian targets.",
    howto={"name": "How a quality of earnings review is done", "description": "Collect, adjust, prove, peg.", "steps": [
        {"name": "Collect", "text": "Gather monthly financials, ledgers, bank statements and tax filings for the review period."},
        {"name": "Adjust", "text": "Identify one-off, non-operating and owner-related items and compute adjusted EBITDA."},
        {"name": "Prove", "text": "Tie reported revenue and expenses to bank statements in a proof of cash."},
        {"name": "Peg", "text": "Analyse monthly working capital to set a normalised target, and list net debt items."}]})]

for p in PAGES:
    html = page(slug=p["slug"], title=p["title"], description=p["desc"], keywords=p["keywords"], hero_kicker=p["kicker"],
                hero_title_html=f'{p["title"]}, <em>{p["em"]}</em>', hero_lead=p["lead"], sections=p["sections"], faqs=p["faqs"],
                related=[(h, "Related", t) for h, t in p["related"]], cta_headline=p["cta_h"], cta_body=p["cta_b"], howto=p["howto"])
    write_page(p["slug"], html)
print("Batch ZZZZI complete")
