# -*- coding: utf-8 -*-
"""Batch XW (5 Dec 2026): transfer pricing tolerance range for AY 2026-27 - CBDT Notification 153/2026 (S.O. 6385(E)) dated 25 November 2026,
issued as the Income-tax (Removal of Difficulties) Order 2026 under section 535 of the Income-tax Act 2025. Verified from 2+ sources: TaxGuru;
Taxscan; Jurishour; SAG Infotech; A2Z Taxcorp; CAclubindia: tolerance range 1% for wholesale trading and 3% for all other cases, for
international transactions and specified domestic transactions for the tax year ending 31 March 2026 (AY 2026-27); notification defines
wholesale trading with conditions (exact definition NOT stated - attributed); tolerance is not a standard deduction from an adjustment
(TaxGuru commentary) - attributed; TP return due date 30 November 2026 not extended (one source) - NOT stated. No fees."""
import advisory_lib as A
from advisory_lib import ul, table, call_box, sources
from build_lib import page, write_page

A.UPDATED = "Last updated: 5 December 2026."
SLUG = "transfer-pricing-tolerance-range-ay-2026-27-1-percent-wholesale-trading-3-percent-others-cbdt-notification-153-2026-removal-of-difficulties"

P = {
    "3ceb": "form-3ceb-tp-audit-india-2026-30-november-checklist.html",
    "mgmt": "management-fees-paid-by-indian-subsidiary-to-foreign-parent-tds-section-393-fts-make-available-dtaa-transfer-pricing-benefit-test-gst-reverse-charge-2026.html",
    "gcc": "gcc-global-capability-centre-india-setup-us-company-safe-harbour-2026.html",
    "dbi": "doing-business-in-india-2026-guide-for-foreign-companies-entity-tax-fdi-compliance-repatriation.html",
}
def L(k, t):
    return f'<a href="{P[k]}">{t}</a>'

C = ("WhatsApp +91 78018 87130 or email info@bharatquantumprospera.com with your related-party transactions, the method used, your margins "
     "against comparables and any TP notice. Or book a call directly.")
