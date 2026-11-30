# -*- coding: utf-8 -*-
"""Batch PF (30 Nov 2026): GST on tobacco, cigarettes and pan masala in India (2026) - from 1 February 2026 the GST
compensation cess on these goods was replaced: pan masala, cigarettes and similar tobacco products moved to the 40% GST slab (from
28%); bidis to 18% (from 28%); a Health Security se National Security Cess on pan masala, levied on production capacity and
machinery rather than retail price alone; additional central excise duty on tobacco products over and above GST (Central Excise
(Amendment) Act, 2025); both laws passed by Parliament in December 2025; compliance for manufacturers, distributors and retailers;
credit and transition from the compensation cess.
Demand: sweep ac311 (30 Nov 2026), all 7 markets: 'gst on tobacco', 'gst on tobacco in india', 'gst on tobacco and pan masala',
'gst on tobacco latest news', 'gst on tobacco products news', 'gst on pan masala with tobacco', 'gst on pan masala in hindi'
(coverage 0.50), 'gst on pan masala without tobacco' (0.40). No tobacco page on the site. Manufacturers, distributors, wholesalers
and retailers of tobacco and pan masala need advice. User steer 26 Nov 2026.
Facts (verified by web search 30 Nov 2026 - All India Radio (1 January 2026) on notification of 1 February 2026 for additional
excise duty, Business Standard (1 January 2026) on GST / cess / excise for sin products, Business Today (31 January 2026) on excise
duty and health cess replacing the compensation levy, Angel One, Deccan Herald, ClearTax on the Health Security se National Security
Cess Bill 2025, BMJ Tobacco Control blog (February 2026)): 40% GST for pan masala, cigarettes and similar; bidis 18%; cess on pan
masala based on production capacity / machinery; excise on tobacco over GST; effective 1 February 2026. Specific excise / cess rates
and overall incidence figures are not quoted. No prices or fees, no portal menu paths. advisory_lib.contact() is not used."""
import advisory_lib as A
from advisory_lib import ul, table, call_box, sources
from build_lib import page, write_page

A.UPDATED = "Last updated: 30 November 2026."
SLUG = "gst-on-tobacco-cigarettes-pan-masala-india-40-percent-1-february-2026-compensation-cess-replaced-health-security-cess-excise-bidi-18-percent"

C = ("WhatsApp +91 78018 87130 or email info@bharatquantumprospera.com with whether you manufacture, distribute or retail "
     "tobacco or pan masala products, the products involved (cigarettes, bidis, chewing tobacco, pan masala with or without "
     "tobacco), your manufacturing set-up if any, and your GST and excise registrations. Or book a call directly.")
