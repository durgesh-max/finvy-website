# -*- coding: utf-8 -*-
"""Batch WE (1 Dec 2026): STPI registration and the Software Technology Park (STP) scheme. Verified from 2+ sources: software development,
IT and IT-enabled services companies, including start-ups, can register under the STP scheme (India Briefing; IndiaFilings; Bajaj Finserv;
CalcGuru); registration is granted by the Director of the STPI centre through a Letter of Permission (India Briefing; TaxTMI); for duty-free
imports the unit signs a legal agreement with STPI, gets premises customs-bonded and executes a bond (India Briefing; IndiaFilings); capital
goods imported duty-free carry an actual-user condition and must be used for export production (STPI Bengaluru procedure document;
TaxTMI); unit must be net foreign exchange positive over the block period (CalcGuru; IncorpX) - five-year figure NOT stated for STP units;
STP scheme membership is optional - sources differ on how it is described - attributed; sections 10A / 10B holiday ended after FY 2010-11,
as reported (CalcGuru; commentary); SOFTEX replaced by the monthly EDF from 1 October 2026 under the FEMA export regulations (site page).
No fees."""
import advisory_lib as A
from advisory_lib import ul, table, call_box, sources
from build_lib import page, write_page

A.UPDATED = "Last updated: 1 December 2026."
SLUG = "stpi-registration-india-2026-stp-scheme-vs-non-stp-letter-of-permission-customs-bonding-duty-free-import-nfe-edf-softex-software-exporters"

P = {
    "edf": "softex-form-replaced-by-edf-software-it-services-export-declaration-stpi-fema-2026.html",
    "exp": "gst-on-export-of-services-lut-without-lut-invoice-format-refund-freelancer-startup-2026.html",
    "sez": "sez-unit-setup-india-2026-letter-of-approval-unit-approval-committee-nfe-positive-five-years-rule-53-annual-performance-report-gst-zero-rated-foreign-company.html",
    "gcc": "gcc-global-capability-centre-india-setup-us-company-safe-harbour-2026.html",
    "dbg": "doing-business-in-india-2026-guide-for-foreign-companies-entity-tax-fdi-compliance-repatriation.html",
}
def L(k, t):
    return f'<a href="{P[k]}">{t}</a>'

C = ("WhatsApp +91 78018 87130 or email info@bharatquantumprospera.com with your entity type, the IT or ITES services you export, "
     "expected imports of equipment and whether you already hold an STPI registration. Or book a call directly.")
