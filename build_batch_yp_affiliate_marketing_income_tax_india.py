# -*- coding: utf-8 -*-
"""Batch YP (6 Dec 2026): affiliate marketing income tax in India - demand sweep ac352 (6 Dec) found 'affiliate earnings in india', 'affiliate
marketing income in india', 'how much does amazon affiliate pay in india', 'what is affiliate income' in all 7 markets; no site page.
Verified: affiliate commission is generally business income; presumptive scheme for small businesses excludes commission income and the
professional presumptive scheme generally does not fit, though some forum replies differ - attributed (CAclubindia forum and article; Income Tax
Department 44AD page; Business Standard); Indian programmes typically deduct TDS on commission at 2% once payments cross INR 20,000 in the year,
or e-commerce TDS where the platform route applies (Dealplexus; Business Standard; site e-commerce page) - stated as typically; GST at 18% on
commission from Indian programmes once registered; registration above the services threshold (site GST pages); foreign programmes - export of
services only if conditions met; AAR rulings (Maharashtra; Karnataka McAfee) have treated India-based marketing for foreign principals that
facilitates sales to Indian customers as intermediary services taxable in India - so the position depends on facts (Taxscan; GST Council AAR
orders) - no blanket position stated. No fees; Amazon commission rates NOT stated."""
import advisory_lib as A
from advisory_lib import ul, table, call_box, sources
from build_lib import page, write_page

A.UPDATED = "Last updated: 6 December 2026."
SLUG = "affiliate-marketing-income-tax-india-2026-amazon-associates-tds-commission-business-income-presumptive-not-allowed-gst-18-percent-foreign-programs-intermediary"

P = {
    "creator": "youtube-instagram-influencer-tax-india-2026.html",
    "eco": "ecommerce-seller-tax-tds-194o-0-1-percent-gst-tcs-section-52-0-5-percent-gstr-8-claim-credit-2026.html",
    "gstreg": "is-gst-registration-mandatory-for-startup-new-small-business-threshold-2026.html",
    "export": "gst-on-export-of-services-lut-without-lut-invoice-format-refund-freelancer-startup-2026.html",
    "adv": "advance-tax-calculator-fy-2026-27-15-december-instalment.html",
}
def L(k, t):
    return f'<a href="{P[k]}">{t}</a>'

C = ("WhatsApp +91 78018 87130 or email info@bharatquantumprospera.com with the affiliate programmes you use (Indian and foreign), your annual "
     "earnings band, any TDS shown in your tax statement and whether you have GST registration. Or book a call directly.")
