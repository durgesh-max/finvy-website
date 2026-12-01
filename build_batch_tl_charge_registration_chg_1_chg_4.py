# -*- coding: utf-8 -*-
"""Batch TL (1 Dec 2026): Charge registration for company loans - CHG-1 and satisfaction in CHG-4. Statute text (Companies Act, 2013):
company must register a charge with the Registrar within 30 days of creation (s.77); unregistered charge not taken into account by a
liquidator or creditor (s.77(3)); charge holder may apply if the company does not (s.78); intimation of payment or satisfaction within 30
days (s.82); company keeps a register of charges (s.85); rectification / extension by the Central Government (s.87). Verified from 2+ sources:
since the Companies (Amendment) Ordinance / Act 2019, the Registrar may allow registration within a further 30 days (60 in all) and then a
further 60 days on higher, ad valorem fees (120 in all) (Taxmann; CAclubindia; taxguru; IndiaFilings; sansalegal) - one source gives 300 days
for registration - attributed as conflicting; CHG-4 may be allowed up to 300 days by the Registrar (Taxmann; CAclubindia); modification also
filed in CHG-1; extension beyond Registrar limits through CHG-8 under section 87 (Taxmann). No amounts; no fees quoted."""
import advisory_lib as A
from advisory_lib import ul, table, call_box, sources
from build_lib import page, write_page

A.UPDATED = "Last updated: 1 December 2026."
SLUG = "charge-registration-company-loan-chg-1-30-days-section-77-satisfaction-chg-4-section-82-delay-chg-8-section-87-2026"

P = {
    "hub": "company-corporate-actions-hub-india-2026-share-capital-sh-7-allotment-pas-3-share-transfer-directors-name-change-registered-office-conversion.html",
    "cma": "cma-report-for-bank-loan-india-cma-data-format-mpbf-dscr-project-report-dpr-msme-loan-documents-list-ca-certified-2026.html",
    "loan": "convert-loan-into-equity-shares-section-62-3-director-loan-foreign-parent-ecb-conversion-pas-3-2026.html",
    "dpt": "form-dpt-3-return-of-deposits-india-2026.html",
    "comp": "compounding-of-offences-companies-act-2013-section-441-regional-director-nclt-gnl-1-procedure-vs-adjudication-section-454-2026.html",
    "cs": "company-secretarial-services-india-remote.html",
}
def L(k, t):
    return f'<a href="{P[k]}">{t}</a>'

C = ("WhatsApp +91 78018 87130 or email info@bharatquantumprospera.com with the loan or sanction letter, the security documents, the date "
     "the charge was created or the loan repaid, and the lender's no-dues letter. Or book a call directly.")
