# -*- coding: utf-8 -*-
"""Batch MY (29 Nov 2026): Demerger in India - what a demerger is, the company law route (scheme of arrangement under sections
230 to 232 of the Companies Act, 2013 through the NCLT, and the fast-track route under section 233 for eligible companies), the
income tax conditions for a tax-neutral demerger (section 2(19AA)), exemptions for the demerged company and shareholders (sections
47(vib) and 47(vid)), cost and holding period of shares (sections 49(2C) / 49(2D)), carry-forward of losses (section 72A(4)), GST
and stamp duty points, and well-known examples.
Demand: sweep ac292 (29 Nov 2026), all 7 markets: 'demerger in india' (coverage 0.00), 'income tax implications on demerger',
'demergers in india 2025', 'demerger examples in india' (0.50). No demerger page on the site. Family businesses separating
divisions, groups preparing for investment or listing, and shareholders of listed demergers need advice. User steer 26 Nov 2026.
Facts (verified by web search 29 Nov 2026 - Taxmann 'Types and Methods of Demerger', Indian Kanoon text of section 2(19AA),
Income Tax Department section 72A notes, iPleaders, Vinod Kothari on fast-track demergers, WIRC-ICAI material): section 2(19AA)
defines demerger as a transfer of one or more undertakings under a scheme of arrangement under sections 230 to 232 of the Companies
Act, 2013, where all property and liabilities of the undertaking pass to the resulting company at book values, the resulting
company issues shares to the demerged company's shareholders on a proportionate basis, shareholders holding at least three-fourths
in value of the demerged company's shares become shareholders of the resulting company, and the transfer is on a going concern
basis; failing any condition loses tax neutrality; section 47(vib) exempts the transfer of the undertaking by the demerged company,
section 47(vid) exempts the issue of shares to shareholders; section 72A(4) lets the resulting company carry forward the losses and
unabsorbed depreciation of the demerged undertaking only for a qualifying demerger; cost of acquisition of shares in the resulting
company is a proportion of the cost of the original shares based on net book value of assets transferred to net worth, with the
original cost reduced accordingly (sections 49(2C) / 49(2D)), and the holding period includes the period the original shares were
held; tax neutrality of fast-track schemes under section 233 has been debated. Examples: ITC's hotels business demerged into ITC
Hotels (effective 1 January 2025) and Reliance Industries' financial services business into Jio Financial Services (2023). The
same concepts continue in the Income-tax Act, 2025 under new section numbers. No court-case claims, no fees, no stamp duty
figures, no portal menu paths. advisory_lib.contact() is not used."""
import advisory_lib as A
from advisory_lib import ul, table, call_box, sources
from build_lib import page, write_page

A.UPDATED = "Last updated: 29 November 2026."
SLUG = "demerger-in-india-meaning-process-nclt-section-230-232-tax-neutral-section-2-19aa-47-vib-72a-cost-of-shares-examples-2026"

C = ("WhatsApp +91 78018 87130 or email info@bharatquantumprospera.com with the group structure, which business or division "
     "is to be separated, the latest financial statements, the shareholding of each company, any accumulated losses, lenders "
     "and key licences involved, and the purpose of the demerger (succession, investment, listing or focus). Or book a call "
     "directly.")
