# -*- coding: utf-8 -*-
"""Batch TQ (1 Dec 2026): LLP compliance hub - lifecycle of a limited liability partnership linking site guides. Facts repeated only from
site page titles / builders (each built from statute text or 2+ sources): registration through FiLLiP with designated partners; Form 11 by 30
May and Form 8 by 30 October (LLP annual filing page); Form 8 not extended by MCA Circular 05/2026 (Form 8 page); partner changes in Form 4
within 30 days and supplementary agreement in Form 3; audit applicability by entity; conversions (LLP to company tax-free conditions under
section 47(xiii) - 1961 Act references as on that page; company to LLP via Form 18); closure through Form 24 under rule 37 after pending
Form 8 / Form 11 (builder tg); ROC calendar page. No new facts; no fees; no penalty amounts."""
import advisory_lib as A
from advisory_lib import ul, table, call_box, sources
from build_lib import page, write_page

A.UPDATED = "Last updated: 1 December 2026."
SLUG = "llp-compliance-hub-india-2026-form-11-30-may-form-8-30-october-form-4-partner-change-form-3-agreement-conversion-closure-form-24"

P = {
    "reg": "llp-registration-india-2026-process-documents-fillip-designated-partner-nri-foreign-partner.html",
    "ann": "llp-annual-filing-form-11-form-8-due-date-fees-late-fee-first-year-status-2026.html",
    "f8": "llp-form-8-due-30-october-2026-no-extension-late-fee.html",
    "ptr": "add-remove-partner-llp-form-4-form-3-supplementary-agreement-30-days-designated-partner-resident-2026.html",
    "aud": "audit-applicability-india-company-llp-partnership-proprietorship-trust-statutory-tax-audit-limits-2026.html",
    "toco": "convert-llp-to-private-limited-company-india-tax-free-conditions-section-47-xiii-capital-gains-losses-2026.html",
    "fromco": "convert-private-limited-company-to-llp-india-rules-form-18-section-47-xiiib-tax-free-conditions-60-lakh-5-crore-2026.html",
    "close": "how-to-close-llp-india-strike-off-form-24-rule-37-not-carrying-business-one-year-pending-form-8-form-11-c-pace-2026.html",
    "roc": "roc-compliance-private-limited-company-llp-2026-27-calendar-due-dates-forms-late-fees.html",
    "vsfirm": "llp-vs-partnership-firm-india-2026-liability-tax-compliance-registration-fdi-conversion.html",
    "vsco": "pvt-ltd-vs-llp.html",
    "plan": "tax-planning-for-business-owners-india-fy-2026-27-presumptive-44ad-44ada-regime-switch-family-salary-partnership-llp-company-115baa.html",
}
def L(k, t):
    return f'<a href="{P[k]}">{t}</a>'

C = ("WhatsApp +91 78018 87130 or email info@bharatquantumprospera.com with the LLP name or LLPIN, partners, last Form 8 and Form 11 "
     "filed, and the change or filing you need. Or book a call directly.")
