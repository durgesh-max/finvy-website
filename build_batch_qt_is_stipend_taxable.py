# -*- coding: utf-8 -*-
"""Batch QT (30 Nov 2026): Is stipend taxable in India - scholarships granted to meet the cost of education are exempt (old section
10(16)); whether a stipend is a scholarship depends on substance: a payment principally for services under an employer-employee
relationship is taxable (salary or other income), while a payment linked to an educational course can qualify; PG medical stipends are
contested - Delhi ITAT held a PG medical student's stipend during MS course and compulsory residency exempt under 10(16) (reported
2026, about 18.34 lakh), while other views and some departmental responses treat it as taxable / subject to TDS; after the course, pay as
junior / senior resident or medical officer under an employment contract is salary; internship stipends paid by companies to students
are usually treated as salary (TDS if above the exemption limit) or income from other sources; research fellowships are often claimed as
scholarships - facts decide; in practice, under the new regime the rebate makes many stipends tax-free - but report in the ITR, claim
refund of TDS, and keep course / offer documents; from Tax Year 2026-27 the scholarship exemption continues under new section numbers of
the Income-tax Act, 2025.
Demand: sweep ac328 (30 Nov 2026) - 'income tax on pg stipend' (0.50), 'tax on stipend' seeds; site has no stipend page. PG medical
residents, interns and research scholars need a CA for return filing and TDS refunds, especially where a notice or TDS mismatch arises.
User steer 26 Nov 2026.
Facts (verified by web search 30 Nov 2026 - Studycafe and the420 on Delhi ITAT PG medical stipend ruling, Taxguru, Medical Dialogues on
departmental clarification, Outlook Money on student stipends, ClearTax on stipend taxability, Taxwink contrary view, TaxTMI forum).
No CBDT circular asserted; rebate limits not quoted; no prices or fees; no portal menu paths. advisory_lib.contact() is not used."""
import advisory_lib as A
from advisory_lib import ul, table, call_box, sources
from build_lib import page, write_page

A.UPDATED = "Last updated: 30 November 2026."
SLUG = "is-stipend-taxable-in-india-pg-medical-resident-stipend-internship-stipend-scholarship-exemption-section-10-16-itat-ruling-tds-itr-2026"

C = ("WhatsApp +91 78018 87130 or email info@bharatquantumprospera.com with your offer or admission letter, the stipend terms "
     "(course-linked or service-linked), Form 16 or payment statements, Form 26AS / AIS showing TDS, and any notice received. "
     "Or book a call directly.")
