# -*- coding: utf-8 -*-
"""Batch VW (1 Dec 2026): Thin capitalisation / interest limitation - section 177 of the Income-tax Act, 2025 (old section 94B). Verified:
applies to an Indian company or the Indian PE of a foreign company paying interest on debt issued by a non-resident associated enterprise,
including third-party debt guaranteed by an AE (site TP safe harbour page; Income Tax Department section 94B pages); triggered where
such interest exceeds INR 1 crore in a year - an applicability threshold, not a cap (Income Tax Department; AAP Tax Law section 177
page); excess interest disallowed is the lower of total interest above 30% of EBITDA or interest to the AE (Income Tax Department;
Business Standard; IndiaFilings); carry forward of disallowed interest for 8 years, set off within the 30% limit (IndiaFilings; TaxClue;
old section 94B(4)) - stated as under the old section, carried over as reported; banks and insurance companies excluded (Business
Standard; old section 94B(3)); IFSC finance company exemption via rule (TaxTMI comparison note); Chennai ITAT held section 94B violated
the India-Denmark treaty non-discrimination clause (KPMG March 2026) - effect on section 177 unconfirmed - attributed. No fees."""
import advisory_lib as A
from advisory_lib import ul, table, call_box, sources
from build_lib import page, write_page

A.UPDATED = "Last updated: 1 December 2026."
SLUG = "thin-capitalisation-interest-limitation-india-section-177-income-tax-act-2025-old-94b-30-percent-ebitda-1-crore-foreign-parent-loan-8-year-carry-forward"

P = {
    "tp": "transfer-pricing-safe-harbour-vs-apa-india-2026-15-5-percent-it-services-form-49-advance-pricing-agreement.html",
    "ecb": "loan-from-nri-director-shareholder-to-indian-company-ecb-2026-rules.html",
    "conv": "convert-loan-into-equity-shares-section-62-3-director-loan-foreign-parent-ecb-conversion-pas-3-2026.html",
    "mgmt": "management-fees-paid-by-indian-subsidiary-to-foreign-parent-tds-section-393-fts-make-available-dtaa-transfer-pricing-benefit-test-gst-reverse-charge-2026.html",
    "roy": "royalty-brand-fee-paid-by-indian-subsidiary-to-foreign-parent-fema-automatic-route-no-cap-since-2009-tds-section-393-dtaa-transfer-pricing-gst-reverse-charge-2026.html",
    "div": "ca-for-india-dividend-repatriation-foreign-parent-step-by-step.html",
    "tpca": "best-ca-transfer-pricing-form-3ceb-india.html",
}
def L(k, t):
    return f'<a href="{P[k]}">{t}</a>'

C = ("WhatsApp +91 78018 87130 or email info@bharatquantumprospera.com with the loan or guarantee agreements, interest schedule, financial "
     "statements showing EBITDA, the lender country and any notice. Or book a call directly.")
