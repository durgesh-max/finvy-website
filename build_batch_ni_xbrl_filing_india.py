# -*- coding: utf-8 -*-
"""Batch NI (29 Nov 2026): XBRL filing in India - what XBRL is, which companies must file financial statements in XBRL under
rule 3 of the Companies (Filing of Documents and Forms in Extensible Business Reporting Language) Rules, 2015 as amended
(listed companies and their Indian subsidiaries, paid-up capital of INR 5 crore or more, turnover of INR 100 crore or more),
exempt classes (NBFCs, housing finance companies, banking and insurance companies), the AOC-4 XBRL / MGT-7 link, taxonomy,
tagging, validation and practical points.
Demand: sweep ac295 (29 Nov 2026), all 7 markets: 'xbrl filing india', 'what is xbrl filing' (coverage 0.50), 'how to learn
xbrl filing' (0.33). No XBRL page on the site. Mid-size and foreign-owned companies crossing the thresholds need conversion and
filing help. User steer 26 Nov 2026.
Facts (verified by web search 29 Nov 2026 - MCA XBRL policy FAQs, ICAI Navi Mumbai compilation of rule 3, Taxmanagementindia
extract of G.S.R. 1372(E) dated 6 November 2017, Mondaq note on the 2016 housing finance company exemption, ca2013.com rules
text): the rules were notified on 9 September 2015; rule 3 covers companies listed in India and their Indian subsidiaries,
companies with paid-up capital of INR 5 crore or more, and companies with turnover of INR 100 crore or more; NBFCs, housing
finance companies and banking and insurance companies are exempt (housing finance companies added in 2016; power sector
companies removed from the exemption list in November 2017); the AOC-4 XBRL e-form was revised with effect from 14 July 2025.
No claim is made about continuing to file after falling below the thresholds. The Ind AS-based class is not quoted (not confirmed
in this search). No fees, no portal menu paths. advisory_lib.contact() is not used."""
import advisory_lib as A
from advisory_lib import ul, table, call_box, sources
from build_lib import page, write_page

A.UPDATED = "Last updated: 29 November 2026."
SLUG = "xbrl-filing-india-what-is-xbrl-applicability-aoc-4-xbrl-5-crore-paid-up-100-crore-turnover-listed-subsidiary-nbfc-exempt-2026"

C = ("WhatsApp +91 78018 87130 or email info@bharatquantumprospera.com with the company's CIN, whether it is listed or an "
     "Indian subsidiary of a listed company, its paid-up capital and turnover, the business it carries on (NBFC, housing "
     "finance, banking or insurance are exempt), the accounting framework used, and the AGM date. Or book a call directly.")
