# -*- coding: utf-8 -*-
"""Batch XU (4 Dec 2026): Project Import Scheme (heading 9801 of the Customs Tariff, Project Imports Regulations 1986) - CBIC Instruction
25/2026-Customs dated 2 December 2026. Verified from 2+ sources (TaxGuru; A2Z Taxcorp): decision on registration within 15 days of a complete
application, otherwise deemed registered and reported to the Principal Commissioner / Commissioner; contracts finalised within 60 days of
receipt of complete documents; live contracts mapped in the Project Import Module, preferably within 60 days of the instruction; bond and bank
guarantee monitoring; quarterly reporting. Background: CAG Report No. 27 of 2026 noted the 1986 Regulations prescribe no timelines for
registration or completion (TaxGuru; CAG press release) - attributed; CAG revenue figure NOT restated. Concessional duty rates under heading
9801 vary by project - NOT stated. No fees."""
import advisory_lib as A
from advisory_lib import ul, table, call_box, sources
from build_lib import page, write_page

A.UPDATED = "Last updated: 4 December 2026."
SLUG = "project-import-scheme-india-heading-9801-registration-15-days-deemed-finalisation-60-days-cbic-instruction-25-2026-foreign-manufacturers"

P = {
    "pli": "india-pli-scheme-foreign-manufacturer-2026.html",
    "emi": "eligible-manufacturer-importer-emi-scheme-deferred-customs-duty-payment-india-2026-section-47-circular-08-2026-aeo-portal-monthly-payment-till-march-2028.html",
    "aar": "customs-advance-ruling-india-validity-extended-three-to-five-years-section-28j-finance-act-2026-caar-classification-valuation-foreign-supplier-importer.html",
    "dbi": "doing-business-in-india-2026-guide-for-foreign-companies-entity-tax-fdi-compliance-repatriation.html",
}
def L(k, t):
    return f'<a href="{P[k]}">{t}</a>'

C = ("WhatsApp +91 78018 87130 or email info@bharatquantumprospera.com with the project, the importing entity, the contract value band, "
     "the port of import and the stage of registration or finalisation. Or book a call directly.")
