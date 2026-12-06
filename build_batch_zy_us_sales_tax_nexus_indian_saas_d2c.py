# -*- coding: utf-8 -*-
"""Batch ZY (6 Dec 2026): US sales tax nexus for Indian SaaS and D2C sellers - user priority (US taxation; 6 Dec 2026); site mentions Wayfair only in
passing on SaaS / D2C incorporation pages.
Verified (2+ sources): South Dakota v. Wayfair (21 June 2018) allowed states to require remote sellers to collect sales tax on economic nexus
(Avalara; Wolters Kluwer); common thresholds are USD 100,000 of sales, some with 200 transactions, and others such as USD 250,000 or USD 500,000;
16 states had dropped the 200-transaction test by early 2026 and Kentucky moves to sales only from 1 August 2026 (Avalara 2025-2026 updates);
which sales count differs by state (Avalara); there is no federal sales tax and Alaska, Delaware, Montana, New Hampshire and Oregon have no
statewide sales tax (TaxJar; Kintsugi); SaaS is taxable in some states, such as Texas and New York, and not in others, with counts of 22 to 26
states depending on how partial taxation is counted (TaxJar; TaxCloud; Kintsugi; Sales Tax Institute) - count attributed as a range; marketplace
facilitators generally collect on marketplace sales - stated generally. Income tax / ECI and India GST export rules linked to site pages. No fees."""
import advisory_lib as A
from advisory_lib import ul, table, call_box, sources
from build_lib import page, write_page

A.UPDATED = "Last updated: 6 December 2026."
SLUG = "us-sales-tax-nexus-for-indian-saas-and-d2c-sellers-2026-wayfair-economic-nexus-100000-thresholds-saas-taxable-states-marketplace-registration"

P = {
    "saas": "us-incorporation-for-saas.html",
    "d2c": "us-incorporation-for-d2c.html",
    "books": "us-bookkeeping-accounting-tax-compliance-for-indian-founders-2026-us-llc-c-corp-form-1120-5472-delaware-franchise-tax-quickbooks-month-end.html",
    "landscape": "us-tax-2026-indian-founders-landscape.html",
    "oidar": "oidar-gst-foreign-saas-ecommerce-india.html",
    "inc": "us-company-registration-from-india-2026.html",
}
def L(k, t):
    return f'<a href="{P[k]}">{t}</a>'

C = ("WhatsApp +91 78018 87130 or email info@bharatquantumprospera.com with what you sell (SaaS, digital goods or physical products), US revenue "
     "and order counts by state for the last 12 months, the platforms you sell through, and whether you have a US entity. Or book a call directly.")