PAGES = [dict(
    slug=SLUG,
    title="GST on Tobacco, Cigarettes and Pan Masala in India (2026): 40% GST From 1 February 2026, Compensation Cess Replaced by Health Security Cess and Excise, and Bidis at 18%",
    em="40% GST plus a new cess and excise - the compensation cess is gone.",
    kicker="/ Manufacturers, distributors, wholesalers and retailers of tobacco and pan masala &middot; Sin goods taxation &middot; Updated 2026-11-30",
    lead=("<strong>From 1 February 2026, the GST compensation cess on tobacco and pan masala was replaced. Pan masala, cigarettes and similar tobacco products moved to the 40% GST slab (from 28%), and bidis to 18%. "
          "On top of GST, pan masala now carries a Health Security se National Security Cess linked to production capacity and machinery, and tobacco products carry additional central excise duty. "
          "Both laws were passed by Parliament in December 2025.</strong>"),
    sections=[
        ("/ The new structure from 1 February 2026", "GST, cess and excise.",
         table(["Item", "Position"], [
             ["Pan masala, cigarettes and similar tobacco products - GST", "40% (earlier 28% plus compensation cess)"],
             ["Bidis - GST", "18% (earlier 28%)"],
             ["GST compensation cess on these goods", "Replaced from 1 February 2026"],
             ["Pan masala", "Health Security se National Security Cess, based on production capacity and machinery, over and above GST"],
             ["Tobacco products", "Additional central excise duty over and above GST"],
             ["Legal basis", "Health Security se National Security Cess Act, 2025 and Central Excise (Amendment) Act, 2025 (passed December 2025)"]])
         + ul("<strong>Capacity-based cess:</strong> the pan masala cess is computed on production capacity and machinery rather than only on sale value, so manufacturers need machine-level records.",
              "<strong>Pan masala without tobacco:</strong> the GST rate and cess position depend on classification - confirm the entry for each product.")),
        ("/ Practical points", "For manufacturers, distributors and retailers.",
         ul("<strong>Manufacturers:</strong> register and file under the new cess and excise laws as applicable, maintain machine and capacity records, and reconcile GST, cess and excise separately.",
            "<strong>Distributors and retailers:</strong> update GST rates to 40% (or 18% for bidis) on invoices from 1 February 2026; the new cess and excise are levied at the manufacturing stage, but they affect pricing.",
            "<strong>Compensation cess credit:</strong> balances of compensation cess credit on hand at the changeover need review against the transition provisions before use or write-off.",
            "<strong>Credit on GST:</strong> GST at 40% flows as input tax credit through the chain for registered dealers; excise and the new cess are separate levies and do not flow as GST credit.",
            "<strong>Enforcement:</strong> tobacco and pan masala are high-risk sectors for evasion checks, e-way bill verification and machine registration; keep records complete.",
            "<strong>Further changes:</strong> rates and procedures in these laws can change by notification - track updates on our monthly news page.")
         + call_box("Tax for tobacco and pan masala businesses", ["GST rate and invoicing update",
                                                                  "Cess and excise registration and returns",
                                                                  "Machine and capacity records",
                                                                  "Compensation cess credit transition",
                                                                  "Audit and enforcement readiness"],
                    "Role, products, manufacturing set-up, registrations.")
         + sources("Health Security se National Security Cess Act, 2025; Central Excise (Amendment) Act, 2025; notifications effective 1 February 2026; All India Radio, Business Standard, Business Today, Angel One, Deccan Herald and ClearTax reports; BMJ Tobacco Control blog (February 2026); site GST 2.0 rates and petrol, diesel and alcohol pages.")),
    ],
    faqs=[("What is the GST on tobacco and pan masala now?", "From 1 February 2026, pan masala, cigarettes and similar tobacco products are in the 40% GST slab, and bidis are at 18%. The compensation cess was replaced."),
          ("Is compensation cess still charged on cigarettes and pan masala?", "No. From 1 February 2026 it was replaced by a Health Security se National Security Cess on pan masala and additional central excise duty on tobacco products, both over and above GST."),
          ("How is the new cess on pan masala calculated?", "It is based on production capacity and machinery rather than retail price alone, so manufacturers need machine-level records."),
          ("What is the GST on bidis?", "Bidis are taxed at 18% GST from 1 February 2026, down from 28%."),
          ("Can dealers claim credit on the new cess or excise?", "No. GST flows as input tax credit, but the new cess and central excise duty are separate levies and do not flow as GST credit."),
          ("What should I send to start?", "WhatsApp +91 78018 87130 or email info@bharatquantumprospera.com with your role, products, manufacturing set-up and GST and excise registrations. Or book a call directly.")],
    related=[("gst-2-0-new-gst-rates-22-september-2025-5-18-40-percent-cars-cement-medicines-insurance-gym-what-changed-for-businesses-2026.html", "GST 2.0 new rates"),
             ("gst-on-petrol-diesel-alcohol-india-outside-gst-section-9-2-article-366-12a-atf-natural-gas-no-itc-fuel-bars-restaurants-2026.html", "Petrol, diesel and alcohol outside GST"),
             ("gst-on-packaged-food-namkeen-snacks-india-22-september-2025-5-percent-biscuits-chocolates-sauces-pasta-packaged-water-fmcg-2026.html", "GST on packaged food"),
             ("gst-notice-response-india-asmt-drc-gstr.html", "GST notice response")],
    cta_h="Making or selling tobacco or pan masala?", cta_b=C,
    keywords="gst on tobacco, gst on tobacco in india, gst on tobacco and pan masala, gst on tobacco latest news, gst on pan masala with tobacco, gst on pan masala without tobacco, gst on cigarettes 40 percent, health security se national security cess, tobacco excise duty 2026, gst on bidi 18 percent",
    desc="GST on tobacco, cigarettes and pan masala from 1 February 2026: 40% GST (bidis 18%); compensation cess replaced by the Health Security se National Security Cess on pan masala (capacity-based) and additional central excise on tobacco, over and above GST.",
    howto={"name": "How to comply with the new tobacco tax regime", "description": "Rate, register, record, reconcile.", "steps": [
        {"name": "Apply the new GST rate", "text": "40% for pan masala, cigarettes and similar; 18% for bidis from 1 February 2026."},
        {"name": "Register under the new laws", "text": "Manufacturers register and file for the new cess and excise as applicable."},
        {"name": "Keep capacity records", "text": "Maintain machine and capacity records for the pan masala cess."},
        {"name": "Reconcile separately", "text": "Reconcile GST, cess and excise, and review old cess credit."}]})]

for p in PAGES:
    html = page(slug=p["slug"], title=p["title"], description=p["desc"], keywords=p["keywords"], hero_kicker=p["kicker"],
                hero_title_html=f'{p["title"]}, <em>{p["em"]}</em>', hero_lead=p["lead"], sections=p["sections"], faqs=p["faqs"],
                related=[(h, "Related", t) for h, t in p["related"]], cta_headline=p["cta_h"], cta_body=p["cta_b"], howto=p["howto"])
    write_page(p["slug"], html)
print("Batch PF complete")
