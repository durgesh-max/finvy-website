# -*- coding: utf-8 -*-
"""Batch TI (1 Dec 2026): Business closure hub - one page linking the site's guides on closing a company, LLP, partnership firm, sole
proprietorship and foreign subsidiary, plus GST, employee and NRI bank exits. Facts repeated only from site page titles / builders: company
strike-off in Form STK-2 and restoration; section 248 notice and NCLT restoration under section 252; dormant status under section 455 (MSC-1,
MSC-3); LLP strike-off in Form 24 under rule 37 with pending Form 8 / Form 11 first (builder tg); partnership dissolution under sections 40-44
of the Partnership Act and deemed transfer under section 8 of the 2025 Act (builder th); GST voluntary cancellation in REG-16 and final return
GSTR-10; full and final settlement within two working days under the Code on Wages; closure rules under the Industrial Relations Code. No new
facts; no fees; no time-to-close claims."""
import advisory_lib as A
from advisory_lib import ul, table, call_box, sources
from build_lib import page, write_page

A.UPDATED = "Last updated: 1 December 2026."
SLUG = "business-closure-hub-india-2026-close-company-stk-2-llp-form-24-partnership-dissolution-sole-proprietorship-dormant-gst-cancellation"

P = {
    "co": "close-company-in-india-strike-off-stk-2-procedure-restore-foreign-subsidiary-2026.html",
    "248": "company-struck-off-section-248-notice-revival-india.html",
    "dorm": "dormant-company-india-section-455-msc-1-msc-3-foreign-subsidiary-vs-strike-off-2026.html",
    "llp": "how-to-close-llp-india-strike-off-form-24-rule-37-not-carrying-business-one-year-pending-form-8-form-11-c-pace-2026.html",
    "firm": "partnership-firm-dissolution-india-2026-section-40-44-partnership-act-settlement-of-accounts-registrar-notice-tax-section-8-old-9b-gst-closure.html",
    "prop": "how-to-close-sole-proprietorship-india-gst-cancellation-reg-16-gstr-10-stock-itc-29-5-shop-licence-udyam-final-itr-bank-account-checklist-2026.html",
    "gst": "gst-registration-cancellation-reg-16-reg-19-gstr-10-revocation-reg-21-certificate-download-2026.html",
    "fnf": "full-and-final-settlement-two-working-days-code-on-wages-2026-resignation-dismissal-retrenchment-section-17-employer-exit-policy.html",
    "ir": "layoff-retrenchment-closure-industrial-relations-code-2026-300-workers-prior-permission-15-days-compensation-reskilling-fund-60-days-notice.html",
    "nri": "how-to-close-nri-bank-account-from-abroad-nre-nro-closure-letter-form-repatriate-balance-usd-1-million-form-145-146-returning-nri-2026.html",
}
def L(k, t):
    return f'<a href="{P[k]}">{t}</a>'

C = ("WhatsApp +91 78018 87130 or email info@bharatquantumprospera.com with the type of entity, when business stopped, pending filings, "
     "staff, assets and liabilities, and GST / tax registrations. Or book a call directly.")
