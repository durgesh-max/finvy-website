# -*- coding: utf-8 -*-
"""Batch ZZZZQ (8 Dec 2026): Single-member LLC tax filing requirements - US owner (Schedule C, Schedule SE) vs foreign owner
(Form 5472 with pro forma Form 1120), LLC taxed as a corporation, 1099-NEC, state filings, BOI and the India side.
Priority sweep ac411 (8 Dec) leftover 'single member llc tax filing requirements / deadline'; 29 pages mention single-member LLCs but none
sets out the filing list by owner type (user priority: US taxation).
Sourced: IRS 'Single member limited liability companies' page - disregarded unless Form 8832 election; owner reports on Schedule C, E or F
of Form 1040; treated as separate entity for employment and certain excise taxes. IRS Topic 554 - self-employment tax if net earnings
USD 400 or more. Form 5472 + pro forma 1120 for foreign-owned DEs: due 15th day of 4th month (April 15 calendar year), Form 7004 extension
6 months, not e-filed - fax or mail per instructions (IRS Form 5472 instructions; HCVT; TaxesForExpats) - USD 25,000 penalty already
verified on site. OBBB section 70433: 1099-NEC / 1099-MISC threshold USD 2,000 for payments made after 31 December 2025, indexed from 2027
(RSM, Crowe, Littler, CMU). FinCEN final rule (Aug 2026, effective 14 Aug 2026) - domestic reporting companies permanently exempt from BOI;
only foreign reporting companies report (Mayer Brown, KPMG, MoFo). No fees; no invented Indian section numbers."""
import advisory_lib as A
from advisory_lib import ul, table, call_box, sources
from build_lib import page, write_page

A.UPDATED = "Last updated: 8 December 2026."
SLUG = "single-member-llc-tax-filing-requirements-2026-us-owner-schedule-c-vs-foreign-owner-form-5472-pro-forma-1120-due-dates-form-7004-1099-nec-2000-boi-exempt"

P = {
    "5472": "file-form-5472-foreign-owned-us-llc.html",
    "parts": "form-5472-part-by-part-guide-for-indian-owned-us-llc-2026-part-iv-v-vi-vii-reportable-transactions-foreign-owned-de-nonmonetary-less-than-full-consideration.html",
    "acct": "do-i-need-an-accountant-for-my-us-llc-2026-indian-non-resident-owner-form-5472-pro-forma-1120-25000-penalty-form-1065-bookkeeping-when-diy-works.html",
    "8832": "irs-form-8832-entity-classification-election-for-indian-owned-us-llc-2026-llc-taxed-as-c-corp-75-days-60-months-late-relief-why-no-s-corp-form-2553.html",
    "state": "us-state-annual-reports-and-franchise-tax-for-indian-owned-llcs-and-corporations-2026-delaware-wyoming-texas-2-65-million-california-deadlines.html",
    "contr": "us-company-paying-indian-contractor-w-8ben-no-1099-gst-lut-pe-risk-2026.html",
    "boi": "boir-cta-us-llc-indian-owner.html",
    "itin": "itin-for-non-residents-indian-founders-2026-form-w-7-who-needs-it-1040-nr-treaty-claims-spouse-certifying-acceptance-agent-ein-without-itin.html",
    "usbk": "us-bookkeeping-accounting-tax-compliance-for-indian-founders-2026-us-llc-c-corp-form-1120-5472-delaware-franchise-tax-quickbooks-month-end.html",
    "llc": "how-to-register-llc-company-in-usa-from-india-odi-ein-form-5472-tax-2026.html",
}
def L(k, t):
    return f'<a href="{P[k]}">{t}</a>'

C = ("WhatsApp +91 78018 87130 or email info@bharatquantumprospera.com with the LLC's state, formation date, owner's country of tax residence, "
     "any Form 8832 election, the years already filed and whether the LLC has US employees or contractors. Or book a call directly.")
