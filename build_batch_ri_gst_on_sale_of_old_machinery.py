# -*- coding: utf-8 -*-
"""Batch RI (30 Nov 2026): GST on sale of old machinery, used capital goods and fixed assets - a registered business selling used plant,
machinery, furniture or other capital goods makes a taxable supply at the rate applicable to the goods; where ITC was taken on the asset,
section 18(6) of the CGST Act requires payment of the higher of (a) GST on the transaction value and (b) the ITC taken reduced by
prescribed percentage points; rule 40(2) describes a reduction of 5 percentage points for every quarter or part from the invoice date, and
rule 44(6) is read by some commentators as a remaining-useful-life computation over a 60-month notional life - commentators differ on which
rule governs and departments may apply the more favourable one to revenue (LKS, Taxguru, TaxTMI) - so compute both; assets on which no ITC
was taken - GST on transaction value; used motor vehicles - margin scheme options (notification 8/2018 - site page); selling as scrap -
site scrap page (RCM / TDS rules for metal scrap); e-way bill and invoice requirements apply as for goods; income tax - sale value reduces
the block of assets (depreciation), and short-term capital gain arises if the block turns negative or ceases (old section 50); from Tax Year
2026-27 these provisions continue under new section numbers of the Income-tax Act, 2025.
Demand: sweep ac335 (30 Nov 2026), all 7 markets: 'gst applicable on sale of old machinery', 'gst on sale of old plant and machinery' (0.40);
site has a GST scrap page touching section 18(6) and a used car page, but no dedicated page. Manufacturers and businesses disposing of
assets need a CA. User steer 26 Nov 2026.
Facts (verified by web search 30 Nov 2026 - Lakshmikumaran & Sridharan article on ITC reversal on sale of used capital goods, Taxguru on
section 18(6) vis-a-vis rules 40(2) and 44(6), TaxTMI forum and blog, Vatupdate note on GST on transfer of used capital assets). Computer-
specific reduction rates not quoted (unverified). No prices or fees; no portal menu paths. advisory_lib.contact() is not used."""
import advisory_lib as A
from advisory_lib import ul, table, call_box, sources
from build_lib import page, write_page

A.UPDATED = "Last updated: 30 November 2026."
SLUG = "gst-on-sale-of-old-machinery-used-capital-goods-fixed-assets-section-18-6-itc-less-5-percent-per-quarter-rule-40-2-44-6-block-of-assets-2026"

C = ("WhatsApp +91 78018 87130 or email info@bharatquantumprospera.com with the asset list (purchase invoice dates, ITC claimed), the "
     "proposed sale value and buyer, whether the assets are sold as working goods or scrap, and the fixed asset register / depreciation "
     "schedule. Or book a call directly.")
