# -*- coding: utf-8 -*-
"""Batch ZA6 (8 Dec 2026): Form 1040-X amended US return guide for Indians, US citizens in India and US-connected NRIs - when to amend
(and when not to), deadlines (3 years from filing / 2 years from payment; 10 years for foreign tax credit refund claims), e-filing, where
to mail from abroad, Where's My Amended Return, amending Form 1040-NR and fixing a wrongly filed Form 1040 by an F-1 / H-1B nonresident.
Priority sweep ac418 (8 Dec) found 'where to send amended tax return 1040x' (0.33), 'tax amendment form 1040x instructions' (0.40),
'amended tax return form 1040x instructions', 'where to file amended tax return 1040x', "where's my amended tax return 1040x" (0.50) in
all 7 markets; no site page on 1040-X (Glob 1040x / amended returned nothing). User priority: US taxation.
Sourced: IRS Tax Tip 2026-35 'When and how to amend a tax return' and Topic 308 (check Where's My Amended Return three weeks after filing;
866-464-2050; refund claim within 3 years of filing or 2 years of payment); IRS 1040-X FAQ (foreign address can delay processing); IRS
1040-X instructions (use 1040-X to amend 1040-NR; attach corrected return marked 'Amended'); IRS 'International - where to file Form
1040-X' page (foreign addresses - no address restated); processing time attributed (practitioner sources 16-20 weeks in 2026); IRS
Publication 514 (10-year period for foreign tax credit refund claims). No fees."""
import advisory_lib as A
from advisory_lib import ul, table, call_box, sources
from build_lib import page, write_page

A.UPDATED = "Last updated: 8 December 2026."
SLUG = "form-1040-x-amended-tax-return-2026-instructions-where-to-mail-from-india-e-file-wheres-my-amended-return-deadline-1040-nr-amend-f1-h1b-indians"

P = {
    "nra": "who-is-a-nonresident-alien-for-us-tax-purposes-2026-substantial-presence-test-183-days-green-card-test-f1-j1-exempt-form-8843-8840-dual-status-1040-nr-indians.html",
    "f1": "f1-student-india-us-tax-treaty-article-21-standard-deduction-form-8843-fica-indian-tax-2026.html",
    "h1b": "h1b-holders-returning-to-india-tax-rnor-401k-2026.html",
    "itin": "itin-for-non-residents-indian-founders-2026-form-w-7-who-needs-it-1040-nr-treaty-claims-spouse-certifying-acceptance-agent-ein-without-itin.html",
    "uscit": "us-citizen-living-in-india-taxes-2026-file-in-both-countries-feie-132900-foreign-tax-credit-fbar-fatca-pfic-schedule-fa-rnor.html",
    "sfcp": "streamlined-filing-compliance-procedures-2026-sfop-vs-sdop-us-citizens-green-card-holders-in-india-missed-fbar-form-14653-14654-330-days-delinquent-fbar-procedures-ended.html",
    "notice": "irs-notices-for-indian-owned-us-companies-and-nris-2026-cp14-cp504-cp161-cp2100-cp2100a-b-notice-cp575-what-they-mean-how-to-respond-from-india.html",
    "dual": "ca-for-nri-us-citizen-dual-tax-india-us-coordinated.html",
}
def L(k, t):
    return f'<a href="{P[k]}">{t}</a>'

C = ("WhatsApp +91 78018 87130 or email info@bharatquantumprospera.com with the original US return, the year, what you think is wrong "
     "(missed income, wrong residency status, missed credit or form) and any IRS notice. Or book a call directly.")
