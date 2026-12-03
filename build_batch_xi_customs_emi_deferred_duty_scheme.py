# -*- coding: utf-8 -*-
"""Batch XI (3 Dec 2026): Eligible Manufacturer Importer (EMI) deferred customs duty scheme, 1 April 2026 to 31 March 2028. Verified from
2+ sources: Notification 12/2026-Customs (N.T.) dated 1 February 2026 adds Eligible Manufacturer Importers as a class allowed deferred payment
of import duty under the proviso to section 47(1) of the Customs Act 1962 (TaxGuru; PDICAI circular copy; India Briefing); Circular 08/2026-
Customs dated 28 February 2026 sets conditions and procedure (TaxGuru; PDICAI; India Briefing); applicant must be an importer and a
manufacturer (India Briefing; TaxGuru) - detailed criteria NOT restated; applications online on the AEO India portal from 1 March 2026,
approved by the designated officer of the Directorate of International Customs, who enables the facility in the customs system (newsonair;
Tribune; India Briefing); facility available 1 April 2026 to 31 March 2028 (Statesman; AngelOne; India Briefing; newsonair); goods cleared
without upfront duty, duty paid on a monthly basis (India Briefing; AngelOne; Asianet) - due dates NOT restated; approved EMIs expected to
progressively obtain AEO-T2 or AEO-T3 status (India Briefing; newsonair); time limits under the Deferred Payment of Import Duty Rules 2016
amended from 1 March 2026 (Notification 03/2026-Customs; TeamLease; TaxGuru) - details not restated. Announced in Budget 2026 (Tribune). No fees."""
import advisory_lib as A
from advisory_lib import ul, table, call_box, sources
from build_lib import page, write_page

A.UPDATED = "Last updated: 3 December 2026."
SLUG = "eligible-manufacturer-importer-emi-scheme-deferred-customs-duty-payment-india-2026-section-47-circular-08-2026-aeo-portal-monthly-payment-till-march-2028"

P = {
    "dbi": "doing-business-in-india-2026-guide-for-foreign-companies-entity-tax-fdi-compliance-repatriation.html",
    "iec": "india-iec-gst-customs-foreign-exporter-importer-2026.html",
    "eou": "100-percent-eou-scheme-india-2026-export-oriented-unit-ftp-chapter-6-letter-of-permission-nfe-positive-dta-sales-duty-free-import-vs-sez-vs-stpi.html",
    "sez": "sez-unit-setup-india-2026-letter-of-approval-unit-approval-committee-nfe-positive-five-years-rule-53-annual-performance-report-gst-zero-rated-foreign-company.html",
}
def L(k, t):
    return f'<a href="{P[k]}">{t}</a>'

C = ("WhatsApp +91 78018 87130 or email info@bharatquantumprospera.com with your IEC, GSTIN, what you manufacture, your import pattern "
     "and any AEO status you hold. Or book a call directly.")
