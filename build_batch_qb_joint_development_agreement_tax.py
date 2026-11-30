# -*- coding: utf-8 -*-
"""Batch QB (30 Nov 2026): Joint development agreement (JDA) taxation for landowners in India - for an individual or HUF landowner
under a registered JDA, capital gains are deemed to arise in the year the completion certificate for the project (whole or part) is
issued (old section 45(5A)); full value of consideration = stamp duty value of the landowner's share in the project on the date of the
completion certificate plus any money received; that value becomes the cost of the flats received for a later sale; 45(5A) does not
apply to companies, firms and others, to unregistered agreements, or where only money is received; if the landowner transfers the
share before the completion certificate, normal capital gains rules apply in that earlier year; the developer deducts TDS at 10% on
monetary consideration (old section 194-IC), not on consideration in kind; GST applies to development rights / flats under the JDA
framework from 1 April 2019 (developer-side reverse charge and residential conditions - details to be reviewed; landowner-side GST on
flats received treated at developer level); possession / part-performance under transfer of property law is why timing used to be
litigated (Chaturbhuj Dwarkadas Kapadia line) - 45(5A) removed that uncertainty for individuals / HUFs; Income-tax Act, 2025 from 1
April 2026 - rule continues under new section numbers (not quoted).
Demand: sweep ac322 (30 Nov 2026), all 7 markets: 'joint development agreement taxability', 'joint development agreement taxation',
'computation of capital gain on jda', 'how do you calculate capital gains tax on a joint development agreement' (coverage 0.50). No
JDA page on the site (redevelopment page covers society members, not land JDAs). Landowners hire CAs. User steer 26 Nov 2026.
Facts (verified by web search 30 Nov 2026 - Income Tax Department page on joint development agreements, ClearTax on section 45(5A) and
income tax on JDA, ICAI WMEC paper on tax aspects of JDAs, ICMAI article, Aditya Birla Capital, Paytm, Motilal Oswal and 5paisa on
194-IC, Taxguru articles, StudyCafe, ITAT Mumbai Nathani Parekh Constructions). Stamp duty value as consideration follows the statute
text. GST details stated generally; no prices or fees, no portal menu paths. advisory_lib.contact() is not used."""
import advisory_lib as A
from advisory_lib import ul, table, call_box, sources
from build_lib import page, write_page

A.UPDATED = "Last updated: 30 November 2026."
SLUG = "joint-development-agreement-tax-india-section-45-5a-capital-gains-completion-certificate-stamp-duty-value-194ic-tds-landowner-gst-2026"

C = ("WhatsApp +91 78018 87130 or email info@bharatquantumprospera.com with the joint development agreement (registered or not), "
     "whether you hold the land as an individual, HUF, firm or company, the share of flats or area and any money you receive, "
     "when the land was acquired, the project status and any completion certificate. Or book a call directly.")
