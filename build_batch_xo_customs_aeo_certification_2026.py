# -*- coding: utf-8 -*-
"""Batch XO (3 Dec 2026): customs Authorised Economic Operator (AEO) certification in India - 2026 changes: deferred duty payment window for
AEO-T2 and AEO-T3 extended from 15 to 30 days; EMI route towards AEO. Verified from 2+ sources: Budget 2026-27 extended the deferral period
under the Deferred Payment of Import Duty Rules 2016 for AEO Tier-2 and Tier-3 (and authorised public undertakings) from 15 to 30 days
(Thomson Reuters; LKS / Mondaq 'AEO privileges rise, obligations deepen'; ICAI journal; TaxTMI); amendments notified 1 February 2026 with effect
from 1 March 2026, as one commentary reports (TaxTMI / Roedl search summary) - attributed; deferral facility extended to Eligible Manufacturer
Importers, who are expected to progress towards AEO-T2 / T3 (India Briefing; Tribune; site EMI page); LKS commentary notes obligations and
risks grow with privileges - attributed; AEO programme tiers AEO-T1, T2, T3 and AEO-LO for logistics operators (CBIC AEO programme - Circular
33/2016-Customs; commentary) - stated generally; applications on the AEO India portal (site EMI page sources). Payment timing under rule 4
described differently across sources - NOT stated. No fees."""
import advisory_lib as A
from advisory_lib import ul, table, call_box, sources
from build_lib import page, write_page

A.UPDATED = "Last updated: 3 December 2026."
SLUG = "aeo-certification-india-customs-authorised-economic-operator-2026-tier-2-tier-3-deferred-duty-30-days-budget-2026-benefits-obligations-foreign-companies"

P = {
    "emi": "eligible-manufacturer-importer-emi-scheme-deferred-customs-duty-payment-india-2026-section-47-circular-08-2026-aeo-portal-monthly-payment-till-march-2028.html",
    "aar": "customs-advance-ruling-india-validity-extended-three-to-five-years-section-28j-finance-act-2026-caar-classification-valuation-foreign-supplier-importer.html",
    "18a": "correct-bill-of-entry-after-customs-clearance-section-18a-voluntary-revision-of-entries-post-clearance-regulations-2025-self-assess-duty-refund-importers-exporters.html",
    "dbi": "doing-business-in-india-2026-guide-for-foreign-companies-entity-tax-fdi-compliance-repatriation.html",
}
def L(k, t):
    return f'<a href="{P[k]}">{t}</a>'

C = ("WhatsApp +91 78018 87130 or email info@bharatquantumprospera.com with your IEC, import and export volumes, current AEO status (if any) "
     "and your compliance record with customs. Or book a call directly.")
