# -*- coding: utf-8 -*-
"""Batch ZZZI (7 Dec 2026): California LLC annual tax - Form FTB 3522, the USD 800 annual tax, timing, the expired first-year exemption, the
gross-receipts LLC fee (FTB 3536) and foreign LLCs doing business in California - for Indian founders - priority sweep ac394 (7 Dec) found
'california limited liability company annual tax ftb 3522' and 'california limited liability company annual tax' in 6 markets (coverage 0.38-0.50);
site mentions California corporations' minimum franchise tax but not the LLC tax form (user priority: US incorporation and US tax).
Verified / sourced: every LLC doing business or organized in California must pay an annual tax of USD 800, paid with FTB 3522 (FTB 'Limited
liability company' page) - a tax, allowed under the rule; AB 85 created a first-year exemption for LLCs, LLPs and LPs organized or registered from 1
January 2021, which covered entities formed in 2021 through 2023 and has expired (FTB report; Corpnet; UpCounsel); an LLC cancelled within 12
months of organizing via short-form cancellation is not subject to the annual tax for its first year (FTB); the LLC fee based on California gross
receipts (above a threshold per third-party guides) is estimated and paid by the 15th day of the 6th month of the tax year with
FTB 3536 (FTB; LegalZoom) - fee amounts NOT stated; annual tax payment generally due by the 15th day of the 4th month of the tax year (third-party
guides; FTB 3522 instructions) - attributed; 'doing business' threshold for foreign LLCs not restated. No fees beyond statutory tax."""
import advisory_lib as A
from advisory_lib import ul, table, call_box, sources
from build_lib import page, write_page

A.UPDATED = "Last updated: 7 December 2026."
SLUG = "california-llc-annual-tax-ftb-3522-800-dollar-tax-due-date-first-year-exemption-ended-ftb-3536-llc-fee-foreign-llc-indian-founders-2026"

P = {
    "ca": "us-incorporation-in-california.html",
    "annual": "us-state-annual-reports-and-franchise-tax-for-indian-owned-llcs-and-corporations-2026-delaware-wyoming-texas-2-65-million-california-deadlines.html",
    "de": "us-incorporation-in-delaware.html",
    "dvl": "delaware-c-corp-vs-llc.html",
    "k1": "us-llc-indian-member-k1-pass-through-tax-ca.html",
    "f5472": "file-form-5472-foreign-owned-us-llc.html",
    "close": "close-us-llc-or-c-corp-from-india-2026-delaware-certificate-of-cancellation-dissolution-final-return-form-5472-close-ein-irs-odi-closure.html",
}
def L(k, t):
    return f'<a href="{P[k]}">{t}</a>'

C = ("WhatsApp +91 78018 87130 or email info@bharatquantumprospera.com with the LLC's state of formation, whether it is registered in California, "
     "where customers, staff and property are, the tax year, and California gross receipts. Or book a call directly.")
