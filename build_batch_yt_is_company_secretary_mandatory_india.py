# -*- coding: utf-8 -*-
"""Batch YT (6 Dec 2026): is a company secretary mandatory in India - demand sweep ac355 (6 Dec, company-compliance seeds) found 'is company
secretary mandatory in india', 'company secretary mandatory appointment / requirement', 'company secretary required' in all 7 markets; site had
audit-applicability and annual-compliance pages but no CS-appointment page.
Verified (2+ sources): section 203 Companies Act 2013 with Rule 8 / 8A of the Companies (Appointment and Remuneration of Managerial Personnel)
Rules 2014 - listed companies and public companies with paid-up capital of INR 10 crore or more need whole-time key managerial personnel including
a company secretary; Rule 8A - any other company (including private) with paid-up share capital of INR 10 crore or more must have a whole-time
company secretary (TaxGuru; CAclubindia; KSandK; Mondaq; compliancecalendar; ICSI CSJ); vacancy / threshold - six months to appoint, as applied
in ROC orders (Mondaq; compliancecalendar); non-compliance - penalties on the company and directors / KMP in default under section 203(5), imposed
in reported ROC adjudication orders (Mondaq; TaxGuru; SCC Online) - amounts NOT stated. Secretarial audit and MGT-8 - pointed to the site audit
applicability page, not restated. No fees."""
import advisory_lib as A
from advisory_lib import ul, table, call_box, sources
from build_lib import page, write_page

A.UPDATED = "Last updated: 6 December 2026."
SLUG = "is-company-secretary-mandatory-in-india-2026-private-company-rule-8a-paid-up-capital-10-crore-section-203-whole-time-cs-six-months-penalty"

P = {
    "audit": "company-audit-applicability-checklist-india-caro-2020-internal-audit-secretarial-audit-cost-audit-thresholds-private-company-2026.html",
    "annual": "private-limited-company-annual-compliance-checklist-india-2026-aoc-4-mgt-7-dir-3-kyc-adt-1-dpt-3-msme-1-board-meetings-agm.html",
    "disq": "director-disqualified-section-164-2-din-deactivated-fix-india.html",
    "board": "board-meetings-agm-private-company-india-section-173-four-meetings-120-days-section-96-agm-six-months-first-agm-nine-months-opc-small-company-2026.html",
    "small": "small-company-definition-india-2026-paid-up-capital-10-crore-turnover-100-crore-gsr-880e-benefits-cash-flow-board-meetings-mgt-7a-caro.html",
}
def L(k, t):
    return f'<a href="{P[k]}">{t}</a>'

C = ("WhatsApp +91 78018 87130 or email info@bharatquantumprospera.com with the company type (private, public, listed), paid-up capital band, "
     "when it crossed INR 10 crore and whether a company secretary is in place. Or book a call directly.")
