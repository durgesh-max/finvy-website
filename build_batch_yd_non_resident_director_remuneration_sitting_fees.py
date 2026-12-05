# -*- coding: utf-8 -*-
"""Batch YD (6 Dec 2026): paying a non-resident director of an Indian company - demand sweep ac347 (6 Dec) found 'non resident director
remuneration', '... fees', '... salary' in all 7 markets; site had nominee-director, DIN and director-resignation pages but no page on paying a
director who lives abroad.
Verified: sitting fees and fees to non-employee directors are a taxable service and the company pays GST under reverse charge, while salary to an
employee-director is outside GST (Circular 140/10/2020-GST dated 10 June 2020; Notification 13/2017-CT(Rate); TaxGuru; Khaitan; RSM; Avalara);
payments to non-residents chargeable to tax in India need TDS at the rate in force or the lower treaty rate with TRC and Form 41 (formerly Form
10F) (CMA Knowledge; CAclubindia; Income Tax Department non-resident guide; site pages); directors' fees article in tax treaties generally lets
the country of the paying company tax the fees (India-Japan and India-Germany treaty Article 16 as cited by CAclubindia / AAR) - stated as
'generally', check the specific treaty; sitting fees permitted under section 197(5) Companies Act 2013 within limits in the rules - cap not
restated (not verified). Director outside India = import of services under reverse charge (general GST rule). No fees."""
import advisory_lib as A
from advisory_lib import ul, table, call_box, sources
from build_lib import page, write_page

A.UPDATED = "Last updated: 6 December 2026."
SLUG = "non-resident-director-remuneration-sitting-fees-india-tds-dtaa-directors-fees-article-form-41-gst-reverse-charge-circular-140-2026"

P = {
    "nominee": "nominee-resident-director-india-foreign-company.html",
    "din": "din-for-foreign-national-director-india-documents-apostille-dsc-process-2026.html",
    "salary": "founder-salary-vs-dividend-india-private-limited-company-tax-director-remuneration-deemed-dividend-nri-founder-2026.html",
    "trc": "nri-dtaa-claim-practical-trc-form-10f.html",
    "board": "board-meetings-agm-private-company-india-section-173-four-meetings-120-days-section-96-agm-six-months-first-agm-nine-months-opc-small-company-2026.html",
}
def L(k, t):
    return f'<a href="{P[k]}">{t}</a>'

C = ("WhatsApp +91 78018 87130 or email info@bharatquantumprospera.com with the director's country of residence, whether they are an employee or "
     "non-executive, what is being paid (sitting fees, commission, salary) and the company's GST status. Or book a call directly.")
