# -*- coding: utf-8 -*-
"""Batch ZZD (7 Dec 2026): UK VAT for Indian companies selling digital services to UK customers - priority sweep ac379 (7 Dec) found 'uk vat on digital
services', 'hmrc vat on digital services', 'uk vat rate on digital services', 'do you pay vat on digital services' in all 7 markets; site mentions UK
VAT only on formation / FTA pages (user priority: UK incorporation and cross-border tax).
Verified (2+ sources): a non-established taxable person (NETP) has no UK VAT registration threshold and must register within 30 days of its first
UK taxable supply, effective from that supply (HMRC VAT Registration Manual VATREG37050; VAT Notice 700/1; Quaderno; Avalara); digital services to UK
consumers are taxed in the UK and non-UK sellers register from the first sale (GOV.UK 'VAT rules for supplies of digital services to consumers';
Avask; Fonoa); UK-established businesses register once taxable turnover exceeds GBP 90,000 in a rolling 12 months (VAT Notice 700/1; Avalara);
standard rate 20% (GOV.UK; Fonoa); B2B services to UK business customers generally follow the customer-location rule with the UK business accounting
for VAT under the reverse charge (VAT Notice 741A place of supply of services) - stated generally; marketplace / platform rules for digital services
NOT detailed. India side: export of services zero-rated under GST with LUT (site page). No fees."""
import advisory_lib as A
from advisory_lib import ul, table, call_box, sources
from build_lib import page, write_page

A.UPDATED = "Last updated: 7 December 2026."
SLUG = "uk-vat-for-indian-companies-selling-digital-services-saas-to-uk-customers-2026-no-threshold-for-non-established-sellers-20-percent-b2b-reverse-charge"

P = {
    "uscomp": "uk-ltd-annual-accounts-corporation-tax-companies-house-compliance-for-indian-founders-2026-ct600-deadlines-19-25-percent-late-filing-penalties.html",
    "form": "uk-incorporation-indian-founder.html",
    "lut": "gst-on-export-of-services-lut-without-lut-invoice-format-refund-freelancer-startup-2026.html",
    "ussales": "us-sales-tax-nexus-for-indian-saas-and-d2c-sellers-2026-wayfair-economic-nexus-100000-thresholds-saas-taxable-states-marketplace-registration.html",
    "oidar": "oidar-gst-foreign-saas-ecommerce-india.html",
    "fta": "india-uk-fta-tax-implications-startups.html",
}
def L(k, t):
    return f'<a href="{P[k]}">{t}</a>'

C = ("WhatsApp +91 78018 87130 or email info@bharatquantumprospera.com with what you sell (SaaS, apps, digital products, courses), whether UK customers "
     "are consumers or businesses, your UK sales so far, platforms used, and whether you have a UK company. Or book a call directly.")