PAGES = [dict(
    slug=SLUG,
    title="Demerger in India (2026): Meaning, Process Through NCLT Under Sections 230-232, Tax-Neutral Conditions Under Section 2(19AA), Shareholder Tax, Cost of Shares, Losses and Examples",
    em="split a business without a tax bill - if every condition is met.",
    kicker="/ Family businesses, company groups and shareholders of demerging companies &middot; Restructuring and capital gains &middot; Updated 2026-11-29",
    lead=("<strong>A demerger transfers one or more undertakings of a company to another company (the resulting company), which issues its shares to the demerged company's shareholders. "
          "In India it is done through a scheme of arrangement under sections 230 to 232 of the Companies Act, 2013, approved by the NCLT, or through the fast-track route under section 233 for eligible companies. "
          "It is tax-neutral for the company and shareholders only if every condition in section 2(19AA) of the Income-tax Act is met - including transfer of all assets and liabilities at book value, proportionate share issue, and at least three-fourths in value of shareholders becoming shareholders of the resulting company.</strong>"),
    sections=[
        ("/ Tax-neutral demerger: conditions and effects", "Sections 2(19AA), 47, 49 and 72A of the Income-tax Act.",
         table(["Point", "Position"], [
             ["Route", "Scheme of arrangement under sections 230 to 232 of the Companies Act, 2013"],
             ["Assets and liabilities", "All property and liabilities of the undertaking pass to the resulting company"],
             ["Values", "Transferred at book values"],
             ["Shares", "Resulting company issues shares to the demerged company's shareholders proportionately"],
             ["Three-fourths test", "Holders of at least three-fourths in value of the demerged company's shares become shareholders of the resulting company"],
             ["Going concern", "The undertaking is transferred on a going concern basis"],
             ["Company-level tax", "Transfer of the undertaking exempt under section 47(vib)"],
             ["Shareholder-level tax", "Receipt of resulting company shares exempt under section 47(vid)"],
             ["Cost of new shares", "Part of the original cost, in the ratio of net book value transferred to net worth; original cost reduced by the same amount (sections 49(2C) / 49(2D))"],
             ["Holding period", "Includes the period the original shares were held"],
             ["Losses", "Resulting company can carry forward the undertaking's losses and unabsorbed depreciation (section 72A(4))"]])
         + ul("<strong>One miss breaks it:</strong> failing any section 2(19AA) condition can make the transfer and the share issue taxable and can cost the loss carry-forward.",
              "<strong>New Act:</strong> the same concepts continue in the Income-tax Act, 2025 under new section numbers.")),
        ("/ Process, practical points and examples", "From board approval to NCLT order.",
         ul("<strong>Scheme and approvals:</strong> board approval of the scheme, valuation and share entitlement ratio, meetings or consents of shareholders and creditors, notices to regulators and the tax department, and the NCLT order.",
            "<strong>Fast-track route:</strong> section 233 allows certain classes, such as small companies and holding and wholly owned subsidiary companies, to use a faster route; whether such schemes meet every tax-neutral condition should be checked case by case.",
            "<strong>GST:</strong> transfer of a going concern is exempt, and input tax credit can be transferred to the resulting company in the prescribed manner.",
            "<strong>Stamp duty:</strong> payable under state law on the NCLT order or transfer; plan for it early.",
            "<strong>Listed demergers:</strong> shareholders receive resulting company shares in the announced ratio, split their original cost under sections 49(2C) / 49(2D), and keep the original holding period. Examples include ITC's hotels business moving into ITC Hotels (effective 1 January 2025) and Reliance Industries' financial services business into Jio Financial Services (2023).",
            "<strong>Alternatives:</strong> a slump sale or a share transfer may suit better where the shareholder base will not move together.")
         + call_box("demergers and group restructuring", ["Structure and section 2(19AA) review",
                                                          "Scheme drafting support and share entitlement ratio",
                                                          "Losses, MAT and tax attribute analysis",
                                                          "GST, stamp duty and registration transfers",
                                                          "Shareholder cost split after listed demergers"],
                    "Group structure, division to separate, financials, shareholding, losses, lenders and licences, purpose.")
         + sources("Income-tax Act, 1961 (sections 2(19AA), 2(42A), 47(vib), 47(vid), 49(2C), 49(2D) and 72A(4)) and the corresponding provisions of the Income-tax Act, 2025; Companies Act, 2013 (sections 230 to 233); Taxmann, Income Tax Department section 72A notes and WIRC-ICAI material; site slump sale, M&A and acquisition pages.")),
    ],
    faqs=[("What is a demerger in India?", "The transfer of one or more undertakings of a company to a resulting company under a scheme of arrangement, with the resulting company issuing its shares to the demerged company's shareholders. It is approved by the NCLT under sections 230 to 232 of the Companies Act, 2013, or through the fast-track route under section 233 for eligible companies."),
          ("Is a demerger taxable in India?", "Not if it meets every condition in section 2(19AA): all assets and liabilities of the undertaking move at book value, the resulting company issues shares proportionately, at least three-fourths in value of shareholders become its shareholders, and the transfer is on a going concern basis. Then the company is exempt under section 47(vib) and shareholders under section 47(vid)."),
          ("How do I calculate the cost of shares received in a demerger?", "Split the cost of your original shares in the ratio of the net book value of assets transferred to the net worth of the demerged company before the demerger. That part becomes the cost of the new shares and is deducted from the cost of the original shares (sections 49(2C) and 49(2D)). The holding period includes the time you held the original shares."),
          ("Can the resulting company use the losses of the demerged business?", "Yes, for a qualifying demerger. Section 72A(4) allows the accumulated losses and unabsorbed depreciation relating to the demerged undertaking to be carried forward by the resulting company."),
          ("What are examples of demergers in India?", "ITC's hotels business was demerged into ITC Hotels, effective 1 January 2025, and Reliance Industries' financial services business into Jio Financial Services in 2023. Many private groups also demerge divisions for succession, investment or focus."),
          ("What should I send to start?", "WhatsApp +91 78018 87130 or email info@bharatquantumprospera.com with the group structure, the division to separate, financial statements, shareholding, losses, lenders and licences, and the purpose. Or book a call directly.")],
    related=[("slump-sale-india-tax-section-50b-net-worth-form-3cea-rule-11uae-going-concern-gst-exemption-vs-share-sale-2026.html", "Slump sale tax under section 50B"),
             ("ma-transactions.html", "M&A transaction support"),
             ("how-to-acquire-a-company-in-india-foreign-buyer-process-fema-cci-tax-2026.html", "How to acquire a company in India"),
             ("convert-private-limited-company-to-llp-india-rules-form-18-section-47-xiiib-tax-free-conditions-60-lakh-5-crore-2026.html", "Convert a company into an LLP")],
    cta_h="Planning to separate a business or division?", cta_b=C,
    keywords="demerger in india, demerger meaning, income tax implications on demerger, demergers in india 2025, demerger examples in india, section 2(19aa), section 47(vib), section 47(vid), cost of shares after demerger 49(2c), section 72a(4) demerger losses, nclt scheme sections 230 232, fast track demerger section 233",
    desc="Demerger in India: NCLT scheme under sections 230-232 or fast-track under 233; tax-neutral if section 2(19AA) conditions are met (book value, proportionate shares, three-fourths shareholders, going concern); 47(vib) / 47(vid) exemptions, cost split under 49(2C) / (2D), 72A(4) losses, examples.",
    howto={"name": "How to plan a tax-neutral demerger", "description": "Define, test, approve, transfer.", "steps": [
        {"name": "Define the undertaking", "text": "Identify the assets, liabilities, people and contracts that move."},
        {"name": "Test section 2(19AA)", "text": "Book values, proportionate shares, three-fourths shareholders, going concern."},
        {"name": "Get approvals", "text": "Board, valuation, shareholders and creditors, regulators and the NCLT."},
        {"name": "Transfer and report", "text": "Stamp duty, GST credit transfer, registrations and shareholder cost split."}]})]

for p in PAGES:
    html = page(slug=p["slug"], title=p["title"], description=p["desc"], keywords=p["keywords"], hero_kicker=p["kicker"],
                hero_title_html=f'{p["title"]}, <em>{p["em"]}</em>', hero_lead=p["lead"], sections=p["sections"], faqs=p["faqs"],
                related=[(h, "Related", t) for h, t in p["related"]], cta_headline=p["cta_h"], cta_body=p["cta_b"], howto=p["howto"])
    write_page(p["slug"], html)
print("Batch MY complete")