PAGES = [dict(
    slug=SLUG,
    title="Transfer Pricing Tolerance Range for AY 2026-27: 1% for Wholesale Trading, 3% for Others - CBDT Notification 153/2026",
    em="the variation band that decides whether a small gap triggers an adjustment.",
    kicker="/ Indian subsidiaries of foreign groups, GCCs, distributors, companies with related-party deals &middot; Transfer pricing &middot; Updated 2026-12-05",
    lead=("<strong>CBDT Notification 153/2026 dated 25 November 2026, issued as the Income-tax (Removal of Difficulties) Order 2026 under the Income-tax Act 2025, sets the transfer pricing tolerance range for AY 2026-27 (the tax year ending 31 March 2026). "
          "It is 1% for wholesale trading and 3% for all other cases, covering international transactions and specified domestic transactions. "
          "If the actual price is within the band of the arm's length price worked out from comparables, the transaction price is generally accepted; outside it, an adjustment can follow. "
          "Commentary stresses the band is not a standard deduction from an adjustment, and wholesale trading has its own conditions in the notification.</strong>"),
    sections=[
        ("/ The tolerance range at a glance", "What the notification sets.",
         table(["Point", "Position"], [
             ["Notification", "153/2026, 25 November 2026 - Income-tax (Removal of Difficulties) Order 2026"],
             ["Year", "AY 2026-27 - tax year ending 31 March 2026"],
             ["Wholesale trading", "1%, subject to the conditions in the notification"],
             ["All other cases", "3%"],
             ["Covers", "International transactions and specified domestic transactions"],
             ["Effect", "Price within the band of the arm's length price is generally accepted"],
             ["Caution", "Not a standard deduction from an adjustment, as commentary notes"]])
         + ul("<strong>TP audit report:</strong> see " + L("3ceb", "Form 3CEB checklist") + ".",
              "<strong>Group charges:</strong> see " + L("mgmt", "management fees to a foreign parent") + ".",
              "<strong>Captive centres:</strong> see " + L("gcc", "GCC setup and safe harbour") + ".")),
        ("/ What groups should do", "Practical points.",
         ul("<strong>Check where you land:</strong> compare actual margins with the comparable range before any assessment.",
            "<strong>Wholesale trading:</strong> confirm you meet the notification's conditions before relying on the 1% band.",
            "<strong>Keep documentation current:</strong> benchmarking, functional analysis and segmentation support the result.",
            "<strong>Plan year-end adjustments:</strong> true-ups before books close reduce later disputes.",
            "<strong>Respond to notices quickly:</strong> TP queries move fast once referred.",
            "<strong>Foreign subsidiaries:</strong> see the " + L("dbi", "doing business in India guide") + ".")
         + call_box("transfer pricing", ["Benchmarking and margin review",
                                         "Form 3CEB and TP documentation",
                                         "Year-end true-up planning",
                                         "TP notice and assessment support",
                                         "Safe harbour and APA options"],
                    "Transactions, method, margins, notices.")
         + sources("Income-tax Act 2025 section 535; CBDT Notification 153/2026 (S.O. 6385(E), 25 November 2026), Income-tax (Removal of Difficulties) Order 2026; TaxGuru, Taxscan, Jurishour, SAG Infotech, A2Z Taxcorp, CAclubindia.")),
    ],
    faqs=[("What is the transfer pricing tolerance range for AY 2026-27?", "1% for wholesale trading and 3% for all other cases, under CBDT Notification 153/2026 dated 25 November 2026."),
          ("Which year does it apply to?", "AY 2026-27 - the tax year ending 31 March 2026."),
          ("Which transactions are covered?", "International transactions and specified domestic transactions."),
          ("Who gets the 1% band?", "Wholesale trading that meets the conditions in the notification."),
          ("Is the band deducted from any adjustment?", "No - commentary notes it is not a standard deduction; it decides whether the transaction price is accepted."),
          ("What should I send to start?", "WhatsApp +91 78018 87130 or email info@bharatquantumprospera.com with your related-party transactions and margins. Or book a call directly.")],
    related=[(P["3ceb"], "Form 3CEB checklist"),
             (P["mgmt"], "Management fees to a foreign parent"),
             (P["gcc"], "GCC setup and safe harbour"),
             (P["dbi"], "Doing business in India guide")],
    cta_h="Related-party deals with a foreign group company?", cta_b=C,
    keywords="transfer pricing tolerance range ay 2026-27, cbdt notification 153/2026, tolerance range 1% wholesale 3%, removal of difficulties order 2026 transfer pricing, arm's length price tolerance india 2026, specified domestic transaction tolerance, transfer pricing india 2026, wholesale trading tolerance 1 percent, tp variation range india, income-tax act 2025 section 535",
    desc="Transfer pricing tolerance range for AY 2026-27: CBDT Notification 153/2026 (25 November 2026, Removal of Difficulties Order under the Income-tax Act 2025) sets 1% for wholesale trading and 3% for others, for international and specified domestic transactions in the tax year ending 31 March 2026.",
    howto={"name": "How to use the tolerance range", "description": "Compute, compare, document, respond.", "steps": [
        {"name": "Compute", "text": "Work out the arm's length price from comparables."},
        {"name": "Compare", "text": "Check if the actual price is within 1% or 3% as applicable."},
        {"name": "Document", "text": "Keep benchmarking and wholesale trading conditions on file."},
        {"name": "Respond", "text": "Use the analysis in any TP query or assessment."}]})]

for p in PAGES:
    html = page(slug=p["slug"], title=p["title"], description=p["desc"], keywords=p["keywords"], hero_kicker=p["kicker"],
                hero_title_html=f'{p["title"]}, <em>{p["em"]}</em>', hero_lead=p["lead"], sections=p["sections"], faqs=p["faqs"],
                related=[(h, "Related", t) for h, t in p["related"]], cta_headline=p["cta_h"], cta_body=p["cta_b"], howto=p["howto"])
    write_page(p["slug"], html)
print("Batch XW complete")
