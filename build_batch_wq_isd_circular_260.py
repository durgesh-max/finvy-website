# -*- coding: utf-8 -*-
"""Batch WQ (2 Dec 2026): Input Service Distributor (ISD) after CBIC Circular 260/06/2026-GST dated 26 October 2026 (seven ISD issues,
57th GST Council). Verified from 2+ sources: issued under section 168(1) on seven practical ISD issues (circular copies on caalley / abcaus
/ a2ztaxcorp; A2Z Taxcorp; TeamLease RegTech; CorpLawUpdates; CalcGuru; Taxscan; TaxGuru); no bar on obtaining more than one ISD
registration for each separately registered vertical or place of business in a State, and a registrant receiving input-service invoices
for distinct persons should take ISD registration (CalcGuru; Taxscan; commentary); invoices issued under rule 54(1A) from a same-PAN,
same-State registration to the ISD only transfer credit and are not outward supplies - to be excluded from turnover and net ITC when
computing refunds (Taxscan headline; TaxGuru; CalcGuru); the transferor passes the entire relevant reverse-charge credit to the ISD and
reversals are made by the eventual recipients (TeamLease; commentary); section 20 and rule 39 unchanged, penalty for wrong distribution
under section 122 (CalcGuru) - attributed; no effective date stated in the circular, as commentary notes. ISD mandatory from 1 April 2025
per site cross-charge page. No fees, no penalty amounts."""
import advisory_lib as A
from advisory_lib import ul, table, call_box, sources
from build_lib import page, write_page

A.UPDATED = "Last updated: 2 December 2026."
SLUG = "input-service-distributor-isd-circular-260-06-2026-gst-more-than-one-isd-per-state-rule-54-1a-transfer-invoices-refund-turnover-rcm-credit-multi-state-business"

P = {
    "cross": "gst-cross-charge-head-office-branch-circular-199-2023-isd-mandatory-1-april-2025-distinct-persons-2026.html",
    "multi": "gst-multistate-registration-master-trn-one-pan-multiple-states-gstn-advisory-1-october-2026-common-registration-information-normal-taxpayers.html",
    "refund": "gst-refund-for-exporters-igst-paid-or-lut-unused-itc-rfd-01-shipping-bill-time-limit-documents-2026.html",
    "nov": "gst-changes-from-1-november-2026-57th-gst-council-cbic-circulars.html",
}
def L(k, t):
    return f'<a href="{P[k]}">{t}</a>'

C = ("WhatsApp +91 78018 87130 or email info@bharatquantumprospera.com with your GSTINs by State, how common service invoices are received "
     "today and any refund claim or notice involving ISD credit. Or book a call directly.")