PAGES = [dict(
    slug=SLUG,
    title="Form 1040-X Amended Tax Return (2026): Instructions, Where to Send It from India, and Tracking Your Amended Return",
    em="amend when the tax, status or credits change - not for every small slip the IRS fixes itself.",
    kicker="/ Indians in the US, US citizens in India and US-connected NRIs &middot; US taxation &middot; Updated 2026-12-08",
    lead=("<strong>Form 1040-X is how an individual corrects a US income tax return already filed - Form 1040, 1040-SR or 1040-NR - to change income, deductions, credits, filing status or residency status. "
          "A refund claim must generally be filed within 3 years of the date the original return was filed or 2 years of the date the tax was paid, whichever is later; IRS Publication 514 allows a longer 10-year period for refund claims based on foreign taxes, which matters when Indian tax is finalised later. "
          "Recent years can be amended electronically through software that supports it; paper 1040-X filers living abroad use the international address on the IRS where-to-file page, and the IRS notes that a foreign address can slow processing. "
          "Track it with the IRS Where's My Amended Return tool, starting about three weeks after filing - practitioner sources report 16 to 20 weeks to process in 2026. "
          "A common case for Indians: an F-1 student or new H-1B worker who filed Form 1040 while still a nonresident alien files Form 1040-X with a corrected Form 1040-NR attached. "
          "CA Durgesh Chavda's team prepares 1040-X amendments for Indian students, professionals, US citizens in India and NRIs, and keeps the Indian return consistent.</strong>"),
    sections=[
        ("/ Amend or not, and the deadlines", "What needs a 1040-X and how long you have.",
         table(["Situation", "File 1040-X?", "Note"], [
             ["Missed income (W-2, 1099, foreign income)", "Yes", "Pay the extra tax and interest early to limit further charges"],
             ["Wrong filing status or dependants", "Yes", "Include a clear explanation in Part II"],
             ["Filed Form 1040 while a nonresident alien", "Yes", "Attach a corrected Form 1040-NR - see " + L("nra", "who is a nonresident alien")],
             ["Missed foreign tax credit or treaty benefit", "Yes", "Foreign tax credit refund claims have a 10-year period (IRS Publication 514)"],
             ["Simple arithmetic error", "Usually no", "The IRS generally corrects math errors itself"],
             ["Forgot to attach a W-2 or schedule", "Usually no", "The IRS normally asks for it by notice - see " + L("notice", "IRS notices explained")],
             ["Missed FBAR", "No - separate", "FBARs are filed with FinCEN; years of missed returns and FBARs may fit " + L("sfcp", "Streamlined procedures")]])
         + ul("<strong>Refund window:</strong> generally 3 years from filing the original return (a return filed early counts as filed on the due date) or 2 years from paying the tax, whichever is later.",
              "<strong>Tax due:</strong> there is no time limit that makes it safe to wait; interest runs from the original due date.",
              "<strong>State returns</strong> usually need their own amendment when the federal return changes.")),
        ("/ How to file, where to send it and how to track it", "From India or anywhere outside the US.",
         ul("<strong>E-file where possible:</strong> amended returns for recent tax years can be filed electronically through software that supports Form 1040-X, which avoids international mail delays.",
            "<strong>Paper filing from abroad:</strong> use the international row of the IRS page 'Where to file addresses for taxpayers and tax professionals filing Form 1040-X' - not the address in the instructions for US states. If you are replying to an IRS notice, use the address in the notice.",
            "<strong>Amending a 1040-NR:</strong> complete a corrected Form 1040-NR, write 'Amended' across the top and attach it to the back of Form 1040-X, as the IRS instructions direct. Nonresidents claiming treaty benefits need an ITIN or SSN - see " + L("itin", "ITIN for non-residents") + ".",
            "<strong>Tracking:</strong> Where's My Amended Return (or 866-464-2050) shows status about three weeks after filing; Where's My Refund does not show amended returns.",
            "<strong>Students and returning workers:</strong> see " + L("f1", "F-1 student tax and treaty") + " and " + L("h1b", "H-1B holders returning to India") + "; US citizens in India: " + L("uscit", "US citizen living in India taxes") + ".")
         + call_box("Form 1040-X amended return", ["Whether an amendment is needed at all", "Resident vs nonresident status and 1040-NR correction", "Foreign tax credit and treaty claims", "E-file or international mailing", "Keeping the Indian return consistent"],
                    "Original US return, W-2 / 1099s, Indian tax return and Form 16 or TDS details, any IRS notice.")
         + sources("IRS Tax Tip 2026-35 'When and how to amend a tax return' and Topic no. 308 Amended returns (Where's My Amended Return after three weeks, 866-464-2050, 3-year / 2-year refund window); IRS Form 1040-X FAQ (foreign address can delay processing); IRS Instructions for Form 1040-X (amending Form 1040-NR, corrected return marked Amended); IRS International where-to-file page for Form 1040-X; IRS Publication 514 (10-year period for foreign tax credit refund claims); practitioner guides (Greenback, Credit Karma, GOBankingRates) on 2026 processing times of 16 to 20 weeks.")),
    ],
    faqs=[
        ("What is Form 1040-X used for?", "It corrects a US individual income tax return already filed - Form 1040, 1040-SR or 1040-NR - for changes in income, deductions, credits, filing status or residency status."),
        ("Where do I send Form 1040-X from India?", "If you file on paper while living abroad, use the international address on the IRS page listing where to file Form 1040-X; if you are responding to an IRS notice, use the address in the notice. E-filing through supporting software avoids mailing delays."),
        ("How long does an amended return take?", "The IRS says to check Where's My Amended Return about three weeks after filing. Practitioner sources report about 16 to 20 weeks to process in 2026, and the IRS notes that a foreign address can add delay."),
        ("How long do I have to amend for a refund?", "Generally 3 years from filing the original return or 2 years from paying the tax, whichever is later. IRS Publication 514 gives a 10-year period for refund claims based on foreign taxes."),
        ("I filed Form 1040 as an F-1 student. What now?", "If you were a nonresident alien, file Form 1040-X with a corrected Form 1040-NR attached and marked Amended. Any FICA withheld in error is a separate claim with the employer or the IRS."),
        ("How do I start?", C),
    ],
    related=[(P["nra"], "Who is a nonresident alien"), (P["f1"], "F-1 student tax"), (P["uscit"], "US citizen living in India taxes"), (P["dual"], "CA for US citizen NRIs")],
    cta_h="Correct a US return without creating new problems",
    cta_b="CA Durgesh Chavda's team checks whether an amendment is needed, prepares Form 1040-X with the right attachments and aligns the Indian return.",
    keywords="form 1040-x, amended tax return, where to send amended tax return 1040x, form 1040x instructions, wheres my amended return, amend 1040-nr, f1 student filed 1040 wrongly, foreign tax credit 10 years, ca durgesh chavda",
    desc="Form 1040-X 2026: when to amend, the 3-year / 2-year refund window and 10-year foreign tax credit rule, e-filing, where to mail from India, Where's My Amended Return, and fixing a 1040 filed by a nonresident.",
    howto={"name": "How to amend a US tax return with Form 1040-X", "description": "Check, prepare, file, track.", "steps": [
        {"name": "Check", "text": "Confirm the change needs a 1040-X (not a math error or missing attachment) and that the refund window is open."},
        {"name": "Prepare", "text": "Complete Form 1040-X with original, change and corrected amounts and an explanation; attach a corrected 1040-NR if amending a nonresident return."},
        {"name": "File", "text": "E-file through supporting software, or mail to the international address on the IRS where-to-file page."},
        {"name": "Track", "text": "Check Where's My Amended Return about three weeks after filing and respond promptly to any IRS letter."}]},
)]

for p in PAGES:
    html = page(slug=p["slug"], title=p["title"], description=p["desc"], keywords=p["keywords"], hero_kicker=p["kicker"],
                hero_title_html=f'{p["title"]}, <em>{p["em"]}</em>', hero_lead=p["lead"], sections=p["sections"], faqs=p["faqs"],
                related=[(h, "Related", t) for h, t in p["related"]], cta_headline=p["cta_h"], cta_body=p["cta_b"], howto=p["howto"])
    write_page(p["slug"], html)
print("Batch ZA6 complete")