PAGES = [dict(
    slug=SLUG,
    title="XBRL Filing in India (2026): What XBRL Is, Which Companies Must File AOC-4 XBRL (Listed and Subsidiaries, INR 5 Crore Paid-Up, INR 100 Crore Turnover), Exemptions, Taxonomy and Filing Steps",
    em="your financial statements, in machine-readable form.",
    kicker="/ Mid-size companies, listed groups and foreign-owned subsidiaries crossing the thresholds &middot; ROC annual filing &middot; Updated 2026-11-29",
    lead=("<strong>XBRL (eXtensible Business Reporting Language) is the tagged, machine-readable format in which certain companies must file their financial statements with the Registrar of Companies, using the AOC-4 XBRL e-form instead of the ordinary AOC-4. "
          "Under rule 3 of the Companies (Filing of Documents and Forms in XBRL) Rules, 2015 as amended, it applies to companies listed in India and their Indian subsidiaries, companies with paid-up capital of INR 5 crore or more, and companies with turnover of INR 100 crore or more. "
          "NBFCs, housing finance companies and banking and insurance companies are exempt.</strong>"),
    sections=[
        ("/ Who must file in XBRL", "Rule 3 of the XBRL Rules, 2015 as amended.",
         table(["Class of company", "XBRL filing?"], [
             ["Listed in India, and Indian subsidiaries of listed companies", "Yes"],
             ["Paid-up capital of INR 5 crore or more", "Yes"],
             ["Turnover of INR 100 crore or more", "Yes"],
             ["NBFCs and housing finance companies", "Exempt"],
             ["Banking and insurance companies", "Exempt"],
             ["Power sector companies", "Not exempt since November 2017"],
             ["Other companies below the thresholds", "Ordinary AOC-4 filing"]])
         + ul("<strong>History:</strong> the rules were notified on 9 September 2015; housing finance companies were added to the exemption in 2016, and power sector companies were removed from it in November 2017.",
              "<strong>Form update:</strong> the AOC-4 XBRL e-form was revised with effect from 14 July 2025 - use the current version and taxonomy.")),
        ("/ How XBRL filing works in practice", "From audited accounts to the filed instance document.",
         ul("<strong>Taxonomy:</strong> the MCA taxonomy defines the elements (tags) for each line item and note, separately for companies following Ind AS and those following the earlier accounting standards.",
            "<strong>Tagging:</strong> the audited balance sheet, profit and loss statement, cash flow statement, notes and auditor's report details are mapped to taxonomy elements to create an instance document.",
            "<strong>Validation:</strong> the instance document is checked with the MCA validation tool, and a pre-scrutiny is completed before the e-form is filed.",
            "<strong>Consistency:</strong> figures in the XBRL instance must match the signed financial statements exactly; mismatches and wrong tagging are common reasons for resubmission.",
            "<strong>Timelines:</strong> AOC-4 XBRL follows the normal AOC-4 due date (within 30 days of the AGM), with the same additional fees for delay - plan the conversion well before the AGM.",
            "<strong>Learning XBRL:</strong> accountants usually learn the taxonomy, a tagging tool and the validation process; for most companies, getting the tagging reviewed by an experienced preparer is more efficient than doing it in-house the first time.")
         + call_box("XBRL conversion and ROC annual filing", ["XBRL applicability check",
                                                             "Tagging, validation and pre-scrutiny",
                                                             "AOC-4 XBRL and MGT-7 filing",
                                                             "Reconciling XBRL with signed accounts",
                                                             "Annual compliance calendar"],
                    "CIN, listing or subsidiary status, paid-up capital and turnover, business, accounting framework, AGM date.")
         + sources("Companies Act, 2013 (section 137); Companies (Filing of Documents and Forms in Extensible Business Reporting Language) Rules, 2015 as amended, including G.S.R. 1372(E) dated 6 November 2017; MCA XBRL policy FAQs; ICAI and ca2013.com rule text; site ROC compliance calendar, audit applicability and Ind AS pages.")),
    ],
    faqs=[("What is XBRL filing?", "XBRL (eXtensible Business Reporting Language) filing means filing financial statements with the Registrar of Companies in a tagged, machine-readable format, using the AOC-4 XBRL e-form instead of the ordinary AOC-4."),
          ("Which companies must file financial statements in XBRL in India?", "Under rule 3 of the XBRL Rules, 2015 as amended: companies listed in India and their Indian subsidiaries, companies with paid-up capital of INR 5 crore or more, and companies with turnover of INR 100 crore or more."),
          ("Which companies are exempt from XBRL filing?", "NBFCs, housing finance companies and companies in the banking and insurance sectors. Power sector companies were removed from the exemption list in November 2017."),
          ("What is the due date for AOC-4 XBRL?", "The same as AOC-4 - within 30 days of the annual general meeting - with the same additional fees for late filing."),
          ("How can I learn XBRL filing?", "Learn the MCA taxonomy, a tagging tool and the validation and pre-scrutiny process. For a company's first XBRL filing, having the tagging reviewed by an experienced preparer reduces rejections and resubmissions."),
          ("What should I send to start?", "WhatsApp +91 78018 87130 or email info@bharatquantumprospera.com with the CIN, listing or subsidiary status, paid-up capital and turnover, business, accounting framework and AGM date. Or book a call directly.")],
    related=[("roc-compliance-private-limited-company-llp-2026-27-calendar-due-dates-forms-late-fees.html", "ROC compliance calendar"),
             ("company-audit-applicability-checklist-india-caro-2020-internal-audit-secretarial-audit-cost-audit-thresholds-private-company-2026.html", "Company audit applicability checklist"),
             ("ind-as-vs-ifrs-differences-carve-outs-applicability-indian-subsidiary-foreign-parent-group-reporting-2026.html", "Ind AS vs IFRS and applicability"),
             ("audit-applicability-india-company-llp-partnership-proprietorship-trust-statutory-tax-audit-limits-2026.html", "Audit applicability for all business types")],
    cta_h="Does your company need to file in XBRL?", cta_b=C,
    keywords="xbrl filing india, what is xbrl filing, xbrl applicability, aoc-4 xbrl, xbrl filing for companies, xbrl 5 crore paid up capital, xbrl 100 crore turnover, xbrl listed company subsidiary, xbrl nbfc exempt, how to learn xbrl filing, mca xbrl taxonomy",
    desc="XBRL filing in India: what XBRL is and who must file AOC-4 XBRL under rule 3 - listed companies and Indian subsidiaries, paid-up capital INR 5 crore+, turnover INR 100 crore+; NBFCs, housing finance, banking and insurance exempt; taxonomy, tagging, validation and due date.",
    howto={"name": "How to file financial statements in XBRL", "description": "Check, tag, validate, file.", "steps": [
        {"name": "Check applicability", "text": "Listed or subsidiary of listed, INR 5 crore paid-up or INR 100 crore turnover, and no exemption."},
        {"name": "Tag the accounts", "text": "Map audited statements and notes to the MCA taxonomy to create the instance document."},
        {"name": "Validate", "text": "Run the MCA validation tool and pre-scrutiny; fix mismatches with the signed accounts."},
        {"name": "File AOC-4 XBRL", "text": "Within 30 days of the AGM, alongside the annual return."}]})]

for p in PAGES:
    html = page(slug=p["slug"], title=p["title"], description=p["desc"], keywords=p["keywords"], hero_kicker=p["kicker"],
                hero_title_html=f'{p["title"]}, <em>{p["em"]}</em>', hero_lead=p["lead"], sections=p["sections"], faqs=p["faqs"],
                related=[(h, "Related", t) for h, t in p["related"]], cta_headline=p["cta_h"], cta_body=p["cta_b"], howto=p["howto"])
    write_page(p["slug"], html)
print("Batch NI complete")