PAGES = [dict(
    slug=SLUG,
    title="Single-Member LLC Tax Filing Requirements (2026): US Owner vs Foreign Owner, Forms and Due Dates",
    em="the same LLC files very different returns depending on who owns it.",
    kicker="/ Single-member LLC owners in the US and India &middot; US taxation &middot; Updated 2026-12-08",
    lead=("<strong>A single-member LLC is ignored for US income tax by default - the IRS treats it as a disregarded entity unless it elects corporate treatment on Form 8832 - so what it files depends on the owner. A US individual owner reports the LLC's profit on Schedule C (or Schedule E or F) of Form 1040, due 15 April for a calendar year, and pays self-employment tax on Schedule SE once net earnings reach USD 400. "
          "A foreign owner, such as an Indian resident or an Indian company, instead files Form 5472 with a pro forma Form 1120 for every year the LLC exists - due on the 15th day of the fourth month (15 April for a calendar year), extendable by six months on Form 7004, sent by fax or mail rather than e-filed, with a USD 25,000 penalty for a missed or incomplete form. "
          "Around these sit Form 1099-NEC for US contractors (USD 2,000 threshold for payments made after 31 December 2025), state annual reports and the owner's own home-country return. Since FinCEN's August 2026 final rule, US-formed LLCs no longer file beneficial ownership (BOI) reports. CA Durgesh Chavda's team prepares single-member LLC filings for US and Indian owners and catches up missed years.</strong>"),
    sections=[
        ("/ What a single-member LLC files, by owner", "Federal income tax filings for a calendar-year LLC.",
         table(["Owner or election", "Federal filing", "Due (calendar year)"], [
             ["US citizen or resident individual", "Form 1040 with Schedule C (or E or F); Schedule SE if net self-employment earnings are USD 400 or more", "15 April; Form 4868 extends filing, not payment"],
             ["Non-resident individual (for example an Indian resident)", "Form 5472 with pro forma Form 1120; owner's Form 1040-NR only if the owner has US filing obligations", "15 April for Form 5472; Form 7004 gives six more months"],
             ["Foreign company (for example an Indian Pvt Ltd)", "Form 5472 with pro forma Form 1120", "15 April; Form 7004 extension"],
             ["LLC that elected corporate treatment (Form 8832)", "Its own Form 1120 corporate return", "15th day of the fourth month after year-end"]])
         + ul("<strong>Zero activity still files:</strong> a foreign-owned LLC with no income still files Form 5472 and the pro forma Form 1120 - see " + L("5472", "how to file Form 5472") + " and " + L("parts", "Form 5472 part by part") + ".",
              "<strong>No e-filing:</strong> the IRS instructions direct the pro forma return and its Form 7004 extension to a fax number or mailing address - check the current instructions before sending.",
              "<strong>Choosing corporate tax:</strong> see " + L("8832", "Form 8832 for an Indian-owned LLC") + ".",
              "<strong>Owner needs a US number?</strong> see " + L("itin", "ITIN for non-residents") + ".")),
        ("/ The other filings around the return", "Contractors, payroll, state, BOI and India.",
         ul("<strong>Form 1099-NEC:</strong> for US contractors paid USD 2,000 or more in a year (payments made after 31 December 2025, indexed from 2027); Indian contractors give Form W-8BEN instead - see " + L("contr", "paying an Indian contractor") + ".",
            "<strong>Payroll and excise:</strong> the IRS treats a single-member LLC as a separate entity for employment and certain excise taxes, so an LLC with employees needs its own EIN and payroll filings.",
            "<strong>State filings:</strong> annual reports, franchise tax and state income tax rules depend on the state - see " + L("state", "US state annual reports and franchise tax") + ".",
            "<strong>BOI:</strong> FinCEN's final rule (effective 14 August 2026) permanently exempts US-formed companies; only foreign companies registered to do business in the US still report - background in " + L("boi", "BOI and the CTA for Indian owners") + ".",
            "<strong>India side:</strong> an Indian resident owner reports the LLC's income and the holding as a foreign asset in the Indian return, and the investment itself falls under the FEMA overseas investment rules - see " + L("llc", "registering a US LLC from India") + ".",
            "<strong>Keeping it all in order:</strong> see " + L("usbk", "US bookkeeping for Indian founders") + " and " + L("acct", "do I need an accountant for my US LLC") + ".")
         + call_box("Single-member LLC filing help", ["Form 5472 and pro forma 1120",
                                                    "Schedule C and Schedule SE",
                                                    "Form 7004 extensions",
                                                    "1099-NEC and W-8BEN review",
                                                    "Missed-year catch-up"],
                    "State, owner residence, years filed.")
         + sources("IRS - Single member limited liability companies; IRS Topic 554, Self-employment tax; IRS Instructions for Form 5472; One, Big, Beautiful Bill section 70433 summaries (RSM, Crowe, Littler); FinCEN BOI final rule, August 2026 (Mayer Brown, KPMG, Morrison Foerster); site guides on Form 5472, Form 8832 and state filings.")),
    ],
    faqs=[("What are the tax filing requirements for a single-member LLC?", "By default the LLC is disregarded, so a US owner reports it on Schedule C (or E or F) of Form 1040, while a foreign owner files Form 5472 with a pro forma Form 1120. An LLC that elected corporate treatment files its own Form 1120."),
          ("When is a single-member LLC tax return due?", "For a calendar year, a US owner's Form 1040 is due 15 April; a foreign-owned LLC's Form 5472 and pro forma Form 1120 are due on the 15th day of the fourth month (15 April), with a six-month extension available on Form 7004."),
          ("Does a single-member LLC with no income need to file?", "A foreign-owned LLC still files Form 5472 and the pro forma Form 1120 each year even with no income; missing it carries a USD 25,000 penalty. A US owner with no activity generally has nothing to report on Schedule C."),
          ("Does a single-member LLC pay self-employment tax?", "A US individual owner pays self-employment tax on Schedule SE when net self-employment earnings are USD 400 or more."),
          ("Does my US LLC still need to file a BOI report?", "Not if it was formed in the US. FinCEN's final rule effective 14 August 2026 permanently exempts US-formed companies; only foreign companies registered to do business in the US report."),
          ("What should I send to start?", "WhatsApp +91 78018 87130 or email info@bharatquantumprospera.com with the LLC's state, owner's residence and years already filed. Or book a call directly.")],
    related=[(P["5472"], "How to file Form 5472"),
             (P["8832"], "Form 8832 for an Indian-owned LLC"),
             (P["state"], "US state annual reports and franchise tax"),
             (P["acct"], "Do I need an accountant for my US LLC")],
    cta_h="Own a single-member LLC?", cta_b=C,
    keywords="single member llc tax filing requirements, single member llc tax deadline, single member llc tax return due date, disregarded entity filing requirements, foreign owned single member llc form 5472, pro forma 1120 due date, form 7004 foreign owned llc, schedule c single member llc, single member llc no income filing, us llc indian owner tax filing",
    desc="Single-member LLC tax filing requirements (2026): US owner Schedule C and Schedule SE vs foreign owner Form 5472 with pro forma Form 1120, 15 April due dates, Form 7004, 1099-NEC at USD 2,000, state filings and the BOI exemption.",
    howto={"name": "How to work out what a single-member LLC files", "description": "Owner, election, return, extras.", "steps": [
        {"name": "Owner", "text": "Identify whether the owner is a US person, a non-resident individual or a foreign company."},
        {"name": "Election", "text": "Check whether the LLC filed Form 8832 to be taxed as a corporation."},
        {"name": "Return", "text": "File Schedule C on Form 1040, Form 5472 with pro forma Form 1120, or Form 1120, by the due date or extend."},
        {"name": "Extras", "text": "Add 1099-NEC, payroll, state filings and the owner's home-country return."}]})]

for p in PAGES:
    html = page(slug=p["slug"], title=p["title"], description=p["desc"], keywords=p["keywords"], hero_kicker=p["kicker"],
                hero_title_html=f'{p["title"]}, <em>{p["em"]}</em>', hero_lead=p["lead"], sections=p["sections"], faqs=p["faqs"],
                related=[(h, "Related", t) for h, t in p["related"]], cta_headline=p["cta_h"], cta_body=p["cta_b"], howto=p["howto"])
    write_page(p["slug"], html)
print("Batch ZZZZQ complete")