PAGES = [dict(
    slug=SLUG,
    title="US Sales Tax for Indian SaaS and D2C Sellers (2026): Economic Nexus after Wayfair, USD 100,000 Thresholds, Which States Tax SaaS, Marketplaces, and When to Register",
    em="there is no US federal sales tax - there are dozens of state rules, and selling from India does not switch them off.",
    kicker="/ Indian SaaS founders, D2C and Shopify brands, Amazon and Etsy sellers with US customers &middot; US sales tax &middot; Updated 2026-12-06",
    lead=("<strong>The US has no federal sales tax, but most states do, and since the Supreme Court's Wayfair decision (21 June 2018) a state can require a seller with no office there to collect its sales tax once sales into the state cross an economic nexus threshold - commonly USD 100,000 of sales, in some states combined with 200 transactions, and higher in a few. "
          "These rules apply to remote sellers wherever they are based, including an Indian company or a US entity run from India. "
          "SaaS is taxable in some states, such as Texas and New York, and not in others; physical D2C goods are taxable in almost every sales-tax state, though marketplaces like Amazon generally collect on their own marketplace sales. "
          "The work is tracking sales by state, registering where you cross a threshold, charging the right rate and filing on time - CA Durgesh Chavda's team sets this up alongside the US books.</strong>"),
    sections=[
        ("/ How US sales tax nexus works", "As commonly applied.",
         table(["Point", "Position"], [
             ["Federal sales tax", "None - each state (and local area) sets its own"],
             ["States with no statewide sales tax", "Alaska (local taxes may apply), Delaware, Montana, New Hampshire, Oregon"],
             ["Economic nexus trigger", "Commonly USD 100,000 of sales into the state; some add 200 transactions; a few use USD 250,000 or USD 500,000"],
             ["Transaction test", "16 states had dropped the 200-transaction test by early 2026; Kentucky moves to sales only from 1 August 2026"],
             ["What counts towards the threshold", "Differs by state - some count all sales, some only taxable sales"],
             ["SaaS", "Taxable in some states (for example Texas, New York), not taxable in others"],
             ["Marketplace sales", "Marketplace facilitators generally collect and remit on sales through their platforms"]])
         + ul("<strong>SaaS founders:</strong> see " + L("saas", "US incorporation for SaaS") + ".",
              "<strong>D2C brands:</strong> see " + L("d2c", "US incorporation for D2C") + ".",
              "<strong>The wider US tax picture:</strong> see " + L("landscape", "US tax for Indian founders in 2026") + ".")),
        ("/ What to do in practice", "From tracking to filing.",
         ul("<strong>Track sales by state:</strong> monthly, from Stripe, Shopify, Paddle or your billing system.",
            "<strong>Check taxability:</strong> SaaS, digital goods and physical goods are treated differently state by state.",
            "<strong>Register before collecting:</strong> register in states where you cross a threshold, then charge tax at checkout.",
            "<strong>File on time:</strong> monthly, quarterly or annual returns depending on the state and volume.",
            "<strong>Keep it in the books:</strong> sales tax collected is a liability, not revenue - see " + L("books", "US bookkeeping for founders") + ".",
            "<strong>India side:</strong> GST on exports and OIDAR rules for digital services into India - see " + L("oidar", "OIDAR GST") + ".")
         + call_box("US sales tax for founders", ["Nexus review by state",
                                                  "SaaS and product taxability check",
                                                  "State registrations and filing calendar",
                                                  "Sales tax in the US books",
                                                  "Entity choice for US selling"],
                    "What you sell, US sales by state, platforms.")
         + sources("South Dakota v. Wayfair, Inc. (US Supreme Court, 21 June 2018); Avalara updates on economic nexus thresholds and states removing transaction tests (2025-2026); Wolters Kluwer state-by-state thresholds; TaxJar, TaxCloud, Kintsugi and Sales Tax Institute on SaaS taxability; site guides on US incorporation and bookkeeping.")),
    ],
    faqs=[("Does an Indian company selling to US customers have to collect US sales tax?", "It can. Since Wayfair, states can require remote sellers - including those outside the US - to collect once sales into the state cross the economic nexus threshold."),
          ("What is the US sales tax threshold?", "Commonly USD 100,000 of sales into a state, sometimes with 200 transactions; a few states use higher thresholds, and many have dropped the transaction test."),
          ("Is SaaS taxable in the US?", "In some states, such as Texas and New York, but not in others; sources count roughly 22 to 26 states taxing SaaS in full or in part."),
          ("Do I need to collect sales tax on Amazon sales?", "Marketplace facilitators generally collect and remit sales tax on sales made through their platforms; your own website sales are your responsibility."),
          ("Is there a federal sales tax in the US?", "No. Sales tax is charged by states and local areas; five states have no statewide sales tax."),
          ("What should I send to start?", "WhatsApp +91 78018 87130 or email info@bharatquantumprospera.com with what you sell and your US sales by state. Or book a call directly.")],
    related=[(P["saas"], "US incorporation for SaaS"),
             (P["d2c"], "US incorporation for D2C"),
             (P["books"], "US bookkeeping and tax for founders"),
             (P["inc"], "US company registration from India")],
    cta_h="Selling to US customers from India?", cta_b=C,
    keywords="us sales tax for indian saas, us sales tax nexus foreign seller, economic nexus threshold 100000 200 transactions, wayfair sales tax remote seller india, is saas taxable in us states, sales tax d2c brand india us customers, shopify us sales tax indian seller, marketplace facilitator amazon sales tax, us sales tax registration from india, sales tax compliance indian founders",
    desc="US sales tax for Indian SaaS and D2C sellers (2026): no federal sales tax; since Wayfair, states require remote sellers including Indian companies to collect once sales cross economic nexus (commonly USD 100,000, some with 200 transactions); SaaS taxable in some states; marketplaces collect on their sales.",
    howto={"name": "How an Indian seller handles US sales tax", "description": "Track, check, register, file.", "steps": [
        {"name": "Track", "text": "Track US sales and order counts by state every month."},
        {"name": "Check", "text": "Check nexus thresholds and whether your product or SaaS is taxable in each state."},
        {"name": "Register", "text": "Register in states where you cross the threshold and start charging tax."},
        {"name": "File", "text": "File returns on each state's calendar and record tax collected as a liability."}]})]

for p in PAGES:
    html = page(slug=p["slug"], title=p["title"], description=p["desc"], keywords=p["keywords"], hero_kicker=p["kicker"],
                hero_title_html=f'{p["title"]}, <em>{p["em"]}</em>', hero_lead=p["lead"], sections=p["sections"], faqs=p["faqs"],
                related=[(h, "Related", t) for h, t in p["related"]], cta_headline=p["cta_h"], cta_body=p["cta_b"], howto=p["howto"])
    write_page(p["slug"], html)
print("Batch ZY complete")
