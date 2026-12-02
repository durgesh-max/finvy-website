# -*- coding: utf-8 -*-
"""Batch WT (2 Dec 2026): E-way bill generation blocked and GSTR-1 restricted for GST return non-filers - rule 138E and rule 59(6) of the
CGST Rules. Verified from 2+ sources: rule 138E restricts e-way bill generation where a taxpayer has not filed GSTR-3B for two consecutive
tax periods, or a composition taxpayer has not furnished CMP-08 for two consecutive quarters (GST portal FAQ on unblocking; ClearTax;
CAclubindia; IndiaFilings; Taxscan); the facility is unblocked automatically on the e-way bill portal once the return / statement is filed and
the default falls below two tax periods (GST portal FAQ; IndiaFilings); EWB-05 application to the officer on sufficient cause, as reported
(one source) - attributed; rule 59(6): GSTR-1 / IFF cannot be furnished if GSTR-3B for the preceding tax period has not been furnished, for
monthly and quarterly (QRMP) filers - CBIC rule text; ICMAI; TaxGuru; amended by Notification 35/2021-Central Tax with effect from 1 January
2022 (ICMAI; West Bengal functionality note); saved GSTR-1 records stay saved and can be filed once rule 59(6) is met (Taxmann). No fees, no
late fee amounts."""
import advisory_lib as A
from advisory_lib import ul, table, call_box, sources
from build_lib import page, write_page

A.UPDATED = "Last updated: 2 December 2026."
SLUG = "e-way-bill-blocked-gstr-3b-not-filed-rule-138e-gstr-1-blocked-rule-59-6-cmp-08-how-to-unblock-2026"

P = {
    "bar": "gst-returns-barred-after-three-years-from-due-date-section-39-11-finance-act-2023-gstr-1-gstr-3b-gstr-9-gstn-advisory-2025-what-to-do.html",
    "86a": "itc-blocked-rule-86a-gst-electronic-credit-ledger-blocked-how-to-unblock-2026.html",
    "due": "gst-return-filing-2026-due-dates-gstr-1-gstr-3b-qrmp-cmp-08-gstr-9-process-late-fee.html",
    "ewb": "e-way-bill-expired-extension-goods-detained-section-129-mov-07-penalty-release-2026.html",
    "2fa": "e-way-bill-and-e-invoice-portal-two-factor-authentication-2fa-mandatory-april-2025-otp-nic-gst-shield-sub-users-transporters-2026.html",
}
def L(k, t):
    return f'<a href="{P[k]}">{t}</a>'

C = ("WhatsApp +91 78018 87130 or email info@bharatquantumprospera.com with your GSTIN, the periods for which GSTR-3B or CMP-08 is pending "
     "and what the e-way bill or GST portal shows. Or book a call directly.")
