# -*- coding: utf-8 -*-
"""Batch ZC2 (9 Dec 2026): difference between FDI and ODI (India, FEMA) and what ODI stands for. FDI = foreign direct investment - a person
resident outside India investing in equity instruments of an unlisted Indian company, or 10% or more of the post-issue paid-up equity
(fully diluted) of a listed Indian company, under the FEMA (Non-debt Instruments) Rules 2019; automatic or government route; reporting by
the Indian company on FIRMS - FC-GPR within 30 days of issue, FC-TRS within 60 days of transfer; FLA by 15 July. ODI = overseas direct
investment - a person resident in India acquiring unlisted foreign equity, or 10% or more of a listed foreign entity, or any stake with
control, under the FEMA (Overseas Investment) Rules 2022, Regulations and RBI Master Direction; once ODI, always ODI; Indian entity
financial commitment up to 400% of net worth (last audited balance sheet), more needs RBI approval; resident individuals within LRS
(USD 250,000 per financial year) and only in an operating entity not engaged in financial services; Form ODI through the AD bank, APR by
31 December, FLA by 15 July. OPI (below 10% listed, no control) is the portfolio counterpart of ODI; FPI the counterpart of FDI.
Priority sweep ac423 (9 Dec): 'difference between fdi and odi' (0.50) and 'what does odi stand for' (0.50) in all 7 markets; site had FDI
and ODI pages but no comparison. User priority: FEMA consultant.
Sourced: RBI - FEM (Overseas Investment) Rules 2022 and Master Direction - Overseas Investment; Income Tax Department copy of the OI Rules
2022; ICSI ODI article and presentation (10% / control test, 400% of net worth, LRS for individuals, operating entity); Taxmann and Razorpay
ODI guides; FEM (Non-debt Instruments) Rules 2019 and the site FDI / FC-GPR / FC-TRS pages (30 / 60 days)."""
import advisory_lib as A
from advisory_lib import ul, table, call_box, sources
from build_lib import page, write_page

A.UPDATED = "Last updated: 9 December 2026."
SLUG = "difference-between-fdi-and-odi-india-2026-what-odi-stands-for-overseas-direct-investment-vs-foreign-direct-investment-fema-rules-limits-filings"

P = {
    "fdi": "fdi-rules-india-2026-automatic-government-route-reporting-draft-foreign-investment-rules.html",
    "odius": "fema-odi-us-entity-indian-founder.html",
    "llp": "odi-by-indian-llp-partnership-firm-overseas-investment-rules-2022-net-worth-400-percent-limit-foreign-subsidiary-restricted-sectors-filings.html",
    "apr": "form-odi-apr-annual-performance-report-india-2026.html",
    "fpi": "fdi-vs-fpi-india-startup-investment.html",
    "fema": "fema-consultant-india-fdi-odi-nri-rbi-filings-compounding-mumbai-delhi-bangalore-pune-hyderabad-chennai-2026.html",
    "fla": "fla-return-foreign-liabilities-assets-rbi-india.html",
}
def L(k, t):
    return f'<a href="{P[k]}">{t}</a>'

C = ("WhatsApp +91 78018 87130 or email info@bharatquantumprospera.com with who is investing (Indian company, LLP, individual or a "
     "foreign investor), the target entity and country, the stake and whether it gives control, and the planned date. Or book a call directly.")