PAGES = [dict(
    slug=SLUG,
    title="California LLC Annual Tax (FTB 3522) for Indian Founders (2026): The USD 800 Annual Tax, When It Is Due, Why the First-Year Exemption Has Ended, the Gross-Receipts LLC Fee (FTB 3536), and Foreign LLCs",
    em="a California LLC owes the annual tax every year it exists - profit or no profit.",
    kicker="/ Indian founders with California LLCs, LLCs from other states doing business in California &middot; US incorporation and tax &middot; Updated 2026-12-07",
    lead=("<strong>Every LLC organized in California, or doing business there, must pay California's annual LLC tax of USD 800 each year, using Form FTB 3522 - whether or not it makes a profit. Guides and the form instructions put the payment generally by the 15th day of the fourth month of the LLC's tax year. "
          "The first-year exemption created by AB 85 applied only to LLCs formed or registered from 2021 through 2023 and has ended; an LLC formed now generally pays from its first year, unless it cancels within 12 months using the short-form cancellation. "
          "Separately, an LLC whose California gross receipts pass the threshold also owes a gross-receipts LLC fee, estimated and paid by the 15th day of the sixth month with Form FTB 3536. LLCs formed in Delaware or elsewhere that are doing business in California face the same annual tax. "
          "CA Durgesh Chavda's team decides whether California registration is needed, files FTB 3522 and 3536 on time, and aligns the federal Form 5472 or partnership filings.</strong>"),
    sections=[
        ("/ California LLC tax at a glance", "As stated by the Franchise Tax Board and common guides.",
         table(["Point", "Position"], [
             ["Who pays", "LLCs organized in California or doing business there"],
             ["Annual tax", "USD 800 each year, profit or not"],
             ["Form", "FTB 3522 (LLC tax voucher)"],
             ["When", "Generally by the 15th day of the 4th month of the tax year"],
             ["First-year exemption", "Only for LLCs formed or registered 2021 to 2023 - ended"],
             ["Short-form cancellation", "Cancel within 12 months - no annual tax for the first year"],
             ["LLC fee", "On California gross receipts above the threshold; estimated with FTB 3536 by the 15th day of the 6th month"]])
         + ul("<strong>California or Delaware:</strong> see " + L("ca", "US incorporation in California") + " and " + L("de", "US incorporation in Delaware") + ".",
              "<strong>All state deadlines:</strong> see " + L("annual", "US state annual reports and franchise tax") + ".")),
        ("/ Practical points for Indian founders", "Avoid paying twice or missing the voucher.",
         ul("<strong>Doing business test:</strong> an LLC formed in another state can still owe California tax if it is doing business there - review where sales, staff and property are.",
            "<strong>Every year counts:</strong> the tax is due even in a loss year or a year with no activity, until the LLC is cancelled.",
            "<strong>Closing down:</strong> cancel properly to stop the annual tax - see " + L("close", "closing a US LLC or C corp") + ".",
            "<strong>Federal filings:</strong> single-member foreign-owned LLCs file Form 5472 - see " + L("f5472", "filing Form 5472") + "; multi-member LLCs file partnership returns - see " + L("k1", "US LLC with Indian members") + ".",
            "<strong>Entity choice:</strong> see " + L("dvl", "Delaware C corp vs LLC") + ".")
         + call_box("California LLC compliance", ["Doing-business and registration review",
                                                   "FTB 3522 annual tax payments",
                                                   "FTB 3536 LLC fee estimates",
                                                   "California Form 568 and federal filings",
                                                   "Cancellation when the LLC is no longer needed"],
                    "State, California activity, tax year, receipts.")
         + sources("California Franchise Tax Board - Limited liability company business type page, FTB 3522 and FTB 3536, and the AB 85 first-year exemption report; LegalZoom, Corpnet and UpCounsel guides on California LLC tax; site guides on US state annual reports and California incorporation.")),
    ],
    faqs=[("What is FTB 3522?", "The California Franchise Tax Board voucher used to pay the LLC annual tax of USD 800 that every LLC organized or doing business in California owes each year."),
          ("When is the California LLC annual tax due?", "Generally by the 15th day of the fourth month of the LLC's tax year, as guides and the form instructions describe - check the current FTB instructions for your year."),
          ("Is there still a first-year exemption?", "No. The AB 85 exemption covered LLCs formed or registered from 2021 through 2023 and has ended; a short-form cancellation within 12 months still avoids the first-year tax."),
          ("What is the LLC fee on FTB 3536?", "A separate fee for LLCs with California gross receipts above the threshold, estimated and paid by the 15th day of the sixth month of the tax year."),
          ("Does a Delaware LLC pay California tax?", "Yes, if it is doing business in California - it owes the same annual tax."),
          ("What should I send to start?", "WhatsApp +91 78018 87130 or email info@bharatquantumprospera.com with the LLC's state, California activity and receipts. Or book a call directly.")],
    related=[(P["ca"], "US incorporation in California"),
             (P["annual"], "US state annual reports and franchise tax"),
             (P["f5472"], "Filing Form 5472"),
             (P["close"], "Closing a US LLC or C corp")],
    cta_h="Running an LLC with California activity?", cta_b=C,
    keywords="california limited liability company annual tax ftb 3522, california llc annual tax, ftb 3522, california llc 800 tax due date, california llc first year exemption ended, ftb 3536 llc fee, california llc gross receipts fee, foreign llc doing business in california tax, delaware llc california tax, california llc for indian founder",
    desc="California LLC annual tax (2026): USD 800 every year for LLCs organized or doing business in California, paid with FTB 3522 generally by the 15th day of the 4th month; first-year exemption (2021-2023) ended; gross-receipts LLC fee via FTB 3536 by the 15th day of the 6th month; foreign LLCs too.",
    howto={"name": "How an Indian founder handles California LLC tax", "description": "Assess, pay, estimate, close.", "steps": [
        {"name": "Assess", "text": "Check whether the LLC is organized in or doing business in California."},
        {"name": "Pay", "text": "Pay the annual tax with FTB 3522 by the due date each year."},
        {"name": "Estimate", "text": "If California gross receipts pass the threshold, estimate the LLC fee with FTB 3536."},
        {"name": "Close", "text": "When no longer needed, cancel the LLC properly to stop the annual tax."}]})]

for p in PAGES:
    html = page(slug=p["slug"], title=p["title"], description=p["desc"], keywords=p["keywords"], hero_kicker=p["kicker"],
                hero_title_html=f'{p["title"]}, <em>{p["em"]}</em>', hero_lead=p["lead"], sections=p["sections"], faqs=p["faqs"],
                related=[(h, "Related", t) for h, t in p["related"]], cta_headline=p["cta_h"], cta_body=p["cta_b"], howto=p["howto"])
    write_page(p["slug"], html)
print("Batch ZZZI complete")
