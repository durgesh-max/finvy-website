# -*- coding: utf-8 -*-
"""Batch NF (29 Nov 2026): Corporate insolvency resolution process (CIRP) under the Insolvency and Bankruptcy Code, 2016 - who can
start it (financial creditors section 7, operational creditors section 9 after a section 8 demand notice, the company itself
section 10), the INR 1 crore minimum default, moratorium (section 14), interim resolution professional, committee of creditors,
resolution plan approval by 66% of CoC voting share, the 330-day outer limit, liquidation if no plan, section 29A, pre-packaged
insolvency for MSMEs, and the IBC (Amendment) Act, 2026 - written for unpaid suppliers, lenders and directors of stressed companies.
Demand: sweep ac294 (29 Nov 2026), all 7 markets: 'insolvency and bankruptcy code (ibc) process' (coverage 0.20), 'ibc
insolvency process' (0.33), 'ibc liquidation process regulations' (0.40-0.50). No IBC page on the site beyond voluntary
liquidation. Operational creditors with unpaid invoices, lenders and promoters facing applications need advice. User steer
26 Nov 2026.
Facts (verified by web search 29 Nov 2026 - SCC Online note on S.O. 1205(E) of 24 March 2020, NCLT / NCLAT orders applying the
INR 1 crore threshold reported by Taxscan, ca2013.com section 4 and 54A text, Taxscan on the INR 10 lakh pre-pack threshold,
Bar & Bench, Taxmann, LKS, LiveLaw and SCC Online analyses of the IBC (Amendment) Act, 2026): minimum default for CIRP is INR 1
crore (S.O. 1205(E), 24 March 2020); pre-packaged insolvency (Chapter III-A, section 54A) is for corporate MSMEs with a minimum
default of INR 10 lakh, and its regulations were amended in 2026; the 330-day outer limit dates from the 2019 amendment; the
IBC (Amendment) Act, 2026 (passed March 2026) adds time limits for admission of applications under sections 7, 9 and 10,
restructures withdrawal under section 12A and allows the CoC, with 66% voting, to seek restoration of CIRP from liquidation
(section 33(1A)); commentators differ on which provisions are in force, some applying from 26 May 2026 and others awaiting
notification. Standard Code features (sections 7, 8, 9, 10, 14, 16-17, 21, 29A, 30-31, 33) are stated generally. No case names,
no fees, no portal menu paths. advisory_lib.contact() is not used."""
import advisory_lib as A
from advisory_lib import ul, table, call_box, sources
from build_lib import page, write_page

A.UPDATED = "Last updated: 29 November 2026."
SLUG = "ibc-insolvency-process-india-cirp-section-7-9-10-1-crore-default-moratorium-coc-330-days-ibc-amendment-2026"

C = ("WhatsApp +91 78018 87130 or email info@bharatquantumprospera.com with whether you are a supplier, lender, director or "
     "shareholder, the amount and age of the default, invoices, contracts and correspondence, any demand notice or NCLT "
     "application received or sent, and the company's latest financial statements if available. Or book a call directly.")
