# -*- coding: utf-8 -*-
"""Batch ZZJ (7 Dec 2026): IRS Form 8833 - treaty-based return position disclosure for Indian companies, NRIs and dual residents - priority sweep
ac384 (7 Dec) found 'irs form 8833 treaty based return position disclosure' and 'irs form treaty based position' in all 7 markets; site has no 8833
page (user priority: US taxation).
Verified (2+ sources): Form 8833 is used to make the treaty-based return position disclosure required by IRC section 6114, and by dual-resident
taxpayers under Regulations section 301.7701(b)-7 (IRS 'About Form 8833'; IRS instructions); Regulations section 301.6114-1(b) specifically requires
reporting for certain positions and 301.6114-1(c) waives reporting for others (IRS; Freeman Law); a separate form for each treaty-based position
each year (IRS form; BrightTax); attached to the return, e.g. Form 1040-NR or 1120-F (BrightTax, H&R Block); penalty under IRC section 6712 is USD
1,000 per failure or USD 10,000 for a C corporation, waivable for reasonable cause (26 USC 6712 via Cornell LII; IRS form instructions). The
no-PE example is stated as a common example, waiver detail NOT listed exhaustively. No fees."""
import advisory_lib as A
from advisory_lib import ul, table, call_box, sources
from build_lib import page, write_page

A.UPDATED = "Last updated: 7 December 2026."
SLUG = "irs-form-8833-treaty-based-return-position-disclosure-for-indian-companies-nris-dual-residents-2026-section-6114-when-required-1000-10000-penalty"

P = {
    "dtaa": "india-us-dtaa-withholding-rates.html",
    "dual": "ca-for-nri-us-citizen-dual-tax-india-us-coordinated.html",
    "contractor": "us-company-paying-indian-contractor-w-8ben-no-1099-gst-lut-pe-risk-2026.html",
    "w8": "what-is-form-w-8ben.html",
    "f1": "f1-student-india-us-tax-treaty-article-21-standard-deduction-form-8843-fica-indian-tax-2026.html",
    "books": "us-bookkeeping-accounting-tax-compliance-for-indian-founders-2026-us-llc-c-corp-form-1120-5472-delaware-franchise-tax-quickbooks-month-end.html",
    "f1120": "what-is-form-1120.html",
}
def L(k, t):
    return f'<a href="{P[k]}">{t}</a>'

C = ("WhatsApp +91 78018 87130 or email info@bharatquantumprospera.com with the US return you file (1040-NR, 1040, 1120-F or 1120), the treaty "
     "benefit you plan to claim, the income type and amount, and your residency facts for the year. Or book a call directly.")
