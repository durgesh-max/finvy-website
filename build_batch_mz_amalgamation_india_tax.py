# -*- coding: utf-8 -*-
"""Batch MZ (29 Nov 2026): Amalgamation (merger) in India - meaning, the Companies Act route (NCLT scheme under sections 230 to
232, fast-track under section 233 for eligible companies), the income tax definition in section 2(1B), tax neutrality for the
company and shareholders (sections 47(vi) and 47(vii)), cost and holding period of new shares, carry-forward of losses under
section 72A and its conditions, amortisation of expenses under section 35DD, GST and stamp duty points.
Demand: sweep ac293 (29 Nov 2026), all 7 markets: 'amalgamation in india' (coverage 0.00). The site had a demerger page and a
reverse-flip / inbound merger page but no general amalgamation page. Groups merging subsidiaries or sister companies, and
founders consolidating entities, need structuring and tax advice. User steer 26 Nov 2026: more call bookings.
Facts (verified by web search 29 Nov 2026 - Taxmann M&A taxation analysis, WIRC-ICAI material on amalgamation and demerger,
TaxTMI and ITAT references on section 2(1B); Income-tax Act, 1961 and Companies Act, 2013): section 2(1B) treats a merger as an
amalgamation where all property and all liabilities of the amalgamating company become those of the amalgamated company and
shareholders holding at least three-fourths in value of the amalgamating company's shares (other than shares already held by the
amalgamated company or its nominee or subsidiary) become shareholders of the amalgamated company; section 47(vi) exempts the
transfer of capital assets by the amalgamating company to an Indian amalgamated company and section 47(vii) exempts the
shareholder's exchange where the consideration is shares in the amalgamated company; the cost of the new shares is the cost of
the old shares and the holding period includes the old period; section 72A allows the accumulated loss and unabsorbed
depreciation of the amalgamating company to be treated as the amalgamated company's for eligible businesses (such as an industrial
undertaking) where the amalgamating company carried on business for three or more years, held at least three-fourths of the book
value of fixed assets for two years, and the amalgamated company holds three-fourths of those assets and continues the business
for five years - otherwise the set-off is reversed as income; section 35DD allows amalgamation expenses to be deducted in five
equal instalments. Examples are not given. The same concepts continue in the Income-tax Act, 2025 under new section numbers. No
court-case claims, no fees, no stamp duty figures, no portal menu paths. advisory_lib.contact() is not used."""
import advisory_lib as A
from advisory_lib import ul, table, call_box, sources
from build_lib import page, write_page

A.UPDATED = "Last updated: 29 November 2026."
SLUG = "amalgamation-in-india-merger-of-companies-process-nclt-section-233-fast-track-tax-neutral-section-2-1b-47-vi-72a-losses-2026"

C = ("WhatsApp +91 78018 87130 or email info@bharatquantumprospera.com with the companies involved and how they are related, "
     "the latest financial statements, the shareholding of each company, any accumulated losses or unabsorbed depreciation, "
     "lenders and key licences, and why you want to merge (simplification, cost, investment or succession). Or book a call "
     "directly.")