PAGES = [dict(
    slug=SLUG,
    title="Thin Capitalisation in India (2026): Interest Limitation Under Section 177 of the Income-tax Act 2025 (Old 94B) - 30% of EBITDA, the INR 1 Crore Trigger, Guaranteed Loans and 8-Year Carry Forward",
    em="interest to a foreign group lender above 30% of EBITDA is not deductible - but it can be carried forward.",
    kicker="/ Indian subsidiaries funded by foreign parents, foreign companies with Indian PEs, CFOs &middot; Interest limitation &middot; Updated 2026-12-01",
    lead=("<strong>India's thin capitalisation rule - section 177 of the Income-tax Act, 2025, which replaced section 94B - limits the interest an Indian company, or the Indian permanent establishment of a foreign company, can deduct on debt from a non-resident associated enterprise, including third-party loans guaranteed by the group. "
          "It applies where such interest exceeds INR 1 crore in a year; the disallowed amount is the lower of total interest above 30% of EBITDA or the interest paid to the associated enterprise. "
          "Under the old section the disallowed interest could be carried forward for 8 years and banks and insurance companies were excluded, and these features are reported to continue. A Chennai tribunal has held the old rule conflicted with the India-Denmark treaty's non-discrimination clause.</strong>"),
    sections=[
        ("/ The rule at a glance", "How the interest limitation works.",
         table(["Point", "Position"], [
             ["Law", "Section 177 of the Income-tax Act, 2025 (old section 94B)"],
             ["Who", "Indian company or Indian PE of a foreign company - the borrower"],
             ["What debt", "Debt from a non-resident associated enterprise, including third-party debt guaranteed by an AE"],
             ["Trigger", "Such interest exceeds INR 1 crore in the year - a threshold, not a cap"],
             ["Disallowance", "Lower of: total interest above 30% of EBITDA, or interest to the AE"],
             ["Carry forward", "8 years under the old section, set off within the 30% limit - reported to continue"],
             ["Exclusions", "Banks and insurance companies under the old section; IFSC finance companies by rule"],
             ["Treaty challenge", "Chennai tribunal: old section 94B conflicted with the India-Denmark non-discrimination clause - effect on section 177 unconfirmed"]])
         + ul("<strong>Group lending rules:</strong> see " + L("ecb", "loans from foreign shareholders under the ECB framework") + ".",
              "<strong>Transfer pricing of the interest rate:</strong> see " + L("tp", "safe harbour vs APA") + ".",
              "<strong>Other parent charges:</strong> " + L("mgmt", "management fees") + " and " + L("roy", "royalty") + ".")),
        ("/ What finance teams should do", "Practical points.",
         ul("<strong>Map group debt:</strong> list loans from foreign AEs and third-party loans the group guarantees.",
            "<strong>Compute EBITDA early:</strong> project the 30% limit before the year closes.",
            "<strong>Consider equity:</strong> converting debt to equity can reduce the disallowance - see " + L("conv", "converting loans into equity") + ".",
            "<strong>Track carry forward:</strong> keep a schedule of disallowed interest and the year it arose.",
            "<strong>Check the treaty:</strong> non-discrimination arguments depend on the lender country and facts.",
            "<strong>Repatriation planning:</strong> compare interest with " + L("div", "dividend repatriation") + ".")
         + call_box("interest limitation", ["Section 177 computation",
                                            "Debt vs equity planning",
                                            "Transfer pricing of interest",
                                            "Treaty position review",
                                            "Assessment support"],
                    "Loan and guarantee agreements, interest schedule, EBITDA, notices.")
         + sources("Income-tax Act, 2025 section 177; Income-tax Act, 1961 section 94B; Income Tax Department section pages; AAP Tax Law; Business Standard; IndiaFilings; TaxClue; TaxTMI; KPMG tax news flash (March 2026) on the Chennai ITAT India-Denmark ruling; site transfer pricing safe harbour page.")),
    ],
    faqs=[("What is thin capitalisation in India?", "A rule in section 177 of the Income-tax Act, 2025 (old section 94B) that limits deduction of interest on debt from a non-resident associated enterprise to 30% of EBITDA."),
          ("When does the interest limitation apply?", "When interest on such debt exceeds INR 1 crore in a year; INR 1 crore is a trigger, not a deduction cap."),
          ("How much interest is disallowed?", "The lower of total interest above 30% of EBITDA or the interest paid to the associated enterprise."),
          ("Can disallowed interest be carried forward?", "Under the old section it could be carried forward for 8 years within the 30% limit, and this is reported to continue."),
          ("Does it apply to loans from banks?", "It covers third-party loans guaranteed by an associated enterprise; banks and insurance companies as borrowers were excluded under the old section."),
          ("What should we send to start?", "WhatsApp +91 78018 87130 or email info@bharatquantumprospera.com with the loan agreements and EBITDA figures. Or book a call directly.")],
    related=[(P["ecb"], "Foreign shareholder loans under ECB"),
             (P["tp"], "Transfer pricing safe harbour vs APA"),
             (P["conv"], "Converting loans into equity"),
             (P["tpca"], "Transfer pricing and Form 48")],
    cta_h="Funding your Indian company with group debt?", cta_b=C,
    keywords="thin capitalisation india, section 94b interest limitation, section 177 income tax act 2025, interest limitation 30 percent ebitda india, 1 crore interest limit non resident ae, thin cap rules india foreign parent loan, interest carry forward 8 years 94b, guaranteed loan thin capitalisation, india denmark non discrimination 94b, ecb interest deduction india",
    desc="Thin capitalisation in India 2026: section 177 of the Income-tax Act 2025 (old 94B) limits interest on debt from a non-resident AE (including group-guaranteed loans) where it exceeds INR 1 crore - disallowance is the lower of interest above 30% of EBITDA or AE interest; 8-year carry forward and bank exclusion reported to continue; India-Denmark ruling.",
    howto={"name": "How to manage the interest limitation", "description": "Map, compute, plan, track.", "steps": [
        {"name": "Map", "text": "List AE loans and group-guaranteed third-party loans."},
        {"name": "Compute", "text": "Calculate 30% of EBITDA and the disallowance."},
        {"name": "Plan", "text": "Consider equity funding or treaty positions."},
        {"name": "Track", "text": "Carry forward disallowed interest with a year-wise schedule."}]})]

for p in PAGES:
    html = page(slug=p["slug"], title=p["title"], description=p["desc"], keywords=p["keywords"], hero_kicker=p["kicker"],
                hero_title_html=f'{p["title"]}, <em>{p["em"]}</em>', hero_lead=p["lead"], sections=p["sections"], faqs=p["faqs"],
                related=[(h, "Related", t) for h, t in p["related"]], cta_headline=p["cta_h"], cta_body=p["cta_b"], howto=p["howto"])
    write_page(p["slug"], html)
print("Batch VW complete")