PAGES = [dict(
    slug=SLUG,
    title="IRS Form 8833 (2026): Treaty-Based Return Position Disclosure for Indian Companies, NRIs and Dual Residents - When It Is Required, Waivers, and the USD 1,000 / USD 10,000 Penalty",
    em="claiming the India-US treaty on a US return usually means telling the IRS which article you rely on.",
    kicker="/ Indian companies with US income, NRIs and Indians with US returns, dual residents, US founders with Indian ties &middot; US tax &middot; Updated 2026-12-07",
    lead=("<strong>Form 8833 is the IRS form used to disclose a treaty-based return position - a position on a US tax return that a tax treaty, such as the India-US treaty, overrides or modifies a rule of the Internal Revenue Code. "
          "Section 6114 requires the disclosure unless the regulations waive it: Regulations section 301.6114-1(b) lists positions that must be reported, and 301.6114-1(c) waives reporting for certain others. Dual residents who claim to be resident in India under the treaty tie-breaker disclose under Regulations section 301.7701(b)-7. "
          "A separate Form 8833 is attached to the return for each treaty position, every year. "
          "Failing to disclose a required position carries a penalty under section 6712 of USD 1,000 per failure, or USD 10,000 for a C corporation, which can be waived for reasonable cause. "
          "CA Durgesh Chavda's team reviews the treaty article, the residency facts and the return together before any treaty position is taken.</strong>"),
    sections=[
        ("/ Form 8833 essentials", "As stated in IRS guidance and the Code.",
         table(["Point", "Position"], [
             ["What it discloses", "A treaty position that overrides or modifies the Internal Revenue Code"],
             ["Legal basis", "Section 6114; Regulations 301.6114-1 and, for dual residents, 301.7701(b)-7"],
             ["Must report", "Positions listed in Regulations 301.6114-1(b)"],
             ["Waived", "Certain positions listed in Regulations 301.6114-1(c)"],
             ["How filed", "Attached to the return - for example Form 1040-NR or Form 1120-F"],
             ["How many", "A separate form for each treaty position, each year"],
             ["Penalty (section 6712)", "USD 1,000 per failure; USD 10,000 for a C corporation; reasonable cause waiver"]])
         + ul("<strong>India-US treaty rates:</strong> see " + L("dtaa", "India-US DTAA withholding rates") + ".",
              "<strong>Dual tax for US citizens and residents with Indian income:</strong> see " + L("dual", "India-US coordinated filing") + ".",
              "<strong>Students on F-1 visas:</strong> see " + L("f1", "F-1 student treaty Article 21") + ".")),
        ("/ Common situations for Indian taxpayers", "Check the waiver rules case by case.",
         ul("<strong>No US permanent establishment:</strong> an Indian company with US customers that claims its business profits are not taxable in the US because it has no permanent establishment there - a commonly cited reportable position, often with a protective Form 1120-F.",
            "<strong>Dual residents:</strong> an individual who is a US resident under US rules but resident in India under the treaty tie-breaker, filing as a nonresident.",
            "<strong>Treaty exemptions on a return:</strong> students, trainees or other individuals claiming a treaty article on Form 1040-NR.",
            "<strong>Withholding already reduced:</strong> reduced treaty withholding on dividends, interest or royalties claimed through " + L("w8", "Form W-8BEN or W-8BEN-E") + " is often within the waiver - confirm before relying on it.",
            "<strong>Contractors and service exports:</strong> see " + L("contractor", "US company paying an Indian contractor") + ".",
            "<strong>US entity returns:</strong> see " + L("f1120", "Form 1120") + " and " + L("books", "US bookkeeping and tax compliance") + ".")
         + call_box("US treaty positions", ["Treaty article and residency review",
                                             "Form 8833 for each position",
                                             "Form 1040-NR, 1120-F and protective filings",
                                             "W-8BEN-E and withholding checks",
                                             "Indian tax and foreign tax credit alignment"],
                    "Return type, treaty claim, income, residency.")
         + sources("IRS - About Form 8833, Treaty-Based Return Position Disclosure Under Section 6114 or 7701(b), and form instructions; 26 USC 6712 (Cornell LII); Regulations section 301.6114-1; Freeman Law and BrightTax guides on treaty disclosure; site guides on India-US DTAA rates and dual filing.")),
    ],
    faqs=[("What is IRS Form 8833?", "The form used to disclose a treaty-based return position - a position that a tax treaty overrides or modifies the Internal Revenue Code - as required by section 6114 or, for dual residents, Regulations 301.7701(b)-7."),
          ("When is Form 8833 required?", "When a treaty-based return position is taken and the disclosure is not waived; Regulations 301.6114-1(b) lists positions that must be reported and 301.6114-1(c) lists waivers."),
          ("What is the penalty for not filing Form 8833?", "Under section 6712, USD 1,000 for each failure, or USD 10,000 for a C corporation; it can be waived for reasonable cause."),
          ("Do I need one form for each treaty benefit?", "Yes - a separate Form 8833 is filed for each treaty-based position, each year, attached to the return."),
          ("Does an Indian company with no US office need Form 8833?", "A claim that US business profits are exempt because there is no US permanent establishment is a commonly cited reportable position, often made with a protective Form 1120-F - review the facts first."),
          ("What should I send to start?", "WhatsApp +91 78018 87130 or email info@bharatquantumprospera.com with the return type and the treaty benefit you plan to claim. Or book a call directly.")],
    related=[(P["dtaa"], "India-US DTAA withholding rates"),
             (P["dual"], "India-US coordinated filing"),
             (P["contractor"], "US company paying an Indian contractor"),
             (P["books"], "US bookkeeping and tax compliance")],
    cta_h="Claiming a treaty benefit on a US return?", cta_b=C,
    keywords="irs form 8833, form 8833 treaty based return position disclosure, irs form treaty based position, form 8833 india us treaty, form 8833 penalty, section 6114 disclosure, form 8833 dual resident, form 8833 1120-f no permanent establishment, form 8833 1040-nr, treaty position disclosure india",
    desc="IRS Form 8833 (2026) for Indian companies, NRIs and dual residents: disclose treaty-based return positions under section 6114 (or 301.7701(b)-7 for dual residents); 301.6114-1(b) required positions and (c) waivers; one form per position per year; USD 1,000 / USD 10,000 (C corporation) penalty.",
    howto={"name": "How to decide on and file Form 8833", "description": "Identify, check, prepare, attach.", "steps": [
        {"name": "Identify", "text": "Identify each position where the India-US treaty overrides or modifies the Code."},
        {"name": "Check", "text": "Check whether Regulations 301.6114-1(b) requires it or 301.6114-1(c) waives it."},
        {"name": "Prepare", "text": "Prepare one Form 8833 per position, citing the treaty article and the facts."},
        {"name": "Attach", "text": "Attach each form to the return, such as Form 1040-NR or Form 1120-F."}]})]

for p in PAGES:
    html = page(slug=p["slug"], title=p["title"], description=p["desc"], keywords=p["keywords"], hero_kicker=p["kicker"],
                hero_title_html=f'{p["title"]}, <em>{p["em"]}</em>', hero_lead=p["lead"], sections=p["sections"], faqs=p["faqs"],
                related=[(h, "Related", t) for h, t in p["related"]], cta_headline=p["cta_h"], cta_body=p["cta_b"], howto=p["howto"])
    write_page(p["slug"], html)
print("Batch ZZJ complete")