PAGES = [dict(
    slug=SLUG,
    title="Difference Between FDI and ODI (India, 2026): What ODI Stands For, Limits and Filings",
    em="FDI is money coming into India; ODI is Indian money going out to a foreign business.",
    kicker="/ Indian founders, companies, LLPs and foreign investors &middot; FEMA &middot; Updated 2026-12-09",
    lead=("<strong>ODI stands for overseas direct investment: a person resident in India - a company, LLP or individual - investing in a foreign entity's unlisted shares, 10% or more of a listed foreign company, or any stake that gives control, under the FEMA (Overseas Investment) Rules 2022. "
          "FDI, foreign direct investment, is the reverse: a person resident outside India investing in an unlisted Indian company, or 10% or more of a listed Indian company, under the FEMA (Non-debt Instruments) Rules 2019. "
          "The filings differ too: FDI is reported by the Indian company (FC-GPR within 30 days of issuing shares, FC-TRS within 60 days of a transfer), while ODI is reported by the Indian investor through its AD bank, followed by an Annual Performance Report by 31 December. "
          "CA Durgesh Chavda's team advises on both directions - FDI into Indian companies and ODI by Indian founders setting up US, UK and other foreign entities.</strong>"),
    sections=[
        ("/ FDI vs ODI side by side", "Direction, law, limits and reporting.",
         table(["Point", "FDI (foreign direct investment)", "ODI (overseas direct investment)"], [
             ["Direction", "Non-resident invests into India", "Indian resident invests abroad"],
             ["Law", "FEMA (Non-debt Instruments) Rules 2019 - see " + L("fdi", "FDI rules"), "FEMA (Overseas Investment) Rules 2022, Regulations and RBI Master Direction"],
             ["What counts", "Unlisted Indian company, or 10%+ of a listed Indian company", "Unlisted foreign equity, 10%+ of a listed foreign entity, or any stake with control - once ODI, always ODI"],
             ["Portfolio counterpart", "FPI (below 10% listed) - see " + L("fpi", "FDI vs FPI"), "OPI (below 10% listed, no control)"],
             ["Who can invest / limits", "Sector caps; automatic or government route", "Indian entity: financial commitment up to 400% of net worth; individuals: within LRS (USD 250,000 per financial year), operating entities only, not financial services"],
             ["Who reports", "The Indian company receiving funds", "The Indian investor, through its AD bank"],
             ["Key filings", "FC-GPR within 30 days of issue; FC-TRS within 60 days of transfer; " + L("fla", "FLA") + " by 15 July", "Form ODI at investment; " + L("apr", "APR") + " by 31 December; FLA by 15 July"]])
         + ul("<strong>Both at once:</strong> an Indian company owned by foreign investors that sets up a foreign subsidiary has FDI coming in and ODI going out - both sets of filings apply.",
              "<strong>Round-tripping:</strong> structures where Indian money goes out and comes back as FDI need care under the OI Rules - check before you invest.",
              "<strong>LLPs and firms:</strong> see " + L("llp", "ODI by an Indian LLP or partnership") + ".")),
        ("/ Common founder situations", "Which side of FEMA applies.",
         ul("<strong>Indian founder opening a US company:</strong> ODI by the founder or an Indian entity - see " + L("odius", "ODI for a US entity") + ".",
            "<strong>Foreign VC investing in your Indian startup:</strong> FDI - the Indian company files FC-GPR after allotment.",
            "<strong>US parent buying an Indian company's shares from residents:</strong> FDI by transfer - FC-TRS within 60 days.",
            "<strong>Indian company buying a stake in a UK business:</strong> ODI if unlisted or 10%+ or with control; check the 400% limit and sector restrictions.",
            "<strong>Late filings:</strong> both regimes allow late submission fees or compounding - see " + L("fema", "FEMA consultant services") + ".")
         + call_box("FDI or ODI for your transaction", ["Which regime applies and who files", "Route, sector caps and pricing rules for FDI", "400% net worth or LRS limits for ODI", "Form ODI, FC-GPR, FC-TRS, APR and FLA timeline", "Late filings and compounding"],
                    "Investor and target details, shareholding before and after, valuation report if any, bank details and board resolutions.")
         + sources("RBI - Foreign Exchange Management (Overseas Investment) Rules 2022 and Master Direction - Overseas Investment (ODI definition, 10% / control test, once ODI always ODI, financial commitment up to 400% of net worth, Form ODI, APR); Income Tax Department copy of the OI Rules 2022; ICSI - ODI article and presentation (LRS for resident individuals, operating entity, LLP 400% limit); Taxmann and Razorpay ODI guides; Foreign Exchange Management (Non-debt Instruments) Rules 2019 (FDI definition, 10% of listed equity); RBI FIRMS reporting - FC-GPR within 30 days of issue, FC-TRS within 60 days of transfer, FLA by 15 July.")),
    ],
    faqs=[
        ("What does ODI stand for?", "Overseas direct investment - investment by a person resident in India in a foreign entity's unlisted shares, 10% or more of a listed foreign entity, or any stake with control, under the FEMA (Overseas Investment) Rules 2022."),
        ("What is the difference between FDI and ODI?", "FDI is investment by a non-resident into an Indian company; ODI is investment by an Indian resident into a foreign entity. Different rules, limits and filings apply to each."),
        ("Who files FDI and ODI reports?", "For FDI the Indian company files FC-GPR or FC-TRS on the RBI FIRMS portal; for ODI the Indian investor reports through its AD bank and files an APR every year."),
        ("How much can an Indian company invest abroad under ODI?", "Its total financial commitment is ordinarily capped at 400% of net worth as per the last audited balance sheet; more needs RBI approval."),
        ("Can an individual make ODI?", "Yes, within the LRS limit of USD 250,000 per financial year, and only in an operating foreign entity that is not engaged in financial services."),
        ("How do I start?", C),
    ],
    related=[(P["odius"], "ODI for a US entity"), (P["fdi"], "FDI rules in India"), (P["apr"], "ODI APR filing"), (P["fema"], "FEMA consultant services")],
    cta_h="Get the FEMA side right before you invest",
    cta_b="CA Durgesh Chavda's team handles FDI and ODI structuring and RBI filings for founders, companies and foreign investors.",
    keywords="difference between fdi and odi, fdi vs odi, what does odi stand for, odi full form, overseas direct investment, foreign direct investment india, odi rules 2022, odi 400 percent net worth, odi lrs 250000, fema consultant, ca durgesh chavda",
    desc="Difference between FDI and ODI: FDI is a non-resident investing into an Indian company; ODI (overseas direct investment) is an Indian resident investing abroad. Rules, 10% test, 400% net worth and LRS limits, FC-GPR / FC-TRS vs Form ODI and APR (2026).",
    howto={"name": "How to tell whether FDI or ODI applies", "description": "Direction, stake and filings.", "steps": [
        {"name": "Check the direction", "text": "Money from a non-resident into an Indian company is FDI; money from an Indian resident into a foreign entity is ODI."},
        {"name": "Check the stake", "text": "Unlisted shares, 10% or more of a listed company, or control make it direct investment rather than portfolio."},
        {"name": "Check the limits", "text": "Sector caps and routes for FDI; 400% of net worth or the LRS limit for ODI."},
        {"name": "File on time", "text": "FC-GPR within 30 days or FC-TRS within 60 days for FDI; Form ODI and the yearly APR for ODI."}]},
)]

for p in PAGES:
    html = page(slug=p["slug"], title=p["title"], description=p["desc"], keywords=p["keywords"], hero_kicker=p["kicker"],
                hero_title_html=f'{p["title"]}, <em>{p["em"]}</em>', hero_lead=p["lead"], sections=p["sections"], faqs=p["faqs"],
                related=[(h, "Related", t) for h, t in p["related"]], cta_headline=p["cta_h"], cta_body=p["cta_b"], howto=p["howto"])
    write_page(p["slug"], html)
print("Batch ZC2 complete")