PAGES = [dict(
    slug=SLUG,
    title="Joint Development Agreement Tax in India (2026): Capital Gains for Landowners Under Section 45(5A), Completion Certificate Timing, Stamp Duty Value, 10% TDS and GST",
    em="taxed when the building is complete - on its stamp duty value.",
    kicker="/ Landowners, families and HUFs giving land to developers &middot; Property tax &middot; Updated 2026-11-30",
    lead=("<strong>For an individual or HUF landowner under a registered joint development agreement, capital gains arise in the year the completion certificate is issued - not when the land is handed over. "
          "The consideration is the stamp duty value of the landowner's share in the project on that date plus any money received, and that value becomes the cost of the flats for a later sale. "
          "The developer deducts 10% TDS on money paid, and transferring your share before completion brings tax forward under the normal rules.</strong>"),
    sections=[
        ("/ How landowners are taxed", "Timing, value and scope.",
         table(["Point", "Position"], [
             ["Who gets the special rule", "Individuals and HUFs under a registered JDA"],
             ["When capital gains arise", "Year the completion certificate for the project (whole or part) is issued"],
             ["Full value of consideration", "Stamp duty value of the landowner's share in the project on that date + money received"],
             ["Cost for a later sale of flats", "The same value becomes the cost of the flats received"],
             ["Share transferred before completion", "Normal capital gains rules apply in the year of that transfer"],
             ["Not covered", "Companies, firms and others; unregistered agreements; money-only deals"],
             ["TDS", "Developer deducts 10% on money paid (not on consideration in kind)"]])
         + ul("<strong>Why the rule exists:</strong> handing over possession under a JDA used to trigger early tax disputes; the special rule fixes timing for individuals and HUFs.",
              "<strong>Law in force:</strong> FY 2025-26 is under the Income-tax Act, 1961; from 1 April 2026 the rule continues under new section numbers of the Income-tax Act, 2025.")),
        ("/ Practical points", "Before you sign and when the building is ready.",
         ul("<strong>Register the agreement:</strong> an unregistered JDA falls outside the special timing rule and can bring tax forward.",
            "<strong>Plan for tax without cash:</strong> tax arises on completion even though you receive flats, not money - plan liquidity or reinvestment.",
            "<strong>Reinvestment relief:</strong> capital gains relief on residential reinvestment or specified bonds may be available within limits and time - see the related pages.",
            "<strong>Selling the flats later:</strong> cost is the completion-date value; holding period and indexation questions need care.",
            "<strong>Firms and companies:</strong> landowners other than individuals and HUFs follow general rules and possession-based tests - take advice early.",
            "<strong>GST:</strong> development rights and flats under JDAs have their own GST rules from 1 April 2019 - review the developer's and landowner's positions together.")
         + call_box("JDA tax help", ["Agreement review before signing",
                                     "Capital gains computation on completion",
                                     "Reinvestment and liquidity planning",
                                     "TDS and Form 26AS matching",
                                     "GST review with the developer"],
                    "Agreement, ownership type, consideration, acquisition date, project status.")
         + sources("Income-tax Act, 1961 and Income-tax Act, 2025; Income Tax Department page on joint development agreements; ICAI WMEC paper and ICMAI article on tax aspects of JDAs; ClearTax, Aditya Birla Capital, Paytm, Motilal Oswal, 5paisa, Taxguru and StudyCafe notes; ITAT Mumbai order; site property sale, redevelopment, section 50C and capital gains account pages.")),
    ],
    faqs=[("When is capital gains tax payable on a joint development agreement?", "For an individual or HUF under a registered JDA, in the year the completion certificate for the project (whole or part) is issued."),
          ("How is capital gain on a JDA calculated?", "Full value is the stamp duty value of your share in the project on the completion certificate date plus any money received, less the indexed or actual cost of the land as applicable."),
          ("Is TDS deducted under a joint development agreement?", "Yes. The developer deducts 10% TDS on money paid to the landowner. No TDS applies on consideration in kind, such as flats."),
          ("What if I sell my share before the completion certificate?", "The special rule does not apply. Capital gains arise under the normal rules in the year you transfer the share."),
          ("Does the JDA rule apply to companies and firms?", "No. It applies only to individuals and HUFs under registered agreements. Others follow the general rules."),
          ("What should I send to start?", "WhatsApp +91 78018 87130 or email info@bharatquantumprospera.com with the agreement, ownership type, consideration, acquisition date and project status. Or book a call directly.")],
    related=[("tax-on-property-sale-india-2026-residents-ltcg-12-5-or-20-indexation-calculation-tds-save-tax.html", "Tax on property sale"),
             ("income-tax-on-housing-society-redevelopment-india-hardship-corpus-compensation-rent-from-builder-new-flat-capital-gains-section-54-2026.html", "Tax on housing society redevelopment"),
             ("best-ca-section-50c-stamp-duty-property-india.html", "Section 50C and stamp duty value"),
             ("capital-gains-account-scheme-cgas-1988-time-limit-account-a-b-withdrawal-closure-nri-2026.html", "Capital gains account scheme")],
    cta_h="Giving land to a developer?", cta_b=C,
    keywords="joint development agreement tax, joint development agreement taxability, computation of capital gain on jda, section 45(5a), jda capital gains completion certificate, stamp duty value jda, 194ic tds jda, landowner jda tax, jda gst, jda income tax india",
    desc="Joint development agreement tax in India: for individuals and HUFs under a registered JDA, capital gains arise in the year of the completion certificate on the stamp duty value of their share plus money received; 10% TDS on money; early transfer and non-individual landowners follow normal rules; GST.",
    howto={"name": "How landowners should handle JDA tax", "description": "Register, plan, compute, reinvest.", "steps": [
        {"name": "Register the JDA", "text": "Keep the agreement registered to use the completion-certificate timing."},
        {"name": "Track the completion certificate", "text": "Tax arises in that year on the stamp duty value of your share plus money."},
        {"name": "Plan liquidity and reinvestment", "text": "Arrange cash for tax or plan reinvestment relief within limits."},
        {"name": "Match TDS and file", "text": "Match the 10% TDS on money and report the gain correctly."}]})]

for p in PAGES:
    html = page(slug=p["slug"], title=p["title"], description=p["desc"], keywords=p["keywords"], hero_kicker=p["kicker"],
                hero_title_html=f'{p["title"]}, <em>{p["em"]}</em>', hero_lead=p["lead"], sections=p["sections"], faqs=p["faqs"],
                related=[(h, "Related", t) for h, t in p["related"]], cta_headline=p["cta_h"], cta_body=p["cta_b"], howto=p["howto"])
    write_page(p["slug"], html)
print("Batch QB complete")