PAGES = [dict(
    slug=SLUG,
    title="Amalgamation in India (2026): Merger of Companies - Process Through NCLT or Fast-Track Section 233, Tax-Neutral Conditions Under Section 2(1B), Shareholder Tax, Losses Under Section 72A and Expenses",
    em="two companies become one - tax-free if the tests are met.",
    kicker="/ Company groups merging subsidiaries or sister companies, and founders consolidating entities &middot; Restructuring and capital gains &middot; Updated 2026-11-29",
    lead=("<strong>An amalgamation merges one or more companies into another (or two or more into a new company). "
          "In India it is done through a scheme of arrangement under sections 230 to 232 of the Companies Act, 2013 approved by the NCLT, or through the fast-track route under section 233 for eligible companies such as small companies and holding and wholly owned subsidiary companies. "
          "It is tax-neutral where section 2(1B) is met - all property and all liabilities move to the amalgamated company and holders of at least three-fourths in value of shares become its shareholders - so neither the company nor its shareholders pay capital gains tax.</strong>"),
    sections=[
        ("/ Tax-neutral amalgamation: conditions and effects", "Sections 2(1B), 47, 49, 72A and 35DD of the Income-tax Act.",
         table(["Point", "Position"], [
             ["Assets and liabilities", "All property and all liabilities of the amalgamating company pass to the amalgamated company"],
             ["Three-fourths test", "Holders of at least three-fourths in value of the amalgamating company's shares become shareholders of the amalgamated company"],
             ["Company-level tax", "Transfer of capital assets to an Indian amalgamated company exempt under section 47(vi)"],
             ["Shareholder-level tax", "Exchange of shares for shares of the amalgamated company exempt under section 47(vii)"],
             ["Cost and holding period", "Cost of old shares carries over to the new shares; holding period includes the old period"],
             ["Losses (section 72A)", "Accumulated loss and unabsorbed depreciation can move to the amalgamated company for eligible businesses, subject to conditions"],
             ["Expenses (section 35DD)", "Amalgamation expenses deductible in five equal yearly instalments"]])
         + ul("<strong>Section 72A conditions:</strong> the amalgamating company must have carried on business for three or more years and held at least three-fourths of the book value of its fixed assets for two years; the amalgamated company must hold three-fourths of those assets and continue the business for five years, or the set-off is reversed as income.",
              "<strong>New Act:</strong> the same concepts continue in the Income-tax Act, 2025 under new section numbers.")),
        ("/ Process and practical points", "From board approval to NCLT or Regional Director order.",
         ul("<strong>NCLT route:</strong> board approval of the scheme, valuation and share exchange ratio, shareholder and creditor meetings or consents, notices to regulators and the tax department, and the NCLT sanction.",
            "<strong>Fast-track route:</strong> section 233 lets eligible companies, such as small companies and holding and wholly owned subsidiary companies, seek approval from the Regional Director without a full NCLT hearing; eligibility should be checked against the current rules.",
            "<strong>Wholly owned subsidiaries:</strong> when a parent absorbs its wholly owned subsidiary, no shares are issued, and the scheme mainly deals with assets, liabilities, employees and licences.",
            "<strong>GST:</strong> transfer of a business as a going concern is exempt, and unused input tax credit can be transferred in the prescribed manner.",
            "<strong>Stamp duty:</strong> payable under state law on the order; plan for it early, especially where land and buildings move.",
            "<strong>Cross-border mergers:</strong> inbound and outbound mergers with foreign companies also need RBI compliance; see the reverse-flip page.")
         + call_box("amalgamations and group restructuring", ["Section 2(1B) and 72A eligibility review",
                                                              "Choosing NCLT or fast-track route",
                                                              "Share exchange ratio and valuation coordination",
                                                              "GST credit, stamp duty and registration transfers",
                                                              "Post-merger tax filings and 35DD claims"],
                    "Companies and relationship, financials, shareholding, losses, lenders and licences, purpose.")
         + sources("Income-tax Act, 1961 (sections 2(1B), 2(42A), 35DD, 47(vi), 47(vii), 49 and 72A) and the corresponding provisions of the Income-tax Act, 2025; Companies Act, 2013 (sections 230 to 234); Taxmann M&A taxation analysis and WIRC-ICAI material; site demerger, slump sale, reverse-flip and M&A pages.")),
    ],
    faqs=[("What is amalgamation in India?", "The merger of one or more companies with another company, or of two or more companies into a new company, under a scheme of arrangement. It is approved by the NCLT under sections 230 to 232 of the Companies Act, 2013, or by the Regional Director under the fast-track route in section 233 for eligible companies."),
          ("Is an amalgamation taxable?", "Not if it meets section 2(1B): all property and all liabilities pass to the amalgamated company and holders of at least three-fourths in value of shares become its shareholders. The company's transfer is then exempt under section 47(vi) and the shareholders' exchange under section 47(vii)."),
          ("What is the cost of shares received in an amalgamation?", "The cost of the shares you held in the amalgamating company becomes the cost of the new shares, and the holding period includes the time you held the old shares."),
          ("Can the losses of the merging company be carried forward?", "For eligible businesses, section 72A lets the amalgamated company carry forward the accumulated loss and unabsorbed depreciation, provided the merging company ran the business for three or more years and held three-fourths of its fixed assets for two years, and the amalgamated company keeps those assets and continues the business for five years."),
          ("What is the difference between amalgamation and demerger?", "An amalgamation combines companies into one; a demerger splits one or more undertakings out of a company into another. Each has its own tax-neutral conditions - section 2(1B) for amalgamation and section 2(19AA) for demerger."),
          ("What should I send to start?", "WhatsApp +91 78018 87130 or email info@bharatquantumprospera.com with the companies and their relationship, financial statements, shareholding, losses, lenders and licences, and the purpose. Or book a call directly.")],
    related=[("demerger-in-india-meaning-process-nclt-section-230-232-tax-neutral-section-2-19aa-47-vib-72a-cost-of-shares-examples-2026.html", "Demerger in India"),
             ("slump-sale-india-tax-section-50b-net-worth-form-3cea-rule-11uae-going-concern-gst-exemption-vs-share-sale-2026.html", "Slump sale tax under section 50B"),
             ("reverse-flip-india-fast-track-inbound-merger-section-233-rbi-tax-2026.html", "Reverse flip and inbound merger"),
             ("ma-transactions.html", "M&A transaction support")],
    cta_h="Planning to merge group companies?", cta_b=C,
    keywords="amalgamation in india, merger of companies india, amalgamation tax india, section 2(1b) amalgamation, section 47(vi) 47(vii), section 72a carry forward losses amalgamation, section 35dd amalgamation expenses, fast track merger section 233, nclt merger process, amalgamation vs demerger",
    desc="Amalgamation in India: merger through an NCLT scheme (sections 230-232) or fast-track section 233; tax-neutral under section 2(1B) when all assets and liabilities move and three-fourths of shareholders join; 47(vi) / 47(vii) exemptions, cost carry-over, section 72A losses and 35DD expenses.",
    howto={"name": "How to plan a tax-neutral amalgamation", "description": "Test, choose route, approve, integrate.", "steps": [
        {"name": "Test section 2(1B) and 72A", "text": "All assets and liabilities, three-fourths shareholders, and loss carry-forward conditions."},
        {"name": "Choose the route", "text": "NCLT scheme or fast-track section 233 if eligible."},
        {"name": "Get approvals", "text": "Board, valuation, shareholders and creditors, regulators, and the sanctioning authority."},
        {"name": "Integrate", "text": "Stamp duty, GST credit transfer, registrations, accounts and 35DD claims."}]})]

for p in PAGES:
    html = page(slug=p["slug"], title=p["title"], description=p["desc"], keywords=p["keywords"], hero_kicker=p["kicker"],
                hero_title_html=f'{p["title"]}, <em>{p["em"]}</em>', hero_lead=p["lead"], sections=p["sections"], faqs=p["faqs"],
                related=[(h, "Related", t) for h, t in p["related"]], cta_headline=p["cta_h"], cta_body=p["cta_b"], howto=p["howto"])
    write_page(p["slug"], html)
print("Batch MZ complete")
