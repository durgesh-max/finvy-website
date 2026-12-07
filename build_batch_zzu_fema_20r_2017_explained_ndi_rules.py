# -*- coding: utf-8 -*-
"""Batch ZZU (7 Dec 2026): FEMA 20(R)/2017-RB explained - what it was, what replaced it in October 2019, and how to read old references today -
priority sweep ac389 (7 Dec) found 'fema 20(r)/2017-rb dated november 7 2017' in all 7 markets (coverage 0.38); site covers current FDI rules but has
no explainer for the old regulation that older agreements, valuation reports and RBI letters still cite (user priority: FEMA consultant).
Verified / sourced: RBI notified the Foreign Exchange Management (Transfer or Issue of Security by a Person Resident Outside India) Regulations, 2017
as FEMA 20(R)/2017-RB on 7 November 2017, replacing FEMA 20/2000-RB and FEMA 24/2000-RB; amended in 2018 and up to March 2019 (RBI notifications;
UNCTAD Investment Laws Navigator); on 17 October 2019 the framework was split - the Central Government's Foreign Exchange Management (Non-debt
Instruments) Rules, 2019 superseded FEMA 20(R) for non-debt instruments, RBI issued the Foreign Exchange Management (Mode of Payment and Reporting of
Non-Debt Instruments) Regulations, 2019 (FEMA 395/2019-RB) and the Foreign Exchange Management (Debt Instruments) Regulations, 2019 (FEMA 396/2019-RB)
(RBI notification list; RBI Debt Instruments Regulations page; legal commentary). Current reporting deadlines (allotment 60 days, FC-GPR 30 days,
FC-TRS 60 days, FLA 15 July) per site FDI rules page; 2026 changes per that page. No fees."""
import advisory_lib as A
from advisory_lib import ul, table, call_box, sources
from build_lib import page, write_page

A.UPDATED = "Last updated: 7 December 2026."
SLUG = "fema-20r-2017-rb-explained-transfer-or-issue-of-security-regulations-7-november-2017-replaced-by-ndi-rules-2019-fema-395-396-what-applies-now"

P = {
    "fdi": "fdi-rules-india-2026-automatic-government-route-reporting-draft-foreign-investment-rules.html",
    "consult": "fema-consultant-india-fdi-odi-nri-rbi-filings-compounding-mumbai-delhi-bangalore-pune-hyderabad-chennai-2026.html",
    "dbg": "doing-business-in-india-2026-guide-for-foreign-companies-entity-tax-fdi-compliance-repatriation.html",
    "valuer": "registered-valuer-india-ibbi-section-247-when-required-asset-classes-eligibility-rvo-vs-merchant-banker-rule-11ua-fema-2026.html",
    "gift": "direct-listing-gift-ifsc-indian-company-equity-instruments-amendment-november-2026.html",
    "nri": "rbi-guidelines-for-nri-2026-kyc-updation-nre-nro-fcnr-accounts-property-home-loans-repatriation-returning-to-india-fema.html",
}
def L(k, t):
    return f'<a href="{P[k]}">{t}</a>'

C = ("WhatsApp +91 78018 87130 or email info@bharatquantumprospera.com with the document that cites FEMA 20(R) (agreement, valuation report, RBI "
     "letter or board resolution), the date of the investment or transfer, and the filings made at the time. Or book a call directly.")