PAGES = [dict(
    slug=SLUG,
    title="IBC Insolvency Process in India (2026): Corporate Insolvency Resolution Process (CIRP) Under Sections 7, 9 and 10, INR 1 Crore Default, Moratorium, Committee of Creditors, 330 Days, Liquidation and the IBC Amendment Act 2026",
    em="what happens when a company cannot pay.",
    kicker="/ Unpaid suppliers and service providers, lenders, and directors of stressed companies &middot; Insolvency and recovery &middot; Updated 2026-11-29",
    lead=("<strong>The corporate insolvency resolution process (CIRP) under the Insolvency and Bankruptcy Code, 2016 lets a financial creditor (section 7), an operational creditor after a demand notice (section 9), or the company itself (section 10) apply to the NCLT once a default of at least INR 1 crore has occurred. "
          "On admission a moratorium stops suits and recovery, an insolvency professional takes over management, and the committee of creditors decides on a resolution plan, which needs 66% of its voting share - within an outer limit of 330 days, failing which the company goes into liquidation. "
          "The IBC (Amendment) Act, 2026 adds admission timelines and changes withdrawal and liquidation rules, with some provisions still awaiting notification.</strong>"),
    sections=[
        ("/ How CIRP works", "Insolvency and Bankruptcy Code, 2016.",
         table(["Stage", "What happens"], [
             ["Who can apply", "Financial creditor (section 7), operational creditor (section 9) or the corporate debtor (section 10)"],
             ["Minimum default", "INR 1 crore (notification of 24 March 2020)"],
             ["Operational creditors", "Must first serve a demand notice (section 8); the debtor can point to a pre-existing dispute or pay"],
             ["Admission", "NCLT admits if debt and default are established; the 2026 amendment adds time limits for this stage"],
             ["Moratorium (section 14)", "Suits, enforcement and recovery against the company are stopped"],
             ["Insolvency professional", "Interim resolution professional, then resolution professional, runs the company"],
             ["Committee of creditors (CoC)", "Financial creditors decide; a resolution plan needs 66% of the voting share"],
             ["Time limit", "330-day outer limit including litigation"],
             ["No plan approved", "Liquidation; the 2026 amendment lets the CoC, with 66% voting, seek restoration of CIRP"]])
         + ul("<strong>Section 29A:</strong> certain persons - including those connected with the defaulting company in specified ways - cannot submit a resolution plan.",
              "<strong>2026 amendment status:</strong> the IBC (Amendment) Act, 2026 was passed in March 2026; some provisions apply from 26 May 2026 and others await notification - check the current position before acting.")),
        ("/ What it means for suppliers, lenders and directors", "Practical points.",
         ul("<strong>Unpaid suppliers (operational creditors):</strong> below the INR 1 crore threshold, IBC is not available - use civil recovery, MSME Samadhaan where eligible, or negotiation; above it, a well-drafted section 8 demand notice and clean invoices are essential.",
            "<strong>Lenders (financial creditors):</strong> record of default from an information utility and loan documentation support a section 7 application.",
            "<strong>Directors and promoters:</strong> once CIRP starts, the board is suspended; co-operate with the resolution professional, and note possible scrutiny of past transactions (preferential, undervalued or fraudulent).",
            "<strong>Pre-packaged insolvency:</strong> corporate MSMEs can use a pre-packaged process (minimum default INR 10 lakh) where the debtor and creditors agree a plan before going to the NCLT; its regulations were amended in 2026.",
            "<strong>Claims:</strong> creditors must file claims with the resolution professional within the time announced; late claims risk being left out of the plan.",
            "<strong>Solvent closure is different:</strong> a company that can pay its debts closes through voluntary liquidation or strike-off, not CIRP.")
         + call_box("IBC, insolvency and recovery support", ["Demand notice and claim preparation",
                                                            "Assessing a section 7, 9 or 10 route",
                                                            "Claim filing with the resolution professional",
                                                            "Director and promoter exposure review",
                                                            "Pre-pack and out-of-court settlement options"],
                    "Your role, default amount and age, invoices and contracts, notices or applications, financials.")
         + sources("Insolvency and Bankruptcy Code, 2016 (sections 4, 7 to 10, 12A, 14, 21, 29A, 30, 31, 33 and Chapter III-A) as amended, including the IBC (Amendment) Act, 2026; notification S.O. 1205(E) dated 24 March 2020; IBBI regulations; Bar & Bench, Taxmann, LKS, LiveLaw and SCC Online analyses of the 2026 amendment; site voluntary liquidation, strike-off and MSME payment pages.")),
    ],
    faqs=[("What is the IBC insolvency process?", "The corporate insolvency resolution process (CIRP) under the Insolvency and Bankruptcy Code, 2016. A creditor or the company applies to the NCLT after a default of at least INR 1 crore; on admission a moratorium applies, an insolvency professional takes over, and the committee of creditors decides on a resolution plan within an outer limit of 330 days, failing which the company is liquidated."),
          ("What is the minimum default to start insolvency under the IBC?", "INR 1 crore, as notified on 24 March 2020. Pre-packaged insolvency for corporate MSMEs has a lower minimum default of INR 10 lakh."),
          ("Can an unpaid supplier file insolvency against a company?", "Yes, as an operational creditor under section 9, if the unpaid amount in default is at least INR 1 crore. The supplier must first serve a demand notice under section 8, and the application can fail if there is a genuine pre-existing dispute."),
          ("What is the moratorium under section 14 of the IBC?", "From admission of the CIRP application, suits and proceedings, enforcement of security and recovery against the company are stopped, so the resolution process can run without a race between creditors."),
          ("What changed with the IBC Amendment Act, 2026?", "It adds time limits for admitting applications under sections 7, 9 and 10, restructures withdrawal of applications under section 12A, and allows the committee of creditors, with 66% voting, to seek restoration of CIRP after a liquidation order. Some provisions apply from 26 May 2026 and others await notification."),
          ("What should I send to start?", "WhatsApp +91 78018 87130 or email info@bharatquantumprospera.com with your role, the default amount and age, invoices and contracts, any notice or application, and the company's financials. Or book a call directly.")],
    related=[("voluntary-liquidation-of-company-india-section-59-ibc-declaration-of-solvency-process-vs-strike-off-tax-section-46-2026.html", "Voluntary liquidation of a company"),
             ("close-company-in-india-strike-off-stk-2-procedure-restore-foreign-subsidiary-2026.html", "Close a company by strike-off"),
             ("amalgamation-in-india-merger-of-companies-process-nclt-section-233-fast-track-tax-neutral-section-2-1b-47-vi-72a-losses-2026.html", "Amalgamation in India"),
             ("ma-transactions.html", "M&A transaction support")],
    cta_h="Owed money by a company, or facing an IBC application?", cta_b=C,
    keywords="ibc insolvency process, insolvency and bankruptcy code process, cirp process india, section 7 ibc, section 9 ibc operational creditor, section 10 ibc, ibc 1 crore default threshold, section 14 moratorium, committee of creditors 66 percent, 330 days cirp, ibc amendment act 2026, pre-packaged insolvency msme, ibc liquidation process",
    desc="IBC insolvency process (CIRP) in India: sections 7, 9 and 10 applicants, INR 1 crore minimum default, section 8 demand notice, section 14 moratorium, resolution professional, CoC approval at 66%, 330-day limit, liquidation, section 29A, MSME pre-pack, and the IBC Amendment Act 2026.",
    howto={"name": "How a creditor approaches the IBC process", "description": "Threshold, notice, apply, claim.", "steps": [
        {"name": "Check the threshold", "text": "Default of at least INR 1 crore; otherwise use other recovery routes."},
        {"name": "Serve notice (operational creditors)", "text": "Section 8 demand notice with invoices and proof of delivery."},
        {"name": "Apply to the NCLT", "text": "Section 7 or 9 application with documents establishing debt and default."},
        {"name": "File and follow the claim", "text": "Submit the claim to the resolution professional and track the CoC process."}]})]

for p in PAGES:
    html = page(slug=p["slug"], title=p["title"], description=p["desc"], keywords=p["keywords"], hero_kicker=p["kicker"],
                hero_title_html=f'{p["title"]}, <em>{p["em"]}</em>', hero_lead=p["lead"], sections=p["sections"], faqs=p["faqs"],
                related=[(h, "Related", t) for h, t in p["related"]], cta_headline=p["cta_h"], cta_body=p["cta_b"], howto=p["howto"])
    write_page(p["slug"], html)
print("Batch NF complete")
