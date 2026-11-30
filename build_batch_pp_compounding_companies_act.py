# -*- coding: utf-8 -*-
"""Batch PP (30 Nov 2026): Compounding of offences under the Companies Act, 2013 (section 441) - only offences punishable with fine
only, or with imprisonment or fine or both, can be compounded; offences punishable with imprisonment only, or imprisonment and fine
together, cannot; the Regional Director compounds where the maximum fine does not exceed 25 lakh, and the NCLT above that; the
application is made through the Registrar of Companies in e-form GNL-1; a similar offence committed within three years of an earlier
compounding cannot be compounded again; failure to comply with the compounding order attracts a higher fine (twice the amount
specified in the section, per ICSI note); defaults that the Act now treats as civil penalties after decriminalisation are dealt with
through in-house adjudication under section 454, not compounding - the first step is to identify which route applies; making good the
default (filing the return, holding the meeting) is expected alongside.
Demand: sweep ac317 (30 Nov 2026), all 7 markets: 'compounding of offences companies act' (0.50), 'procedure for compounding of
offences under companies act 2013' (0.43), 'compounding of offences companies act 2013' (0.40). Site has FEMA compounding, AOC-4 /
MGT-7 late fee and increase of authorised capital pages, but no Companies Act compounding page. Companies with defaults hire CA / CS.
User steer 26 Nov 2026.
Facts (verified by web search 30 Nov 2026 - ICSI papers on compounding of offences and on compounding and adjudication, iPleaders,
India Briefing practical guide, CAclubindia on section 441, Taxguru on compounding vs adjudication and how to decide the route,
TaxTMI, Indian Kanoon). Government filing fees for GNL-1 and compounding amounts are not quoted (user's 27 Nov rule); the 25 lakh
figure is the statutory jurisdiction limit. Any 2025-26 amendment to section 441 not verified - not asserted. No portal menu paths.
advisory_lib.contact() is not used."""
import advisory_lib as A
from advisory_lib import ul, table, call_box, sources
from build_lib import page, write_page

A.UPDATED = "Last updated: 30 November 2026."
SLUG = "compounding-of-offences-companies-act-2013-section-441-regional-director-nclt-gnl-1-procedure-vs-adjudication-section-454-2026"

C = ("WhatsApp +91 78018 87130 or email info@bharatquantumprospera.com with the company's CIN, the default (which section and "
     "which period), any notice or show cause from the Registrar, whether the default has been made good, whether any "
     "prosecution has been filed, and any earlier compounding in the last three years. Or book a call directly.")
