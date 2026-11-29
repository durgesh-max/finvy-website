# -*- coding: utf-8 -*-
"""Batch NU (29 Nov 2026): GST on solar power plants in India - solar cells, modules, generators and solar-powered devices moved
from 12% to 5% on 22 September 2025; solar EPC contracts valued under the 70:30 goods-services formula (effective rate about 8.9%,
down from 13.8%); input tax credit on solar plants for businesses (generally available where used for taxable business supplies,
but not where the output is exempt electricity sold to the grid); inverted duty refunds for manufacturers; registration and
invoicing for EPC contractors and installers.
Demand: sweep ac304 (29 Nov 2026), all 7 markets: 'gst on solar power plant installation', 'gst rate on solar power plant', 'gst
input on solar power plant', 'gst itc on solar power plant', 'gst applicable on solar power plant', 'gst refund on solar power
plant', 'gst credit on solar power plant', 'gst registration for solar power plant' (coverage 0.40). No solar page on the site.
Factories, commercial buildings, developers and EPC contractors need rate, valuation and credit advice. User steer 26 Nov 2026.
Facts (verified by web search 29 Nov 2026 - PIB release of the Ministry of New and Renewable Energy, EY alert of September 2025,
pv magazine, PV Tech, Tribune, Upstox, Busy): from 22 September 2025 solar power generators, solar power-based devices and
photovoltaic cells (whether or not assembled in modules or panels) moved from 12% to 5%; solar EPC contracts follow the valuation
formula for renewable energy projects (70% goods / 30% services), with EY putting the effective rate at 8.9% (from 13.8%); the
government noted the cut may deepen the inverted duty structure, with the existing refund mechanism available. Electricity being
exempt from GST (so credit is not available for plants whose only output is electricity sold) and credit for plant and machinery
used for taxable business supplies are standard rules stated generally; credit treatment of rooftop plants can depend on facts and
is flagged. No prices or fees, no portal menu paths. advisory_lib.contact() is not used."""
import advisory_lib as A
from advisory_lib import ul, table, call_box, sources
from build_lib import page, write_page

A.UPDATED = "Last updated: 29 November 2026."
SLUG = "gst-on-solar-power-plant-india-5-percent-solar-modules-22-september-2025-epc-70-30-valuation-itc-input-credit-refund-2026"

C = ("WhatsApp +91 78018 87130 or email info@bharatquantumprospera.com with whether you are buying, installing or manufacturing, "
     "the plant size and location (rooftop, ground-mounted, captive or grid sale), how the contract is split between supply and "
     "installation, how the electricity will be used, and your GST registration. Or book a call directly.")
