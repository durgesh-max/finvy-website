# -*- coding: utf-8 -*-
"""Batch RM (30 Nov 2026): How to close a sole proprietorship in India - a proprietorship has no separate legal existence, so closure means
winding up the business and cancelling each registration taken in the proprietor's name: (1) settle dues, collect receivables, dispose of
stock and assets; (2) GST - file pending GSTR-1 / GSTR-3B (and annual return where applicable), apply for cancellation in REG-16 with the
reason, effective date and stock details; officer issues the cancellation order in REG-19; under section 29(5) pay an amount equal to ITC on
inputs in stock, semi-finished / finished goods and capital goods (reduced as prescribed), or the output tax on them, whichever is higher;
file the final return GSTR-10 within three months of the date of cancellation or of the cancellation order, whichever is later (section 45 -
site GST cancellation page); (3) cancel or surrender shop and establishment / trade licence, Udyam registration update, professional tax
registration, FSSAI / IEC or other licences with their authorities; (4) PF / ESI closure if registered; (5) TDS - file final TDS returns and
deal with TAN if obtained; (6) income tax - business income up to closure is reported in the proprietor's own ITR for that year; books and
tax audit if applicable; stock / assets sold or taken over are dealt with in the final computation (depreciation block, closing stock);
inform the Assessing Officer where appropriate; (7) close the current account after all transactions clear; (8) keep books and GST records
for the prescribed retention period - notices can come later. The proprietor's PAN continues (it is the individual's PAN). Sources are mostly
commercial guides - steps verified against GST law as stated on the site's GST cancellation page.
Demand: sweep ac338 (30 Nov 2026), all 7 markets: 'how to close a proprietorship' (0.50); site covers GST cancellation and conversion of a
proprietorship to a company, but no end-to-end closure page. Small business owners closing down need a CA. User steer 26 Nov 2026.
Facts (verified by web search 30 Nov 2026 - Razorpay on GST cancellation, IncorpX and RegisterKaro guides to closing a proprietorship,
Freedom251 note; GSTR-10 three-month rule as stated on the site's GST cancellation page (section 45)). No prices or fees; no portal menu paths.
advisory_lib.contact() is not used."""
import advisory_lib as A
from advisory_lib import ul, table, call_box, sources
from build_lib import page, write_page

A.UPDATED = "Last updated: 30 November 2026."
SLUG = "how-to-close-sole-proprietorship-india-gst-cancellation-reg-16-gstr-10-stock-itc-29-5-shop-licence-udyam-final-itr-bank-account-checklist-2026"

C = ("WhatsApp +91 78018 87130 or email info@bharatquantumprospera.com with your list of registrations (GST, shop licence, Udyam, PT, "
     "FSSAI, IEC, PF / ESI, TAN), closing stock and asset details, pending returns or notices, and the planned closure date. "
     "Or book a call directly.")