PAGES = [dict(
    slug=SLUG,
    title="Charge Registration for Company Loans (2026): Form CHG-1 Within 30 Days under Section 77, Satisfaction in CHG-4 under Section 82, and Fixing Delays",
    em="the bank will not release funds without it - and a missed window costs more each month.",
    kicker="/ Private companies borrowing from banks, NBFCs or lenders &middot; Company law &middot; Updated 2026-12-01",
    lead=("<strong>When a company gives security for a loan - on property, plant, receivables or other assets - it must register the charge with the Registrar of Companies in Form CHG-1 within 30 days of creation under section 77 of the Companies Act, 2013. "
          "Once the loan is repaid, the company reports satisfaction in Form CHG-4 within 30 days under section 82. "
          "An unregistered charge is not taken into account by a liquidator or other creditors, which is why lenders insist on it.</strong>"),
    sections=[
        ("/ Charge filings at a glance", "Create, modify, satisfy.",
         table(["Event", "Form", "Time limit (as reported)"], [
             ["Charge created", "CHG-1 (section 77)", "30 days; Registrar may allow up to 60, then up to 120 days at higher fees"],
             ["Charge modified", "CHG-1", "Same windows as creation"],
             ["Loan repaid / charge satisfied", "CHG-4 (section 82)", "30 days; Registrar may allow up to 300 days"],
             ["Beyond Registrar limits", "CHG-8 (section 87)", "Application to the Central Government"],
             ["Company does not file", "Charge holder may apply (section 78)", "-"]])
         + ul("<strong>Conflicting reports:</strong> most sources describe a 120-day outer limit for CHG-1 after the 2019 amendment; one cites 300 days - confirm before relying on the longer period.",
              "<strong>Register of charges:</strong> the company keeps its own register of charges (section 85).",
              "<strong>Missed deadlines:</strong> see " + L("comp", "compounding") + " for defaults already committed.")),
        ("/ Getting it right", "Practical steps.",
         ul("<strong>Collect documents:</strong> sanction letter, loan agreement and security documents.",
            "<strong>Board approval:</strong> borrowing and creating security within the board and shareholder limits.",
            "<strong>File jointly:</strong> CHG-1 and CHG-4 need the charge holder's signature as well as the company's.",
            "<strong>Bank loans:</strong> lenders often need financial projections too - see " + L("cma", "CMA report") + ".",
            "<strong>Director and group loans:</strong> check whether they are deposits - see " + L("dpt", "DPT-3") + ".",
            "<strong>On repayment:</strong> get the no-dues letter and file CHG-4 promptly so the asset is free.")
         + call_box("company charge filings", ["CHG-1 for new or modified charges",
                                               "CHG-4 on loan closure",
                                               "Delayed filing and CHG-8",
                                               "Register of charges",
                                               "Board and shareholder approvals"],
                    "Sanction letter, security documents, dates, no-dues letter.")
         + sources("Companies Act, 2013 sections 77, 78, 82, 85 and 87; Companies (Registration of Charges) Rules, 2014 as amended; Companies (Amendment) Act, 2019; Taxmann, CAclubindia, taxguru, IndiaFilings, ICSI material; site company law pages.")),
    ],
    faqs=[("What is the time limit to register a charge?", "30 days from creation under section 77; the Registrar may allow up to 60 days, and then up to 120 days at higher fees, as most sources report."),
          ("Which form is used to register a charge?", "Form CHG-1, which is also used for modifications."),
          ("What happens when a loan is repaid?", "File Form CHG-4 within 30 days of satisfaction under section 82; the Registrar may allow up to 300 days."),
          ("What if the charge is not registered?", "It is not taken into account by a liquidator or other creditors under section 77(3)."),
          ("Can the lender register the charge?", "Yes, the charge holder may apply if the company does not, under section 78."),
          ("What should I send to start?", "WhatsApp +91 78018 87130 or email info@bharatquantumprospera.com with the sanction letter and security documents. Or book a call directly.")],
    related=[(P["hub"], "Company corporate actions hub"),
             (P["cma"], "CMA report for bank loans"),
             (P["dpt"], "DPT-3 return of deposits"),
             (P["cs"], "Company secretarial services")],
    cta_h="Took a secured loan or repaid one?", cta_b=C,
    keywords="chg-1 charge registration, charge registration time limit, section 77 companies act, chg-4 satisfaction of charge, section 82 charge satisfaction, chg-8 condonation, register charge with roc, company loan charge filing, chg-1 delay, satisfaction of charge 300 days",
    desc="Charge registration for company loans: CHG-1 within 30 days under section 77 (Registrar may allow 60, then 120 days at higher fees), satisfaction in CHG-4 within 30 days under section 82 (up to 300 days), CHG-8 under section 87, charge holder filing under section 78.",
    howto={"name": "How to register a charge with the ROC", "description": "Approve, document, file, record.", "steps": [
        {"name": "Approve", "text": "Board approval for borrowing and security."},
        {"name": "Document", "text": "Sanction letter, loan and security documents."},
        {"name": "File CHG-1", "text": "With the charge holder within 30 days."},
        {"name": "Record and close", "text": "Register of charges; CHG-4 on repayment."}]})]

for p in PAGES:
    html = page(slug=p["slug"], title=p["title"], description=p["desc"], keywords=p["keywords"], hero_kicker=p["kicker"],
                hero_title_html=f'{p["title"]}, <em>{p["em"]}</em>', hero_lead=p["lead"], sections=p["sections"], faqs=p["faqs"],
                related=[(h, "Related", t) for h, t in p["related"]], cta_headline=p["cta_h"], cta_body=p["cta_b"], howto=p["howto"])
    write_page(p["slug"], html)
print("Batch TL complete")