PAGES = [dict(
    slug=SLUG,
    title="GST on Solar Power Plants in India (2026): 5% on Solar Modules and Devices From 22 September 2025, EPC 70:30 Valuation, Input Tax Credit, Refunds and Registration",
    em="lower rates, but credit depends on how the power is used.",
    kicker="/ Factories and commercial users installing solar, developers, EPC contractors and manufacturers &middot; GST on renewable energy &middot; Updated 2026-11-29",
    lead=("<strong>From 22 September 2025, solar cells, modules, solar power generators and solar-powered devices are taxed at 5% GST, down from 12%. "
          "Solar EPC contracts that combine supply and installation are valued under the 70:30 formula - 70% treated as goods at 5% and 30% as services at 18% - for an effective rate of about 8.9%, down from about 13.8%. "
          "A business using solar power for its taxable operations can generally claim input tax credit on the plant, but a plant whose only output is electricity sold to the grid cannot, because electricity is exempt from GST.</strong>"),
    sections=[
        ("/ Rates and valuation", "Solar goods and EPC contracts after 22 September 2025.",
         table(["Supply", "GST position"], [
             ["Solar cells and modules (PV), solar power generators, solar-powered devices", "5% (earlier 12%)"],
             ["Solar EPC contract (supply plus installation)", "70% of value as goods at 5%, 30% as services at 18% - about 8.9% effective (earlier about 13.8%)"],
             ["Installation or O&amp;M services billed separately", "Services rate applies"],
             ["Electricity generated and sold", "Exempt"],
             ["Supplies before 22 September 2025", "Old rates under the change-in-rate rules"]])
         + ul("<strong>Contract structure:</strong> the 70:30 valuation applies to composite renewable energy projects; separately billed supply and services contracts are taxed on their own terms - structure contracts deliberately.",
              "<strong>Wind equipment:</strong> wind mills and wind-operated electricity generators moved to 5% on the same date.")),
        ("/ Input tax credit, refunds and registration", "What businesses and contractors should check.",
         ul("<strong>Credit for business users:</strong> a business using solar power for its own taxable manufacturing or services can generally claim credit on the plant as plant and machinery; treatment of rooftop installations has been examined case by case, so document the facts.",
            "<strong>No credit for exempt output:</strong> where the plant only generates electricity for sale, the output is exempt and credit on the plant is not available.",
            "<strong>Mixed use:</strong> where power is partly used in the business and partly sold, credit is apportioned between taxable and exempt use.",
            "<strong>Manufacturers and inverted duty:</strong> with output at 5% and many inputs at 18%, solar equipment manufacturers may accumulate credit; refund under the inverted duty structure rules can apply.",
            "<strong>EPC contractors:</strong> register in each state where projects are executed as required, invoice with the 70:30 split shown clearly, and track place of supply for site-based work.",
            "<strong>Residential buyers:</strong> households pay GST as part of the price and cannot claim credit; subsidies do not change the GST rate.")
         + call_box("GST for solar projects", ["Rate and contract structuring",
                                               "70:30 valuation and invoicing",
                                               "Credit eligibility for captive plants",
                                               "Inverted duty refunds for manufacturers",
                                               "Multi-state registration for EPC contractors"],
                    "Role, plant size and type, contract split, use of electricity, registration.")
         + sources("Rate notifications effective 22 September 2025 for renewable energy devices; PIB release of the Ministry of New and Renewable Energy (September 2025); EY alert on renewable energy reforms; pv magazine, PV Tech, Tribune, Upstox and Busy reports; site GST 2.0 rates, works contract, inverted duty refund and blocked credit pages.")),
    ],
    faqs=[("What is the GST rate on a solar power plant?", "Solar cells, modules, solar power generators and solar-powered devices are taxed at 5% from 22 September 2025 (earlier 12%). A combined supply-and-installation EPC contract is valued 70% as goods at 5% and 30% as services at 18%, about 8.9% overall."),
          ("Can a business claim GST input tax credit on a solar power plant?", "Generally yes, where the plant is used for the business's own taxable supplies, as plant and machinery. Credit is not available where the plant only produces electricity for sale, because electricity is exempt; mixed use requires apportionment."),
          ("What is the 70:30 rule for solar EPC contracts?", "For composite renewable energy projects, 70% of the contract value is treated as supply of goods (taxed at the goods rate, now 5%) and 30% as services (taxed at 18%). After the September 2025 change, the effective rate is about 8.9%, down from about 13.8%."),
          ("Is GST charged on electricity sold from a solar plant?", "No. Electricity is exempt from GST, which is why credit on a plant used only to sell electricity is not available."),
          ("Can solar equipment manufacturers get a GST refund?", "Where output tax at 5% is lower than tax on inputs, accumulated credit may be refundable under the inverted duty structure rules, subject to their conditions."),
          ("What should I send to start?", "WhatsApp +91 78018 87130 or email info@bharatquantumprospera.com with your role, plant size and type, contract split, how the electricity will be used and your GST registration. Or book a call directly.")],
    related=[("gst-2-0-new-gst-rates-22-september-2025-5-18-40-percent-cars-cement-medicines-insurance-gym-what-changed-for-businesses-2026.html", "GST 2.0 new rates"),
             ("gst-inverted-duty-structure-refund-rule-89-5-formula-inputs-only-2-years-rfd-01-90-percent-provisional-2026.html", "Inverted duty structure refund"),
             ("gst-on-works-contract-services-india-18-percent-government-works-12-to-18-22-september-2025-itc-section-17-5-construction-2026.html", "GST on works contracts"),
             ("gst-blocked-credits-section-17-5-itc-on-car-food-insurance-construction-csr-gifts-exceptions-2026.html", "Blocked credits under section 17(5)")],
    cta_h="Installing or supplying a solar plant?", cta_b=C,
    keywords="gst on solar power plant, gst rate on solar power plant, gst on solar power plant installation, gst itc on solar power plant, gst input on solar power plant, gst credit on solar power plant, gst refund on solar power plant, gst registration for solar power plant, solar panel gst 5 percent, solar epc 70 30 gst",
    desc="GST on solar power plants in India: solar modules, cells and devices 5% from 22 September 2025 (earlier 12%); EPC contracts valued 70:30 for about 8.9% effective; ITC for business use but not for plants selling exempt electricity; inverted duty refunds; registration for EPC contractors.",
    howto={"name": "How to handle GST on a solar project", "description": "Classify, value, credit, register.", "steps": [
        {"name": "Classify the contract", "text": "Separate goods supply, composite EPC (70:30) or separate services."},
        {"name": "Apply current rates", "text": "5% on solar goods from 22 September 2025; services at 18%."},
        {"name": "Check credit", "text": "Taxable business use: credit generally available; electricity sale only: no credit."},
        {"name": "Register and invoice", "text": "State registrations for project sites and invoices showing the valuation split."}]})]

for p in PAGES:
    html = page(slug=p["slug"], title=p["title"], description=p["desc"], keywords=p["keywords"], hero_kicker=p["kicker"],
                hero_title_html=f'{p["title"]}, <em>{p["em"]}</em>', hero_lead=p["lead"], sections=p["sections"], faqs=p["faqs"],
                related=[(h, "Related", t) for h, t in p["related"]], cta_headline=p["cta_h"], cta_body=p["cta_b"], howto=p["howto"])
    write_page(p["slug"], html)
print("Batch NU complete")