PAGES = [dict(
    slug=SLUG,
    title="LLP Compliance in India (2026): A Hub for Form 11 by 30 May, Form 8 by 30 October, Partner Changes (Form 4, Form 3), Audit, Conversion and Closure",
    em="lighter than a company - but two annual forms and every partner change still have deadlines.",
    kicker="/ LLP partners, founders, professionals, NRIs and foreign partners &middot; LLP compliance &middot; Updated 2026-12-01",
    lead=("<strong>Every LLP files Form 11 (annual return) by 30 May and Form 8 (statement of account and solvency) by 30 October each year, whether or not it did any business. "
          "Partner changes are reported in Form 4 within 30 days, with the LLP agreement updated through Form 3. "
          "This hub maps each stage of an LLP's life - registration, yearly filings, partner changes, audit, conversion and closure - to a detailed guide.</strong>"),
    sections=[
        ("/ LLP lifecycle", "Find your step.",
         table(["Stage", "What applies", "Guide"], [
             ["Registration", "FiLLiP, designated partners, NRI or foreign partners", L("reg", "LLP registration")],
             ["Annual return", "Form 11 by 30 May", L("ann", "LLP annual filing")],
             ["Accounts and solvency", "Form 8 by 30 October (not extended by Circular 05/2026)", L("f8", "Form 8")],
             ["Partner joins or leaves", "Form 4 within 30 days; supplementary agreement in Form 3", L("ptr", "Partner changes")],
             ["Audit", "Statutory and tax audit limits", L("aud", "Audit applicability")],
             ["Convert to a company", "Tax-free conditions and process", L("toco", "LLP to company")],
             ["Company to LLP", "Form 18 and tax-free conditions", L("fromco", "Company to LLP")],
             ["Closure", "Form 24 after pending Form 8 and Form 11", L("close", "Close an LLP")]])
         + ul("<strong>Full calendar:</strong> see the " + L("roc", "ROC compliance calendar") + " for companies and LLPs.",
              "<strong>Choosing a structure:</strong> compare " + L("vsfirm", "LLP vs partnership firm") + " and " + L("vsco", "LLP vs private limited") + ".")),
        ("/ Staying compliant", "Habits that help.",
         ul("<strong>Nil years too:</strong> Form 8 and Form 11 are due even if the LLP had no business.",
            "<strong>Partner changes:</strong> file within 30 days and update the agreement.",
            "<strong>Designated partners:</strong> keep at least one resident designated partner, as the partner-change guide explains.",
            "<strong>Income tax:</strong> LLPs file their own income tax return; plan partner remuneration - see " + L("plan", "tax planning") + ".",
            "<strong>Inactive LLP?</strong> Close it properly rather than letting filings lapse.",
            "<strong>Foreign partners:</strong> FDI and FEMA reporting apply alongside MCA filings.")
         + call_box("LLP compliance", ["Form 11 and Form 8 filing",
                                       "Partner changes and agreements",
                                       "LLP income tax return",
                                       "Conversion planning",
                                       "LLP closure"],
                    "LLPIN, partners, last filings, required change.")
         + sources("LLP Act, 2008 and LLP Rules, 2009 as summarised on the linked Bharat Quantum Prospera guides (each built from statute text, MCA material or two or more sources).")),
    ],
    faqs=[("What are the annual filings for an LLP?", "Form 11 (annual return) by 30 May and Form 8 (statement of account and solvency) by 30 October."),
          ("Does an LLP with no business still file?", "Yes. Form 8 and Form 11 are due every year until the LLP is closed."),
          ("How is a partner change reported?", "In Form 4 within 30 days, with the LLP agreement updated through Form 3."),
          ("Was the Form 8 due date extended for 2026?", "No. As the Form 8 guide explains, MCA Circular 05/2026 covers only AOC-4 and MGT-7."),
          ("How do I close an LLP?", "File pending Form 8 and Form 11, then apply for strike-off in Form 24."),
          ("What should I send to start?", "WhatsApp +91 78018 87130 or email info@bharatquantumprospera.com with the LLPIN and last filings. Or book a call directly.")],
    related=[(P["ann"], "LLP annual filing - Form 11 and Form 8"),
             (P["ptr"], "Add or remove an LLP partner"),
             (P["close"], "How to close an LLP"),
             (P["roc"], "ROC compliance calendar")],
    cta_h="Need your LLP filings handled?", cta_b=C,
    keywords="llp compliance india, llp annual compliance, llp form 11 due date, llp form 8 due date, llp partner change form 4, llp form 3, llp compliance checklist 2026, llp annual return, close llp form 24, llp conversion",
    desc="LLP compliance in India: hub for Form 11 by 30 May, Form 8 by 30 October, partner changes in Form 4 within 30 days and Form 3, audit applicability, conversion to and from a company, and closure through Form 24.",
    howto={"name": "How to keep an LLP compliant", "description": "File, update, review, close.", "steps": [
        {"name": "File yearly", "text": "Form 11 by 30 May and Form 8 by 30 October."},
        {"name": "Update changes", "text": "Form 4 within 30 days and Form 3 for agreements."},
        {"name": "Review", "text": "Audit applicability and income tax return."},
        {"name": "Close if inactive", "text": "Pending filings, then Form 24."}]})]

for p in PAGES:
    html = page(slug=p["slug"], title=p["title"], description=p["desc"], keywords=p["keywords"], hero_kicker=p["kicker"],
                hero_title_html=f'{p["title"]}, <em>{p["em"]}</em>', hero_lead=p["lead"], sections=p["sections"], faqs=p["faqs"],
                related=[(h, "Related", t) for h, t in p["related"]], cta_headline=p["cta_h"], cta_body=p["cta_b"], howto=p["howto"])
    write_page(p["slug"], html)
print("Batch TQ complete")