PAGES = [dict(
    slug=SLUG,
    title="Affiliate Marketing Income Tax in India (2026): Amazon Associates and Other Programmes - Business Income, TDS on Commission, No Easy Presumptive Route, GST and Foreign Programmes",
    em="affiliate links feel like side income - the tax rules treat it as a commission business.",
    kicker="/ Bloggers, YouTubers, Instagram creators, deal sites and affiliate marketers &middot; Creator tax &middot; Updated 2026-12-06",
    lead=("<strong>Affiliate commission - from Amazon Associates, other Indian programmes or foreign networks - is generally taxed as business income, so expenses such as your website, tools and ads can be set against it if you keep books. "
          "The presumptive scheme for small businesses excludes commission income, and the professional presumptive scheme does not generally fit either, so most affiliates file with proper accounts (some forum views differ). "
          "Indian programmes typically deduct TDS on commission - commonly 2% once payments cross INR 20,000 in the year - which you claim against your final tax. "
          "GST at 18% applies to commission from Indian programmes once you are registered; for foreign programmes, export treatment is possible but advance rulings have treated India-based marketing for foreign principals as intermediary services taxable in India, so the facts matter.</strong>"),
    sections=[
        ("/ How affiliate income is taxed", "Common positions.",
         table(["Point", "Position"], [
             ["Head of income", "Generally business income"],
             ["Expenses", "Website, hosting, tools, ads and content costs, if books are kept"],
             ["Small-business presumptive scheme", "Excludes commission income"],
             ["Professional presumptive scheme", "Generally does not fit affiliate income"],
             ["TDS from Indian programmes", "Commonly 2% on commission above INR 20,000 a year; claim it in your return"],
             ["GST on Indian programmes", "18% once registered"],
             ["Foreign programmes", "Export possible; intermediary treatment risk depending on facts"]])
         + ul("<strong>YouTube, Instagram and brand deals:</strong> see " + L("creator", "influencer and creator tax") + ".",
              "<strong>Do you need GST registration?</strong> see " + L("gstreg", "is GST registration mandatory") + ".",
              "<strong>Exporting services under LUT:</strong> see " + L("export", "GST on export of services") + ".")),
        ("/ Staying compliant", "Practical steps.",
         ul("<strong>Download payout reports:</strong> commission statements from every programme, Indian and foreign.",
            "<strong>Match TDS:</strong> check the TDS in your tax statement against the programme's reports.",
            "<strong>Keep books:</strong> since the presumptive route is generally closed, record income and expenses properly.",
            "<strong>Pay advance tax:</strong> foreign programmes deduct nothing in India - see " + L("adv", "advance tax calculator") + ".",
            "<strong>Check the GST position for foreign programmes:</strong> export with LUT or intermediary - get it reviewed before you register.",
            "<strong>Selling products too?</strong> see " + L("eco", "e-commerce seller TDS and GST TCS") + ".")
         + call_box("affiliate and creator income", ["Income head and expense review",
                                                     "TDS reconciliation and advance tax",
                                                     "GST registration and export vs intermediary review",
                                                     "Books of account and ITR filing",
                                                     "Business structure as income grows"],
                    "Programmes, earnings band, TDS, GST status.")
         + sources("Income-tax Act 2025 (business income, presumptive schemes, TDS on commission); Income Tax Department 44AD guidance; CAclubindia; Business Standard; Dealplexus; CGST and IGST Acts (intermediary place of supply); Maharashtra and Karnataka AAR rulings on marketing for foreign principals (GST Council; Taxscan).")),
    ],
    faqs=[("Is affiliate income taxable in India?", "Yes - affiliate commission is generally taxed as business income, with expenses allowed if you keep books."),
          ("Can I use the presumptive scheme for affiliate income?", "The small-business presumptive scheme excludes commission income and the professional one generally does not fit, so most affiliates keep books; some forum views differ."),
          ("Does Amazon deduct TDS on affiliate commission?", "Indian programmes typically deduct TDS on commission - commonly 2% once payments cross INR 20,000 in the year - which you claim in your return."),
          ("Is GST payable on affiliate income?", "GST at 18% applies to commission from Indian programmes once registered; registration is needed above the threshold."),
          ("Is income from foreign affiliate programmes an export?", "It can be, if export conditions are met, but advance rulings have treated India-based marketing for foreign principals as intermediary services taxable in India - the facts decide."),
          ("What should I send to start?", "WhatsApp +91 78018 87130 or email info@bharatquantumprospera.com with your programmes and earnings band. Or book a call directly.")],
    related=[(P["creator"], "Influencer and creator tax"),
             (P["gstreg"], "Is GST registration mandatory"),
             (P["export"], "GST on export of services"),
             (P["adv"], "Advance tax calculator")],
    cta_h="Earning from affiliate links?", cta_b=C,
    keywords="affiliate marketing income tax india, affiliate income tax india, amazon affiliate income tax, amazon associates tds, affiliate commission tds 2 percent, affiliate income 44ad, affiliate marketing gst india, foreign affiliate income gst export, affiliate income itr, affiliate earnings india tax",
    desc="Affiliate marketing income tax in India (2026): commission is business income; small-business presumptive scheme excludes commission; Indian programmes commonly deduct 2% TDS above INR 20,000; 18% GST once registered; foreign programmes may be export or intermediary depending on facts.",
    howto={"name": "How to handle affiliate income tax in India", "description": "Collect, reconcile, account, file.", "steps": [
        {"name": "Collect", "text": "Download commission statements from every affiliate programme."},
        {"name": "Reconcile", "text": "Match TDS in your tax statement with the programme reports."},
        {"name": "Account", "text": "Keep books of income and expenses and pay advance tax."},
        {"name": "File", "text": "Report business income in the right ITR and handle GST if registered."}]})]

for p in PAGES:
    html = page(slug=p["slug"], title=p["title"], description=p["desc"], keywords=p["keywords"], hero_kicker=p["kicker"],
                hero_title_html=f'{p["title"]}, <em>{p["em"]}</em>', hero_lead=p["lead"], sections=p["sections"], faqs=p["faqs"],
                related=[(h, "Related", t) for h, t in p["related"]], cta_headline=p["cta_h"], cta_body=p["cta_b"], howto=p["howto"])
    write_page(p["slug"], html)
print("Batch YP complete")
