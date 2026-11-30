# -*- coding: utf-8 -*-
"""Batch SV (1 Dec 2026): GST notices and litigation hub - a stage-by-stage map linking the site's GST notice / dispute pages. Facts
repeated only from the site's own verified pages: section 74A for FY 2024-25 onwards (notice within 42 months, order within 12 months,
no penalty in ordinary cases if tax and interest paid within 60 days - builder st, from CBIC statute text); section 128A waiver for FY
2017-18 to 2019-20 - window closed, SPL-07 rejections appealable (builder su); GSTAT - launched 24 September 2025, three months to appeal
for orders from 1 April 2026, further 10% pre-deposit (builder ss); interest under section 50 (page slug: 18%). Other pages described
generally without new figures. No fees; no new facts."""
import advisory_lib as A
from advisory_lib import ul, table, call_box, sources
from build_lib import page, write_page

A.UPDATED = "Last updated: 1 December 2026."
SLUG = "gst-notices-and-litigation-hub-india-2026-drc-01c-asmt-10-audit-summons-74a-drc-07-128a-appeal-apl-01-gstat-stage-by-stage-guide"

P = {
    "resp": "gst-notice-response-india-asmt-drc-gstr.html",
    "drc01c": "gst-drc-01c-drc-01b-notice-reply-itc-mismatch-gstr-2b-3b-liability-mismatch-gstr-1-3b-rule-88c-88d-2026.html",
    "upi": "gst-notice-for-upi-transactions-small-traders-bank-receipts-registration-threshold-exempt-goods-how-to-reply-2026.html",
    "audit": "gst-audit-by-department-section-65-adt-01-notice-documents-timeline-adt-02-findings-2026.html",
    "summons": "gst-summons-section-70-inspection-search-section-67-drc-07-gstr-3a-what-to-do-2026.html",
    "74a": "gst-section-74a-show-cause-notice-fy-2024-25-onwards-42-months-order-12-months-penalty-10-percent-fraud-15-25-50-percent-pay-within-60-days.html",
    "int": "gst-interest-on-late-payment-section-50-18-percent-net-cash-liability-wrong-itc-rule-88b-2026.html",
    "drc07": "gst-demand-order-drc-07-what-to-do-time-barred-unsigned-order-rectification-section-161-payment-drc-03a-appeal-2026.html",
    "refund": "gst-refund-rejected-what-to-do-rfd-08-show-cause-notice-reply-rfd-09-rule-92-3-rfd-06-rejection-order-pmt-03-recredit-appeal-2026.html",
    "128a": "gst-section-128a-waiver-scheme-2026-status-spl-07-rejection-appeal-high-court-rulings-interest-penalty-fy-2017-18-to-2019-20.html",
    "apl01": "gst-appeal-apl-01-section-107-time-limit-pre-deposit-format-appellate-authority-2026.html",
    "gstat": "gst-appellate-tribunal-gstat-2026-appeal-time-limit-three-months-30-june-2026-backlog-pre-deposit-10-percent-benches-e-courts-portal.html",
    "aar": "gst-advance-ruling-aar-how-to-apply-ara-01-questions-section-97-90-days-binding-appeal-aaar-2026.html",
    "vd": "discovered-gstr-9-shortfall-voluntary-disclosure-urgent-india.html",
    "tool": "income-tax-gst-notice-reply-draft-letter-generator-free-tool-format-word.html",
}
def L(k, t):
    return f'<a href="{P[k]}">{t}</a>'

C = ("WhatsApp +91 78018 87130 or email info@bharatquantumprospera.com with the notice, order or intimation you received, the tax period, "
     "your returns for that period, and any reply already filed. Or book a call directly.")