PAGES = [dict(
    slug=SLUG,
    title="E-Way Bill Blocked Because GSTR-3B Is Not Filed (2026): Rule 138E Two-Period Default, CMP-08 for Composition Dealers, GSTR-1 Blocked Under Rule 59(6) and How to Unblock",
    em="two missed GSTR-3B returns and your trucks stop - here is how to get moving again.",
    kicker="/ Traders, manufacturers, composition dealers and transporters &middot; GST compliance &middot; Updated 2026-12-02",
    lead=("<strong>Rule 138E of the CGST Rules blocks e-way bill generation for a taxpayer who has not filed GSTR-3B for two consecutive tax periods, or a composition dealer who has not furnished CMP-08 for two consecutive quarters. "
          "The block lifts automatically on the e-way bill portal once the pending returns are filed and the default falls below two periods. "
          "Separately, rule 59(6) stops GSTR-1 or IFF from being filed until GSTR-3B for the preceding tax period is filed, for monthly and quarterly filers alike. "
          "Both blocks are fixed the same way: file the pending GSTR-3B returns, with late fee and interest, as quickly as possible.</strong>"),
    sections=[
        ("/ The two blocks at a glance", "What triggers them and how they lift.",
         table(["Point", "Position"], [
             ["E-way bill block", "Rule 138E - GSTR-3B not filed for two consecutive tax periods"],
             ["Composition dealers", "CMP-08 not furnished for two consecutive quarters"],
             ["Unblocking", "Automatic once returns are filed and the default falls below two periods"],
             ["Officer route", "Application in EWB-05 on sufficient cause, as reported"],
             ["GSTR-1 block", "Rule 59(6) - GSTR-1 / IFF cannot be filed until GSTR-3B for the preceding period is filed"],
             ["Since", "Current rule 59(6) form from 1 January 2022 (Notification 35/2021-Central Tax)"],
             ["Saved data", "Saved GSTR-1 records stay saved and can be filed once GSTR-3B is filed"]])
         + ul("<strong>Due dates:</strong> see " + L("due", "GST return due dates") + ".",
              "<strong>Very old returns:</strong> returns past three years cannot be filed - see " + L("bar", "the three-year bar") + ".",
              "<strong>Credit ledger blocked too?</strong> See " + L("86a", "rule 86A blocked ITC") + ".")),
        ("/ How to get unblocked fast", "Practical points.",
         ul("<strong>List what is pending:</strong> check which GSTR-3B or CMP-08 periods are unfiled.",
            "<strong>File oldest first:</strong> clear the earliest periods until fewer than two remain unfiled.",
            "<strong>Funds for tax:</strong> arrange cash for tax, late fee and interest before filing.",
            "<strong>Goods in transit:</strong> without an e-way bill goods can be detained - see " + L("ewb", "e-way bill detention") + ".",
            "<strong>Portal login:</strong> keep 2FA working on the e-way bill portal - see " + L("2fa", "e-way bill 2FA") + ".",
            "<strong>Stay current:</strong> set reminders so GSTR-3B never slips two periods again.")
         + call_box("GST return backlog and blocks", ["Pending return review",
                                                      "GSTR-3B and CMP-08 filing",
                                                      "Liability and credit reconciliation",
                                                      "E-way bill unblocking support",
                                                      "Monthly compliance calendar"],
                    "GSTIN, pending periods, portal screenshots.")
         + sources("CGST Rules rules 59(6) and 138E; Notification 35/2021-Central Tax; GST portal FAQs on unblocking of e-way bill generation; ClearTax, CAclubindia, IndiaFilings, Taxscan, Taxmann, TaxGuru, ICMAI.")),
    ],
    faqs=[("Why is my e-way bill generation blocked?", "Under rule 138E, generation is blocked if GSTR-3B has not been filed for two consecutive tax periods, or CMP-08 for two consecutive quarters for composition dealers."),
          ("How do I unblock e-way bill generation?", "File the pending GSTR-3B or CMP-08; the facility is unblocked automatically once the default falls below two tax periods."),
          ("Why can I not file GSTR-1?", "Rule 59(6) bars filing GSTR-1 or IFF until GSTR-3B for the preceding tax period is filed."),
          ("Does rule 59(6) apply to quarterly filers?", "Yes. QRMP filers cannot file GSTR-1 / IFF until GSTR-3B for the preceding tax period is filed."),
          ("Will my saved GSTR-1 data be lost?", "No. Saved records remain and can be filed once GSTR-3B is filed."),
          ("What should I send to start?", "WhatsApp +91 78018 87130 or email info@bharatquantumprospera.com with your GSTIN and pending periods. Or book a call directly.")],
    related=[(P["due"], "GST return due dates"),
             (P["bar"], "GST returns barred after three years"),
             (P["86a"], "Rule 86A blocked ITC"),
             (P["ewb"], "E-way bill detention")],
    cta_h="E-way bill or GSTR-1 blocked?", cta_b=C,
    keywords="e-way bill blocked gstr-3b not filed, rule 138e e-way bill, e-way bill unblock, ewb blocked two returns, cmp-08 not filed e-way bill blocked, gstr-1 blocked rule 59(6), cannot file gstr-1 gstr-3b pending, ewb-05 unblock application, e-way bill generation facility blocked, gst return default block",
    desc="E-way bill blocked 2026: rule 138E blocks generation if GSTR-3B is unfiled for two consecutive periods (CMP-08 two quarters for composition); unblocks automatically once filed; EWB-05 route as reported; rule 59(6) bars GSTR-1 / IFF until preceding GSTR-3B is filed (since 1 January 2022).",
    howto={"name": "How to unblock e-way bills and GSTR-1", "description": "List, file, verify, prevent.", "steps": [
        {"name": "List", "text": "Identify pending GSTR-3B or CMP-08 periods."},
        {"name": "File", "text": "File the oldest pending returns with tax, late fee and interest."},
        {"name": "Verify", "text": "Check the e-way bill portal shows the facility unblocked."},
        {"name": "Prevent", "text": "Set reminders so returns never fall two periods behind."}]})]

for p in PAGES:
    html = page(slug=p["slug"], title=p["title"], description=p["desc"], keywords=p["keywords"], hero_kicker=p["kicker"],
                hero_title_html=f'{p["title"]}, <em>{p["em"]}</em>', hero_lead=p["lead"], sections=p["sections"], faqs=p["faqs"],
                related=[(h, "Related", t) for h, t in p["related"]], cta_headline=p["cta_h"], cta_body=p["cta_b"], howto=p["howto"])
    write_page(p["slug"], html)
print("Batch WT complete")
