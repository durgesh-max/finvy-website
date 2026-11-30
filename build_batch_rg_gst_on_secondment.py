# -*- coding: utf-8 -*-
"""Batch RG (30 Nov 2026): GST on secondment of employees from a foreign group company to India - Supreme Court in Northern Operating
Systems (May 2022, service tax) looked at substance over form and treated the overseas group company as providing manpower supply to the
Indian entity on the facts; GST authorities then issued many show cause notices on secondment; CBIC Instruction 05/2023-GST (13 December
2023) asked field formations not to apply the ruling mechanically and to examine facts case by case; CBIC Circular 210/4/2024-GST (26 June
2024) on valuation of import of services by a related person - where the overseas related party raises no invoice and the Indian entity
is eligible for full input tax credit, the value of supply may be deemed nil (open market value under the valuation rule second proviso),
so no GST is leviable - and where invoices are raised, the invoice value can be accepted; Delhi High Court (Metal One Corporation) quashed
secondment show cause notices as futile in light of the circular; entities not eligible for full ITC (exempt supplies, blocked credits) are
outside the nil-value relief; income tax side - reimbursement of seconded employees' salary can raise PE and TDS questions for the foreign
company and transfer pricing for the Indian entity; employees - salary TDS in India, social security / certificate of coverage (site PF for
foreign employees page); Income-tax Act, 2025 from 1 April 2026 - continues under new section numbers.
Demand: sweep ac335 (30 Nov 2026): 'gst impact on secondment', 'is secondment allowance taxable' (0.33); secondment only mentioned in passing
on the import of services RCM page; foreign MNCs with Indian subsidiaries are the site's core audience. User steer 19 Nov 2026 (foreign
client content) and 26 Nov 2026.
Facts (verified by web search 30 Nov 2026 - Trilegal analysis of secondment under GST post NOS ruling and Circular 210/4/2024, Taxmann on CBIC
instructions on seconded employees and on applicability of the NOS decision, Mondaq / Acuity Law on Instruction 05/2023-GST, Metalegal and
MBG Corp notes, TaxTMI). Circular text not quoted directly - secondary sources; Delhi HC appeal status not checked. No prices or fees; no portal
menu paths. advisory_lib.contact() is not used."""
import advisory_lib as A
from advisory_lib import ul, table, call_box, sources
from build_lib import page, write_page

A.UPDATED = "Last updated: 30 November 2026."
SLUG = "gst-on-secondment-of-employees-india-foreign-group-company-northern-operating-systems-circular-210-2024-nil-value-full-itc-pe-tds-transfer-pricing-2026"

C = ("WhatsApp +91 78018 87130 or email info@bharatquantumprospera.com with the secondment agreement, cost recharge invoices or "
     "arrangements, details of who employs, controls and pays the seconded staff, the Indian entity's ITC position, and any GST "
     "or income tax notice received. Or book a call directly.")