PAGES = [dict(
    slug=SLUG,
    title="Project Imports Under Customs Heading 9801 (2026): Registration Decided in 15 Days or Deemed, Finalisation in 60 Days - CBIC Instruction 25/2026",
    em="a faster, time-bound route for plant and machinery imports for new projects.",
    kicker="/ Foreign manufacturers, EPC contractors, power, infrastructure and industrial projects &middot; Customs &middot; Updated 2026-12-04",
    lead=("<strong>The Project Import Scheme lets machinery, equipment and components for an industrial plant or project be imported under a single classification, heading 9801 of the Customs Tariff, once the contract is registered with customs under the Project Imports Regulations 1986. "
          "CBIC Instruction 25/2026-Customs dated 2 December 2026, as reported, now asks field formations to decide registration within 15 days of a complete application - failing which the contract is deemed registered - and to finalise contracts within 60 days of receiving complete documents. "
          "Live contracts are to be mapped in the Project Import Module, with bond and bank guarantee monitoring and quarterly reporting. "
          "The timelines follow a CAG audit that noted the 1986 Regulations set no time limits for registration or completion.</strong>"),
    sections=[
        ("/ The instruction at a glance", "What changes for project importers.",
         table(["Point", "Position"], [
             ["Scheme", "Project imports under heading 9801, Customs Tariff; Project Imports Regulations 1986"],
             ["Instruction", "25/2026-Customs, 2 December 2026, as reported"],
             ["Registration", "Decision within 15 days of a complete application"],
             ["If not decided", "Contract deemed registered; reported to the Principal Commissioner or Commissioner"],
             ["Finalisation", "Within 60 days of receipt of complete documents"],
             ["Monitoring", "Project Import Module mapping, bond and bank guarantee tracking, quarterly reporting"],
             ["Background", "CAG Report No. 27 of 2026 noted no prescribed timelines"]])
         + ul("<strong>Manufacturing incentives:</strong> see " + L("pli", "PLI scheme for foreign manufacturers") + ".",
              "<strong>Deferred duty:</strong> see " + L("emi", "Eligible Manufacturer Importer scheme") + ".",
              "<strong>Classification certainty:</strong> see " + L("aar", "customs advance rulings") + ".")),
        ("/ How to use the faster timelines", "Practical points.",
         ul("<strong>File a complete application:</strong> the 15-day clock runs only from a complete application.",
            "<strong>Track the deemed date:</strong> keep proof of the filing date in case registration is deemed.",
            "<strong>Keep import records tidy:</strong> bills of entry, contract amendments and end-use evidence speed finalisation.",
            "<strong>Close out on time:</strong> submit reconciliation documents promptly so the 60-day finalisation can run.",
            "<strong>Release security:</strong> follow up bonds and bank guarantees after finalisation.",
            "<strong>Foreign companies:</strong> see the " + L("dbi", "doing business in India guide") + ".")
         + call_box("project imports", ["Contract registration application",
                                        "Import documentation and tracking",
                                        "Reconciliation and finalisation",
                                        "Bond and bank guarantee release",
                                        "Customs and GST credit alignment"],
                    "Project, importer, port, stage.")
         + sources("Customs Tariff Act 1975, heading 9801; Project Imports Regulations 1986; CBIC Instruction 25/2026-Customs (2 December 2026); CAG Report No. 27 of 2026; TaxGuru, A2Z Taxcorp.")),
    ],
    faqs=[("What is the Project Import Scheme?", "A customs facility under heading 9801 that lets goods for an industrial plant or project be imported under one classification once the contract is registered under the Project Imports Regulations 1986."),
          ("How quickly must customs decide registration now?", "Within 15 days of a complete application under Instruction 25/2026-Customs, as reported; otherwise the contract is deemed registered."),
          ("How long does finalisation take?", "Contracts are to be finalised within 60 days of receipt of complete documents."),
          ("Why the new timelines?", "A CAG audit (Report No. 27 of 2026) noted the 1986 Regulations set no time limits for registration or completion."),
          ("Does this change the duty rate?", "No - the instruction is about process timelines; rates under heading 9801 depend on the project."),
          ("What should I send to start?", "WhatsApp +91 78018 87130 or email info@bharatquantumprospera.com with the project and stage. Or book a call directly.")],
    related=[(P["pli"], "PLI scheme for foreign manufacturers"),
             (P["emi"], "EMI deferred customs duty"),
             (P["aar"], "Customs advance ruling"),
             (P["dbi"], "Doing business in India guide")],
    cta_h="Importing machinery for a new plant or project?", cta_b=C,
    keywords="project import scheme india, heading 9801 customs, project import registration 15 days, project import finalisation 60 days, cbic instruction 25/2026 customs, project imports regulations 1986, deemed registration project import, project import module, plant machinery import india customs, cag project imports audit 2026",
    desc="Project imports under customs heading 9801: CBIC Instruction 25/2026-Customs (2 December 2026) - registration decided within 15 days of a complete application or deemed registered, finalisation within 60 days of complete documents, Project Import Module mapping and guarantee monitoring.",
    howto={"name": "How to move a project import contract faster", "description": "Apply, track, import, finalise.", "steps": [
        {"name": "Apply", "text": "File a complete registration application with the contract and documents."},
        {"name": "Track", "text": "Note the 15-day date for deemed registration."},
        {"name": "Import", "text": "Import under heading 9801 against the registered contract."},
        {"name": "Finalise", "text": "Submit reconciliation documents for finalisation within 60 days."}]})]

for p in PAGES:
    html = page(slug=p["slug"], title=p["title"], description=p["desc"], keywords=p["keywords"], hero_kicker=p["kicker"],
                hero_title_html=f'{p["title"]}, <em>{p["em"]}</em>', hero_lead=p["lead"], sections=p["sections"], faqs=p["faqs"],
                related=[(h, "Related", t) for h, t in p["related"]], cta_headline=p["cta_h"], cta_body=p["cta_b"], howto=p["howto"])
    write_page(p["slug"], html)
print("Batch XU complete")