PAGES = [dict(
    slug=SLUG,
    title="Is a Company Secretary Mandatory in India? (2026): Private Companies and Rule 8A, the INR 10 Crore Paid-Up Capital Line, Section 203, Six Months to Appoint, and Penalties",
    em="most small private companies do not need one - until the paid-up capital reaches INR 10 crore.",
    kicker="/ Private and public companies, funded startups, Indian subsidiaries of foreign groups &middot; Company law &middot; Updated 2026-12-06",
    lead=("<strong>A whole-time company secretary is mandatory for listed companies and for public companies with paid-up capital of INR 10 crore or more, as key managerial personnel under section 203 of the Companies Act 2013. "
          "Under Rule 8A, any other company - including a private company - with paid-up share capital of INR 10 crore or more must also appoint a whole-time company secretary. "
          "Private companies below that line do not need one, though many use a practising company secretary for filings. "
          "Once the threshold is crossed, the appointment is generally expected within six months, and registrars have imposed penalties on companies and directors in default under section 203(5). "
          "Funding rounds and conversions that lift paid-up capital past INR 10 crore are the usual trigger people miss.</strong>"),
    sections=[
        ("/ Who needs a whole-time company secretary", "Section 203 and Rule 8A at a glance.",
         table(["Company", "Whole-time company secretary?"], [
             ["Listed company", "Yes - as key managerial personnel"],
             ["Public company, paid-up capital INR 10 crore or more", "Yes - as key managerial personnel"],
             ["Private company, paid-up capital INR 10 crore or more", "Yes - Rule 8A"],
             ["Private company below INR 10 crore paid-up capital", "No - optional"],
             ["After crossing the threshold or a vacancy", "Appoint within six months, as generally applied"],
             ["Not appointed", "Penalties on the company and directors / KMP in default under section 203(5)"]])
         + ul("<strong>Secretarial audit and MGT-8:</strong> separate thresholds - see " + L("audit", "audit applicability checklist") + ".",
              "<strong>Yearly filings:</strong> see " + L("annual", "private company annual compliance checklist") + ".",
              "<strong>Still a small company?</strong> see " + L("small", "small company definition and benefits") + ".")),
        ("/ Practical points", "Avoiding the common miss.",
         ul("<strong>Watch paid-up capital, not authorised capital:</strong> the test is shares actually issued and paid up.",
            "<strong>Funding rounds:</strong> a large allotment or conversion can cross INR 10 crore overnight - plan the appointment with it.",
            "<strong>Board resolution and DIR-12 / MGT-14 style filings:</strong> record the appointment properly with the Registrar.",
            "<strong>Board meetings:</strong> the company secretary supports meetings and minutes - see " + L("board", "board meetings and AGM rules") + ".",
            "<strong>Director exposure:</strong> defaults can affect directors - see " + L("disq", "director disqualification and DIN deactivation") + ".",
            "<strong>Subsidiaries of foreign groups:</strong> capital infusions often push them over the line first.")
         + call_box("company law compliance", ["Threshold check and appointment timeline",
                                               "Board resolutions and Registrar filings",
                                               "Annual compliance and audit applicability",
                                               "Adjudication notice replies",
                                               "Compliance calendar for funded companies"],
                    "Company type, paid-up capital band.")
         + sources("Companies Act 2013 section 203; Companies (Appointment and Remuneration of Managerial Personnel) Rules 2014, Rules 8 and 8A; TaxGuru; CAclubindia; KSandK; Mondaq (ROC adjudication orders); compliancecalendar; SCC Online; ICSI Chartered Secretary.")),
    ],
    faqs=[("Is a company secretary mandatory for a private limited company?", "Only if its paid-up share capital is INR 10 crore or more (Rule 8A); smaller private companies do not need a whole-time company secretary."),
          ("Which companies must appoint a whole-time company secretary?", "Listed companies, public companies with paid-up capital of INR 10 crore or more, and any other company with paid-up share capital of INR 10 crore or more."),
          ("How long do we have to appoint after crossing INR 10 crore?", "Generally six months, as applied in Registrar orders."),
          ("What is the penalty for not appointing a company secretary?", "Penalties on the company and on directors or key managerial personnel in default under section 203(5); Registrars have imposed them in adjudication orders."),
          ("Does authorised capital count?", "No - the test is paid-up share capital, the amount actually issued and paid."),
          ("What should I send to start?", "WhatsApp +91 78018 87130 or email info@bharatquantumprospera.com with the company type and paid-up capital band. Or book a call directly.")],
    related=[(P["audit"], "Audit applicability checklist"),
             (P["annual"], "Private company annual compliance"),
             (P["small"], "Small company definition"),
             (P["disq"], "Director disqualification and DIN")],
    cta_h="Crossed INR 10 crore paid-up capital?", cta_b=C,
    keywords="is company secretary mandatory in india, company secretary mandatory for private company, rule 8a whole time company secretary, section 203 company secretary, paid up capital 10 crore company secretary, company secretary appointment six months, penalty for not appointing company secretary, kmp appointment private company, whole time cs requirement, company secretary required",
    desc="Is a company secretary mandatory in India (2026)? Yes for listed companies, public companies with paid-up capital of INR 10 crore or more and, under Rule 8A, any other company with paid-up capital of INR 10 crore or more; appoint within six months; penalties under section 203(5).",
    howto={"name": "How to check and meet the company secretary requirement", "description": "Check, plan, appoint, file.", "steps": [
        {"name": "Check", "text": "Check the company type and paid-up share capital against INR 10 crore."},
        {"name": "Plan", "text": "Plan the appointment around any allotment that crosses the line."},
        {"name": "Appoint", "text": "Appoint a whole-time company secretary by board resolution within six months."},
        {"name": "File", "text": "Make the required Registrar filings and update company records."}]})]

for p in PAGES:
    html = page(slug=p["slug"], title=p["title"], description=p["desc"], keywords=p["keywords"], hero_kicker=p["kicker"],
                hero_title_html=f'{p["title"]}, <em>{p["em"]}</em>', hero_lead=p["lead"], sections=p["sections"], faqs=p["faqs"],
                related=[(h, "Related", t) for h, t in p["related"]], cta_headline=p["cta_h"], cta_body=p["cta_b"], howto=p["howto"])
    write_page(p["slug"], html)
print("Batch YT complete")