PAGES = [dict(
    slug=SLUG,
    title="Is Stipend Taxable in India? (2026): PG Medical Resident Stipend, Internship Stipend, the Scholarship Exemption and the ITAT Ruling",
    em="it depends on whether you are paid to study or paid to work.",
    kicker="/ PG medical residents, interns, research scholars, students &middot; Income tax &middot; Updated 2026-11-30",
    lead=("<strong>Scholarships granted to meet the cost of education are exempt from income tax, but a stipend is exempt only if it is really a scholarship. "
          "A payment mainly for services under an employer-employee relationship - most corporate internship stipends and pay after a medical course - is taxable. "
          "PG medical stipends are contested: the Delhi tribunal recently held one exempt as linked to the course, while other views treat it as taxable. Report it correctly and claim any TDS refund.</strong>"),
    sections=[
        ("/ How different stipends are treated", "Substance over label.",
         table(["Type", "Usual position"], [
             ["Scholarship to meet cost of education", "Exempt (old section 10(16))"],
             ["PG medical stipend during the course", "Contested - Delhi ITAT held exempt; other views and departmental responses treat as taxable"],
             ["Pay as resident / medical officer after the course", "Salary - taxable"],
             ["Corporate internship stipend", "Usually salary (TDS if above exemption limit) or other income"],
             ["Research fellowship", "Often claimed as scholarship - depends on terms"],
             ["From Tax Year 2026-27", "Scholarship exemption continues under new section numbers of the Income-tax Act, 2025"]])
         + ul("<strong>The test:</strong> tribunals look at whether the payment is principally for education or principally consideration for services; calling it a stipend does not decide it.",
              "<strong>Low tax in practice:</strong> many students and interns owe little or no tax under the new regime after the rebate - but TDS may still be deducted and needs a return to recover.")),
        ("/ Practical points", "File correctly, keep papers.",
         ul("<strong>Keep documents:</strong> admission or offer letter, stipend terms, course rules and payment statements support your position.",
            "<strong>File a return:</strong> report the stipend - as exempt or taxable - and claim refund of any TDS.",
            "<strong>Check AIS:</strong> TDS and payments reported by the hospital or company appear in AIS / Form 26AS; mismatches trigger notices.",
            "<strong>Exempt claim:</strong> if claiming the scholarship exemption for a PG stipend, keep the ITAT reasoning and course link documented; the position may be challenged.",
            "<strong>After the course:</strong> residents and medical officers are salaried - see the income tax for doctors page.",
            "<strong>NRIs and foreign stipends:</strong> residency and treaty rules can change the answer - get advice.")
         + call_box("Stipend tax help", ["Taxable or exempt assessment",
                                         "ITR filing and TDS refund",
                                         "AIS / 26AS mismatch fixes",
                                         "Reply to notices on stipend income",
                                         "Doctors' tax after residency"],
                    "Offer / admission letter, stipend terms, Form 16, AIS, notices.")
         + sources("Income-tax Act, 1961 and Income-tax Act, 2025 (scholarship exemption); Delhi ITAT ruling on PG medical stipend as reported by Studycafe and the420; Taxguru; Medical Dialogues on departmental clarification; Outlook Money, ClearTax and Taxwink notes; site income tax for doctors, TDS on salary and Form 26AS vs AIS pages.")),
    ],
    faqs=[("Is stipend taxable in India?", "It depends. A scholarship to meet the cost of education is exempt. A stipend that is mainly payment for services, such as most corporate internship stipends, is taxable."),
          ("Is PG medical stipend taxable?", "It is contested. The Delhi ITAT held a PG medical student's stipend during the course exempt as a scholarship, but other views treat it as taxable. Pay after the course as a resident or medical officer is salary."),
          ("Is internship stipend taxable?", "Usually yes - as salary or other income. Many interns owe little or no tax after the rebate, but TDS may be deducted and can be recovered by filing a return."),
          ("Do I need to file ITR on stipend?", "Filing is advisable to report the stipend and claim any TDS refund, and is required where income exceeds the basic exemption limit."),
          ("Is a research fellowship taxable?", "Fellowships linked to research study are often claimed as exempt scholarships; the terms of the fellowship decide."),
          ("What should I send to start?", "WhatsApp +91 78018 87130 or email info@bharatquantumprospera.com with your letter, stipend terms, Form 16, AIS and any notice. Or book a call directly.")],
    related=[("income-tax-for-doctors-india-2026-section-44ada-presumptive-50-percent-75-lakh-tax-audit-books-44aa-consultant-tds-salaried-doctor-itr.html", "Income tax for doctors"),
             ("tds-on-salary-section-392-old-192-rates-limit-calculation-form-130-2026-27.html", "TDS on salary"),
             ("form-26as-vs-ais-vs-tis-india-2026.html", "Form 26AS vs AIS vs TIS"),
             ("itr-refund-delayed-2026-why-and-what-to-do.html", "ITR refund delayed")],
    cta_h="Stipend and unsure about tax?", cta_b=C,
    keywords="is stipend taxable in india, pg medical stipend taxable, income tax on pg stipend, internship stipend taxable, stipend tax exemption section 10(16), scholarship exemption income tax, itat pg stipend exempt, stipend tds refund, research fellowship taxable, how to show stipend in itr",
    desc="Is stipend taxable in India: scholarships for education exempt (old 10(16)); stipend exempt only if really a scholarship; PG medical stipend contested - Delhi ITAT held exempt, other views taxable; internship stipends usually salary; residents' pay salary; file ITR, claim TDS refund, keep documents.",
    howto={"name": "How to treat a stipend for income tax", "description": "Classify, document, report, recover.", "steps": [
        {"name": "Classify the stipend", "text": "Education-linked scholarship or payment for services?"},
        {"name": "Keep documents", "text": "Admission / offer letter, stipend terms, payment statements."},
        {"name": "Report in the ITR", "text": "Show it as exempt or taxable with the right head."},
        {"name": "Recover TDS", "text": "Match AIS / 26AS and claim the refund."}]})]

for p in PAGES:
    html = page(slug=p["slug"], title=p["title"], description=p["desc"], keywords=p["keywords"], hero_kicker=p["kicker"],
                hero_title_html=f'{p["title"]}, <em>{p["em"]}</em>', hero_lead=p["lead"], sections=p["sections"], faqs=p["faqs"],
                related=[(h, "Related", t) for h, t in p["related"]], cta_headline=p["cta_h"], cta_body=p["cta_b"], howto=p["howto"])
    write_page(p["slug"], html)
print("Batch QT complete")