PAGES = [dict(
    slug=SLUG,
    title="UK VAT for Indian Companies Selling Digital Services and SaaS to UK Customers (2026): No Threshold for Non-Established Sellers, 20% Rate, B2B Reverse Charge, and the India GST Side",
    em="for a seller based outside the UK there is no VAT threshold on digital sales to UK consumers - the first sale counts.",
    kicker="/ Indian SaaS, app, course and digital product businesses with UK customers &middot; UK VAT &middot; Updated 2026-12-07",
    lead=("<strong>An Indian company selling digital services - SaaS, apps, online courses, downloads - to consumers in the UK is generally liable for UK VAT on those sales, and as a non-established taxable person it has no registration threshold: it must register with HMRC within 30 days of its first UK taxable supply. "
          "The GBP 90,000 threshold applies only to UK-established businesses. The standard rate is 20%. "
          "Sales to UK business customers work differently: the UK business generally accounts for the VAT itself under the reverse charge, so the Indian supplier does not charge UK VAT on those invoices. "
          "On the Indian side, these sales are exports of services, zero-rated under GST when made under a letter of undertaking. "
          "CA Durgesh Chavda's team maps which UK sales are B2C or B2B and sets up the UK VAT and Indian GST treatment together.</strong>"),
    sections=[
        ("/ How UK VAT applies to an Indian digital seller", "As commonly applied.",
         table(["Situation", "UK VAT position"], [
             ["Digital services to UK consumers (B2C)", "UK VAT due; non-established seller registers from the first sale"],
             ["Registration deadline for non-established sellers", "Within 30 days of the first UK taxable supply"],
             ["GBP 90,000 threshold", "Applies to UK-established businesses only"],
             ["Standard rate", "20%"],
             ["Services to UK businesses (B2B)", "UK customer generally accounts for VAT under the reverse charge"],
             ["UK Ltd set up for UK sales", "UK-established - the GBP 90,000 threshold test applies"],
             ["India GST on the same sale", "Export of services - zero-rated with a letter of undertaking"]])
         + ul("<strong>India GST on exports:</strong> see " + L("lut", "GST on export of services and LUT") + ".",
              "<strong>Selling to the US too?</strong> see " + L("ussales", "US sales tax for Indian SaaS") + ".",
              "<strong>Foreign SaaS selling into India:</strong> see " + L("oidar", "OIDAR GST") + ".")),
        ("/ Practical steps", "Before your next UK sale.",
         ul("<strong>Classify customers:</strong> collect business VAT numbers to separate B2B sales from consumer sales.",
            "<strong>Evidence of location:</strong> keep billing address, IP and payment country data for UK consumers.",
            "<strong>Register on time:</strong> within 30 days of the first UK consumer sale if you sell directly.",
            "<strong>Charge and file:</strong> add 20% UK VAT to UK consumer prices and file VAT returns on schedule.",
            "<strong>UK company or not:</strong> selling through a UK Ltd changes the threshold test - see " + L("form", "UK company formation from India") + " and " + L("uscomp", "UK Ltd compliance") + ".",
            "<strong>India-UK trade deal:</strong> see " + L("fta", "India-UK FTA tax points for startups") + ".")
         + call_box("UK VAT for digital sellers", ["B2C vs B2B mapping of UK sales",
                                                  "HMRC VAT registration and returns",
                                                  "Pricing and invoicing with UK VAT",
                                                  "India GST export treatment and LUT",
                                                  "UK entity vs direct selling decision"],
                    "What you sell, UK customers, sales, platforms.")
         + sources("HMRC VAT Registration Manual (VATREG37050 non-established taxable persons; VATREG37200 place of supply and reverse charge); VAT Notice 700/1; VAT Notice 741A place of supply of services; GOV.UK - VAT rules for supplies of digital services to consumers; Quaderno, Avalara, Fonoa and Avask guides; site guides on GST export of services and OIDAR.")),
    ],
    faqs=[("Does an Indian company selling digital services to UK consumers need UK VAT registration?", "Generally yes - as a non-established seller it has no threshold and must register within 30 days of its first UK taxable supply."),
          ("What is the UK VAT rate on digital services?", "The standard rate of 20%."),
          ("Does the GBP 90,000 threshold apply to Indian sellers?", "No - it applies to UK-established businesses; non-established sellers register from the first taxable supply."),
          ("Do I charge UK VAT to UK business customers?", "Generally no - for B2B services the UK business customer accounts for VAT under the reverse charge."),
          ("Is GST payable in India on these UK sales?", "They are exports of services, zero-rated under GST when made under a letter of undertaking and the export conditions are met."),
          ("What should I send to start?", "WhatsApp +91 78018 87130 or email info@bharatquantumprospera.com with what you sell and your UK customer mix. Or book a call directly.")],
    related=[(P["lut"], "GST on export of services and LUT"),
             (P["ussales"], "US sales tax for Indian SaaS"),
             (P["form"], "UK company formation from India"),
             (P["uscomp"], "UK Ltd accounts and corporation tax")],
    cta_h="Selling digital services to the UK?", cta_b=C,
    keywords="uk vat on digital services, hmrc vat on digital services, uk vat rate on digital services, uk vat for indian saas company, non established taxable person uk vat, uk vat registration no threshold overseas seller, uk vat reverse charge b2b services, vat on digital services uk consumers, uk vat 90000 threshold, indian company uk vat registration",
    desc="UK VAT for Indian digital sellers (2026): non-established sellers have no threshold and register within 30 days of the first UK sale; 20% rate; B2B services use the UK reverse charge; GBP 90,000 threshold only for UK-established businesses; exports zero-rated under Indian GST with LUT.",
    howto={"name": "How an Indian digital seller handles UK VAT", "description": "Classify, register, charge, align.", "steps": [
        {"name": "Classify", "text": "Split UK sales into consumer (B2C) and business (B2B) using VAT numbers."},
        {"name": "Register", "text": "Register with HMRC within 30 days of the first UK consumer sale."},
        {"name": "Charge", "text": "Charge 20% UK VAT on consumer sales and file VAT returns."},
        {"name": "Align", "text": "Treat the sales as zero-rated exports under Indian GST with an LUT."}]})]

for p in PAGES:
    html = page(slug=p["slug"], title=p["title"], description=p["desc"], keywords=p["keywords"], hero_kicker=p["kicker"],
                hero_title_html=f'{p["title"]}, <em>{p["em"]}</em>', hero_lead=p["lead"], sections=p["sections"], faqs=p["faqs"],
                related=[(h, "Related", t) for h, t in p["related"]], cta_headline=p["cta_h"], cta_body=p["cta_b"], howto=p["howto"])
    write_page(p["slug"], html)
print("Batch ZZD complete")
