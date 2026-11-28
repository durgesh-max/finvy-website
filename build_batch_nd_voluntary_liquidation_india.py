# -*- coding: utf-8 -*-
"""Batch ND (29 Nov 2026): Voluntary liquidation of a company in India - section 59 of the Insolvency and Bankruptcy Code, 2016
and the IBBI (Voluntary Liquidation Process) Regulations, 2017; who can use it (solvent companies that have not defaulted),
the declaration of solvency, member and creditor approvals, the insolvency professional as liquidator, claims, distribution and
the NCLT dissolution order; voluntary liquidation vs strike-off (section 248 of the Companies Act); and tax on distribution
(section 46 and deemed dividend under section 2(22)(c)).
Demand: sweep ac294 (29 Nov 2026), all 7 markets: 'voluntary liquidation of company in india', 'voluntary winding up india'
(coverage 0.33), 'how to put a company into voluntary liquidation', 'what is voluntary liquidation', 'voluntary liquidation
india', 'company liquidation india' (0.40-0.50). The site covers closure only through strike-off. Promoters closing solvent
companies with assets, and foreign parents winding up Indian subsidiaries, need advice. User steer 26 Nov 2026.
Facts (verified by web search 29 Nov 2026 - IBBI FAQs on the voluntary liquidation process, IBBI regulations text, ICSI guidance
on voluntary winding up, ca2013.com section 59 text): a corporate person intending to liquidate voluntarily that has not committed
any default may initiate under section 59; a majority of directors make a declaration (affidavit) that the company has no debt or
will be able to pay its debts in full from the proceeds of assets, and that it is not being liquidated to defraud anyone; the
declaration is accompanied by audited financial statements for the previous two years (or since incorporation) and a valuation
report of assets by a registered valuer; members pass a special resolution within four weeks of the declaration (or an ordinary
resolution where the articles provide for liquidation on expiry of duration or an event); where the company owes debts, creditors
representing two-thirds in value of the debt approve; an insolvency professional is appointed liquidator; the process ends with
the NCLT order dissolving the company. The page does not state completion timelines (amendments under discussion). Income-tax
Act, 1961: distribution of assets on liquidation is not a transfer by the company (section 46(1)); shareholders are taxed under
section 46(2) on the value received less the part treated as deemed dividend under section 2(22)(c) to the extent of accumulated
profits. The same concepts continue in the Income-tax Act, 2025 under new section numbers. No court-case claims, no fees, no
portal menu paths. advisory_lib.contact() is not used."""
import advisory_lib as A
from advisory_lib import ul, table, call_box, sources
from build_lib import page, write_page

A.UPDATED = "Last updated: 29 November 2026."
SLUG = "voluntary-liquidation-of-company-india-section-59-ibc-declaration-of-solvency-process-vs-strike-off-tax-section-46-2026"

C = ("WhatsApp +91 78018 87130 or email info@bharatquantumprospera.com with the company name or CIN, the latest audited "
     "financial statements, what assets and liabilities remain (bank balances, property, receivables, tax refunds, loans), "
     "whether any creditor or tax dispute is pending, who the shareholders are (resident or foreign), and why you want to close. "
     "Or book a call directly.")