PAGES = [dict(
    slug=SLUG,
    title="AEO Certification in India (2026): Customs Authorised Economic Operator Tiers, Deferred Duty Now 30 Days for AEO-T2 and T3, Benefits and Obligations",
    em="trusted-trader status now buys a longer duty credit window - and more scrutiny.",
    kicker="/ Importers, exporters, foreign-owned manufacturers, logistics operators &middot; Customs &middot; Updated 2026-12-03",
    lead=("<strong>India's Authorised Economic Operator (AEO) programme recognises compliant traders in tiers - AEO-T1, AEO-T2 and AEO-T3, with a separate track for logistics operators. "
          "Budget 2026-27 extended the deferred duty payment window under the Deferred Payment of Import Duty Rules 2016 for AEO Tier-2 and Tier-3 from 15 to 30 days, reported as effective from 1 March 2026, and opened deferral to Eligible Manufacturer Importers who are expected to move towards AEO-T2 or T3. "
          "Commentary notes that as privileges rise, so do obligations and the cost of slipping. "
          "For foreign-owned plants and large importers, AEO status is now a working-capital decision as much as a compliance badge.</strong>"),
    sections=[
        ("/ The programme at a glance", "What AEO status means in 2026.",
         table(["Point", "Position"], [
             ["Programme", "Authorised Economic Operator - customs trusted-trader recognition"],
             ["Tiers", "AEO-T1, AEO-T2, AEO-T3; separate track for logistics operators"],
             ["2026 change", "Deferred duty window for AEO-T2 and T3 extended from 15 to 30 days"],
             ["Effective", "1 March 2026, as one commentary reports"],
             ["Rules", "Deferred Payment of Import Duty Rules 2016, section 47 Customs Act"],
             ["Related", "Eligible Manufacturer Importers get deferral and are expected to progress to AEO-T2 / T3"],
             ["Watch", "Obligations and risks grow with privileges, as commentary notes"]])
         + ul("<strong>Manufacturer-importers:</strong> see the " + L("emi", "EMI scheme") + ".",
              "<strong>Certainty on classification:</strong> see " + L("aar", "customs advance rulings") + ".",
              "<strong>Fixing past entries:</strong> see " + L("18a", "section 18A revision") + ".")),
        ("/ Should you apply - and how to stay eligible", "Practical points.",
         ul("<strong>Assess the cash benefit:</strong> compare duty paid at clearance with a 30-day deferral cycle.",
            "<strong>Check your record:</strong> AEO depends on a clean customs, tax and financial compliance history.",
            "<strong>Build internal controls:</strong> documented procedures for classification, valuation and record keeping.",
            "<strong>Plan the tier:</strong> map steps from T1 towards T2 or T3, or via the EMI route.",
            "<strong>Keep it:</strong> pay deferred duty on time and keep controls current - lapses can cost the status.",
            "<strong>Foreign companies:</strong> see the " + L("dbi", "doing business in India guide") + ".")
         + call_box("AEO certification", ["Eligibility and gap review",
                                          "Internal control documentation",
                                          "Application on the AEO India portal",
                                          "Deferred duty payment process",
                                          "Ongoing compliance monitoring"],
                    "IEC, volumes, current status, compliance record.")
         + sources("Customs Act 1962 section 47; Deferred Payment of Import Duty Rules 2016 as amended in 2026; CBIC AEO programme; Budget 2026-27; Thomson Reuters, Lakshmikumaran & Sridharan (Mondaq), ICAI journal, TaxTMI, India Briefing, Tribune.")),
    ],
    faqs=[("What is AEO certification in India?", "Customs recognition of compliant traders as Authorised Economic Operators, in tiers AEO-T1, T2 and T3, with a separate track for logistics operators."),
          ("What changed for AEOs in 2026?", "Budget 2026-27 extended the deferred duty payment window for AEO-T2 and T3 from 15 to 30 days."),
          ("From when does the 30-day deferral apply?", "From 1 March 2026, as one commentary reports."),
          ("Can non-AEO manufacturers defer duty?", "Eligible Manufacturer Importers can, and are expected to progress towards AEO-T2 or T3."),
          ("Are there downsides to AEO status?", "Commentary notes that obligations and risks grow with the privileges - controls must be maintained."),
          ("What should I send to start?", "WhatsApp +91 78018 87130 or email info@bharatquantumprospera.com with your IEC and import volumes. Or book a call directly.")],
    related=[(P["emi"], "EMI deferred customs duty"),
             (P["aar"], "Customs advance ruling"),
             (P["18a"], "Correct a bill of entry after clearance"),
             (P["dbi"], "Doing business in India guide")],
    cta_h="Thinking about AEO status for your imports?", cta_b=C,
    keywords="aeo certification india 2026, authorised economic operator india, aeo t2 t3 benefits, deferred duty 30 days aeo, budget 2026 aeo changes, deferred payment of import duty rules 2026, aeo india portal application, aeo customs india foreign company, aeo tier 3 india, aeo logistics operator india",
    desc="AEO certification in India 2026: customs Authorised Economic Operator tiers (T1, T2, T3, logistics); Budget 2026-27 extended deferred duty for AEO-T2 and T3 from 15 to 30 days (reported effective 1 March 2026); EMI route towards AEO; obligations grow with privileges.",
    howto={"name": "How to approach AEO certification", "description": "Assess, prepare, apply, maintain.", "steps": [
        {"name": "Assess", "text": "Work out the cash benefit and check your compliance record."},
        {"name": "Prepare", "text": "Document internal controls and procedures."},
        {"name": "Apply", "text": "Apply on the AEO India portal for the right tier."},
        {"name": "Maintain", "text": "Pay deferred duty on time and keep controls current."}]})]

for p in PAGES:
    html = page(slug=p["slug"], title=p["title"], description=p["desc"], keywords=p["keywords"], hero_kicker=p["kicker"],
                hero_title_html=f'{p["title"]}, <em>{p["em"]}</em>', hero_lead=p["lead"], sections=p["sections"], faqs=p["faqs"],
                related=[(h, "Related", t) for h, t in p["related"]], cta_headline=p["cta_h"], cta_body=p["cta_b"], howto=p["howto"])
    write_page(p["slug"], html)
print("Batch XO complete")
