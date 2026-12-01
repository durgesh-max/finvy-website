# -*- coding: utf-8 -*-
"""Batch WD (1 Dec 2026): Setting up and running an SEZ unit in India. Verified: unit proposals considered by the Unit Approval Committee
(UAC) of the SEZ, with Letter of Approval issued by the Development Commissioner (MEPZ / SEEPZ UAC agendas; SEZ Rules 2006 rules 18-19);
LOA format (Form G) - acceptance within 45 days of issue, valid for five years from commencement of production (MEPZ Form G; worldtradescanner
copy of SEZ Rules); unit must be net foreign exchange (NFE) positive, calculated cumulatively over five years under rule 53 (Public
Accounts Committee report; Taxaj; IFSCA SEZ compliance FAQ booklet); Annual Performance Report filed on SEZ Online and reviewed by the UAC
(UAC agendas; Taxaj); supplies to SEZ units / developers are zero-rated under section 16 of the IGST Act (site LUT page; widely reported);
section 10AA deduction under the 1961 Act available only to units that began operations by 31 March 2020, as reported (Taxaj; commentary)
- attributed; no 2025 Act section number stated. No fees, no proposed DESH law."""
import advisory_lib as A
from advisory_lib import ul, table, call_box, sources
from build_lib import page, write_page

A.UPDATED = "Last updated: 1 December 2026."
SLUG = "sez-unit-setup-india-2026-letter-of-approval-unit-approval-committee-nfe-positive-five-years-rule-53-annual-performance-report-gst-zero-rated-foreign-company"

P = {
    "lut": "is-lut-mandatory-for-export-of-goods-gst-rfd-11-rule-96a-export-without-igst-vs-igst-refund-3-months-sez-eligibility-2026.html",
    "exp": "gst-on-export-of-services-lut-without-lut-invoice-format-refund-freelancer-startup-2026.html",
    "dbg": "doing-business-in-india-2026-guide-for-foreign-companies-entity-tax-fdi-compliance-repatriation.html",
    "refund": "gst-refund-for-exporters-igst-paid-or-lut-unused-itc-rfd-01-shipping-bill-time-limit-documents-2026.html",
}
def L(k, t):
    return f'<a href="{P[k]}">{t}</a>'

C = ("WhatsApp +91 78018 87130 or email info@bharatquantumprospera.com with the SEZ you are considering, the business activity, "
     "expected exports and imports, and whether you already hold a Letter of Approval. Or book a call directly.")