PAGES = [dict(
    slug=SLUG,
    title="Compounding of Offences Under the Companies Act, 2013 (2026): Section 441, Regional Director or NCLT, GNL-1 Procedure, and When Adjudication Applies Instead",
    em="first find the right route - compounding or adjudication.",
    kicker="/ Companies, directors and officers in default &middot; Companies Act compliance &middot; Updated 2026-11-30",
    lead=("<strong>Under section 441 of the Companies Act, 2013, offences punishable with fine only, or with imprisonment or fine or both, can be compounded - those punishable with imprisonment only, or imprisonment together with fine, cannot. "
          "The Regional Director compounds where the maximum fine does not exceed 25 lakh, and the NCLT above that, on an application made through the Registrar in e-form GNL-1. "
          "Many defaults are now civil penalties dealt with through adjudication under section 454 instead, so the first step is to identify which route applies.</strong>"),
    sections=[
        ("/ How compounding works", "Eligibility, authority and limits.",
         table(["Point", "Position"], [
             ["Compoundable", "Offences punishable with fine only, or imprisonment or fine or both"],
             ["Not compoundable", "Offences punishable with imprisonment only, or imprisonment and fine together"],
             ["Authority", "Regional Director where maximum fine is up to 25 lakh; NCLT above that"],
             ["Application", "Through the Registrar of Companies in e-form GNL-1, with the default made good where possible"],
             ["Repeat offence", "A similar offence within three years of an earlier compounding cannot be compounded"],
             ["Non-compliance with the order", "Higher fine than the section provides"]])
         + ul("<strong>Compounding vs adjudication:</strong> after decriminalisation, many procedural defaults carry a penalty decided by an adjudicating officer under section 454 - compounding is for defaults still framed as offences.",
              "<strong>Prosecution:</strong> compounding is possible before or after prosecution is launched; once a case is pending, the court's role must be factored in.")),
        ("/ Practical points", "For companies and directors.",
         ul("<strong>Identify the section:</strong> read the penalty clause for the default - fine, penalty or imprisonment - to choose compounding, adjudication or neither.",
            "<strong>Make good the default:</strong> file the pending return, hold the meeting or appoint the auditor before or with the application.",
            "<strong>Common defaults:</strong> delayed AGM, non-appointment of auditor or company secretary, issues in share allotment, related party approvals and register maintenance.",
            "<strong>Who applies:</strong> the company and each officer in default can apply; directors should check their own exposure.",
            "<strong>Annual filing delays:</strong> late AOC-4 and MGT-7 are handled through additional fees and penalties - see the annual filing pages.",
            "<strong>Track record:</strong> keep compounding orders on file - a repeat within three years removes the option.")
         + call_box("Companies Act default help", ["Route check: compounding or adjudication",
                                                   "GNL-1 compounding application",
                                                   "Adjudication reply and hearing",
                                                   "Making good the default",
                                                   "Director exposure review"],
                    "CIN, default and period, notices, prosecution, earlier compounding.")
         + sources("Companies Act, 2013, sections 441 and 454; ICSI papers on compounding and adjudication; iPleaders, India Briefing, CAclubindia, Taxguru and TaxTMI analyses; site AOC-4 late fee, MGT-7 annual return and authorised capital pages.")),
    ],
    faqs=[("Which offences can be compounded under the Companies Act?", "Offences punishable with fine only, or with imprisonment or fine or both. Offences punishable with imprisonment only, or imprisonment together with fine, cannot be compounded."),
          ("Who compounds offences under section 441?", "The Regional Director, where the maximum fine does not exceed 25 lakh, and the NCLT where it is higher. The application goes through the Registrar of Companies in e-form GNL-1."),
          ("What is the difference between compounding and adjudication?", "Compounding settles an offence under section 441. Defaults that the Act treats as civil penalties are decided by an adjudicating officer under section 454 - the penalty clause of the section tells you which applies."),
          ("Can the same offence be compounded twice?", "Not within three years. A similar offence committed within three years of an earlier compounding cannot be compounded."),
          ("Is compounding possible after prosecution starts?", "Yes, compounding is possible before or after prosecution is launched, but the pending court case has to be factored in."),
          ("What should I send to start?", "WhatsApp +91 78018 87130 or email info@bharatquantumprospera.com with the CIN, the default, notices, whether it has been made good, any prosecution and earlier compounding. Or book a call directly.")],
    related=[("company-annual-filing-india-2026-aoc-4-mgt-7-due-date-fee-waiver-circular-05-2026-ccfs-status-check.html", "Company annual filing"),
             ("aoc-4-filing-deadline-30-october-2026-late-fee-india.html", "AOC-4 deadline and late fee"),
             ("best-ca-fema-compounding-voluntary-india.html", "FEMA compounding"),
             ("increase-authorised-share-capital-sh-7-section-61-64-ordinary-resolution-30-days-before-fundraise-2026.html", "Increase authorised capital")],
    cta_h="Company default or ROC notice?", cta_b=C,
    keywords="compounding of offences companies act, compounding of offences companies act 2013, section 441 companies act, procedure for compounding of offences, regional director compounding 25 lakh, nclt compounding, gnl-1 compounding, compounding vs adjudication section 454, roc default compounding",
    desc="Compounding of offences under the Companies Act, 2013: section 441 for offences with fine only or fine or imprisonment; Regional Director up to 25 lakh maximum fine, NCLT above; GNL-1 through the ROC; no repeat within three years; adjudication under section 454 for penalties.",
    howto={"name": "How to deal with a Companies Act default", "description": "Route, rectify, apply, comply.", "steps": [
        {"name": "Identify the route", "text": "Read the penalty clause: compounding (offence) or adjudication (penalty)."},
        {"name": "Make good the default", "text": "File the return, hold the meeting or appoint the officer."},
        {"name": "Apply", "text": "File GNL-1 through the ROC for the Regional Director or NCLT, or reply in adjudication."},
        {"name": "Comply with the order", "text": "Pay within time and keep the order - non-compliance raises the fine."}]})]

for p in PAGES:
    html = page(slug=p["slug"], title=p["title"], description=p["desc"], keywords=p["keywords"], hero_kicker=p["kicker"],
                hero_title_html=f'{p["title"]}, <em>{p["em"]}</em>', hero_lead=p["lead"], sections=p["sections"], faqs=p["faqs"],
                related=[(h, "Related", t) for h, t in p["related"]], cta_headline=p["cta_h"], cta_body=p["cta_b"], howto=p["howto"])
    write_page(p["slug"], html)
print("Batch PP complete")
