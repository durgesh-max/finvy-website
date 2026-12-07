# -*- coding: utf-8 -*-
"""Batch ZZV (7 Dec 2026): IRS Forms 8804, 8805 and 8813 - section 1446 withholding for US partnerships and multi-member LLCs with Indian partners -
priority sweep ac390 (7 Dec) found 'form 8804 and 8805 mailing address / instructions / extension', 'irs form 8804 and 8805' in all 7 markets
(coverage 0.20-0.50); site has no mention of 8804 or 8805 (user priority: US taxation).
Verified / sourced: Forms 8804, 8805 and 8813 report and pay section 1446 withholding tax on effectively connected taxable income (ECTI) allocable to
foreign partners; Form 8805 goes to each foreign partner whether or not tax is paid, by the Form 8804 due date including extensions, and a copy of
each Form 8805 is attached to Form 8804; from the December 2026 revision copies B, C and D of Form 8805 were removed - the partnership attaches all
8805s to Form 8804 and furnishes a copy to each partner; Form 8813 installments are due on the 15th day of the 4th, 6th, 9th and 12th months of the
partnership tax year; Form 7004 extends time to file Form 8804 but not to pay; forms are filed with Internal Revenue Service Center, P.O. Box 409101,
Ogden, UT 84409 per the 01/2026 instructions; foreign partners attach Form 8805 to Form 1040-NR or 1120-F to claim the credit and need a valid TIN for
a refund (IRS Instructions for Forms 8804, 8805 and 8813 (01/2026); IRS 'Reporting and paying tax on partnership withholding'; IRS About Form 8805;
Thomson Reuters UltraTax help). Form 8804 due date stated as generally the 15th day of the 3rd month after year end - check instructions;
withholding rates described as the highest applicable US rate by partner type, numbers NOT stated. No fees."""
import advisory_lib as A
from advisory_lib import ul, table, call_box, sources
from build_lib import page, write_page

A.UPDATED = "Last updated: 7 December 2026."
SLUG = "irs-form-8804-8805-8813-section-1446-withholding-us-llc-partnership-with-indian-partners-2026-due-dates-installments-extension-mailing-address-credit"

P = {
    "k1": "us-llc-indian-member-k1-pass-through-tax-ca.html",
    "f7004": "irs-form-7004-extension-for-indian-owned-us-llc-and-c-corporation-2026-6-months-form-1120-5472-foreign-owned-de-fax-mail-does-not-extend-payment.html",
    "itin": "itin-for-non-residents-indian-founders-2026-form-w-7-who-needs-it-1040-nr-treaty-claims-spouse-certifying-acceptance-agent-ein-without-itin.html",
    "f8833": "irs-form-8833-treaty-based-return-position-disclosure-for-indian-companies-nris-dual-residents-2026-section-6114-when-required-1000-10000-penalty.html",
    "f8832": "irs-form-8832-entity-classification-election-for-indian-owned-us-llc-2026-llc-taxed-as-c-corp-75-days-60-months-late-relief-why-no-s-corp-form-2553.html",
    "dtaa": "india-us-dtaa-withholding-rates.html",
    "books": "us-bookkeeping-accounting-tax-compliance-for-indian-founders-2026-us-llc-c-corp-form-1120-5472-delaware-franchise-tax-quickbooks-month-end.html",
}
def L(k, t):
    return f'<a href="{P[k]}">{t}</a>'

C = ("WhatsApp +91 78018 87130 or email info@bharatquantumprospera.com with the LLC or partnership details, each partner's residence and tax ID "
     "status, the operating agreement profit shares, and the year's income and expenses. Or book a call directly.")
