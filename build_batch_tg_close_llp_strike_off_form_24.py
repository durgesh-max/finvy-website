# -*- coding: utf-8 -*-
"""Batch TG (1 Dec 2026): How to close an LLP in India - strike-off through LLP Form 24. Verified from 2+ sources: an LLP that has not
carried on business or operation for one year or more (or since incorporation) may apply to the Registrar to remove its name, in LLP Form 24
under rule 37 of the LLP Rules, 2009, with the consent of partners (MCA Form 24 page and instruction kit listing; CAclubindia; IndiaFilings;
taxguru); overdue annual returns - Form 8 and Form 11 - must be filed up to the end of the financial year in which business stopped before
applying (taxguru; compliancecalendar; legalsuvidha); the Registrar can also strike off on its own motion (sources differ on the period - not
stated). Processing by C-PACE from 27 August 2024 - attributed as reported. Nil assets and liabilities and closed bank accounts are commonly
required per practitioner guides - attributed. No fees; no penalty amounts; no time-to-close claims."""
import advisory_lib as A
from advisory_lib import ul, table, call_box, sources
from build_lib import page, write_page

A.UPDATED = "Last updated: 1 December 2026."
SLUG = "how-to-close-llp-india-strike-off-form-24-rule-37-not-carrying-business-one-year-pending-form-8-form-11-c-pace-2026"

P = {
    "ann": "llp-annual-filing-form-11-form-8-due-date-fees-late-fee-first-year-status-2026.html",
    "f8": "llp-form-8-due-30-october-2026-no-extension-late-fee.html",
    "co": "close-company-in-india-strike-off-stk-2-procedure-restore-foreign-subsidiary-2026.html",
    "rev": "company-struck-off-section-248-notice-revival-india.html",
    "prop": "how-to-close-sole-proprietorship-india-gst-cancellation-reg-16-gstr-10-stock-itc-29-5-shop-licence-udyam-final-itr-bank-account-checklist-2026.html",
    "gst": "gst-registration-cancellation-reg-16-reg-19-gstr-10-revocation-reg-21-certificate-download-2026.html",
}
def L(k, t):
    return f'<a href="{P[k]}">{t}</a>'

C = ("WhatsApp +91 78018 87130 or email info@bharatquantumprospera.com with the LLP name or LLPIN, the date business stopped, the status of "
     "Form 8 and Form 11 filings, bank accounts and any GST or tax registrations. Or book a call directly.")
