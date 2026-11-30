# -*- coding: utf-8 -*-
"""Batch QC (30 Nov 2026): Capital gains on sale of land and building together (factory, office, commercial property) in India - when
a business sells land with a building on which depreciation was claimed, the building is a depreciable asset in a block, so its gain is
computed under the block rules and treated as short-term regardless of holding period (old section 50), while land is not
depreciable and gives long-term gain if held over 24 months; the composite price must be reasonably bifurcated between land and
building (ITAT Surat; ITAT Ahmedabad held factory land long-term and building / borewell short-term under section 50); stamp duty
value can override the price for land and building (old section 50C); long-term gains on land taxed at 12.5% without indexation for
transfers on or after 23 July 2024, with the option of 20% with indexation only for resident individuals / HUFs on property acquired
before that date (not for firms / companies); reinvestment: specified bonds (old section 54EC) up to the annual limit within six months
- courts have allowed it for depreciable buildings held long-term though the department may contest; shifting of industrial undertaking
relief (old section 54G) subject to conditions; GST: land and completed building outside GST, movable plant sold with it is taxable;
buyer deducts 1% TDS on immovable property above the threshold (old section 194-IA); slump sale as an alternative for a whole
undertaking (site slump sale page); Income-tax Act, 2025 from 1 April 2026 - provisions continue under new section numbers.
Demand: sweep ac322 (30 Nov 2026), all 7 markets: 'capital gain on sale of land and building together', 'capital gain on sale of
factory land & building', 'capital gain on sale of industrial land and building', 'calculation of capital gain on sale of land and
building' (coverage 0.50). Site property sale page covers residential individuals; no business land-and-building page. User steer 26
Nov 2026.
Facts (verified by web search 30 Nov 2026 - ITAT orders (Surat on bifurcation, Ahmedabad on factory land long-term vs building short-term,
Vertex Manufacturing), Delhi High Court order (2012), ICAI BoS material on exemptions, Income Tax Department pages on capital gains
exemptions, Taxguru guide on a company selling industrial plot with building, itatonline Q&A, TaxTMI). 12.5% rate / grandfathering
option, 54EC annual limit and 194-IA threshold follow the Finance (No.2) Act 2024 and statute as widely published - not quoted beyond
the rate; no prices or fees; no portal menu paths. advisory_lib.contact() is not used."""
import advisory_lib as A
from advisory_lib import ul, table, call_box, sources
from build_lib import page, write_page

A.UPDATED = "Last updated: 30 November 2026."
SLUG = "capital-gain-on-sale-of-land-and-building-together-factory-india-section-50-depreciable-short-term-land-long-term-50c-54ec-54g-2026"

C = ("WhatsApp +91 78018 87130 or email info@bharatquantumprospera.com with who owns the property (individual, firm, LLP or company), "
     "when the land and building were acquired, depreciation claimed on the building, the sale agreement and price, the stamp duty "
     "value, any plant sold with it, and your reinvestment plans. Or book a call directly.")
