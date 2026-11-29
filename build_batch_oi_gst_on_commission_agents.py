# -*- coding: utf-8 -*-
"""Batch OI (29 Nov 2026): GST on commission agents in India (2026) - insurance agents (including LIC agents): GST on commission
paid by the insurer under reverse charge (Notification 13/2017-CT(R)), so an agent with only such income need not register;
insurers cannot claim credit on commission for individual life and health policies exempt from 22 September 2025; mutual fund
distributors: forward charge at 18%, registration on crossing the services threshold; commission agents for agricultural produce:
services of a commission agent for sale or purchase of agricultural produce exempt; section 24 compulsory registration for agents
making taxable supplies on behalf of principals; recovery agents to banks and NBFCs under reverse charge; transport booking
commission generally 18%.
Demand: sweep ac306 (29 Nov 2026), all 7 markets: 'gst applicability on commission agent', 'gst on insurance commission agent',
'gst on insurance agent commission in india', 'gst on lic commission agent', 'gst on commission agent of agriculture', 'gst on
transport commission agent' (coverage 0.50), 'gst on mutual fund commission agent' (0.40). No commission agent page on the site.
Insurance agents, MF distributors, mandi commission agents and brokers need advice. User steer 26 Nov 2026.
Facts (verified by web search 29 Nov 2026 - TaxGuru on MF distributors and insurance agents, Creso on GST 2025 for MFDs and agents,
Business Standard on CBIC clarification of no ITC on commission for exempt individual policies, Taxgarden, IndiaFilings,
CAclubindia expert answers): insurance agent commission under reverse charge (entry 7 of Notification 13/2017-CT(R)); agents with
only reverse-charge supplies exempt from registration (Notification 5/2017-CT); individual life and health premiums exempt from 22
September 2025 and insurers cannot take credit on related commission; MFD commission under forward charge, unchanged. Claims that
registered agents must switch to forward charge conflict with the notification text and are not used. Recovery agent reverse
charge (entry 10 of 13/2017), agricultural produce commission agent exemption (entry 54 of 12/2017) and section 24 are standard
rules stated generally. No prices or fees, no portal menu paths. advisory_lib.contact() is not used."""
import advisory_lib as A
from advisory_lib import ul, table, call_box, sources
from build_lib import page, write_page

A.UPDATED = "Last updated: 29 November 2026."
SLUG = "gst-on-commission-agents-india-insurance-agent-lic-rcm-mutual-fund-distributor-18-percent-agriculture-commission-section-24-2026"

C = ("WhatsApp +91 78018 87130 or email info@bharatquantumprospera.com with the kinds of commission you earn (insurance, mutual "
     "funds, agricultural produce, transport, recovery, other), your approximate turnover range, whether you sell on behalf of "
     "principals, and your GST registration. Or book a call directly.")
