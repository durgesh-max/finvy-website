# -*- coding: utf-8 -*-
"""Batch NN (29 Nov 2026): GST on works contract services in India - what a works contract is (section 2(119) of the CGST Act,
treated as a supply of services), the general 18% rate, the move of most concessional government works contracts from 12% to 18%
with input tax credit from 22 September 2025, the transition rule for work before and after that date, blocked credit for
construction of immovable property for own use (section 17(5)(c) and (d)), residential real estate rates being separate, and TDS
points for contractors.
Demand: sweep ac299 (29 Nov 2026), all 7 markets: 'gst on works contract & real estate transactions', 'gst on works contract from
18 july 2022' (coverage 0.33), 'gst on works contract 12 to 18', 'services to government', 'for residential house' (0.40), 'gst on
works contract services', 'for construction', 'to government', '2025' (0.50). No works contract page on the site. Contractors,
builders and businesses constructing premises need rate and credit advice. User steer 26 Nov 2026.
Facts (verified by web search 29 Nov 2026 - ClearTax construction GST note, constructionplacements and taxaj summaries of the
September 2025 changes, taxclue and Busy works contract guides, West Bengal commercial tax presentation on the 56th GST Council
changes, GST Council FAQs): specified works contracts for government, local authorities and governmental authorities that earlier
had a 12% rate moved to 18% with input tax credit from 22 September 2025; work certified or invoiced before that date follows the
old rate under the change-in-rate rules; the general works contract rate is 18%. A separate 5% entry relates to residential
housing projects and its scope was not confirmed, so residential real estate rates are not stated here. Section 2(119) definition
and section 17(5)(c) / (d) blocked credits stated generally. TDS: section 194C for contractors and GST TDS by government
departments stated generally. No fees, no portal menu paths. advisory_lib.contact() is not used."""
import advisory_lib as A
from advisory_lib import ul, table, call_box, sources
from build_lib import page, write_page

A.UPDATED = "Last updated: 29 November 2026."
SLUG = "gst-on-works-contract-services-india-18-percent-government-works-12-to-18-22-september-2025-itc-section-17-5-construction-2026"

C = ("WhatsApp +91 78018 87130 or email info@bharatquantumprospera.com with whether you are a contractor or the customer, the "
     "type of work (civil, interior, electrical, roads, buildings), who the customer is (government, business, individual), "
     "contract dates and billing milestones around 22 September 2025, and how GST has been charged so far. Or book a call "
     "directly.")