PAGES = [dict(
    slug=SLUG,
    title="Input Service Distributor (ISD) After Circular 260/06/2026-GST (2026): More Than One ISD Per State, Rule 54(1A) Transfer Invoices Out of the Refund Formula, Reverse-Charge Credit and What Multi-State Businesses Should Check",
    em="the ISD rules for groups with several GSTINs just got clearer - and refund maths may change.",
    kicker="/ Multi-State businesses, groups with several GSTINs and exporters &middot; GST input credit &middot; Updated 2026-12-02",
    lead=("<strong>CBIC Circular 260/06/2026-GST of 26 October 2026 answers seven practical questions on the Input Service Distributor (ISD) mechanism. "
          "There is no bar on taking more than one ISD registration for each separately registered vertical or place of business in a State, and a registrant that receives input-service invoices for distinct persons should hold an ISD registration. "
          "Invoices issued under rule 54(1A) from a same-PAN, same-State registration to the ISD only transfer credit and are not outward supplies, so commentary says they should be left out of turnover and net ITC when computing refunds. "
          "The transferor passes the full reverse-charge credit to the ISD and the recipients make any reversals; section 20 and rule 39 are unchanged.</strong>"),
    sections=[
        ("/ The clarifications at a glance", "What Circular 260 settles.",
         table(["Point", "Position"], [
             ["Circular", "260/06/2026-GST, 26 October 2026, under section 168(1)"],
             ["ISD registrations per State", "More than one allowed - one for each separately registered vertical or place of business"],
             ["Who must register as ISD", "A registrant receiving input-service invoices for distinct persons"],
             ["Rule 54(1A) transfer invoices", "Credit transfer only, not outward supplies"],
             ["Refund formula", "Leave transfer invoices out of turnover and net ITC, as commentary notes"],
             ["Reverse-charge credit", "Passed in full to the ISD; reversals by the eventual recipients"],
             ["Law unchanged", "Section 20 and rule 39; wrong distribution still under section 122, as reported"]])
         + ul("<strong>ISD and cross-charge basics:</strong> see " + L("cross", "cross-charge and mandatory ISD") + ".",
              "<strong>Registering in several States:</strong> see " + L("multi", "GST multistate registration") + ".",
              "<strong>Other October circulars:</strong> see " + L("nov", "GST changes from 1 November 2026") + ".")),
        ("/ What multi-State businesses should check", "Practical points.",
         ul("<strong>Map common services:</strong> list which invoices are common and which GSTIN receives them.",
            "<strong>Registration structure:</strong> decide whether separate ISD registrations per vertical make sense.",
            "<strong>Refund claims:</strong> recompute pending refunds without rule 54(1A) transfer invoices - see " + L("refund", "GST refunds for exporters") + ".",
            "<strong>Reverse-charge services:</strong> pass the full credit to the ISD and track reversals at recipient level.",
            "<strong>Distribution basis:</strong> keep working papers for the rule 39 allocation each month.",
            "<strong>Pending notices:</strong> commentary says pending show cause notices should be decided in line with the circular.")
         + call_box("ISD and multi-State GST", ["ISD registration review",
                                                "Monthly distribution working",
                                                "Refund recomputation",
                                                "Reverse-charge credit flow",
                                                "Notice replies on ISD credit"],
                    "GSTINs, invoice flow, refunds, notices.")
         + sources("CBIC Circular 260/06/2026-GST dated 26 October 2026; CGST Act sections 2(61), 20, 25 and 122; CGST Rules rules 39 and 54(1A); A2Z Taxcorp, TeamLease RegTech, CorpLawUpdates, CalcGuru, Taxscan, TaxGuru, Lakshmikumaran & Sridharan.")),
    ],
    faqs=[("Can a business have more than one ISD registration in a State?", "Yes. Circular 260/06/2026-GST says there is no bar on more than one ISD registration for each separately registered vertical or place of business."),
          ("Are rule 54(1A) invoices to the ISD outward supplies?", "No. They only transfer credit within the same PAN and State and are not outward supplies."),
          ("How does this affect GST refunds?", "Commentary says rule 54(1A) transfer invoices should be excluded from turnover and net ITC when computing refunds."),
          ("Who reverses credit on reverse-charge services distributed by an ISD?", "The transferor passes the full credit to the ISD and the eventual recipients make any reversals."),
          ("Did Circular 260 change section 20 or rule 39?", "No, as reported - the distribution rules and penalty provisions are unchanged."),
          ("What should I send to start?", "WhatsApp +91 78018 87130 or email info@bharatquantumprospera.com with your GSTINs and invoice flow. Or book a call directly.")],
    related=[(P["cross"], "Cross-charge and mandatory ISD"),
             (P["multi"], "GST multistate registration"),
             (P["refund"], "GST refunds for exporters"),
             (P["nov"], "GST changes from 1 November 2026")],
    cta_h="Running ISD across several GSTINs?", cta_b=C,
    keywords="circular 260/06/2026, input service distributor gst 2026, more than one isd registration same state, rule 54(1a) transfer invoice, isd refund turnover net itc, isd reverse charge credit, isd circular cbic october 2026, multi state gst isd, rule 39 distribution, isd registration vertical",
    desc="ISD after CBIC Circular 260/06/2026-GST (26 October 2026): more than one ISD registration per State allowed per separately registered vertical or place; rule 54(1A) transfer invoices are not outward supplies and stay out of the refund formula as commentary notes; reverse-charge credit passed fully to the ISD; section 20 and rule 39 unchanged.",
    howto={"name": "How multi-State businesses should apply Circular 260", "description": "Map, structure, recompute, document.", "steps": [
        {"name": "Map", "text": "List common service invoices and the receiving GSTINs."},
        {"name": "Structure", "text": "Decide the ISD registrations needed in each State."},
        {"name": "Recompute", "text": "Recheck refund claims without transfer invoices."},
        {"name": "Document", "text": "Keep monthly rule 39 distribution working papers."}]})]

for p in PAGES:
    html = page(slug=p["slug"], title=p["title"], description=p["desc"], keywords=p["keywords"], hero_kicker=p["kicker"],
                hero_title_html=f'{p["title"]}, <em>{p["em"]}</em>', hero_lead=p["lead"], sections=p["sections"], faqs=p["faqs"],
                related=[(h, "Related", t) for h, t in p["related"]], cta_headline=p["cta_h"], cta_body=p["cta_b"], howto=p["howto"])
    write_page(p["slug"], html)
print("Batch WQ complete")