PAGES = [dict(
    slug=SLUG,
    title="GST on Secondment of Employees to India (2026): Northern Operating Systems, Circular 210/2024 Nil Value With Full ITC, Notices, PE and TDS",
    em="the Supreme Court raised the risk - Circular 210 lowered it for most.",
    kicker="/ Foreign group companies, Indian subsidiaries, CFOs and HR &middot; GST and cross-border tax &middot; Updated 2026-11-30",
    lead=("<strong>After the Supreme Court's Northern Operating Systems ruling in May 2022, GST officers issued notices treating secondment of overseas employees to Indian entities as an import of manpower services. "
          "CBIC then told field officers not to apply the ruling mechanically, and Circular 210/4/2024 provides that where the overseas related party raises no invoice and the Indian entity can claim full input tax credit, the value can be treated as nil. "
          "The Delhi High Court has quashed secondment notices on that basis - but entities without full ITC, and the income tax side, still need care.</strong>"),
    sections=[
        ("/ Where things stand", "Rulings, instructions and circulars.",
         table(["Development", "Effect"], [
             ["Supreme Court - Northern Operating Systems (May 2022)", "Substance over form; secondment treated as manpower supply on the facts (service tax)"],
             ["CBIC Instruction 05/2023-GST (13 December 2023)", "Examine each case on facts; no mechanical application"],
             ["Circular 210/4/2024-GST (26 June 2024)", "No invoice + full ITC eligibility: value may be deemed nil; invoice value accepted where raised"],
             ["Delhi High Court (Metal One Corporation)", "Secondment notices quashed as futile in light of the circular"],
             ["Entities without full ITC", "Nil-value relief may not apply - GST under reverse charge on value"]])
         + ul("<strong>Check your ITC position:</strong> exempt supplies, blocked credits or partial reversal can take you outside the relief.",
              "<strong>Secondary sources:</strong> this summary relies on law-firm analyses of the circular - review the circular text and your facts before relying on it.")),
        ("/ Practical points", "GST, income tax and payroll together.",
         ul("<strong>Agreements:</strong> document who employs, controls and can terminate the seconded staff, and how costs flow.",
            "<strong>Invoices:</strong> decide whether the overseas entity raises cost recharge invoices - it changes the GST value and documentation.",
            "<strong>Notices:</strong> reply to old show cause notices citing the instruction, the circular and High Court rulings.",
            "<strong>PE and TDS:</strong> salary reimbursements to the foreign company can raise permanent establishment and withholding questions.",
            "<strong>Transfer pricing:</strong> recharges are related-party transactions - benchmark and report them.",
            "<strong>Employees:</strong> India salary TDS, residency, and social security or certificate of coverage need to line up.")
         + call_box("Secondment tax help", ["GST exposure review under Circular 210",
                                            "Replies to secondment show cause notices",
                                            "Secondment agreement and recharge structure",
                                            "PE, TDS and transfer pricing check",
                                            "Expat payroll and social security"],
                    "Agreement, recharges, control and pay details, ITC position, notices.")
         + sources("CGST Act and valuation rules for related-party supplies; Supreme Court in CC, CE & ST v. Northern Operating Systems (May 2022); CBIC Instruction 05/2023-GST and Circular 210/4/2024-GST as analysed by Trilegal, Taxmann, Mondaq / Acuity Law, Metalegal and MBG Corp; Delhi High Court (Metal One Corporation); site import of services RCM, transfer pricing, expat tax and PF for foreign employees pages.")),
    ],
    faqs=[("Is GST payable on secondment of employees to India?", "It can be, as an import of manpower services after the Northern Operating Systems ruling. But under Circular 210/4/2024, where no invoice is raised and the Indian entity can claim full ITC, the value may be treated as nil."),
          ("What did the Supreme Court decide in Northern Operating Systems?", "In May 2022, looking at substance over form, it treated the overseas group company as supplying manpower to the Indian entity on the facts (under service tax)."),
          ("What does Circular 210/4/2024 say about secondment?", "For related-party imports of services, where no invoice is raised and the recipient is eligible for full ITC, the value can be deemed nil; where an invoice is raised, the invoice value can be accepted."),
          ("Are old secondment GST notices still valid?", "The Delhi High Court quashed secondment notices as futile in light of the circular. Each case still depends on facts and ITC eligibility."),
          ("Does secondment create income tax issues for the foreign company?", "It can raise permanent establishment and TDS questions on reimbursements, and transfer pricing for the Indian entity."),
          ("What should I send to start?", "WhatsApp +91 78018 87130 or email info@bharatquantumprospera.com with the agreement, recharges, control and pay details, ITC position and notices. Or book a call directly.")],
    related=[("gst-reverse-charge-import-of-services-india-rcm-self-invoice-itc-2026.html", "GST reverse charge on import of services"),
             ("transfer-pricing-safe-harbour-vs-apa-india-2026-15-5-percent-it-services-form-49-advance-pricing-agreement.html", "Transfer pricing safe harbour and APA"),
             ("expat-tax-india-foreign-employee-residency-rnor-salary-pf-dtaa-2026.html", "Expat tax in India"),
             ("pf-for-foreign-employees-india-international-worker-epf-calculation-full-salary-certificate-of-coverage-2026.html", "PF for foreign employees")],
    cta_h="Seconding staff to India?", cta_b=C,
    keywords="gst on secondment, gst impact on secondment, secondment of employees gst india, northern operating systems gst, circular 210/4/2024 secondment, secondment nil value full itc, secondment show cause notice, expat secondment tax india, secondment pe risk india, secondment transfer pricing",
    desc="GST on secondment of employees to India: Supreme Court Northern Operating Systems (May 2022) manpower supply; CBIC Instruction 05/2023 case-by-case; Circular 210/4/2024 nil value where no invoice and full ITC; Delhi HC quashed notices; PE, TDS, transfer pricing and payroll points.",
    howto={"name": "How to manage GST on secondment", "description": "Review, value, respond, align.", "steps": [
        {"name": "Review the arrangement", "text": "Agreement, control, pay flow and recharges."},
        {"name": "Check ITC and value", "text": "Apply Circular 210 - nil value if no invoice and full ITC; else invoice value."},
        {"name": "Respond to notices", "text": "Cite the instruction, circular and High Court rulings."},
        {"name": "Align income tax", "text": "Check PE, TDS on reimbursements and transfer pricing."}]})]

for p in PAGES:
    html = page(slug=p["slug"], title=p["title"], description=p["desc"], keywords=p["keywords"], hero_kicker=p["kicker"],
                hero_title_html=f'{p["title"]}, <em>{p["em"]}</em>', hero_lead=p["lead"], sections=p["sections"], faqs=p["faqs"],
                related=[(h, "Related", t) for h, t in p["related"]], cta_headline=p["cta_h"], cta_body=p["cta_b"], howto=p["howto"])
    write_page(p["slug"], html)
print("Batch RG complete")
