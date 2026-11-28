# -*- coding: utf-8 -*-
"""Batch NG (29 Nov 2026): Registered valuers in India - the framework under section 247 of the Companies Act, 2013 and the
Companies (Registered Valuers and Valuation) Rules, 2017 administered by the IBBI; the three asset classes; eligibility,
educational course through a registered valuers organisation (RVO) and the valuation examination; when a registered valuer's
report is required under the Companies Act and IBC; and how this differs from valuations for income tax (rule 11UA, merchant
banker) and FEMA (chartered accountant, SEBI-registered merchant banker or practising cost accountant).
Demand: sweep ac294 (29 Nov 2026), all 7 markets: 'registered valuer india' (coverage 0.50), 'registered valuers framework
india', 'registered valuer eligibility in india', 'ibbi registered valuer in india', 'registered valuer organisation in india'
(0.33). The site has FEMA and ESOP valuation pages but nothing on the registered valuer framework. Companies raising money,
issuing sweat equity, doing schemes or buying assets from directors need to know which valuation they need. User steer 26 Nov.
Facts (verified by web search 29 Nov 2026 - IBBI FAQs on registration as valuer (individuals and entities), IBBI text of the
Rules, IBBI agenda notes, ICSI copy of the Rules): section 247 and the Rules took effect on 18 October 2017; valuations required
under the Companies Act and the Insolvency and Bankruptcy Code must be done by a valuer registered with the IBBI; three asset
classes - land and building, plant and machinery, and securities or financial assets - and a valuer may value only the class for
which registered; individuals, partnerships and companies can register if they meet the eligibility conditions; the path
includes a 50-hour educational course through an RVO in the asset class and passing the valuation examination conducted by IBBI
or its designated agency; recognised RVOs include the ICSI Registered Valuers Organisation and the IOV Registered Valuers
Foundation (all three classes) and the Institution of Estate Managers and Appraisers (land and building); other valuations (for
example income tax or SEBI) are governed by their own rules. Companies Act triggers named generally: preferential allotment
(section 62(1)(c) with rules), sweat equity, non-cash transactions with directors (section 192), schemes (sections 230-232) and
minority buy-out (section 236). Rule 11UA (merchant banker for DCF) and FEMA pricing (CA / SEBI-registered merchant banker /
practising cost accountant) stated generally. A reported 2026 amendment to rule 12 is not relied on. No fees or salary figures,
no portal menu paths. advisory_lib.contact() is not used."""
import advisory_lib as A
from advisory_lib import ul, table, call_box, sources
from build_lib import page, write_page

A.UPDATED = "Last updated: 29 November 2026."
SLUG = "registered-valuer-india-ibbi-section-247-when-required-asset-classes-eligibility-rvo-vs-merchant-banker-rule-11ua-fema-2026"

C = ("WhatsApp +91 78018 87130 or email info@bharatquantumprospera.com with what the valuation is for (share issue, sweat "
     "equity, transfer to or from a foreign investor, scheme, asset purchase from a director, ESOP or tax), the type of company "
     "and investors involved, the latest financial statements, and your deadline. Or book a call directly.")