PAGES = [dict(
    slug=SLUG,
    title="Paying a Non-Resident Director in India (2026): Sitting Fees, Remuneration and Salary, TDS and Treaty Rates, Form 41, and GST Reverse Charge",
    em="directors abroad can be paid from India - the tax, treaty and GST steps just have to line up.",
    kicker="/ Indian subsidiaries of foreign groups, startups with overseas founders or investors &middot; Directors &middot; Updated 2026-12-06",
    lead=("<strong>An Indian company can pay sitting fees, commission or remuneration to a director who lives abroad, but three things must line up. "
          "Income tax: payments to a non-resident that are taxable in India need TDS at the rate in force, or the lower tax treaty rate if the director gives a tax residency certificate and Form 41 (formerly Form 10F); the directors' fees article in most treaties lets the country of the paying company tax the fees. "
          "GST: fees to a non-employee director are a taxable service on which the company pays GST under reverse charge, while salary to an employee-director is outside GST (Circular 140/10/2020-GST). "
          "Company law: sitting fees are allowed under the Companies Act within the limits in the rules, with board and shareholder approvals for remuneration.</strong>"),
    sections=[
        ("/ How each payment is treated", "Common positions - check the director's role and treaty.",
         table(["Payment", "Income tax (TDS)", "GST"], [
             ["Sitting fees to a non-resident director", "TDS at the rate in force or treaty rate with TRC and Form 41", "Company pays under reverse charge"],
             ["Commission to a non-executive director abroad", "TDS as above", "Company pays under reverse charge"],
             ["Salary to a whole-time director (employee)", "TDS on salary; residence and treaty rules apply", "Outside GST"],
             ["Director based outside India", "Treaty directors' fees article generally lets India tax", "Import of services - reverse charge"],
             ["Reimbursed travel at actual", "Facts matter - keep bills", "Check pure agent conditions"]])
         + ul("<strong>Appointing the director first:</strong> see " + L("din", "DIN for a foreign national director") + ".",
              "<strong>Need a director resident in India too?</strong> see " + L("nominee", "resident director for foreign companies") + ".",
              "<strong>Claiming treaty rates:</strong> see " + L("trc", "how DTAA claims work with TRC and Form 41") + ".")),
        ("/ Getting it right", "Practical steps for the company.",
         ul("<strong>Fix the role:</strong> employee-director or non-executive - it changes both TDS and GST.",
            "<strong>Collect treaty papers:</strong> TRC, Form 41 and PAN or the permitted alternative before the first payment.",
            "<strong>Deduct and deposit TDS:</strong> then report it in the non-resident TDS return.",
            "<strong>Pay GST under reverse charge:</strong> and take input tax credit where eligible.",
            "<strong>Approvals:</strong> board resolution for sitting fees; shareholder approval where remuneration rules require it - see " + L("board", "board meetings and AGM rules") + ".",
            "<strong>Founder directors abroad:</strong> salary versus dividend choices are covered in " + L("salary", "founder salary vs dividend") + ".")
         + call_box("paying directors abroad", ["TDS rate and treaty review",
                                                "TRC, Form 41 and remittance paperwork",
                                                "GST reverse charge and returns",
                                                "Board and shareholder approvals",
                                                "Remittance forms and bank documentation"],
                    "Director country, role, payment type.")
         + sources("Companies Act 2013 section 197(5) and rules on sitting fees; Income-tax Act 2025 (TDS on payments to non-residents, section 393) and Rules 2026 Form 41; tax treaty directors' fees articles (for example India-Japan and India-Germany Article 16); CBIC Circular 140/10/2020-GST; Notification 13/2017-Central Tax (Rate); TaxGuru; Khaitan &amp; Co; RSM India; Avalara; CAclubindia; CMA Knowledge.")),
    ],
    faqs=[("Can an Indian company pay sitting fees to a non-resident director?", "Yes - sitting fees are allowed under the Companies Act within the limits in the rules, subject to TDS and GST."),
          ("What TDS applies to fees paid to a non-resident director?", "TDS at the rate in force for non-residents, or the lower tax treaty rate if the director gives a TRC and Form 41 (formerly Form 10F)."),
          ("Can the director's home country tax the fees instead?", "Most treaties have a directors' fees article that lets the country of the paying company tax them; the home country usually gives credit - check the specific treaty."),
          ("Is GST payable on fees to a non-resident director?", "Yes - fees to a non-employee director are a taxable service and the Indian company pays GST under reverse charge; salary to an employee-director is outside GST."),
          ("Does a whole-time director abroad get salary or fees?", "A director in employment gets salary with salary TDS rules; residence and treaty rules decide where it is taxed."),
          ("What should I send to start?", "WhatsApp +91 78018 87130 or email info@bharatquantumprospera.com with the director's country and payment type. Or book a call directly.")],
    related=[(P["din"], "DIN for a foreign national director"),
             (P["nominee"], "Resident director for foreign companies"),
             (P["trc"], "DTAA claims with TRC and Form 41"),
             (P["salary"], "Founder salary vs dividend")],
    cta_h="Paying a director who lives abroad?", cta_b=C,
    keywords="non resident director remuneration india, non resident director fees tds, sitting fees non resident director, directors fees dtaa article 16, tds on payment to non resident director, gst on director sitting fees reverse charge, circular 140/10/2020 director remuneration gst, foreign director salary india tax, form 41 trc director fees, paying foreign director indian company",
    desc="Paying a non-resident director in India (2026): sitting fees and commission need TDS at the non-resident rate or treaty rate with TRC and Form 41; treaty directors' fees articles generally let India tax; GST under reverse charge on non-employee director fees (Circular 140/10/2020); salary to employee-directors outside GST.",
    howto={"name": "How to pay a non-resident director", "description": "Role, treaty papers, TDS, GST, approvals.", "steps": [
        {"name": "Role", "text": "Confirm whether the director is an employee or non-executive."},
        {"name": "Treaty papers", "text": "Collect the TRC, Form 41 and PAN details."},
        {"name": "TDS", "text": "Deduct TDS at the applicable rate and deposit it."},
        {"name": "GST", "text": "Pay GST under reverse charge on fees to non-employee directors."},
        {"name": "Approvals", "text": "Record board and shareholder approvals before paying."}]})]

for p in PAGES:
    html = page(slug=p["slug"], title=p["title"], description=p["desc"], keywords=p["keywords"], hero_kicker=p["kicker"],
                hero_title_html=f'{p["title"]}, <em>{p["em"]}</em>', hero_lead=p["lead"], sections=p["sections"], faqs=p["faqs"],
                related=[(h, "Related", t) for h, t in p["related"]], cta_headline=p["cta_h"], cta_body=p["cta_b"], howto=p["howto"])
    write_page(p["slug"], html)
print("Batch YD complete")