PAGES = [dict(
    slug=SLUG,
    title="Business Closure in India (2026): A Hub for Closing a Company, LLP, Partnership Firm, Sole Proprietorship or Foreign Subsidiary - Strike-off, Dormant Status, GST and Staff",
    em="pick your entity, then follow the right exit - filings stop only when the closure is complete.",
    kicker="/ Founders, partners, proprietors, NRIs and foreign parents &middot; Business closure &middot; Updated 2026-12-01",
    lead=("<strong>Every business form has its own exit: a company applies for strike-off in Form STK-2 or parks itself as dormant under section 455, an LLP applies in Form 24, a partnership firm is dissolved under the Partnership Act, and a sole proprietorship closes by shutting its registrations one by one. "
          "Across all of them, GST must be cancelled with a final return, staff dues settled, and tax returns brought up to date. "
          "This hub maps each route to a detailed guide.</strong>"),
    sections=[
        ("/ Choose your exit", "By entity.",
         table(["Entity", "Route", "Guide"], [
             ["Private company", "Strike-off in Form STK-2", L("co", "Company closure")],
             ["Company not closing yet", "Dormant status under section 455 (MSC-1, MSC-3)", L("dorm", "Dormant company")],
             ["Company already struck off", "Section 248 notice; restoration through the NCLT (section 252)", L("248", "Struck-off company")],
             ["LLP", "Strike-off in Form 24 (rule 37); file Form 8 and Form 11 first", L("llp", "Close an LLP")],
             ["Partnership firm", "Dissolution under sections 40 to 44; deemed transfer under section 8", L("firm", "Firm dissolution")],
             ["Sole proprietorship", "Close GST, licences, Udyam, bank and final return", L("prop", "Close a proprietorship")],
             ["Foreign subsidiary", "Strike-off or dormant status", L("co", "Closing a foreign subsidiary")]])
         + ul("<strong>Not sure?</strong> Dormant status keeps the entity alive with lighter compliance; strike-off ends it.",
              "<strong>Struck off by the Registrar?</strong> Restoration is through the NCLT - see " + L("248", "section 248 guide") + ".")),
        ("/ Common closure steps", "For every entity.",
         ul("<strong>GST:</strong> voluntary cancellation in REG-16 and final return GSTR-10 - see " + L("gst", "GST cancellation") + ".",
            "<strong>Staff:</strong> full and final settlement within two working days - see " + L("fnf", "F&amp;F settlement") + "; closure rules - see " + L("ir", "Industrial Relations Code") + ".",
            "<strong>Tax:</strong> file pending returns and TDS returns, then surrender TAN.",
            "<strong>Creditors and assets:</strong> settle liabilities and realise or distribute assets before applying.",
            "<strong>Banks:</strong> close accounts after the last payment - NRIs see " + L("nri", "NRI account closure") + ".",
            "<strong>Records:</strong> keep books and filings after closure in case of later notices.")
         + call_box("closing a business", ["Exit route selection",
                                           "Pending filings catch-up",
                                           "GST, TDS and tax closure",
                                           "Staff and creditor settlement",
                                           "Strike-off or dissolution filing"],
                    "Entity type, stop date, pending filings, staff, registrations.")
         + sources("Companies Act, 2013 sections 248, 252 and 455; LLP Rules, 2009 rule 37; Indian Partnership Act, 1932; Income-tax Act, 2025 section 8; CGST law; Code on Wages and Industrial Relations Code - as summarised on the linked Bharat Quantum Prospera guides (each built from statute text or two or more sources).")),
    ],
    faqs=[("How do I close a private limited company in India?", "Apply for strike-off in Form STK-2 once the conditions are met - see the company closure guide."),
          ("What if I want to pause a company instead of closing it?", "A company can apply for dormant status under section 455 using Form MSC-1."),
          ("How is an LLP closed?", "By applying for strike-off in LLP Form 24 under rule 37, after filing pending Form 8 and Form 11."),
          ("How is a partnership firm closed?", "By dissolution under sections 40 to 44 of the Indian Partnership Act, followed by settlement of accounts and closure of registrations."),
          ("What must every business do on closure?", "Cancel GST with a final return, settle staff and creditors, file pending tax returns, and close bank accounts."),
          ("What should I send to start?", "WhatsApp +91 78018 87130 or email info@bharatquantumprospera.com with the entity type, stop date and pending filings. Or book a call directly.")],
    related=[(P["co"], "Company closure - STK-2"),
             (P["llp"], "Close an LLP - Form 24"),
             (P["firm"], "Partnership firm dissolution"),
             (P["prop"], "Close a sole proprietorship")],
    cta_h="Planning to close a business?", cta_b=C,
    keywords="business closure india, how to close business in india, close private limited company, close llp, dissolve partnership firm, close sole proprietorship, dormant company india, strike off company stk-2, gst cancellation on closure, close foreign subsidiary india",
    desc="Business closure in India: hub for closing a company (STK-2, dormant under section 455, NCLT restoration), LLP (Form 24), partnership firm (sections 40-44), sole proprietorship and foreign subsidiary, with GST, staff, tax and bank closure steps.",
    howto={"name": "How to close a business in India", "description": "Choose, clear, file, close.", "steps": [
        {"name": "Choose the route", "text": "Strike-off, dormant status or dissolution by entity."},
        {"name": "Clear dues", "text": "Staff, creditors, taxes and GST."},
        {"name": "Catch up filings", "text": "Pending returns and annual filings."},
        {"name": "File and close", "text": "Strike-off or dissolution, then bank and registrations."}]})]

for p in PAGES:
    html = page(slug=p["slug"], title=p["title"], description=p["desc"], keywords=p["keywords"], hero_kicker=p["kicker"],
                hero_title_html=f'{p["title"]}, <em>{p["em"]}</em>', hero_lead=p["lead"], sections=p["sections"], faqs=p["faqs"],
                related=[(h, "Related", t) for h, t in p["related"]], cta_headline=p["cta_h"], cta_body=p["cta_b"], howto=p["howto"])
    write_page(p["slug"], html)
print("Batch TI complete")