PAGES = [dict(
    slug=SLUG,
    title="IRS Forms 8804, 8805 and 8813 (2026): Section 1446 Withholding for US LLCs and Partnerships with Indian Partners - Who Files, Installments, Due Dates, Extension, Mailing Address and Claiming the Credit",
    em="a US LLC with Indian members pays US tax on their share of business profit before any money is distributed.",
    kicker="/ Indian founders and NRIs in multi-member US LLCs and partnerships, US partners with Indian co-owners &middot; US tax &middot; Updated 2026-12-07",
    lead=("<strong>When a US partnership - including a multi-member LLC taxed as a partnership - has effectively connected taxable income allocable to foreign partners such as Indian residents, section 1446 requires it to pay withholding tax on that share, whether or not any cash is distributed. "
          "It pays in installments with Form 8813 on the 15th day of the 4th, 6th, 9th and 12th months of its tax year, files the annual Form 8804 (generally by the 15th day of the third month after year end, extendable with Form 7004 - which does not extend payment), and gives each foreign partner a Form 8805, attaching copies to Form 8804. Since the December 2026 revision, Form 8805 no longer has copies B, C and D. "
          "The forms go to the IRS Service Center at P.O. Box 409101, Ogden, UT 84409 under the current instructions. Each Indian partner then attaches Form 8805 to Form 1040-NR (or 1120-F for a company) to claim the credit, and needs a valid US taxpayer number for any refund. "
          "CA Durgesh Chavda's team runs the partnership return, the 1446 withholding and each Indian partner's US and Indian filings together.</strong>"),
    sections=[
        ("/ The three forms", "As described in the IRS instructions (01/2026).",
         table(["Form", "Purpose", "Timing"], [
             ["Form 8813", "Installment payments of section 1446 tax", "15th day of the 4th, 6th, 9th and 12th months of the tax year"],
             ["Form 8804", "Annual return of section 1446 tax", "Generally 15th day of the 3rd month after year end; extend with Form 7004"],
             ["Form 8805", "Statement to each foreign partner", "By the Form 8804 due date, including extensions"]])
         + table(["Point", "Position"], [
             ["Who must withhold", "Partnerships with effectively connected income allocable to foreign partners"],
             ["Cash distribution needed?", "No - tax is due on the allocable share"],
             ["Where to file (01/2026 instructions)", "Internal Revenue Service Center, P.O. Box 409101, Ogden, UT 84409"],
             ["Form 8805 change", "December 2026 revision removed copies B, C and D"],
             ["Partner's credit", "Attach Form 8805 to Form 1040-NR or 1120-F"],
             ["Refunds", "Need a valid US taxpayer identification number"]])
         + ul("<strong>K-1s and partnership tax for Indian members:</strong> see " + L("k1", "US LLC with Indian members") + ".",
              "<strong>Extensions:</strong> see " + L("f7004", "Form 7004 extension") + ".",
              "<strong>Taxpayer numbers:</strong> see " + L("itin", "ITIN for non-residents") + ".")),
        ("/ Practical points for Indian partners", "Where the cash and credits line up.",
         ul("<strong>Plan cash flow:</strong> installments are due during the year, so the LLC needs funds even when profits are not distributed.",
            "<strong>Get taxpayer numbers early:</strong> an ITIN or other TIN is needed to claim refunds of excess withholding.",
            "<strong>Indian tax:</strong> the same profit is taxable in India for a resident; claim foreign tax credit for US tax using the treaty - see " + L("dtaa", "India-US DTAA rates") + " and " + L("f8833", "Form 8833") + ".",
            "<strong>Consider the structure:</strong> an LLC taxed as a C corporation avoids partner-level 1446 withholding but adds corporate tax and dividend withholding - see " + L("f8832", "Form 8832") + ".",
            "<strong>Bookkeeping:</strong> accurate allocations depend on clean books - see " + L("books", "US bookkeeping and tax compliance") + ".")
         + call_box("Section 1446 compliance", ["Form 1065 and K-1s",
                                                 "Form 8813 installment planning",
                                                 "Form 8804 and 8805 filing",
                                                 "Partner Form 1040-NR or 1120-F",
                                                 "Indian ITR and foreign tax credit"],
                    "Partnership, partners, profit shares, numbers.")
         + sources("IRS - Instructions for Forms 8804, 8805 and 8813 (01/2026 and December 2026 revision notes); IRS - Reporting and paying tax on partnership withholding; IRS - About Form 8805; Thomson Reuters UltraTax help on section 1446 forms; site guides on US LLC partnership tax and Form 7004.")),
    ],
    faqs=[("What are Forms 8804 and 8805?", "Form 8804 is the partnership's annual return of section 1446 withholding tax on income allocable to foreign partners; Form 8805 is the statement given to each foreign partner showing their share and the tax paid."),
          ("When are the section 1446 payments due?", "Installments on Form 8813 are due on the 15th day of the 4th, 6th, 9th and 12th months of the partnership tax year."),
          ("Can Form 8804 be extended?", "Yes, with Form 7004 - but that extends only the time to file, not the time to pay."),
          ("Where do I mail Forms 8804, 8805 and 8813?", "Under the 01/2026 instructions, to the Internal Revenue Service Center, P.O. Box 409101, Ogden, UT 84409 - check the current instructions before mailing."),
          ("How does an Indian partner use Form 8805?", "Attach it to Form 1040-NR (or Form 1120-F for a company) to claim credit for the tax withheld; a valid US taxpayer number is needed for any refund."),
          ("What should I send to start?", "WhatsApp +91 78018 87130 or email info@bharatquantumprospera.com with the partnership details and partner information. Or book a call directly.")],
    related=[(P["k1"], "US LLC with Indian members - K-1 tax"),
             (P["f7004"], "Form 7004 extension"),
             (P["itin"], "ITIN for non-residents"),
             (P["f8832"], "Form 8832 entity classification")],
    cta_h="US LLC with Indian partners?", cta_b=C,
    keywords="form 8804 and 8805, irs form 8804 and 8805, form 8804 and 8805 instructions, form 8804 and 8805 mailing address, form 8804 extension, form 8813 due dates, section 1446 withholding foreign partner, us llc indian partner withholding, form 8805 1040-nr credit, partnership withholding nonresident alien",
    desc="IRS Forms 8804, 8805 and 8813 (2026) for US LLCs and partnerships with Indian partners: section 1446 withholding on allocable income, installments on the 15th of months 4, 6, 9 and 12, Form 8804 with Form 7004 extension, Form 8805 to each partner, Ogden mailing address, and claiming the credit on 1040-NR.",
    howto={"name": "How a US LLC with Indian partners handles section 1446", "description": "Estimate, pay, file, credit.", "steps": [
        {"name": "Estimate", "text": "Estimate effectively connected income allocable to each foreign partner."},
        {"name": "Pay", "text": "Pay installments with Form 8813 on the 15th day of the 4th, 6th, 9th and 12th months."},
        {"name": "File", "text": "File Form 8804 with a copy of each Form 8805, extending with Form 7004 if needed."},
        {"name": "Credit", "text": "Each partner attaches Form 8805 to Form 1040-NR or 1120-F and claims Indian foreign tax credit."}]})]

for p in PAGES:
    html = page(slug=p["slug"], title=p["title"], description=p["desc"], keywords=p["keywords"], hero_kicker=p["kicker"],
                hero_title_html=f'{p["title"]}, <em>{p["em"]}</em>', hero_lead=p["lead"], sections=p["sections"], faqs=p["faqs"],
                related=[(h, "Related", t) for h, t in p["related"]], cta_headline=p["cta_h"], cta_body=p["cta_b"], howto=p["howto"])
    write_page(p["slug"], html)
print("Batch ZZV complete")