PAGES = [dict(
    slug=SLUG,
    title="How to Close a Sole Proprietorship in India (2026): GST Cancellation (REG-16, GSTR-10), ITC on Stock, Shop Licence, Udyam, Final ITR and Bank Account Checklist",
    em="no single closure form - you shut down each registration one by one.",
    kicker="/ Proprietors, small business owners, freelancers winding up &middot; Business closure &middot; Updated 2026-11-30",
    lead=("<strong>A sole proprietorship is not a separate legal entity, so there is no single closure filing - you wind up the business and cancel each registration held in your name. "
          "The biggest step is GST: file pending returns, apply for cancellation in REG-16, pay back ITC on stock and capital goods under section 29(5), and file the final return GSTR-10 within three months. "
          "Then surrender licences, report the final income in your own ITR and close the current account last.</strong>"),
    sections=[
        ("/ Closure checklist", "Registration by registration.",
         table(["Item", "What to do"], [
             ["GST", "File pending returns; REG-16 cancellation; REG-19 order; GSTR-10 within three months"],
             ["ITC on stock and capital goods", "Pay back under section 29(5) - higher of ITC or output tax on them"],
             ["Shop and establishment / trade licence", "Surrender or cancel with the local authority"],
             ["Udyam, professional tax, FSSAI, IEC", "Update or cancel with each authority"],
             ["PF / ESI", "Close registrations if obtained"],
             ["TDS / TAN", "File final TDS returns; deal with TAN"],
             ["Income tax", "Report business income up to closure in your own ITR; books and audit if applicable"],
             ["Bank account", "Close the current account after all transactions clear"]])
         + ul("<strong>Your PAN stays:</strong> a proprietorship uses the individual's PAN, so it is not cancelled.",
              "<strong>Records:</strong> keep books and GST records for the retention period - notices can arrive after closure.")),
        ("/ Practical points", "Avoid tail-end notices.",
         ul("<strong>Stock and assets:</strong> sell, transfer or take them over before cancellation - each choice affects GST and income tax.",
            "<strong>Pending returns first:</strong> cancellation and refunds stall if returns or dues are pending.",
            "<strong>Effective date:</strong> choose a date that matches when trading actually stopped.",
            "<strong>Customers and vendors:</strong> issue final invoices and credit notes; update GST details with buyers who claim ITC.",
            "<strong>Converting instead of closing:</strong> moving the business into a company can be tax-neutral if conditions are met - see the conversion page.",
            "<strong>Notices later:</strong> reply promptly using your closure records.")
         + call_box("Proprietorship closure help", ["GST cancellation and GSTR-10",
                                                    "ITC on stock computation",
                                                    "Licence and registration surrender list",
                                                    "Final ITR and books",
                                                    "Notices after closure"],
                    "Registrations, stock and assets, pending returns, closure date.")
         + sources("CGST Act sections 29 and 45, CGST Rules (REG-16, REG-19, GSTR-10); Razorpay, IncorpX, RegisterKaro and Freedom251 guides to closing a proprietorship and cancelling GST; site GST cancellation, proprietorship conversion, books of accounts and shop owner tax pages.")),
    ],
    faqs=[("How do I close a sole proprietorship in India?", "Wind up the business and cancel each registration in your name - GST (REG-16 and GSTR-10), shop licence, Udyam, professional tax and others - then report final income in your ITR and close the current account."),
          ("Is there a form to close a proprietorship?", "No single form. A proprietorship is not a separate entity, so each registration is cancelled with its own authority."),
          ("What happens to ITC on stock when I cancel GST?", "Under section 29(5) you pay back an amount equal to the ITC on stock and capital goods (reduced as prescribed) or the output tax on them, whichever is higher."),
          ("When is GSTR-10 due?", "Within three months of the date of cancellation or the cancellation order, whichever is later."),
          ("Do I need to surrender my PAN?", "No. A proprietorship uses the proprietor's personal PAN, which continues."),
          ("What should I send to start?", "WhatsApp +91 78018 87130 or email info@bharatquantumprospera.com with your registrations, stock and assets, pending returns and closure date. Or book a call directly.")],
    related=[("gst-registration-cancellation-reg-16-reg-19-gstr-10-revocation-reg-21-certificate-download-2026.html", "GST registration cancellation"),
             ("convert-proprietorship-to-private-limited-company-india-business-transfer-section-47-xiv-gst-itc-02-2026.html", "Convert a proprietorship to a company"),
             ("sole-proprietorship-registration-india-documents-gst-udyam-shop-licence-online-2026.html", "Sole proprietorship registration"),
             ("books-of-accounts-for-sole-proprietorship-india-section-44aa-limits-2-5-lakh-25-lakh-specified-profession-rule-6f-retention-penalty-271a-2026.html", "Books of accounts and retention")],
    cta_h="Closing your business?", cta_b=C,
    keywords="how to close a proprietorship, how to close sole proprietorship in india, close proprietorship firm, proprietorship closure gst cancellation, reg-16 gstr-10 proprietorship, itc on stock section 29(5), surrender shop licence, close udyam registration, final itr proprietorship closure, wind up sole proprietorship",
    desc="How to close a sole proprietorship in India: no single form - cancel each registration; GST REG-16, REG-19 and GSTR-10 within three months; pay ITC on stock under section 29(5); surrender shop licence, Udyam, PT, FSSAI, IEC; PF / ESI, TDS; final ITR; close bank account; keep records.",
    howto={"name": "How to close a sole proprietorship", "description": "Wind up, cancel GST, surrender, report.", "steps": [
        {"name": "Wind up", "text": "Collect dues, settle creditors, deal with stock and assets."},
        {"name": "Cancel GST", "text": "File pending returns, REG-16, pay ITC on stock, file GSTR-10."},
        {"name": "Surrender other registrations", "text": "Shop licence, Udyam, PT, FSSAI, IEC, PF / ESI, TAN."},
        {"name": "Report and close", "text": "Final income in your ITR; close the current account; keep records."}]})]

for p in PAGES:
    html = page(slug=p["slug"], title=p["title"], description=p["desc"], keywords=p["keywords"], hero_kicker=p["kicker"],
                hero_title_html=f'{p["title"]}, <em>{p["em"]}</em>', hero_lead=p["lead"], sections=p["sections"], faqs=p["faqs"],
                related=[(h, "Related", t) for h, t in p["related"]], cta_headline=p["cta_h"], cta_body=p["cta_b"], howto=p["howto"])
    write_page(p["slug"], html)
print("Batch RM complete")