PAGES = [dict(
    slug=SLUG,
    title="STPI Registration in India (2026): STP Scheme vs Non-STP Registration, Letter of Permission, Customs Bonding, Duty-Free Imports, Net Foreign Exchange and What Changes With the EDF for Software Exporters",
    em="worth it if you import equipment duty-free - otherwise know what you are signing up to.",
    kicker="/ Software, IT and ITES exporters, start-ups and foreign-owned capability centres &middot; STPI &middot; Updated 2026-12-01",
    lead=("<strong>Software development, IT and IT-enabled services companies, start-ups included, can register under the Software Technology Park (STP) scheme. The Director of the STPI centre grants registration through a Letter of Permission. "
          "The main benefit is duty-free import of capital goods for export work. To get it, the unit signs a legal agreement with STPI, has its premises bonded by Customs and executes a bond. The goods carry an actual-user condition, and the unit must stay net foreign exchange positive over its block period. "
          "The old section 10A income-tax holiday ended long ago. From 1 October 2026 software exports are declared on the monthly EDF instead of SOFTEX, so many exporters are now asking whether full STP membership is still worth it.</strong>"),
    sections=[
        ("/ STPI at a glance", "Who, how and what it brings.",
         table(["Point", "Position"], [
             ["Who can register", "Software development, IT and ITES companies, including start-ups"],
             ["Approving authority", "Director of the STPI centre, through a Letter of Permission"],
             ["For duty-free imports", "Legal agreement with STPI, customs-bonded premises and a bond"],
             ["Imported capital goods", "Actual-user condition; to be used for export production"],
             ["Export obligation", "Net foreign exchange positive over the block period"],
             ["Income-tax holiday", "Section 10A / 10B holiday ended after FY 2010-11, as reported"],
             ["Export declaration", "Monthly EDF replaces SOFTEX from 1 October 2026"]])
         + ul("<strong>EDF change:</strong> see " + L("edf", "SOFTEX replaced by EDF") + ".",
              "<strong>GST on exports:</strong> see " + L("exp", "GST on export of services") + ".",
              "<strong>Alternative route:</strong> compare with an " + L("sez", "SEZ unit") + ".")),
        ("/ Choosing the right route", "Practical points.",
         ul("<strong>Equipment-heavy:</strong> if you plan to import significant hardware duty-free, the STP scheme can help.",
            "<strong>Services only:</strong> a pure services exporter with little import need may not gain much from full membership.",
            "<strong>Foreign-owned centres:</strong> set up the entity first and plan transfer pricing - see " + L("gcc", "GCC setup") + ".",
            "<strong>Track NFE:</strong> keep monthly working papers of export receipts against imports and other outflows.",
            "<strong>Bond discipline:</strong> moving, selling or disposing of bonded goods needs STPI and Customs permission.",
            "<strong>Entity and tax:</strong> see the " + L("dbg", "doing-business guide") + ".")
         + call_box("STPI and software exports", ["STP vs non-STP route review",
                                                  "Registration documents",
                                                  "NFE tracking and reports",
                                                  "EDF and FEMA export reporting",
                                                  "GST LUT and refunds"],
                    "Entity, services, import plan, STPI status.")
         + sources("Software Technology Park scheme under the Foreign Trade Policy; STPI centre procedure documents (STPI Bengaluru); India Briefing, IndiaFilings, TaxTMI, CalcGuru, Bajaj Finserv, IncorpX; FEMA export regulations 2026 on the EDF.")),
    ],
    faqs=[("Who grants STPI registration?", "The Director of the STPI centre, through a Letter of Permission."),
          ("Is STPI registration mandatory for software exporters?", "Sources describe STP scheme membership as optional - the benefits apply only if you register, so the choice depends on your import needs and reporting."),
          ("What is the main benefit of the STP scheme today?", "Duty-free import of capital goods for export production, subject to an actual-user condition, a legal agreement, customs bonding and a bond."),
          ("Do STP units still get a tax holiday?", "No. The section 10A / 10B holiday ended after FY 2010-11, as reported."),
          ("Do STP units still use SOFTEX forms?", "From 1 October 2026 software exports are declared on the monthly EDF under the FEMA export regulations."),
          ("What should I send to start?", "WhatsApp +91 78018 87130 or email info@bharatquantumprospera.com with your entity, services and import plan. Or book a call directly.")],
    related=[(P["edf"], "SOFTEX replaced by EDF"),
             (P["sez"], "SEZ unit setup"),
             (P["gcc"], "GCC setup in India"),
             (P["exp"], "GST on export of services")],
    cta_h="Deciding on STPI registration?", cta_b=C,
    keywords="stpi registration, stp scheme registration, stpi letter of permission, stpi vs non stpi, stpi duty free import, stpi nfe positive, software technology park registration 2026, stpi customs bonding, stpi edf softex, is stpi registration mandatory",
    desc="STPI registration 2026: software, IT and ITES companies register under the STP scheme through a Letter of Permission from the STPI Director; duty-free capital goods imports need a legal agreement, customs bonding and a bond with an actual-user condition; NFE positive over the block period; 10A holiday ended; EDF replaces SOFTEX from 1 October 2026.",
    howto={"name": "How to decide on and get STPI registration", "description": "Assess, apply, bond, report.", "steps": [
        {"name": "Assess", "text": "Check whether duty-free imports justify STP membership."},
        {"name": "Apply", "text": "Apply to the STPI centre for a Letter of Permission."},
        {"name": "Bond", "text": "Sign the legal agreement and complete customs bonding."},
        {"name": "Report", "text": "Track NFE and file EDF declarations."}]})]

for p in PAGES:
    html = page(slug=p["slug"], title=p["title"], description=p["desc"], keywords=p["keywords"], hero_kicker=p["kicker"],
                hero_title_html=f'{p["title"]}, <em>{p["em"]}</em>', hero_lead=p["lead"], sections=p["sections"], faqs=p["faqs"],
                related=[(h, "Related", t) for h, t in p["related"]], cta_headline=p["cta_h"], cta_body=p["cta_b"], howto=p["howto"])
    write_page(p["slug"], html)
print("Batch WE complete")
