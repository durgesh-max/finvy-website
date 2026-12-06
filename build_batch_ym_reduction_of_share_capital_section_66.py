# -*- coding: utf-8 -*-
"""Batch YM (6 Dec 2026): reduction of share capital under section 66 - demand sweep ac350 (6 Dec) found 'reduction of share capital companies
act 2013' in all 7 markets; site covered capital reduction only as one row in the foreign-parent capital-back comparison.
Verified (2+ sources): section 66 - company limited by shares may reduce capital by special resolution, subject to NCLT confirmation; articles
must authorise (alter under section 14 if not) (LegalServiceIndia; CAclubindia; TaxGuru; ca2013); NCLT (Procedure for Reduction of Share Capital
of Company) Rules 2016 - application in Form RSC-1, Registrar certificate in RSC-7 (ca2013; Treelife; Casemine); notice to the Central Government,
Registrar, SEBI for listed companies and creditors; objections within three months, else presumed none (TaxGuru; ICSI CSJ); no reduction while in
arrears on repayment of deposits or interest (LegalServiceIndia; ca2013); buybacks under section 68 are outside section 66 (LegalServiceIndia);
certified order filed with the Registrar in INC-28 within 30 days (TaxGuru; NCLT orders); tax - payout taxed as dividend to the extent of
accumulated profits, balance as capital gains, with some debate on whether reduction is a transfer (Mondaq; Nishith Desai; TaxGuru) - stated
as commonly treated; new Act section numbers NOT stated. Foreign shareholders: FEMA pricing and reporting (site pages). No fees."""
import advisory_lib as A
from advisory_lib import ul, table, call_box, sources
from build_lib import page, write_page

A.UPDATED = "Last updated: 6 December 2026."
SLUG = "reduction-of-share-capital-section-66-companies-act-2013-nclt-process-rsc-1-creditors-objections-inc-28-tax-dividend-capital-gains-2026"

P = {
    "capital": "get-capital-back-from-indian-subsidiary-dividend-buyback-capital-reduction-tax-2026.html",
    "buyback": "buyback-of-shares-by-private-company-india-2026-section-68-process-board-special-resolution-10-25-percent-sh-8-sh-9-sh-11-tax-capital-gains.html",
    "hub": "company-corporate-actions-hub-india-2026-share-capital-sh-7-allotment-pas-3-share-transfer-directors-name-change-registered-office-conversion.html",
    "fctrs": "form-fc-trs-filing-checklist-india-2026.html",
}
def L(k, t):
    return f'<a href="{P[k]}">{t}</a>'

C = ("WhatsApp +91 78018 87130 or email info@bharatquantumprospera.com with why you want to reduce capital (return surplus cash, write off losses, "
     "exit a shareholder), the capital and reserves band, creditors and whether any shareholder is outside India. Or book a call directly.")