PAGES = [dict(
    slug=SLUG,
    title="How to Close an LLP in India (2026): Strike-off through Form 24 under Rule 37, Pending Form 8 and Form 11, and the Closure Checklist",
    em="an inactive LLP still has filings due every year - closing it properly ends that.",
    kicker="/ LLP partners, founders, NRIs and foreign partners &middot; LLP closure &middot; Updated 2026-12-01",
    lead=("<strong>An LLP that has not carried on any business or operation for one year or more can apply to the Registrar to strike off its name using LLP Form 24 under rule 37 of the LLP Rules, 2009, with the partners' consent. "
          "Before applying, the LLP must file its overdue annual returns - Form 8 and Form 11 - up to the end of the financial year in which it stopped business. "
          "Until the name is struck off, the annual filings keep falling due.</strong>"),
    sections=[
        ("/ LLP strike-off at a glance", "What applies.",
         table(["Point", "Position (as reported)"], [
             ["Who can apply", "An LLP with no business or operation for one year or more"],
             ["Form", "LLP Form 24, rule 37 of the LLP Rules 2009"],
             ["Consent", "Partners must consent to the application"],
             ["Before applying", "File overdue Form 8 and Form 11 up to the year business stopped - see " + L("ann", "LLP annual filing")],
             ["Processing", "Centralised processing (C-PACE) from 27 August 2024 (reported)"],
             ["Registrar action", "The Registrar can also strike off an inactive LLP on its own motion"]])
         + ul("<strong>Assets and liabilities:</strong> practitioner guides commonly require nil assets and liabilities and closed bank accounts before filing.",
              "<strong>Liability continues:</strong> partners stay answerable for acts before the strike-off.",
              "<strong>Companies are different:</strong> see the " + L("co", "company strike-off guide") + " for STK-2.")),
        ("/ Closure checklist", "In order.",
         ul("<strong>Stop operations:</strong> record the date business stopped.",
            "<strong>Clear dues:</strong> settle creditors, recover debtors and pay taxes.",
            "<strong>Cancel GST:</strong> file the cancellation and final return - see " + L("gst", "GST cancellation") + ".",
            "<strong>Catch up filings:</strong> Form 8 and Form 11 up to the year of closure - see " + L("f8", "Form 8 guide") + ".",
            "<strong>Close bank accounts:</strong> and prepare the statement of accounts.",
            "<strong>File Form 24:</strong> with the required attachments and partner consent.")
         + call_box("closing an LLP", ["Closure eligibility review",
                                       "Pending Form 8 and Form 11 filings",
                                       "GST and tax closure",
                                       "Statement of accounts",
                                       "Form 24 filing and follow-up"],
                    "LLPIN, date business stopped, filing status, bank and tax registrations.")
         + sources("Limited Liability Partnership Act, 2008 and LLP Rules, 2009 (rule 37, as amended); MCA LLP Form 24 page and instruction kit; CAclubindia, IndiaFilings, taxguru, compliancecalendar, legalsuvidha; site LLP and company closure pages.")),
    ],
    faqs=[("How do I close an LLP in India?", "If it has not carried on business for one year or more, apply to strike off its name in LLP Form 24 under rule 37 of the LLP Rules, 2009."),
          ("Do I need to file pending returns before closing an LLP?", "Yes. File overdue Form 8 and Form 11 up to the end of the financial year in which business stopped."),
          ("Who must consent to the LLP strike-off?", "The partners of the LLP."),
          ("Can the Registrar strike off an LLP on its own?", "Yes, the Registrar can strike off an inactive LLP on its own motion."),
          ("Are partners released from liability after strike-off?", "No. Partners remain answerable for acts before the strike-off."),
          ("What should I send to start?", "WhatsApp +91 78018 87130 or email info@bharatquantumprospera.com with the LLPIN, closure date and filing status. Or book a call directly.")],
    related=[(P["ann"], "LLP annual filing - Form 8 and Form 11"),
             (P["co"], "Close a company - strike-off"),
             (P["prop"], "Close a sole proprietorship"),
             (P["rev"], "Struck-off company revival")],
    cta_h="Want to close an inactive LLP?", cta_b=C,
    keywords="how to close llp india, llp strike off, llp form 24, rule 37 llp rules, close inactive llp, llp closure procedure 2026, llp form 8 form 11 before closure, llp c-pace, llp winding up, llp name removal",
    desc="How to close an LLP in India: strike-off in LLP Form 24 under rule 37 when there is no business for one year or more; partner consent; file pending Form 8 and Form 11 first; C-PACE processing (reported); closure checklist.",
    howto={"name": "How to close an LLP through Form 24", "description": "Stop, clear, file, apply.", "steps": [
        {"name": "Stop business", "text": "Record the date operations ceased."},
        {"name": "Clear dues", "text": "Settle liabilities, cancel GST, close bank accounts."},
        {"name": "File returns", "text": "Pending Form 8 and Form 11 up to the closure year."},
        {"name": "Apply", "text": "File LLP Form 24 with partner consent."}]})]

for p in PAGES:
    html = page(slug=p["slug"], title=p["title"], description=p["desc"], keywords=p["keywords"], hero_kicker=p["kicker"],
                hero_title_html=f'{p["title"]}, <em>{p["em"]}</em>', hero_lead=p["lead"], sections=p["sections"], faqs=p["faqs"],
                related=[(h, "Related", t) for h, t in p["related"]], cta_headline=p["cta_h"], cta_body=p["cta_b"], howto=p["howto"])
    write_page(p["slug"], html)
print("Batch TG complete")
