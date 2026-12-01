# -*- coding: utf-8 -*-
"""Batch UZ (1 Dec 2026): Crypto holdings now reportable - CBDT Income-tax (Amendment) Rules 2026 extending FATCA / CRS reporting to
crypto-assets, CBDCs and e-money (CARF). Verified from 2+ sources: Notification No. 19/2026 (G.S.R. 158(E)) dated 5 March 2026 under sections
295 and 285BA of the 1961 Act amends rules 114F, 114G and 114H; in force from 1 January 2026 (Income Tax Department notification PDF; SCC
Online; taxmann; Business Standard 6 March 2026); extends reporting to relevant crypto-assets, central bank digital currencies and specified
electronic money products; rule 114F(5A) defines relevant crypto-asset; rule 114G(6A) - gross proceeds need not be reported under CRS where
reported under CARF (SCC Online; taxmann; Mondaq / indialaw); information exchange on crypto transactions limited to tax administration
purposes (as summarised). Domestic reporting / first exchange dates (5paisa) NOT asserted. Draft Income-tax Rules 2026 to replace 114F-114H
noted by sources - framework may be renumbered. VDA tax rules per site crypto page. No fees; no amounts."""
import advisory_lib as A
from advisory_lib import ul, table, call_box, sources
from build_lib import page, write_page

A.UPDATED = "Last updated: 1 December 2026."
SLUG = "crypto-holdings-reported-to-income-tax-carf-crs-notification-19-2026-rules-114f-114g-114h-cbdc-e-money-from-1-january-2026"

P = {
    "vda": "crypto-vda-tax-india-2026-complete.html",
    "fo": "tax-on-crypto-futures-perpetuals-trading-india-30-percent-vda-or-speculative-business-income-1-percent-tds-usdt-inr-settled-2026.html",
    "fa": "do-i-need-to-report-foreign-assets-itr-schedule-fa-who-must-file-penalty-2026.html",
    "bca": "best-ca-crypto-vda-tax-india-2026.html",
    "ais": "form-26as-vs-ais-vs-tis-india-2026.html",
    "web3": "best-ca-web3-crypto-startup-india-2026.html",
}
def L(k, t):
    return f'<a href="{P[k]}">{t}</a>'

C = ("WhatsApp +91 78018 87130 or email info@bharatquantumprospera.com with your exchange and wallet statements (Indian and foreign), past "
     "returns and any notice received. Or book a call directly.")