PAGES = [dict(
    slug=SLUG,
    title="Voluntary Liquidation of a Company in India (2026): Section 59 IBC Process, Declaration of Solvency, Approvals, Liquidator, NCLT Dissolution, Voluntary Liquidation vs Strike-Off, and Tax on Distribution",
    em="close a solvent company the formal way.",
    kicker="/ Promoters closing solvent companies, and foreign parents winding up Indian subsidiaries &middot; Company closure &middot; Updated 2026-11-29",
    lead=("<strong>Voluntary liquidation is the formal way to close a solvent company in India under section 59 of the Insolvency and Bankruptcy Code, 2016. "
          "A majority of directors declare that the company can pay its debts in full, members pass a special resolution, creditors holding two-thirds in value of debt approve where there are debts, and an insolvency professional acts as liquidator - realising assets, settling claims, distributing the surplus and applying to the NCLT for a dissolution order. "
          "It suits companies with assets or stakeholders to settle; a defunct company with no assets or liabilities can usually be closed by strike-off instead.</strong>"),
    sections=[
        ("/ The voluntary liquidation process", "Section 59 of the IBC and the IBBI (Voluntary Liquidation Process) Regulations, 2017.",
         table(["Step", "What happens"], [
             ["Eligibility", "A company that has not committed any default and intends to liquidate voluntarily"],
             ["Declaration of solvency", "Majority of directors declare by affidavit that the company has no debt or can pay it in full from its assets, and is not being liquidated to defraud anyone"],
             ["Supporting documents", "Audited financial statements for the previous two years (or since incorporation) and a registered valuer's report on assets"],
             ["Members' approval", "Special resolution within four weeks of the declaration (ordinary resolution where the articles provide for liquidation on expiry of duration or an event)"],
             ["Creditors' approval", "Where the company owes debts, creditors representing two-thirds in value of the debt approve"],
             ["Liquidator", "An insolvency professional is appointed to run the process"],
             ["Claims and distribution", "Public announcement, claims verified, assets realised, creditors paid, surplus distributed to shareholders"],
             ["Dissolution", "Liquidator applies to the NCLT, which passes an order dissolving the company"]])
         + ul("<strong>Tax and regulatory clearances:</strong> pending assessments, GST registration, TDS filings and any FEMA reporting for foreign shareholders should be dealt with before the final application.",
              "<strong>Timelines:</strong> the regulations set time limits for each stage and are amended from time to time - plan with the current text.")),
        ("/ Voluntary liquidation vs strike-off, and tax on distribution", "Choosing the route and what shareholders pay.",
         ul("<strong>Strike-off (section 248 of the Companies Act):</strong> for a company with no business, assets or liabilities; simpler and faster, but not suitable where assets must be distributed or claims settled.",
            "<strong>Voluntary liquidation:</strong> for a solvent company with assets, creditors, contracts or a foreign parent that wants a formal, final closure with an NCLT order.",
            "<strong>Company-level tax:</strong> distributing assets to shareholders on liquidation is not treated as a transfer by the company (section 46(1)); gains on selling assets during liquidation are still taxed.",
            "<strong>Shareholder-level tax:</strong> the money or assets received are taxed in two parts - the portion out of accumulated profits is a deemed dividend (section 2(22)(c)), and the rest is capital gains against the cost of shares (section 46(2)).",
            "<strong>Foreign shareholders:</strong> treaty rates may apply to the dividend and gains portions; repatriation and FEMA reporting follow the distribution.",
            "<strong>New Act:</strong> the same tax concepts continue in the Income-tax Act, 2025 under new section numbers.")
         + call_box("company closure and voluntary liquidation", ["Strike-off vs voluntary liquidation choice",
                                                                  "Declaration of solvency and valuation coordination",
                                                                  "Tax clearances and final returns",
                                                                  "Distribution tax for resident and foreign shareholders",
                                                                  "FEMA reporting and repatriation"],
                    "CIN, audited accounts, remaining assets and liabilities, disputes, shareholders, reason for closure.")
         + sources("Insolvency and Bankruptcy Code, 2016 (section 59) and IBBI (Voluntary Liquidation Process) Regulations, 2017 as amended; IBBI FAQs on voluntary liquidation; ICSI guidance on voluntary winding up; Companies Act, 2013 (section 248); Income-tax Act, 1961 (sections 2(22)(c) and 46) and the corresponding provisions of the Income-tax Act, 2025; site strike-off, foreign subsidiary closure and dividend repatriation pages.")),
    ],
    faqs=[("What is voluntary liquidation of a company?", "A process under section 59 of the Insolvency and Bankruptcy Code for a solvent company to close itself: directors declare solvency, members and (where there are debts) creditors approve, an insolvency professional realises assets and pays creditors, the surplus goes to shareholders, and the NCLT dissolves the company."),
          ("Who can opt for voluntary liquidation in India?", "A company that has not committed any default and whose directors can declare that it has no debt or will pay its debts in full from the proceeds of its assets, and that it is not being liquidated to defraud anyone."),
          ("What is the difference between voluntary liquidation and strike-off?", "Strike-off under section 248 of the Companies Act suits a company with no business, assets or liabilities. Voluntary liquidation suits a solvent company with assets, creditors or contracts that need to be settled and distributed, ending with an NCLT dissolution order."),
          ("How are shareholders taxed on liquidation?", "The amount received is split: the part out of the company's accumulated profits is a deemed dividend under section 2(22)(c), and the balance is capital gains against the cost of the shares under section 46(2)."),
          ("Who acts as liquidator in a voluntary liquidation?", "An insolvency professional registered with the IBBI, appointed by the members (and approved by creditors where required), who runs the process and applies to the NCLT for dissolution."),
          ("What should I send to start?", "WhatsApp +91 78018 87130 or email info@bharatquantumprospera.com with the CIN, audited accounts, remaining assets and liabilities, any disputes, the shareholders and the reason for closure. Or book a call directly.")],
    related=[("close-company-in-india-strike-off-stk-2-procedure-restore-foreign-subsidiary-2026.html", "Close a company by strike-off (STK-2)"),
             ("ca-for-india-dividend-repatriation-foreign-parent-step-by-step.html", "Dividend repatriation to a foreign parent"),
             ("get-capital-back-from-indian-subsidiary-dividend-buyback-capital-reduction-tax-2026.html", "Getting capital back from an Indian subsidiary"),
             ("amalgamation-in-india-merger-of-companies-process-nclt-section-233-fast-track-tax-neutral-section-2-1b-47-vi-72a-losses-2026.html", "Amalgamation in India")],
    cta_h="Closing a company that still has assets?", cta_b=C,
    keywords="voluntary liquidation of company in india, voluntary winding up india, what is voluntary liquidation, how to put a company into voluntary liquidation, voluntary liquidation india, company liquidation india, section 59 ibc, declaration of solvency, ibbi voluntary liquidation regulations 2017, voluntary liquidation vs strike off, tax on liquidation distribution section 46",
    desc="Voluntary liquidation of a company in India under section 59 IBC: declaration of solvency, special resolution, two-thirds creditor approval, insolvency professional as liquidator, NCLT dissolution; strike-off vs liquidation; tax on distribution (section 46 and deemed dividend).",
    howto={"name": "How to put a solvent company into voluntary liquidation", "description": "Declare, approve, liquidate, dissolve.", "steps": [
        {"name": "Check the route", "text": "Strike-off if no assets or liabilities; voluntary liquidation if assets or claims remain."},
        {"name": "Declare solvency", "text": "Directors' affidavit with audited accounts and a registered valuer's report."},
        {"name": "Approve and appoint", "text": "Members' special resolution, creditor approval where needed, insolvency professional as liquidator."},
        {"name": "Liquidate and dissolve", "text": "Claims, realisation, tax clearances, distribution and the NCLT dissolution order."}]})]

for p in PAGES:
    html = page(slug=p["slug"], title=p["title"], description=p["desc"], keywords=p["keywords"], hero_kicker=p["kicker"],
                hero_title_html=f'{p["title"]}, <em>{p["em"]}</em>', hero_lead=p["lead"], sections=p["sections"], faqs=p["faqs"],
                related=[(h, "Related", t) for h, t in p["related"]], cta_headline=p["cta_h"], cta_body=p["cta_b"], howto=p["howto"])
    write_page(p["slug"], html)
print("Batch ND complete")