PAGES = [dict(
    slug=SLUG,
    title="FEMA 20(R)/2017-RB Explained (2026): The Transfer or Issue of Security Regulations of 7 November 2017, What Replaced Them in October 2019 (NDI Rules, FEMA 395 and 396), and What Applies Now",
    em="older documents still cite FEMA 20(R) - the transaction date decides which rules govern it.",
    kicker="/ Foreign investors, Indian companies with foreign shareholders, NRIs, lawyers and valuers reading older documents &middot; FEMA &middot; Updated 2026-12-07",
    lead=("<strong>FEMA 20(R)/2017-RB is the Reserve Bank of India notification of 7 November 2017 - the Foreign Exchange Management (Transfer or Issue of Security by a Person Resident Outside India) Regulations, 2017 - which governed foreign investment in Indian companies, LLPs and other entities after replacing FEMA 20/2000-RB and FEMA 24/2000-RB. "
          "On 17 October 2019 the framework was split: the Central Government's Foreign Exchange Management (Non-debt Instruments) Rules, 2019 took over equity and other non-debt instruments, the RBI's Mode of Payment and Reporting of Non-Debt Instruments Regulations (FEMA 395/2019-RB) took over payment and reporting, and the Debt Instruments Regulations (FEMA 396/2019-RB) took over debt. "
          "So a transaction completed before 17 October 2019 is judged under FEMA 20(R) as amended at the time, while anything later follows the 2019 rules and their amendments. "
          "CA Durgesh Chavda's team reviews older FEMA filings, regularises past gaps and handles current FDI reporting.</strong>"),
    sections=[
        ("/ From FEMA 20(R) to the 2019 framework", "Timeline from RBI notifications.",
         table(["Date", "Instrument", "Effect"], [
             ["2000", "FEMA 20/2000-RB and FEMA 24/2000-RB", "Original foreign investment regulations"],
             ["7 November 2017", "FEMA 20(R)/2017-RB", "Consolidated Transfer or Issue of Security Regulations"],
             ["2018 to March 2019", "Amendments to FEMA 20(R)", "Changes to the 2017 regulations"],
             ["17 October 2019", "Non-debt Instruments Rules, 2019 (Central Government)", "Govern equity and other non-debt instruments"],
             ["17 October 2019", "FEMA 395/2019-RB", "Mode of payment and reporting of non-debt instruments"],
             ["17 October 2019", "FEMA 396/2019-RB", "Debt instruments"]])
         + ul("<strong>Current FDI rules, routes and deadlines:</strong> see " + L("fdi", "FDI rules in India") + ".",
              "<strong>Running an Indian subsidiary:</strong> see the " + L("dbg", "doing business in India guide") + ".",
              "<strong>Recent amendments:</strong> see " + L("gift", "the November 2026 equity instruments amendment") + ".")),
        ("/ Reading old references today", "Practical points.",
         ul("<strong>Date of the transaction decides:</strong> a share issue or transfer before 17 October 2019 is tested against FEMA 20(R) as it stood then.",
            "<strong>Old agreements and reports:</strong> references to FEMA 20(R) in shareholder agreements or valuation reports usually need updating for new transactions - see " + L("valuer", "registered valuers and FEMA valuation") + ".",
            "<strong>Current filings:</strong> allotment within 60 days, FC-GPR within 30 days, FC-TRS within 60 days and the FLA return by 15 July - details on the " + L("fdi", "FDI rules page") + ".",
            "<strong>Past delays:</strong> missed filings can often be regularised by late submission fee or compounding - see " + L("consult", "FEMA consultant") + ".",
            "<strong>NRIs:</strong> for accounts, property and repatriation see " + L("nri", "RBI guidelines for NRIs") + ".")
         + call_box("FEMA review and regularisation", ["Review of pre-2019 FDI transactions",
                                                        "Updating agreements and valuation references",
                                                        "FC-GPR, FC-TRS and FLA filings",
                                                        "Late submission and compounding",
                                                        "Current NDI Rules compliance"],
                    "Document, transaction date, filings made.")
         + sources("RBI - FEMA 20(R)/2017-RB (7 November 2017) and amendments; RBI - notification list including FEMA 395/2019-RB and FEMA 396/2019-RB (17 October 2019); Foreign Exchange Management (Non-debt Instruments) Rules, 2019; UNCTAD Investment Laws Navigator; site guide on FDI rules in India.")),
    ],
    faqs=[("What is FEMA 20(R)/2017-RB?", "The RBI's Foreign Exchange Management (Transfer or Issue of Security by a Person Resident Outside India) Regulations, 2017, notified on 7 November 2017, which governed foreign investment in Indian entities."),
          ("Is FEMA 20(R) still in force?", "No, for new transactions. From 17 October 2019 the Non-debt Instruments Rules, 2019, FEMA 395/2019-RB and FEMA 396/2019-RB replaced it."),
          ("Which rules apply to a share transfer made in 2018?", "FEMA 20(R) as amended at the time of the transfer, because the transaction pre-dates 17 October 2019."),
          ("What is FEMA 395?", "The RBI's Foreign Exchange Management (Mode of Payment and Reporting of Non-Debt Instruments) Regulations, 2019, which deal with payment and reporting."),
          ("Can old FEMA reporting gaps be fixed?", "Often yes, through late submission or compounding, depending on the contravention."),
          ("What should I send to start?", "WhatsApp +91 78018 87130 or email info@bharatquantumprospera.com with the document and the transaction date. Or book a call directly.")],
    related=[(P["fdi"], "FDI rules in India"),
             (P["consult"], "FEMA consultant"),
             (P["dbg"], "Doing business in India guide"),
             (P["valuer"], "Registered valuers and FEMA valuation")],
    cta_h="Dealing with an old FEMA 20(R) reference?", cta_b=C,
    keywords="fema 20(r)/2017-rb, fema 20r 2017 dated november 7 2017, transfer or issue of security by a person resident outside india regulations 2017, fema 20r replaced by ndi rules, non-debt instruments rules 2019, fema 395 2019, fema 396 debt instruments regulations, fema 20 vs ndi rules, old fdi regulations india, fema 20r amendment",
    desc="FEMA 20(R)/2017-RB explained (2026): the RBI Transfer or Issue of Security Regulations of 7 November 2017, replaced on 17 October 2019 by the Non-debt Instruments Rules, FEMA 395 (payment and reporting) and FEMA 396 (debt); which rules apply to older transactions, and current filings.",
    howto={"name": "How to handle an old FEMA 20(R) reference", "description": "Date, test, update, regularise.", "steps": [
        {"name": "Date", "text": "Find the date of the investment or transfer."},
        {"name": "Test", "text": "Apply FEMA 20(R) for pre-17 October 2019 transactions and the 2019 rules after that."},
        {"name": "Update", "text": "Update agreements and valuation references for any new transaction."},
        {"name": "Regularise", "text": "Fix past reporting gaps by late submission or compounding."}]})]

for p in PAGES:
    html = page(slug=p["slug"], title=p["title"], description=p["desc"], keywords=p["keywords"], hero_kicker=p["kicker"],
                hero_title_html=f'{p["title"]}, <em>{p["em"]}</em>', hero_lead=p["lead"], sections=p["sections"], faqs=p["faqs"],
                related=[(h, "Related", t) for h, t in p["related"]], cta_headline=p["cta_h"], cta_body=p["cta_b"], howto=p["howto"])
    write_page(p["slug"], html)
print("Batch ZZU complete")