PAGES = [dict(
    slug=SLUG,
    title="GST on Works Contract Services in India (2026): 18% Rate, Government Works Contracts Moved From 12% to 18% on 22 September 2025, Transition Rules, Blocked ITC on Construction and TDS",
    em="18% is now the norm, including most government work.",
    kicker="/ Civil, interior and infrastructure contractors, and businesses building their own premises &middot; GST on construction services &middot; Updated 2026-11-29",
    lead=("<strong>A works contract - a contract to build, fabricate, install, repair or renovate immovable property where goods and services are both supplied - is treated as a supply of services under GST and is generally taxed at 18%. "
          "From 22 September 2025, most specified works contracts for government, local authorities and governmental authorities that earlier had a 12% rate moved to 18% with input tax credit. "
          "Work certified or billed before that date follows the old rate, and a business generally cannot claim credit for works contracts used to construct its own building.</strong>"),
    sections=[
        ("/ Works contract rates and rules", "CGST Act section 2(119) and rate notifications.",
         table(["Point", "Position"], [
             ["What is a works contract", "Building, construction, fabrication, completion, erection, installation, fitting out, improvement, modification, repair, maintenance, renovation or alteration of immovable property involving transfer of property in goods"],
             ["Nature of supply", "Supply of services"],
             ["General rate", "18%"],
             ["Specified government works contracts", "Moved from 12% to 18% with input tax credit from 22 September 2025"],
             ["Work before 22 September 2025", "Old rate applies where the work was completed and invoiced, or certified, before the change, under the change-in-rate rules"],
             ["Residential real estate projects", "Separate rate entries apply - check the project's category before applying any concessional rate"]])
         + ul("<strong>The 18 July 2022 change:</strong> an earlier round had already withdrawn the concessional rate for many government works contracts, leaving it only for specified works; the September 2025 change moved most of those remaining works to 18%.",
              "<strong>Composite contracts:</strong> a contract that only supplies goods, or only labour, is not a works contract - classification decides the rate.")),
        ("/ Credit, contracts and TDS", "Points contractors and customers miss.",
         ul("<strong>Blocked credit for own construction:</strong> section 17(5)(c) and (d) block input tax credit on works contracts and goods or services used to construct immovable property on the taxpayer's own account (other than plant and machinery), even for business premises.",
            "<strong>Contractor's credit:</strong> a contractor supplying works contracts onward can claim credit on inputs and sub-contracts used for that taxable supply.",
            "<strong>Contracts spanning 22 September 2025:</strong> map work certified, invoices raised and payments received against the change date; rate escalation clauses in government contracts may need to be invoked.",
            "<strong>Government contracts:</strong> government departments deduct TDS under GST on payments above the threshold, and income tax TDS under section 194C applies to contract payments.",
            "<strong>Invoicing:</strong> show the works contract classification, rate and place of supply (the location of the immovable property).",
            "<strong>Sub-contractors:</strong> sub-contracts are separate supplies with their own rate analysis; align them with the main contract's classification.")
         + call_box("GST for contractors and construction", ["Works contract classification and rate review",
                                                            "Transition around 22 September 2025",
                                                            "Credit on construction and blocked credits",
                                                            "GST TDS and section 194C",
                                                            "Notices and audits on works contracts"],
                    "Contractor or customer, type of work, customer, contract dates and milestones, GST charged so far.")
         + sources("CGST Act, 2017 (sections 2(119), 14 and 17(5)); rate notifications under Notification 11/2017-Central Tax (Rate) as amended, including September 2025 changes effective 22 September 2025; GST Council FAQs; ClearTax, taxclue and Busy guides and summaries of the 56th GST Council changes; site GST blocked credits, GST TDS and notice pages.")),
    ],
    faqs=[("What is the GST rate on works contract services?", "Generally 18%. A works contract is treated as a supply of services, and from 22 September 2025 most specified government works contracts that earlier had 12% also moved to 18% with input tax credit."),
          ("What changed for government works contracts on 22 September 2025?", "Specified works contracts for government, local authorities and governmental authorities - such as civil works that earlier enjoyed 12% - moved to 18% with input tax credit. Work completed and invoiced or certified before 22 September 2025 follows the old rate."),
          ("What was the 18 July 2022 change for works contracts?", "It withdrew the concessional rate for many government works contracts and kept it only for specified works. The September 2025 change then moved most of those remaining specified works to 18%."),
          ("Can a business claim GST credit on construction of its office or factory building?", "Generally no. Section 17(5)(c) and (d) block credit on works contracts and goods or services used to construct immovable property on the business's own account, other than plant and machinery."),
          ("What is the GST rate on construction of a residential house?", "It depends on the type of supply. Works contracts are generally 18%, while sale of under-construction residential units in real estate projects has separate rate entries. Check the project and contract before applying any concessional rate."),
          ("What should I send to start?", "WhatsApp +91 78018 87130 or email info@bharatquantumprospera.com with your role, the type of work, the customer, contract dates and milestones around 22 September 2025, and how GST has been charged. Or book a call directly.")],
    related=[("gst-blocked-credits-section-17-5-itc-on-car-food-insurance-construction-csr-gifts-exceptions-2026.html", "Blocked credits under section 17(5)"),
             ("gst-on-manpower-supply-labour-contractor-india-18-percent-rcm-security-services-hospital-school-government-194c-tds-2026.html", "GST on manpower supply and labour contractors"),
             ("gst-on-advance-received-services-goods-time-of-supply-receipt-voucher-refund-voucher-gstr-1-table-11-2026.html", "GST on advances and time of supply"),
             ("gst-notice-response-india-asmt-drc-gstr.html", "GST notice response")],
    cta_h="Contractor or building your own premises?", cta_b=C,
    keywords="gst on works contract, gst on works contract services, gst on works contract 12 to 18, gst on works contract to government, gst on works contract for construction, gst on works contract for residential house, gst on works contract from 18 july 2022, gst on works contract 2025, section 2(119) works contract, itc on construction section 17(5)",
    desc="GST on works contract services in India: 18% general rate; most specified government works contracts moved from 12% to 18% with ITC from 22 September 2025; transition for earlier work; section 17(5)(c)/(d) blocked credit on own construction; residential project rates separate; TDS.",
    howto={"name": "How to apply GST on a works contract", "description": "Classify, date, credit, deduct.", "steps": [
        {"name": "Classify the contract", "text": "Works contract (goods plus services on immovable property) or pure goods / labour."},
        {"name": "Apply the rate and date", "text": "18% generally; work before 22 September 2025 may follow the old rate."},
        {"name": "Check credit", "text": "Contractor credit on inputs; customer credit blocked for own construction."},
        {"name": "Handle TDS", "text": "GST TDS by government departments and section 194C TDS on contract payments."}]})]

for p in PAGES:
    html = page(slug=p["slug"], title=p["title"], description=p["desc"], keywords=p["keywords"], hero_kicker=p["kicker"],
                hero_title_html=f'{p["title"]}, <em>{p["em"]}</em>', hero_lead=p["lead"], sections=p["sections"], faqs=p["faqs"],
                related=[(h, "Related", t) for h, t in p["related"]], cta_headline=p["cta_h"], cta_body=p["cta_b"], howto=p["howto"])
    write_page(p["slug"], html)
print("Batch NN complete")