PAGES = [dict(
    slug=SLUG,
    title="Eligible Manufacturer Importer (EMI) Scheme 2026: Clear Imports Now, Pay Customs Duty Monthly - Section 47, Circular 08/2026 and AEO Path till March 2028",
    em="manufacturers importing inputs can free up working capital tied in customs duty.",
    kicker="/ Manufacturers, foreign-owned plants in India, importers of inputs &middot; Customs duty &middot; Updated 2026-12-03",
    lead=("<strong>Announced in Budget 2026, the Eligible Manufacturer Importer (EMI) scheme lets approved manufacturers clear imported goods without paying customs duty upfront and pay it on a monthly basis instead. "
          "Notification 12/2026-Customs (N.T.) of 1 February 2026 added EMIs to the importers allowed deferred payment under the proviso to section 47(1) of the Customs Act; Circular 08/2026-Customs of 28 February 2026 sets the conditions and procedure. "
          "Applications are made online on the AEO India portal and approved by the Directorate of International Customs; the facility runs from 1 April 2026 to 31 March 2028, and approved EMIs are expected to move towards AEO-T2 or AEO-T3 status. "
          "For plants that import regularly, this can release working capital otherwise locked in duty at the port.</strong>"),
    sections=[
        ("/ The scheme at a glance", "What EMI status gives you.",
         table(["Point", "Position"], [
             ["Legal basis", "Notification 12/2026-Customs (N.T.), 1 February 2026 - section 47(1) proviso"],
             ["Procedure", "Circular 08/2026-Customs, 28 February 2026"],
             ["Who", "Importers who are also manufacturers and meet the circular's conditions"],
             ["Benefit", "Clear goods without upfront duty; pay duty monthly"],
             ["Apply", "Online on the AEO India portal; approval by the Directorate of International Customs"],
             ["Window", "Facility from 1 April 2026 to 31 March 2028"],
             ["Expectation", "Progress towards AEO-T2 or AEO-T3 status during the period"],
             ["Related change", "Time limits under the Deferred Payment of Import Duty Rules 2016 amended from 1 March 2026"]])
         + ul("<strong>Foreign companies:</strong> see the " + L("dbi", "doing business in India guide") + ".",
              "<strong>Import basics:</strong> see " + L("iec", "IEC, GST and customs for importers") + ".",
              "<strong>Other routes:</strong> compare " + L("eou", "100% EOU") + " and " + L("sez", "SEZ units") + ".")),
        ("/ How to decide and apply", "Practical points.",
         ul("<strong>Check eligibility:</strong> read the circular's conditions against your manufacturing and compliance record.",
            "<strong>Model the benefit:</strong> compare duty paid at clearance with monthly payment on your import cycle.",
            "<strong>Prepare the data:</strong> keep IEC, GST, manufacturing licences and import history in order before applying.",
            "<strong>Plan the payments:</strong> set up a monthly duty payment routine so the facility is not withdrawn.",
            "<strong>Plan for AEO:</strong> map the steps towards AEO-T2 or AEO-T3 during the scheme period.",
            "<strong>GST side:</strong> IGST on imports and its credit still need to be reconciled.")
         + call_box("customs duty deferral for manufacturers", ["EMI eligibility review",
                                                               "Application on the AEO India portal",
                                                               "Monthly duty payment process",
                                                               "AEO-T2 / T3 roadmap",
                                                               "IGST credit reconciliation"],
                    "IEC, GSTIN, products, import pattern.")
         + sources("Customs Act 1962 section 47; Notification 12/2026-Customs (N.T.) dated 1 February 2026; Circular 08/2026-Customs dated 28 February 2026; Notification 03/2026-Customs; Budget 2026; India Briefing, TaxGuru, Tribune, The Statesman, AngelOne, News On Air, TeamLease RegTech.")),
    ],
    faqs=[("What is the Eligible Manufacturer Importer scheme?", "A customs facility letting approved manufacturer-importers clear goods without upfront duty and pay it monthly."),
          ("What is the legal basis?", "Notification 12/2026-Customs (N.T.) of 1 February 2026 under the proviso to section 47(1), with procedure in Circular 08/2026-Customs."),
          ("How long does the EMI facility run?", "From 1 April 2026 to 31 March 2028."),
          ("Where do I apply?", "Online on the AEO India portal; the Directorate of International Customs approves applications."),
          ("Do I need AEO status?", "Approved EMIs are expected to progressively obtain AEO-T2 or AEO-T3 status during the scheme period."),
          ("What should I send to start?", "WhatsApp +91 78018 87130 or email info@bharatquantumprospera.com with your IEC, GSTIN and import pattern. Or book a call directly.")],
    related=[(P["dbi"], "Doing business in India guide"),
             (P["iec"], "IEC, GST and customs for importers"),
             (P["eou"], "100% EOU scheme"),
             (P["sez"], "SEZ unit setup")],
    cta_h="Importing inputs for your plant in India?", cta_b=C,
    keywords="eligible manufacturer importer scheme, emi scheme customs 2026, deferred customs duty payment india, circular 08/2026 customs, notification 12/2026 customs nt, section 47 deferred payment, aeo portal emi application, customs duty monthly payment manufacturer, deferred payment of import duty rules 2026, budget 2026 customs deferral",
    desc="Eligible Manufacturer Importer (EMI) scheme 2026: approved manufacturer-importers clear goods without upfront customs duty and pay monthly (Notification 12/2026-Customs (N.T.), Circular 08/2026-Customs); apply on the AEO India portal; facility 1 April 2026 to 31 March 2028; path to AEO-T2 / T3.",
    howto={"name": "How to apply for the EMI deferred duty facility", "description": "Check, prepare, apply, operate.", "steps": [
        {"name": "Check", "text": "Match your business against Circular 08/2026 conditions."},
        {"name": "Prepare", "text": "Organise IEC, GST, licences and import data."},
        {"name": "Apply", "text": "Apply online on the AEO India portal."},
        {"name": "Operate", "text": "Pay duty monthly and plan the AEO upgrade."}]})]

for p in PAGES:
    html = page(slug=p["slug"], title=p["title"], description=p["desc"], keywords=p["keywords"], hero_kicker=p["kicker"],
                hero_title_html=f'{p["title"]}, <em>{p["em"]}</em>', hero_lead=p["lead"], sections=p["sections"], faqs=p["faqs"],
                related=[(h, "Related", t) for h, t in p["related"]], cta_headline=p["cta_h"], cta_body=p["cta_b"], howto=p["howto"])
    write_page(p["slug"], html)
print("Batch XI complete")