PAGES = [dict(
    slug=SLUG,
    title="GST Notices and Litigation in India (2026): A Stage-by-Stage Hub - DRC-01C, ASMT-10, Audit, Summons, 74A, DRC-07, 128A, APL-01 and GSTAT",
    em="find your stage, then the right next step.",
    kicker="/ Businesses facing GST notices, demands and appeals &middot; GST litigation &middot; Updated 2026-12-01",
    lead=("<strong>A GST dispute usually moves in stages: a mismatch intimation or scrutiny notice, sometimes an audit, summons or search, then a show cause notice, a demand order, a first appeal and - now that it is functioning - the GST Appellate Tribunal. "
          "From FY 2024-25 demands run under section 74A, where paying tax and interest within 60 days of the notice removes penalty in ordinary cases. "
          "This hub maps each stage to a detailed guide so you can act within the time limits.</strong>"),
    sections=[
        ("/ Stage map", "Where are you in the process?",
         table(["Stage", "What you have received", "Guide"], [
             ["1. Mismatch or scrutiny", "DRC-01B / DRC-01C intimation, ASMT-10 or other notice", L("drc01c", "DRC-01B / 01C replies") + " &middot; " + L("resp", "Notice response")],
             ["1a. Small traders", "Notice based on UPI or bank receipts", L("upi", "UPI transaction notices")],
             ["2. Audit or investigation", "ADT-01 audit notice; summons, inspection or search", L("audit", "Department audit") + " &middot; " + L("summons", "Summons and search")],
             ["3. Show cause notice", "Demand notice - FY 2024-25 onwards under section 74A", L("74a", "Section 74A notices")],
             ["3a. Interest", "Interest demand on late payment", L("int", "Interest under section 50")],
             ["4. Demand order", "DRC-07 order", L("drc07", "Demand order - what to do")],
             ["4a. Refunds", "Refund rejection or deficiency", L("refund", "Refund rejected")],
             ["4b. Old waiver claims", "SPL-07 rejection of a section 128A waiver", L("128a", "Section 128A in 2026")],
             ["5. First appeal", "Appeal to the appellate authority", L("apl01", "APL-01 appeal")],
             ["6. Tribunal", "Second appeal", L("gstat", "GST Appellate Tribunal")]])
         + ul("<strong>Prevent disputes:</strong> " + L("aar", "advance rulings") + " settle classification and similar questions in advance; " + L("vd", "voluntary disclosure") + " can limit exposure when you find a shortfall yourself.",
              "<strong>Drafting help:</strong> start with the " + L("tool", "notice reply letter generator") + ", then tailor it.",
              "<strong>Time limits:</strong> each stage has its own deadline - check the linked guide the day a notice arrives.")),
        ("/ Ground rules", "Habits that protect your position.",
         ul("<strong>Read the notice period and section first:</strong> the year and provision decide the time limits and penalties.",
            "<strong>Reconcile before replying:</strong> GSTR-1, GSTR-3B, GSTR-2B and the annual return for the period.",
            "<strong>Use the 60-day window:</strong> under section 74A, paying undisputed tax with interest early removes or cuts penalty.",
            "<strong>Reply on record:</strong> file replies and documents on the portal, and attend hearings.",
            "<strong>Appeal on time:</strong> first appeal, then the Tribunal - with the required pre-deposits.",
            "<strong>Get help early:</strong> disputes are cheaper to resolve at stage 1 than at stage 6.")
         + call_box("a GST notice or dispute", ["Stage assessment",
                                                "Reconciliation and reply",
                                                "Hearing representation",
                                                "Appeal and Tribunal filing",
                                                "Recovery and stay management"],
                    "Notice or order, tax period, returns, earlier replies.")
         + sources("CGST Act, 2017 and rules as summarised on the linked Bharat Quantum Prospera guides (each built from statute text or two or more sources); site GST litigation pages.")),
    ],
    faqs=[("What should I do first when I get a GST notice?", "Identify the stage, tax period and section, then reconcile your returns and reply within the stated time."),
          ("Which provision applies to GST demands from FY 2024-25?", "Section 74A, with a 42-month notice limit and a 12-month order limit."),
          ("Can I avoid penalty on a GST show cause notice?", "In ordinary cases under section 74A, paying tax and interest within 60 days of the notice means no penalty."),
          ("Where do I appeal a GST demand order?", "First to the appellate authority (APL-01), then to the GST Appellate Tribunal."),
          ("Is the GST Appellate Tribunal working?", "Yes. It was launched on 24 September 2025 and has a Principal Bench and State Benches."),
          ("What should I send to start?", "WhatsApp +91 78018 87130 or email info@bharatquantumprospera.com with the notice or order, period and returns. Or book a call directly.")],
    related=[(P["74a"], "Section 74A notices"),
             (P["drc07"], "GST demand order (DRC-07)"),
             (P["gstat"], "GST Appellate Tribunal 2026"),
             (P["resp"], "GST notice response")],
    cta_h="Facing a GST notice or dispute?", cta_b=C,
    keywords="gst notice help, gst litigation india 2026, gst notice stages, drc-01c reply, asmt-10 reply, gst show cause notice 74a, gst demand order drc-07, gst appeal apl-01, gst appellate tribunal, gst dispute lawyer ca",
    desc="GST notices and litigation in India (2026): stage-by-stage hub - DRC-01B / 01C and ASMT-10, UPI notices, audit and summons, section 74A show cause notices, interest, DRC-07 orders, refund rejections, section 128A rejections, APL-01 appeals and the GST Appellate Tribunal.",
    howto={"name": "How to handle a GST dispute stage by stage", "description": "Identify, reconcile, reply, appeal.", "steps": [
        {"name": "Identify the stage", "text": "Intimation, audit, show cause notice, order or appeal."},
        {"name": "Reconcile", "text": "Returns for the period."},
        {"name": "Reply or pay", "text": "Use the 60-day window where it helps."},
        {"name": "Appeal on time", "text": "APL-01, then the Tribunal."}]})]

for p in PAGES:
    html = page(slug=p["slug"], title=p["title"], description=p["desc"], keywords=p["keywords"], hero_kicker=p["kicker"],
                hero_title_html=f'{p["title"]}, <em>{p["em"]}</em>', hero_lead=p["lead"], sections=p["sections"], faqs=p["faqs"],
                related=[(h, "Related", t) for h, t in p["related"]], cta_headline=p["cta_h"], cta_body=p["cta_b"], howto=p["howto"])
    write_page(p["slug"], html)
print("Batch SV complete")