PAGES = [dict(
    slug=SLUG,
    title="GST on Commission Agents in India (2026): Insurance and LIC Agents Under Reverse Charge, Mutual Fund Distributors at 18%, Agricultural Commission Agents and Registration",
    em="who pays the GST depends on whose commission it is.",
    kicker="/ Insurance and LIC agents, mutual fund distributors, mandi commission agents, recovery agents and brokers &middot; GST on commission &middot; Updated 2026-11-29",
    lead=("<strong>GST on commission paid to insurance agents, including LIC agents, is paid by the insurer under reverse charge, so an agent earning only such commission need not register for GST. "
          "Mutual fund distributors pay GST at 18% on their commission under forward charge once they cross the registration threshold. "
          "Commission agents for the sale or purchase of agricultural produce are exempt, but agents making taxable supplies on behalf of principals must register regardless of turnover.</strong>"),
    sections=[
        ("/ How GST applies by type of agent", "Who pays and at what rate.",
         table(["Agent", "GST position"], [
             ["Insurance agent (including LIC agents) - commission from insurer", "Insurer pays under reverse charge (Notification 13/2017-CT(R))"],
             ["Agent with only reverse charge commission", "Not required to register for that income"],
             ["Mutual fund distributor - commission from AMC", "Forward charge at 18% once registered"],
             ["Commission agent for sale or purchase of agricultural produce", "Exempt"],
             ["Recovery agent to a bank or NBFC", "Bank / NBFC pays under reverse charge"],
             ["Agent supplying taxable goods on behalf of a principal", "Compulsory registration (section 24)"],
             ["Transport booking and other commission", "Generally 18% on the commission"]])
         + ul("<strong>Insurance after 22 September 2025:</strong> individual life and health insurance premiums are exempt, and insurers cannot claim credit on commission for those policies - the reverse charge on agent commission continues.",
              "<strong>Aggregate turnover:</strong> reverse charge commission is still counted in aggregate turnover when checking thresholds for other taxable income.")),
        ("/ Practical points for agents", "Registration, mixed income and records.",
         ul("<strong>Mixed income:</strong> an agent earning insurance commission and mutual fund commission may need to register because of the mutual fund income; insurance commission stays under reverse charge and is reported, not charged.",
            "<strong>Registration threshold:</strong> for forward charge services, registration is required above the services threshold (20 lakh, or 10 lakh in special category states).",
            "<strong>Mandi commission agents:</strong> the exemption covers commission for agricultural produce; commission on processed or non-agricultural goods is taxable, and agents selling taxable goods for principals must register.",
            "<strong>Del credere and sub-agents:</strong> commission paid by a main agent to sub-agents follows its own rules - check whether reverse charge applies to that layer.",
            "<strong>Income tax:</strong> commission income carries TDS under the income tax rules; match TDS credits with GST turnover.",
            "<strong>Records:</strong> keep commission statements from insurers, AMCs and principals to support returns and reverse charge reporting.")
         + call_box("GST for commission agents", ["Registration need and threshold check",
                                                  "Mixed insurance and mutual fund income",
                                                  "Agricultural commission agent exemption",
                                                  "Agent registration under section 24",
                                                  "Return filing and reconciliation"],
                    "Types of commission, turnover range, principals, registration.")
         + sources("Notification 13/2017-Central Tax (Rate) (reverse charge on services); Notification 12/2017-Central Tax (Rate) (exemptions including agricultural produce); Notification 5/2017-Central Tax (registration exemption); CGST Act, 2017 (sections 22 and 24); CBIC clarification on credit for exempt insurance (September 2025); TaxGuru, Creso, Taxgarden and Business Standard notes; site reverse charge, agricultural produce and registration pages.")),
    ],
    faqs=[("Do insurance agents pay GST on commission?", "No. GST on commission paid to insurance agents, including LIC agents, is paid by the insurance company under reverse charge, so the agent does not charge GST on it."),
          ("Does an LIC agent need GST registration?", "An agent earning only commission that falls under reverse charge is not required to register for that income. Registration may be needed if the agent also earns other taxable income above the threshold."),
          ("Is GST charged on mutual fund distributor commission?", "Yes. Mutual fund distributors pay GST at 18% on commission under forward charge once they cross the services registration threshold and register."),
          ("Is GST charged on commission agents for agricultural produce?", "Services of a commission agent for the sale or purchase of agricultural produce are exempt. Commission on processed or other goods is taxable."),
          ("Must a commission agent register for GST regardless of turnover?", "Yes, where the agent makes taxable supplies on behalf of other taxable persons - section 24 requires compulsory registration for such agents."),
          ("What should I send to start?", "WhatsApp +91 78018 87130 or email info@bharatquantumprospera.com with the kinds of commission you earn, your turnover range, whether you sell for principals and your GST registration. Or book a call directly.")],
    related=[("gst-reverse-charge-import-of-services-india-rcm-self-invoice-itc-2026.html", "GST reverse charge"),
             ("gst-on-agricultural-produce-india-farm-produce-exemption-warehousing-storage-transport-gta-definition-processing-agriculturist-2026.html", "GST on agricultural produce"),
             ("is-gst-registration-mandatory-for-startup-new-small-business-threshold-2026.html", "Is GST registration mandatory"),
             ("gst-on-travel-agent-tour-operator-india-5-percent-without-itc-18-percent-air-ticket-rule-32-3-hotel-booking-commission-2026.html", "GST on travel agent commission")],
    cta_h="Earning commission income?", cta_b=C,
    keywords="gst applicability on commission agent, gst on insurance commission agent, gst on insurance agent commission in india, gst on lic commission agent, gst on commission agent of agriculture, gst on transport commission agent, gst on mutual fund commission agent, insurance agent rcm, section 24 agent registration, recovery agent rcm",
    desc="GST on commission agents in India: insurance and LIC agent commission under reverse charge on the insurer (no registration for that income alone); mutual fund distributors 18% forward charge; agricultural produce commission agents exempt; recovery agents RCM; section 24 compulsory registration.",
    howto={"name": "How to check GST on commission income", "description": "Classify, register, charge, report.", "steps": [
        {"name": "Classify each commission", "text": "Insurance (reverse charge), mutual fund (forward charge), agricultural produce (exempt) or other."},
        {"name": "Check registration", "text": "Only reverse charge income: no registration; other taxable income above the threshold or agent for principals: register."},
        {"name": "Charge GST where due", "text": "18% on forward charge commission such as mutual fund distribution."},
        {"name": "Report and reconcile", "text": "Report reverse charge supplies and match commission statements and TDS."}]})]

for p in PAGES:
    html = page(slug=p["slug"], title=p["title"], description=p["desc"], keywords=p["keywords"], hero_kicker=p["kicker"],
                hero_title_html=f'{p["title"]}, <em>{p["em"]}</em>', hero_lead=p["lead"], sections=p["sections"], faqs=p["faqs"],
                related=[(h, "Related", t) for h, t in p["related"]], cta_headline=p["cta_h"], cta_body=p["cta_b"], howto=p["howto"])
    write_page(p["slug"], html)
print("Batch OI complete")