PAGES = [dict(
    slug=SLUG,
    title="Registered Valuer in India (2026): IBBI Framework Under Section 247, When a Registered Valuer Report Is Required, Asset Classes, Eligibility and RVOs, vs Merchant Banker (Rule 11UA) and FEMA Valuations",
    em="the right valuer for the right law.",
    kicker="/ Companies raising capital, issuing sweat equity, doing schemes or buying assets from directors &middot; Valuation rules &middot; Updated 2026-11-29",
    lead=("<strong>A registered valuer is a person or firm registered with the Insolvency and Bankruptcy Board of India (IBBI) under section 247 of the Companies Act, 2013 and the Companies (Registered Valuers and Valuation) Rules, 2017. "
          "Valuations required under the Companies Act and the Insolvency and Bankruptcy Code - such as preferential allotments, sweat equity, non-cash transactions with directors, schemes and insolvency - must be done by a registered valuer in the right asset class: land and building, plant and machinery, or securities or financial assets. "
          "Income tax and FEMA valuations follow their own rules, so one company may need more than one report.</strong>"),
    sections=[
        ("/ Which valuation does your transaction need?", "Companies Act, IBC, income tax and FEMA.",
         table(["Purpose", "Who values"], [
             ["Preferential allotment, sweat equity, non-cash transactions with directors (section 192), schemes (sections 230-232), minority buy-out (section 236)", "Registered valuer (IBBI) in the relevant asset class"],
             ["Insolvency and liquidation under the IBC", "Registered valuers appointed in the process"],
             ["Income tax fair market value of unquoted shares (rule 11UA)", "Methods such as DCF need a SEBI-registered merchant banker; some methods are computed from the books"],
             ["FEMA pricing for issue or transfer involving non-residents", "Chartered accountant, SEBI-registered merchant banker or practising cost accountant"],
             ["US-style ESOP valuations for foreign parents (409A)", "Independent appraiser under US rules"]])
         + ul("<strong>One report rarely fits all:</strong> a share issue to a foreign investor can need a FEMA valuation, an income tax valuation and, for a preferential allotment, a registered valuer's report - plan them together so the numbers reconcile.",
              "<strong>Asset class matters:</strong> a registered valuer can only value the class for which registered, so a share valuation needs a valuer in securities or financial assets.")),
        ("/ The registered valuer framework", "Section 247 and the Registered Valuers Rules, 2017.",
         ul("<strong>In force:</strong> section 247 and the Rules apply from 18 October 2017; the IBBI is the authority that registers and regulates valuers.",
            "<strong>Three asset classes:</strong> land and building; plant and machinery; securities or financial assets.",
            "<strong>Who can register:</strong> individuals, partnerships and companies meeting the eligibility conditions in the Rules, including qualifications and experience for the asset class.",
            "<strong>Path to registration:</strong> enrol with a registered valuers organisation (RVO), complete the 50-hour educational course for the asset class, pass the valuation examination, and apply to the IBBI.",
            "<strong>RVOs:</strong> recognised RVOs include the ICSI Registered Valuers Organisation and the IOV Registered Valuers Foundation (all three classes) and the Institution of Estate Managers and Appraisers (land and building).",
            "<strong>Checking a valuer:</strong> confirm the valuer's IBBI registration and asset class before engaging, and that the report states the purpose, valuation date, methods and assumptions.")
         + call_box("valuation planning and coordination", ["Identifying which valuations a deal needs",
                                                            "Coordinating registered valuer, merchant banker and FEMA reports",
                                                            "Preferential allotment and sweat equity compliance",
                                                            "Rule 11UA and FEMA pricing alignment",
                                                            "Board and shareholder approvals"],
                    "Purpose, company and investors, financial statements, deadline.")
         + sources("Companies Act, 2013 (sections 54, 62, 192, 230 to 232, 236 and 247) and Companies (Registered Valuers and Valuation) Rules, 2017; Insolvency and Bankruptcy Code, 2016; Income-tax Rules (rule 11UA); FEM (Non-debt Instruments) Rules, 2019; IBBI FAQs on registration as valuer; site FEMA valuation, ESOP valuation, sweat equity and share swap pages.")),
    ],
    faqs=[("What is a registered valuer in India?", "A person or firm registered with the IBBI under section 247 of the Companies Act, 2013 and the Companies (Registered Valuers and Valuation) Rules, 2017, who can carry out valuations required under the Companies Act and the Insolvency and Bankruptcy Code in the asset class for which registered."),
          ("When does a company need a registered valuer?", "For valuations required under the Companies Act and the IBC - for example preferential allotments, sweat equity, non-cash transactions with directors, schemes of arrangement, minority buy-outs and insolvency or liquidation. Income tax and FEMA valuations follow their own rules."),
          ("What are the asset classes for registered valuers?", "Three: land and building; plant and machinery; and securities or financial assets. A valuer can only value assets in the class for which registered."),
          ("How do you become a registered valuer in India?", "Meet the qualification and experience conditions for the asset class, enrol with a registered valuers organisation, complete the 50-hour educational course, pass the valuation examination, and apply to the IBBI for registration."),
          ("Is a registered valuer report enough for FEMA or income tax?", "Not automatically. FEMA pricing needs a valuation by a chartered accountant, SEBI-registered merchant banker or practising cost accountant, and income tax rule 11UA needs a merchant banker for methods such as DCF. Many transactions need these reports alongside a registered valuer's report."),
          ("What should I send to start?", "WhatsApp +91 78018 87130 or email info@bharatquantumprospera.com with the purpose of the valuation, the company and investors, the latest financial statements and your deadline. Or book a call directly.")],
    related=[("fema-valuation-report-india-foreign-investment-fair-value-validity-90-days-2026.html", "FEMA valuation report for share transfers"),
             ("best-ca-esop-valuation-409a-rule-11ua-india.html", "ESOP valuation: 409A and rule 11UA"),
             ("sweat-equity-shares-india-tax-rules-limits-valuation-startup-deferral-2026.html", "Sweat equity shares"),
             ("share-swap-india-fema-rule-9a-fdi-odi-cross-border-swap-valuation-capital-gains-tax-50ca-56-2-x-2026.html", "Share swaps in India")],
    cta_h="Not sure which valuation report you need?", cta_b=C,
    keywords="registered valuer india, registered valuers framework india, registered valuer eligibility in india, ibbi registered valuer, registered valuer organisation india, section 247 companies act, companies registered valuers and valuation rules 2017, registered valuer asset classes, registered valuer vs merchant banker, rule 11ua valuation, fema valuation who can sign",
    desc="Registered valuers in India: IBBI framework under section 247 and the 2017 Rules, three asset classes, eligibility, RVO course and exam; when a registered valuer report is needed (preferential issue, sweat equity, section 192, schemes, IBC) vs merchant banker (rule 11UA) and FEMA valuations.",
    howto={"name": "How to choose the right valuer for a transaction", "description": "Purpose, law, class, coordinate.", "steps": [
        {"name": "Name the purpose", "text": "Share issue, sweat equity, scheme, director transaction, FEMA transfer or tax."},
        {"name": "Map the law", "text": "Companies Act / IBC, income tax rule 11UA, FEMA - each may need its own report."},
        {"name": "Check registration and class", "text": "IBBI registration in the right asset class, or merchant banker / CA as the rule requires."},
        {"name": "Coordinate the reports", "text": "Same valuation date and consistent assumptions across reports."}]})]

for p in PAGES:
    html = page(slug=p["slug"], title=p["title"], description=p["desc"], keywords=p["keywords"], hero_kicker=p["kicker"],
                hero_title_html=f'{p["title"]}, <em>{p["em"]}</em>', hero_lead=p["lead"], sections=p["sections"], faqs=p["faqs"],
                related=[(h, "Related", t) for h, t in p["related"]], cta_headline=p["cta_h"], cta_body=p["cta_b"], howto=p["howto"])
    write_page(p["slug"], html)
print("Batch NG complete")