PAGES = [dict(
    slug=SLUG,
    title="SEZ Unit Setup in India (2026): Letter of Approval, Unit Approval Committee, Net Foreign Exchange Over Five Years Under Rule 53, Annual Performance Report and GST Zero-Rating for Foreign Companies and Exporters",
    em="the approval is the start - staying NFE positive for five years is the real test.",
    kicker="/ Foreign companies, exporters, IT and manufacturing units &middot; Special Economic Zones &middot; Updated 2026-12-01",
    lead=("<strong>A unit in a Special Economic Zone is approved by the zone's Unit Approval Committee, and the Development Commissioner then issues a Letter of Approval that the unit must accept within 45 days; the approval runs for five years from the start of production or operations. "
          "In return for duty-free imports and zero-rated GST on supplies it receives, the unit must stay net foreign exchange positive, measured cumulatively over five years under rule 53 of the SEZ Rules 2006, and report each year through an Annual Performance Report on SEZ Online. "
          "The old income-tax holiday under section 10AA is reported to be limited to units that began operations by 31 March 2020, so new units should plan on the regular tax position.</strong>"),
    sections=[
        ("/ The SEZ unit at a glance", "Approval, obligations and reporting.",
         table(["Point", "Position"], [
             ["Who approves", "Unit Approval Committee of the SEZ; Letter of Approval issued by the Development Commissioner"],
             ["Accepting the LOA", "Within 45 days of issue"],
             ["LOA validity", "Five years from commencement of production or operations"],
             ["Core obligation", "Net foreign exchange positive, cumulatively over five years (rule 53)"],
             ["Annual reporting", "Annual Performance Report on SEZ Online, reviewed by the UAC"],
             ["GST on inward supplies", "Supplies to SEZ units are zero-rated under section 16 of the IGST Act"],
             ["Income-tax holiday", "Section 10AA (1961 Act) reported as limited to units starting by 31 March 2020"]])
         + ul("<strong>Zero-rated supplies:</strong> see " + L("lut", "LUT and SEZ supplies") + ".",
              "<strong>Service exporters:</strong> see " + L("exp", "GST on export of services") + ".",
              "<strong>Refunds:</strong> see " + L("refund", "GST refunds for exporters") + ".")),
        ("/ What foreign companies and exporters should plan", "Practical points.",
         ul("<strong>Entity first:</strong> the SEZ unit usually sits inside an Indian company - see the " + L("dbg", "doing-business guide") + ".",
            "<strong>Model the NFE:</strong> project exports against imports, royalty and other outflows for the full five years before applying.",
            "<strong>Track monthly:</strong> keep NFE working papers that match what goes into the Annual Performance Report.",
            "<strong>Domestic sales:</strong> sales into India from the unit carry duties and conditions - plan them in advance.",
            "<strong>Tax position:</strong> new units should not assume the old section 10AA holiday - budget for regular corporate tax.",
            "<strong>Changes:</strong> new activities, expansion or exit usually need UAC approval first.")
         + call_box("SEZ unit setup and compliance", ["Entity and SEZ feasibility review",
                                                      "NFE projection and tracking",
                                                      "Annual Performance Report support",
                                                      "GST zero-rating and refunds",
                                                      "Tax and transfer pricing planning"],
                    "Zone, activity, export and import plan, LOA status.")
         + sources("Special Economic Zones Act 2005 and SEZ Rules 2006 (rules 18, 19 and 53); Letter of Approval format (Form G, MEPZ); MEPZ and SEEPZ Unit Approval Committee agendas and minutes; IFSCA SEZ compliance FAQ booklet; IGST Act section 16; Public Accounts Committee report; Taxaj.")),
    ],
    faqs=[("Who approves an SEZ unit?", "The Unit Approval Committee of the zone considers the proposal, and the Development Commissioner issues the Letter of Approval."),
          ("How long is an SEZ Letter of Approval valid?", "Five years from commencement of production or operations; it must be accepted within 45 days of issue."),
          ("What is the NFE requirement for an SEZ unit?", "The unit must be net foreign exchange positive, calculated cumulatively over five years under rule 53 of the SEZ Rules 2006."),
          ("Is GST charged on supplies to an SEZ unit?", "Supplies to SEZ units are zero-rated under section 16 of the IGST Act."),
          ("Is the section 10AA tax holiday still available?", "It is reported to be limited to units that began operations by 31 March 2020, so new units should plan for regular tax."),
          ("What should I send to start?", "WhatsApp +91 78018 87130 or email info@bharatquantumprospera.com with the zone, activity and export plan. Or book a call directly.")],
    related=[(P["lut"], "LUT and SEZ supplies"),
             (P["exp"], "GST on export of services"),
             (P["refund"], "GST refunds for exporters"),
             (P["dbg"], "Doing business in India guide")],
    cta_h="Planning an SEZ unit in India?", cta_b=C,
    keywords="sez unit setup india, sez letter of approval validity, unit approval committee sez, nfe positive five years sez, rule 53 sez rules, sez annual performance report, sez online apr, gst zero rated supply to sez, section 10aa sunset 31 march 2020, foreign company sez india",
    desc="SEZ unit setup in India 2026: Unit Approval Committee approval, Letter of Approval accepted within 45 days and valid five years from commencement, NFE positive cumulatively over five years under rule 53, Annual Performance Report on SEZ Online, GST zero-rating under IGST section 16, section 10AA limited to units starting by 31 March 2020 as reported.",
    howto={"name": "How to set up an SEZ unit", "description": "Plan, apply, accept, report.", "steps": [
        {"name": "Plan", "text": "Model five-year exports, imports and NFE."},
        {"name": "Apply", "text": "Submit the unit proposal for UAC consideration."},
        {"name": "Accept", "text": "Accept the Letter of Approval within 45 days."},
        {"name": "Report", "text": "File the Annual Performance Report and track NFE."}]})]

for p in PAGES:
    html = page(slug=p["slug"], title=p["title"], description=p["desc"], keywords=p["keywords"], hero_kicker=p["kicker"],
                hero_title_html=f'{p["title"]}, <em>{p["em"]}</em>', hero_lead=p["lead"], sections=p["sections"], faqs=p["faqs"],
                related=[(h, "Related", t) for h, t in p["related"]], cta_headline=p["cta_h"], cta_body=p["cta_b"], howto=p["howto"])
    write_page(p["slug"], html)
print("Batch WD complete")
