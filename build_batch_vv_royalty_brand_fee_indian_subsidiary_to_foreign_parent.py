# -*- coding: utf-8 -*-
"""Batch VV (1 Dec 2026): Royalty and brand / trademark fees paid by an Indian subsidiary to its foreign parent. Verified: Press Note 8 (2009
Series) dated 16 December 2009 moved royalty, lump-sum technology fees and trademark / brand royalty payments to the automatic route and
removed the earlier caps (5% domestic / 8% exports, USD 2 million lump sum; 1% / 2% for trademark-only) (TaxGuru; BCAJ; CAclubindia;
law.asia; Nishith Desai); Foreign Exchange Management (Current Account Transactions) (Amendment) Rules, 2010 dated 5 May 2010, effective
16 December 2009, RBI A.P. (DIR Series) Circular 52 of 13 May 2010 (Taxmanagementindia; worldtradescanner). Royalty between parent and
subsidiary is an international transaction between associated enterprises - transfer pricing applies (beaconfiling; site TP pages);
GST reverse charge on imported IP licensing services (beaconfiling; site remittance GST page). Withholding section 393 (old 195), TRC /
Form 41, Forms 145 / 146, Form 48 (site form map). Treaty royalty rates on site DTAA pages - specific rates NOT restated; domestic rate
NOT stated. No fees."""
import advisory_lib as A
from advisory_lib import ul, table, call_box, sources
from build_lib import page, write_page

A.UPDATED = "Last updated: 1 December 2026."
SLUG = "royalty-brand-fee-paid-by-indian-subsidiary-to-foreign-parent-fema-automatic-route-no-cap-since-2009-tds-section-393-dtaa-transfer-pricing-gst-reverse-charge-2026"

P = {
    "mgmt": "management-fees-paid-by-indian-subsidiary-to-foreign-parent-tds-section-393-fts-make-available-dtaa-transfer-pricing-benefit-test-gst-reverse-charge-2026.html",
    "fran": "franchise-foreign-brand-in-india-master-franchise-royalty-tax-gst-trademark-2026.html",
    "us": "india-us-dtaa-withholding-rates.html",
    "forms": "old-vs-new-income-tax-form-numbers-2026-15ca-145-15cb-146-10f-41.html",
    "nope": "no-pe-declaration-india-format-sample-foreign-vendor-trc-form-41-10f-what-indian-customers-ask-for-2026.html",
    "tp": "best-ca-transfer-pricing-form-3ceb-india.html",
    "gst": "gst-on-foreign-remittance-india-outward-inward-currency-conversion-rule-32-rcm-import-of-services-export-tcs-difference-2026.html",
    "itr": "does-foreign-company-need-to-file-income-tax-return-in-india-royalty-fees-dividend-capital-gains-itr-6-2026.html",
}
def L(k, t):
    return f'<a href="{P[k]}">{t}</a>'

C = ("WhatsApp +91 78018 87130 or email info@bharatquantumprospera.com with the licence or brand agreement, the royalty basis, the parent "
     "country and its tax residency certificate, and any notice. Or book a call directly.")