PAGES = [dict(
    slug=SLUG,
    title="GST on Sale of Old Machinery and Used Capital Goods (2026): Section 18(6), ITC Less 5% per Quarter vs Tax on Sale Value, Rules 40(2) / 44(6) and Income Tax",
    em="pay the higher of tax on the price or the ITC you still hold.",
    kicker="/ Manufacturers, businesses disposing of assets, CFOs &middot; GST &middot; Updated 2026-11-30",
    lead=("<strong>Selling used machinery or other capital goods is a taxable supply for a registered business. "
          "Where you claimed ITC on the asset, section 18(6) makes you pay the higher of GST on the sale price or the ITC taken reduced by 5 percentage points for every quarter of use. "
          "Commentators differ on whether rule 40(2) or rule 44(6) sets the reduction, so compute both - and remember the sale also reduces your income tax block of assets.</strong>"),
    sections=[
        ("/ How the GST is worked out", "Section 18(6) step by step.",
         table(["Situation", "GST payable"], [
             ["ITC taken on the asset", "Higher of GST on transaction value and ITC less prescribed reduction"],
             ["Reduction (rule 40(2) view)", "5 percentage points for every quarter or part from the invoice date"],
             ["Rule 44(6) view", "Read by some as remaining-useful-life over a 60-month notional life - debated"],
             ["No ITC taken", "GST on the transaction value"],
             ["Used cars / vehicles", "Margin scheme options - see the used car page"],
             ["Sold as scrap", "Scrap rules apply - see the scrap page"]])
         + ul("<strong>Rate:</strong> GST applies at the rate for the goods sold - check the HSN of the asset, not the business's output rate.",
              "<strong>Debate:</strong> because sources disagree on rule 40(2) vs 44(6), work out both and keep the computation on file.")),
        ("/ Practical points", "Before you sell or scrap.",
         ul("<strong>Pull purchase data:</strong> invoice dates and ITC claimed for each asset decide the reduced ITC figure.",
            "<strong>Invoice and e-way bill:</strong> issue a tax invoice and generate e-way bills where required.",
            "<strong>Group transfers:</strong> sales to related entities need fair value and valuation-rule checks.",
            "<strong>Income tax:</strong> the sale value reduces the block of assets; a negative or ceased block gives short-term capital gain.",
            "<strong>Assets bought before GST:</strong> transitional credit history matters - review case by case.",
            "<strong>Closing a unit:</strong> on cancellation of registration, ITC on stock and capital goods held must be paid back - see the GST cancellation page.")
         + call_box("Asset disposal tax help", ["Section 18(6) computation",
                                                "Invoice and e-way bill set-up",
                                                "Related-party asset transfer review",
                                                "Block of assets and capital gain",
                                                "Unit closure GST reversals"],
                    "Asset list, ITC claimed, sale value, buyer, depreciation schedule.")
         + sources("CGST Act section 18(6); CGST Rules 40(2) and 44(6); Lakshmikumaran & Sridharan on ITC reversal on sale of used capital goods; Taxguru on section 18(6) vis-a-vis rules 40(2) and 44(6); TaxTMI discussions; Vatupdate note; Income-tax Act provisions on block of assets; site GST scrap, used car, depreciation and GST cancellation pages.")),
    ],
    faqs=[("Is GST payable on sale of old machinery?", "Yes, for a registered business. Where ITC was claimed on the machinery, pay the higher of GST on the sale price and the ITC taken reduced by the prescribed percentage points (section 18(6))."),
          ("How is the ITC reduced on sale of capital goods?", "Under the rule 40(2) view, by 5 percentage points for every quarter or part from the invoice date. Some read rule 44(6) as a remaining-useful-life method - compute both."),
          ("What if no ITC was taken on the asset?", "GST is payable on the transaction value at the rate for the goods."),
          ("Is GST on old cars different?", "Yes. Used motor vehicles can fall under the margin scheme - see the GST used car page."),
          ("How does the sale affect income tax?", "The sale value reduces the block of assets for depreciation; if the block becomes negative or ceases, short-term capital gain arises."),
          ("What should I send to start?", "WhatsApp +91 78018 87130 or email info@bharatquantumprospera.com with the asset list, ITC claimed, sale value, buyer and depreciation schedule. Or book a call directly.")],
    related=[("gst-on-scrap-sale-india-metal-scrap-18-percent-rcm-unregistered-10-october-2024-2-percent-tds-fixed-assets-section-18-6-tcs-2026.html", "GST on scrap sale"),
             ("gst-on-sale-of-used-car-by-company-registered-person-margin-scheme-18-percent-depreciated-value-notification-8-2018-2026.html", "GST on sale of used cars"),
             ("income-tax-depreciation-rates-india-block-of-assets-wdv-building-5-10-furniture-10-plant-machinery-15-computer-40-intangible-25-2026.html", "Depreciation rates and block of assets"),
             ("gst-registration-cancellation-reg-16-reg-19-gstr-10-revocation-reg-21-certificate-download-2026.html", "GST registration cancellation")],
    cta_h="Selling or scrapping old assets?", cta_b=C,
    keywords="gst on sale of old machinery, gst on sale of used capital goods, section 18(6) gst, gst on sale of fixed assets, itc reversal on sale of capital goods, rule 40(2) 5 percent per quarter, rule 44(6) capital goods, gst on sale of old plant and machinery, gst on sale of second hand machinery, block of assets sale income tax",
    desc="GST on sale of old machinery and used capital goods: section 18(6) - higher of GST on transaction value and ITC less 5 percentage points per quarter (rule 40(2) view; rule 44(6) debated); no-ITC assets at transaction value; used cars margin scheme; scrap rules; income tax block of assets.",
    howto={"name": "How to compute GST on sale of used capital goods", "description": "Gather, compute, compare, invoice.", "steps": [
        {"name": "Gather data", "text": "Invoice date and ITC claimed for each asset."},
        {"name": "Compute reduced ITC", "text": "ITC less 5 points per quarter (and the rule 44(6) view)."},
        {"name": "Compare with tax on price", "text": "Pay the higher amount."},
        {"name": "Invoice and record", "text": "Tax invoice, e-way bill, and update the block of assets."}]})]

for p in PAGES:
    html = page(slug=p["slug"], title=p["title"], description=p["desc"], keywords=p["keywords"], hero_kicker=p["kicker"],
                hero_title_html=f'{p["title"]}, <em>{p["em"]}</em>', hero_lead=p["lead"], sections=p["sections"], faqs=p["faqs"],
                related=[(h, "Related", t) for h, t in p["related"]], cta_headline=p["cta_h"], cta_body=p["cta_b"], howto=p["howto"])
    write_page(p["slug"], html)
print("Batch RI complete")