PAGES = [dict(
    slug=SLUG,
    title="Capital Gain on Sale of Land and Building Together in India (2026): Factory and Commercial Property, Section 50 for Depreciable Buildings, Land as Long-Term, 50C and Reliefs",
    em="split the price - the building and the land are taxed differently.",
    kicker="/ Businesses, firms and companies selling factories, offices and commercial property &middot; Capital gains &middot; Updated 2026-11-30",
    lead=("<strong>When a business sells land with a building it has depreciated, the two are taxed differently: the building's gain is computed under the block-of-assets rules and treated as short-term whatever the holding period, while land held over 24 months gives long-term gain - taxed at 12.5% without indexation for sales from 23 July 2024. "
          "The composite price must be reasonably split between land and building, and stamp duty value can override the agreed price. "
          "Reinvestment reliefs, GST on plant sold along, and the buyer's 1% TDS complete the picture.</strong>"),
    sections=[
        ("/ How each part is taxed", "Land vs depreciable building.",
         table(["Point", "Position"], [
             ["Building on which depreciation was claimed", "Gain computed under block rules; short-term regardless of holding period"],
             ["Land (not depreciable)", "Long-term if held over 24 months; 12.5% without indexation for sales from 23 July 2024"],
             ["Indexation option", "20% with indexation only for resident individuals / HUFs on property bought before 23 July 2024 - not firms or companies"],
             ["Price split", "Composite consideration to be reasonably bifurcated, often on stamp duty value or a valuer's report"],
             ["Stamp duty value", "Can replace the agreed price where higher, within tolerance"],
             ["Plant and machinery sold with it", "Separate block treatment and GST at the applicable rate"]])
         + ul("<strong>Tribunal guidance:</strong> tribunals have required a reasonable split of a composite price and held factory land long-term while the building and borewell were short-term under the block rules.",
              "<strong>Law in force:</strong> from 1 April 2026 the Income-tax Act, 2025 applies; these provisions continue under new section numbers.")),
        ("/ Reliefs and practical points", "Reducing and managing the tax.",
         ul("<strong>Specified bonds:</strong> investment in notified bonds within six months can exempt long-term gains up to the annual limit; courts have allowed this for depreciable buildings held long-term, though the department may contest.",
            "<strong>Shifting an industrial undertaking:</strong> relief is available where a factory moves from an urban area and gains are reinvested as specified.",
            "<strong>Set-off:</strong> short-term gains on the building can absorb carried-forward losses; plan the timing.",
            "<strong>GST:</strong> land and a completed building are outside GST; movable plant and fittings sold with it are taxable supplies.",
            "<strong>Buyer's TDS:</strong> the buyer deducts 1% on immovable property above the threshold - match it in Form 26AS.",
            "<strong>Whole undertaking:</strong> if the entire business is sold as a going concern, slump sale rules may apply instead - see the slump sale page.")
         + call_box("Business property sale help", ["Land vs building price split",
                                                    "Capital gains computation",
                                                    "Stamp duty value review",
                                                    "Bond and relocation reliefs",
                                                    "GST and TDS on the deal"],
                    "Owner type, acquisition dates, depreciation, agreement, stamp duty value, plans.")
         + sources("Income-tax Act, 1961 and Income-tax Act, 2025; Finance (No. 2) Act, 2024; ITAT orders (Surat, Ahmedabad, Mumbai); Delhi High Court (2012); ICAI study material on capital gains exemptions; Income Tax Department pages on capital gains exemptions; Taxguru, itatonline and TaxTMI notes; site property sale, section 50C, slump sale and capital gains account pages.")),
    ],
    faqs=[("How is capital gain calculated when land and building are sold together?", "Split the price reasonably between land and building. The building, if depreciated, is taxed as short-term under the block rules; land held over 24 months is long-term at 12.5% without indexation for sales from 23 July 2024."),
          ("Is gain on sale of a factory building short-term?", "Yes, if depreciation was claimed on it as part of a block of assets - the gain is treated as short-term whatever the holding period."),
          ("Can a company claim indexation on land sold after 23 July 2024?", "No. The 20% with indexation option is only for resident individuals and HUFs on property acquired before that date. Companies and firms pay 12.5% without indexation on long-term gains."),
          ("Can I save tax on sale of factory land and building with bonds?", "Investment in notified bonds within six months can exempt long-term gains up to the annual limit; for depreciable buildings, courts have allowed it, though it may be contested."),
          ("Is GST payable on sale of land and building?", "No on land and a completed building. Yes on movable plant, machinery and fittings sold along with them."),
          ("What should I send to start?", "WhatsApp +91 78018 87130 or email info@bharatquantumprospera.com with owner type, acquisition dates, depreciation, the agreement, stamp duty value and reinvestment plans. Or book a call directly.")],
    related=[("tax-on-property-sale-india-2026-residents-ltcg-12-5-or-20-indexation-calculation-tds-save-tax.html", "Tax on property sale"),
             ("best-ca-section-50c-stamp-duty-property-india.html", "Section 50C and stamp duty value"),
             ("slump-sale-india-tax-section-50b-net-worth-form-3cea-rule-11uae-going-concern-gst-exemption-vs-share-sale-2026.html", "Slump sale"),
             ("joint-development-agreement-tax-india-section-45-5a-capital-gains-completion-certificate-stamp-duty-value-194ic-tds-landowner-gst-2026.html", "Joint development agreement tax")],
    cta_h="Selling a factory or commercial property?", cta_b=C,
    keywords="capital gain on sale of land and building together, capital gain on sale of factory land and building, capital gain on sale of industrial land and building, calculation of capital gain on sale of land and building, section 50 depreciable asset short term, land long term capital gain 12.5, 54ec on depreciable building, 54g industrial undertaking, gst on sale of factory, 194ia tds",
    desc="Capital gain on sale of land and building together: depreciated building short-term under block rules, land long-term after 24 months at 12.5% without indexation (indexation option only for resident individuals / HUFs); split the price; stamp duty value; bonds and relocation relief; GST on plant; 1% TDS.",
    howto={"name": "How to compute gains on selling land and building", "description": "Split, compute, relieve, comply.", "steps": [
        {"name": "Split the price", "text": "Apportion the sale price between land and building reasonably."},
        {"name": "Compute each part", "text": "Building under block rules (short-term); land long-term if held over 24 months."},
        {"name": "Apply stamp duty and reliefs", "text": "Check stamp duty value; consider bonds or relocation relief."},
        {"name": "Handle GST and TDS", "text": "GST on plant sold along; match the buyer's 1% TDS."}]})]

for p in PAGES:
    html = page(slug=p["slug"], title=p["title"], description=p["desc"], keywords=p["keywords"], hero_kicker=p["kicker"],
                hero_title_html=f'{p["title"]}, <em>{p["em"]}</em>', hero_lead=p["lead"], sections=p["sections"], faqs=p["faqs"],
                related=[(h, "Related", t) for h, t in p["related"]], cta_headline=p["cta_h"], cta_body=p["cta_b"], howto=p["howto"])
    write_page(p["slug"], html)
print("Batch QC complete")