PAGES = [dict(
    slug=SLUG,
    title="Your Crypto Is Now Reportable: CBDT Notification 19/2026 Extends FATCA / CRS to Crypto-Assets, CBDCs and E-Money (CARF) from 1 January 2026 - Rules 114F, 114G, 114H",
    em="exchanges and wallets will report - clean up past crypto returns now.",
    kicker="/ Crypto investors and traders, NRIs with foreign exchange accounts, crypto businesses &middot; Income tax &middot; Updated 2026-12-01",
    lead=("<strong>The CBDT's Income-tax (Amendment) Rules, 2026 - Notification No. 19/2026 dated 5 March 2026 - amended rules 114F, 114G and 114H to extend India's FATCA / CRS reporting to crypto-assets, central bank digital currencies and specified e-money products, in force from 1 January 2026. "
          "This aligns India with the international Crypto-Asset Reporting Framework (CARF), so information on crypto accounts and transactions can flow to the tax department, including from abroad. "
          "If your crypto gains or foreign holdings are missing from past returns, now is the time to correct them.</strong>"),
    sections=[
        ("/ The change at a glance", "What the notification does (as reported).",
         table(["Point", "Position"], [
             ["Notification", "No. 19/2026, G.S.R. 158(E), 5 March 2026"],
             ["Rules amended", "114F, 114G and 114H of the Income-tax Rules, 1962"],
             ["In force from", "1 January 2026"],
             ["New scope", "Relevant crypto-assets, CBDCs and specified electronic money products"],
             ["Definition", "Rule 114F(5A) defines relevant crypto-asset"],
             ["No double reporting", "Rule 114G(6A) - proceeds reported under CARF need not be reported again under CRS"]])
         + ul("<strong>New rules later:</strong> sources note the Income-tax Rules 2026 framework may renumber these provisions - the reporting obligation continues.",
              "<strong>Tax rates are separate:</strong> reporting rules do not change how crypto is taxed - see " + L("vda", "crypto (VDA) tax") + ".",
              "<strong>Derivatives:</strong> crypto futures follow their own rules - see " + L("fo", "crypto futures tax") + ".")),
        ("/ What crypto holders should do", "Practical points.",
         ul("<strong>Gather records:</strong> statements from every Indian and foreign exchange and wallet.",
            "<strong>Check past returns:</strong> make sure gains, losses and TDS were reported correctly.",
            "<strong>Foreign holdings:</strong> report in Schedule FA where required - see " + L("fa", "Schedule FA") + ".",
            "<strong>Expect matching:</strong> reported information can be compared with your return - keep AIS and records aligned - see " + L("ais", "26AS vs AIS") + ".",
            "<strong>Crypto businesses:</strong> exchanges and service providers face new reporting duties - see " + L("web3", "web3 advisory") + ".",
            "<strong>Need help:</strong> see " + L("bca", "crypto tax support") + ".")
         + call_box("crypto reporting and tax", ["Crypto gains and loss computation",
                                                 "Past return review and updated returns",
                                                 "Schedule FA for foreign holdings",
                                                 "Notice replies on crypto income",
                                                 "Exchange reporting compliance"],
                    "Exchange and wallet statements, past returns, notices.")
         + sources("CBDT Notification No. 19/2026 (G.S.R. 158(E)) dated 5 March 2026 - Income-tax (Amendment) Rules, 2026 amending rules 114F, 114G and 114H (Income Tax Department notification PDF); SCC Online; taxmann; Business Standard (6 March 2026); Mondaq / indialaw; KPMG on the draft rules.")),
    ],
    faqs=[("Will my crypto holdings be reported to the income tax department?", "Yes. From 1 January 2026, FATCA / CRS reporting covers crypto-assets, CBDCs and specified e-money under Notification 19/2026."),
          ("Which rules were amended for crypto reporting?", "Rules 114F, 114G and 114H of the Income-tax Rules, 1962, through Notification No. 19/2026 dated 5 March 2026."),
          ("What is CARF?", "The Crypto-Asset Reporting Framework - an international standard for exchanging crypto account information between tax authorities."),
          ("Does this change how crypto is taxed?", "No. It changes reporting; the tax rules for virtual digital assets stay the same."),
          ("I did not report crypto gains earlier. What now?", "Review past returns and consider an updated return where eligible, with professional help."),
          ("What should I send to start?", "WhatsApp +91 78018 87130 or email info@bharatquantumprospera.com with exchange and wallet statements. Or book a call directly.")],
    related=[(P["vda"], "Crypto (VDA) tax in India"),
             (P["fa"], "Schedule FA for foreign assets"),
             (P["fo"], "Crypto futures tax"),
             (P["bca"], "Crypto tax support")],
    cta_h="Holding crypto in India or abroad?", cta_b=C,
    keywords="crypto reporting income tax india, carf india 2026, crypto asset reporting framework india, notification 19/2026, rules 114f 114g 114h amendment, cbdc reporting crs, crypto exchange reporting tax department, foreign crypto exchange india tax, crypto holdings reported ais, income-tax amendment rules 2026 crypto",
    desc="Crypto holdings now reportable: CBDT Notification 19/2026 (5 March 2026) amended rules 114F, 114G, 114H to extend FATCA / CRS reporting to crypto-assets, CBDCs and e-money from 1 January 2026, aligning India with CARF; review past crypto returns and foreign holdings.",
    howto={"name": "How to prepare for crypto reporting", "description": "Gather, review, correct, monitor.", "steps": [
        {"name": "Gather", "text": "Statements from all exchanges and wallets."},
        {"name": "Review", "text": "Check gains, losses and TDS in past returns."},
        {"name": "Correct", "text": "File updated returns or Schedule FA where needed."},
        {"name": "Monitor", "text": "Keep AIS, records and returns aligned."}]})]

for p in PAGES:
    html = page(slug=p["slug"], title=p["title"], description=p["desc"], keywords=p["keywords"], hero_kicker=p["kicker"],
                hero_title_html=f'{p["title"]}, <em>{p["em"]}</em>', hero_lead=p["lead"], sections=p["sections"], faqs=p["faqs"],
                related=[(h, "Related", t) for h, t in p["related"]], cta_headline=p["cta_h"], cta_body=p["cta_b"], howto=p["howto"])
    write_page(p["slug"], html)
print("Batch UZ complete")