PAGES = [dict(
    slug=SLUG,
    title="Reduction of Share Capital Under Section 66 of the Companies Act 2013 (2026): NCLT Process, RSC-1, Creditor Objections, INC-28, and Tax as Dividend or Capital Gains",
    em="the slower route to return capital or clean up losses - with the NCLT and creditors in the loop.",
    kicker="/ Private and unlisted companies, Indian subsidiaries of foreign groups, founders cleaning up the cap table &middot; Company law and tax &middot; Updated 2026-12-06",
    lead=("<strong>Under section 66 of the Companies Act 2013 a company limited by shares can reduce its share capital - to return surplus capital, write off accumulated losses or cancel unpaid capital - by a special resolution confirmed by the National Company Law Tribunal (NCLT). "
          "The articles must allow it, the application is made in Form RSC-1, and notice goes to the Central Government, the Registrar and creditors, who have three months to object; a company in arrears on deposits cannot reduce capital. "
          "Once the NCLT confirms, the order is filed with the Registrar in Form INC-28 within 30 days. "
          "For tax, a payout is commonly treated as a dividend to the extent of accumulated profits and the balance as capital gains - so the order of steps, the creditor position and the tax computation all need planning.</strong>"),
    sections=[
        ("/ The rules at a glance", "Section 66 and the NCLT rules.",
         table(["Point", "Position"], [
             ["Who can use it", "Company limited by shares, if the articles allow"],
             ["Approval", "Special resolution, then NCLT confirmation"],
             ["Application", "Form RSC-1 under the NCLT reduction rules"],
             ["Notices", "Central Government, Registrar, SEBI (listed), creditors"],
             ["Objection window", "Three months, else presumed no objection"],
             ["Bar", "No reduction while in arrears on deposits or interest"],
             ["After the order", "File INC-28 with the Registrar within 30 days"],
             ["Not covered", "Buybacks under section 68 follow their own route"]])
         + ul("<strong>Faster for smaller payouts:</strong> see " + L("buyback", "buyback of shares by a private company") + ".",
              "<strong>Foreign parent comparing routes:</strong> see " + L("capital", "dividend vs buyback vs capital reduction") + ".",
              "<strong>Other share capital changes:</strong> see " + L("hub", "the corporate actions hub") + ".")),
        ("/ When capital reduction is used", "Typical reasons and the tax angle.",
         ul("<strong>Returning surplus capital:</strong> larger one-off returns than buyback limits allow.",
            "<strong>Writing off losses:</strong> setting accumulated losses against capital to clean up the balance sheet - often no cash moves.",
            "<strong>Selective reduction:</strong> exiting particular shareholders, subject to fairness before the NCLT.",
            "<strong>Tax on payouts:</strong> dividend to the extent of accumulated profits, capital gains on the balance, as commonly treated.",
            "<strong>Foreign shareholders:</strong> FEMA pricing and reporting apply - see " + L("fctrs", "Form FC-TRS checklist") + ".",
            "<strong>Plan the timeline:</strong> notices, the objection window and hearings take months - start early.")
         + call_box("capital reduction", ["Route choice - reduction, buyback or dividend",
                                          "Special resolution and RSC-1 application",
                                          "Creditor and auditor certificates",
                                          "Tax computation for shareholders",
                                          "INC-28 filing and FEMA reporting"],
                    "Purpose, capital band, creditors, shareholders.")
         + sources("Companies Act 2013 section 66 and the NCLT (Procedure for Reduction of Share Capital of Company) Rules 2016 (RSC-1 to RSC-7); LegalServiceIndia; CAclubindia; TaxGuru; ca2013; Treelife; ICSI Chartered Secretary; Mondaq and Nishith Desai on tax treatment.")),
    ],
    faqs=[("How is share capital reduced in India?", "By a special resolution under section 66 of the Companies Act 2013, confirmed by the NCLT, with notice to the Central Government, Registrar and creditors."),
          ("How long do creditors have to object?", "Three months from the notice; if no objection is received, the NCLT presumes there is none."),
          ("Which forms are used?", "Form RSC-1 for the NCLT application, and INC-28 to file the confirmed order with the Registrar within 30 days; the Registrar's certificate is in RSC-7."),
          ("Is a buyback the same as a capital reduction?", "No - buybacks under section 68 follow their own limits and process outside section 66."),
          ("How is money returned on a capital reduction taxed?", "Commonly as a dividend to the extent of accumulated profits, with the balance treated as capital gains."),
          ("What should I send to start?", "WhatsApp +91 78018 87130 or email info@bharatquantumprospera.com with the purpose and capital band. Or book a call directly.")],
    related=[(P["buyback"], "Buyback of shares by a private company"),
             (P["capital"], "Dividend vs buyback vs capital reduction"),
             (P["hub"], "Corporate actions hub"),
             (P["fctrs"], "Form FC-TRS checklist")],
    cta_h="Thinking about reducing share capital?", cta_b=C,
    keywords="reduction of share capital companies act 2013, section 66 capital reduction, capital reduction nclt process, rsc-1 form, reduction of share capital procedure, creditors objection three months capital reduction, inc-28 capital reduction, capital reduction tax dividend capital gains, selective capital reduction india, write off losses against capital",
    desc="Reduction of share capital under section 66 (2026): special resolution plus NCLT confirmation, Form RSC-1, notice to Central Government, Registrar and creditors with three months to object, no reduction while in deposit arrears, INC-28 within 30 days; payouts taxed as dividend to the extent of accumulated profits, balance capital gains.",
    howto={"name": "How to reduce share capital in India", "description": "Articles, resolution, application, notices, order, filing.", "steps": [
        {"name": "Articles", "text": "Confirm the articles allow reduction, or alter them first."},
        {"name": "Resolution", "text": "Pass a special resolution of shareholders."},
        {"name": "Application", "text": "File the application with the NCLT in Form RSC-1 with the required certificates."},
        {"name": "Notices", "text": "Serve notice on the Central Government, Registrar and creditors and wait out the three-month window."},
        {"name": "Order and filing", "text": "Obtain NCLT confirmation and file INC-28 with the Registrar within 30 days."}]})]

for p in PAGES:
    html = page(slug=p["slug"], title=p["title"], description=p["desc"], keywords=p["keywords"], hero_kicker=p["kicker"],
                hero_title_html=f'{p["title"]}, <em>{p["em"]}</em>', hero_lead=p["lead"], sections=p["sections"], faqs=p["faqs"],
                related=[(h, "Related", t) for h, t in p["related"]], cta_headline=p["cta_h"], cta_body=p["cta_b"], howto=p["howto"])
    write_page(p["slug"], html)
print("Batch YM complete")