PAGES = [dict(
    slug=SLUG,
    title="Royalty and Brand Fees Paid by an Indian Subsidiary to Its Foreign Parent (2026): No FEMA Cap Since 2009, Withholding Under Section 393 and Treaties, Transfer Pricing and GST Reverse Charge",
    em="FEMA no longer caps royalty - tax, transfer pricing and GST now do the policing.",
    kicker="/ Foreign groups licensing technology, trademarks and brands to Indian subsidiaries &middot; FEMA, withholding, transfer pricing, GST &middot; Updated 2026-12-01",
    lead=("<strong>Since 16 December 2009 (Press Note 8 of 2009, followed by the Current Account Transactions amendment rules of 5 May 2010), Indian companies can pay royalty, technology fees and trademark or brand royalty to foreign collaborators under the automatic route without the old percentage caps. "
          "The limits that matter now come from tax: the Indian subsidiary must withhold tax under section 393 of the Income-tax Act, 2025 (old section 195) at the domestic or treaty rate, file Forms 145 / 146, justify the rate as arm's length under transfer pricing because parent and subsidiary are associated enterprises, and pay GST under reverse charge on the imported licence.</strong>"),
    sections=[
        ("/ The rules at a glance", "What applies to intra-group royalty.",
         table(["Topic", "Position"], [
             ["FEMA", "Automatic route, no percentage or lump-sum cap since 16 December 2009"],
             ["Earlier caps (removed)", "5% domestic / 8% exports and USD 2 million lump sum; 1% / 2% for brand-only royalty"],
             ["Legal basis", "Press Note 8 (2009 Series); Current Account Transactions amendment rules, 5 May 2010; RBI circular 52 of 13 May 2010"],
             ["Withholding", "Section 393 (old 195) - treaty rate with TRC and Form 41 (old 10F)"],
             ["Remittance forms", "Form 145 / 146 (old 15CA / 15CB)"],
             ["Transfer pricing", "International transaction between associated enterprises - arm's length rate; Form 48 (old 3CEB)"],
             ["GST", "Indian subsidiary pays GST under reverse charge on the imported licence"]])
         + ul("<strong>Treaty royalty rates:</strong> see the " + L("us", "India-US withholding rates") + " and other country treaty pages.",
              "<strong>Management fees are different:</strong> see " + L("mgmt", "management fees to a foreign parent") + ".",
              "<strong>Franchise models:</strong> see " + L("fran", "franchising a foreign brand in India") + ".")),
        ("/ What finance teams should do", "Practical points.",
         ul("<strong>Sign a clear licence:</strong> define the IP, territory, royalty base and payment terms.",
            "<strong>Support the rate:</strong> benchmark the royalty and show the benefit the Indian company gets from the brand or technology - see " + L("tp", "transfer pricing") + ".",
            "<strong>Collect treaty documents:</strong> see " + L("nope", "TRC, Form 41 and no-PE declarations") + ".",
            "<strong>Withhold and file:</strong> use the " + L("forms", "new form numbers") + " for remittance reporting.",
            "<strong>Pay GST:</strong> see " + L("gst", "reverse charge on imported services") + ".",
            "<strong>Parent compliance:</strong> see " + L("itr", "foreign company Indian return") + ".")
         + call_box("royalty and brand fees", ["Licence structuring",
                                               "Withholding and Forms 145 / 146",
                                               "Transfer pricing benchmarking",
                                               "GST reverse charge",
                                               "Notice and assessment support"],
                    "Licence agreement, royalty basis, TRC, invoices, notices.")
         + sources("Press Note 8 (2009 Series); Foreign Exchange Management (Current Account Transactions) (Amendment) Rules, 2010; RBI A.P. (DIR Series) Circular 52 of 13 May 2010; Income-tax Act, 2025 section 393; TaxGuru, BCAJ, CAclubindia, law.asia, Nishith Desai, Taxmanagementindia, beaconfiling.")),
    ],
    faqs=[("Is there a FEMA limit on royalty paid to a foreign parent?", "No percentage or lump-sum cap applies since 16 December 2009; payments are under the automatic route, subject to the Current Account Transactions Rules."),
          ("What were the old royalty limits?", "5% of domestic sales and 8% of exports, a USD 2 million lump sum, and 1% / 2% for brand-only royalty - all removed by Press Note 8 of 2009."),
          ("Which section governs tax withholding on royalty to a foreign parent?", "Section 393 of the Income-tax Act, 2025 (old section 195), at the domestic or treaty rate."),
          ("Does transfer pricing apply to royalty paid to a parent?", "Yes. It is an international transaction between associated enterprises and must be at arm's length."),
          ("Is GST payable on royalty to a foreign parent?", "Yes, the Indian subsidiary pays GST under reverse charge on the imported licence."),
          ("What should we send to start?", "WhatsApp +91 78018 87130 or email info@bharatquantumprospera.com with the licence agreement and TRC. Or book a call directly.")],
    related=[(P["mgmt"], "Management fees to a foreign parent"),
             (P["fran"], "Franchising a foreign brand in India"),
             (P["us"], "India-US withholding rates"),
             (P["tp"], "Transfer pricing and Form 48")],
    cta_h="Charging royalty or brand fees to your Indian subsidiary?", cta_b=C,
    keywords="royalty paid to foreign parent india, brand fee indian subsidiary, trademark royalty india fema, royalty limit fema removed 2009, press note 8 2009 royalty, section 393 tds royalty, section 195 royalty foreign company, transfer pricing royalty india, gst reverse charge royalty, royalty dtaa rate india",
    desc="Royalty and brand fees from an Indian subsidiary to a foreign parent (2026): automatic route with no FEMA cap since 16 December 2009 (Press Note 8 of 2009; 2010 amendment rules); withholding under section 393 (old 195) at domestic or treaty rate; Forms 145 / 146; transfer pricing and Form 48; GST reverse charge.",
    howto={"name": "How to pay royalty to a foreign parent compliantly", "description": "License, benchmark, withhold, report.", "steps": [
        {"name": "License", "text": "Sign a licence defining the IP and royalty base."},
        {"name": "Benchmark", "text": "Support the rate as arm's length with benefit evidence."},
        {"name": "Withhold", "text": "Apply section 393 with TRC and Form 41; file Forms 145 / 146."},
        {"name": "Report", "text": "Cover it in the Form 48 report and pay GST under reverse charge."}]})]

for p in PAGES:
    html = page(slug=p["slug"], title=p["title"], description=p["desc"], keywords=p["keywords"], hero_kicker=p["kicker"],
                hero_title_html=f'{p["title"]}, <em>{p["em"]}</em>', hero_lead=p["lead"], sections=p["sections"], faqs=p["faqs"],
                related=[(h, "Related", t) for h, t in p["related"]], cta_headline=p["cta_h"], cta_body=p["cta_b"], howto=p["howto"])
    write_page(p["slug"], html)
print("Batch VV complete")
