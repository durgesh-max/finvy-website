# -*- coding: utf-8 -*-
"""Batch ZB4 (8 Dec 2026): do LLCs and partnerships get a Form 1099-NEC / 1099-MISC - depends on the LLC's federal tax classification:
single-member LLC (disregarded) and LLC taxed as partnership generally receive 1099s; LLC taxed as C or S corporation generally exempt under
the corporate exemption, except payments for legal services (1099-NEC box 1) and gross proceeds to attorneys (1099-MISC box 10) and medical
and health care payments (1099-MISC box 6). W-9 tax classification decides; USD 2,000 threshold for payments made after 31 December 2025;
1099-NEC due 31 January (1 February 2027 for 2026 payments); card and payment-app payments go on 1099-K, not 1099-NEC; e-filing required at
10 or more information returns; IRIS from 1 January 2027; foreign contractors give W-8BEN, not W-9. No fees.
Priority sweep ac420 (8 Dec) found '1099 reporting llc partnership', '1099 misc for llc partnerships' (0.50) in all 7 markets; no dedicated
page (site has single-member LLC filing, IRIS, W-8 vs W-9 and Indian-contractor pages). User priority: US accounting and bookkeeping, US tax.
Sourced: IRS Instructions for Forms 1099-MISC and 1099-NEC (corporate exemption; attorney and medical exceptions; card / third-party network
payments excluded); IRS '10 or more returns: e-filing required'; University of Missouri System 1099 guide (no corporate exemption for box 6 or
attorney payments in 1099-NEC box 1); Bizee / Tax1099 / UpCounsel (LLC classification via W-9); Federal Register 2026-07519 (USD 2,000)."""
import advisory_lib as A
from advisory_lib import ul, table, call_box, sources
from build_lib import page, write_page

A.UPDATED = "Last updated: 8 December 2026."
SLUG = "do-llcs-get-a-1099-2026-llc-partnership-single-member-s-corp-c-corp-1099-nec-1099-misc-rules-attorney-medical-exception-w-9-2000-threshold-iris"

P = {
    "smllc": "single-member-llc-tax-filing-requirements-2026-us-owner-schedule-c-vs-foreign-owner-form-5472-pro-forma-1120-due-dates-form-7004-1099-nec-2000-boi-exempt.html",
    "iris": "irs-fire-system-retired-iris-for-1099-e-filing-2027-new-iris-tcc-from-1-january-2027-foreign-filer-tcc-indian-owned-us-company-1099-nec-deadline.html",
    "w8w9": "w8-vs-w9-difference-which-form-indian-freelancer-nri-indian-company-us-llc-gives-us-client-2026-w-8ben-w-8ben-e-24-percent-backup-withholding.html",
    "indc": "us-company-paying-indian-contractor-w-8ben-no-1099-gst-lut-pe-risk-2026.html",
    "qbo": "outsourced-quickbooks-bookkeeping-services-usa-2026-what-a-qbo-bookkeeper-does-monthly-close-accountant-user-access-1099-nec-2000-how-to-choose-indian-owned-llc.html",
    "month": "monthly-bookkeeping-checklist-us-small-business-2026-month-end-close-template-bank-reconciliation-accruals-payroll-tax-deposit-15th-sales-tax-1099-indian-owned-llc.html",
}
def L(k, t):
    return f'<a href="{P[k]}">{t}</a>'

C = ("WhatsApp +91 78018 87130 or email info@bharatquantumprospera.com with your vendor list for the year, the W-9s or W-8s you hold, "
     "how each vendor was paid (bank, card, payment app) and whether you have an IRIS account. Or book a call directly.")
PAGES = [dict(
    slug=SLUG,
    title="Do LLCs Get a 1099? (2026) LLC, Partnership, S Corp and C Corp Rules for Form 1099-NEC and 1099-MISC",
    em="it depends on how the LLC is taxed - the W-9 tells you.",
    kicker="/ US businesses paying vendors, LLC owners receiving 1099s &middot; US accounting and tax &middot; Updated 2026-12-08",
    lead=("<strong>Whether an LLC gets a Form 1099-NEC or 1099-MISC depends on how it is taxed, not on the letters LLC. A single-member LLC treated as a disregarded entity and an LLC taxed as a partnership generally receive 1099s; an LLC that has elected to be taxed as a C or S corporation generally does not, under the corporate exemption. "
          "The corporate exemption does not apply to payments for legal services (Form 1099-NEC box 1), gross proceeds paid to attorneys (Form 1099-MISC box 10) or medical and health care payments (Form 1099-MISC box 6). "
          "The tax classification box on the vendor's Form W-9 is how you tell. For payments made after 31 December 2025 the general reporting threshold is USD 2,000 per payee per year; Form 1099-NEC is due by 31 January (1 February 2027 for 2026 payments). "
          "Payments made by card or through payment apps are reported by the processor on Form 1099-K, not by you on Form 1099-NEC. "
          "CA Durgesh Chavda's team reviews vendor W-9s, prepares and e-files 1099s for US businesses, including Indian-owned LLCs and C-corporations, and ties them to the books.</strong>"),
    sections=[
        ("/ Who gets a 1099 - by tax classification", "Read the vendor's W-9 before year-end.",
         table(["Vendor's tax classification (W-9)", "Gets 1099-NEC for services?", "Exceptions / notes"], [
             ["Individual / sole proprietor", "Yes, at USD 2,000 or more (payments after 2025)", "Use the name and TIN on the W-9"],
             ["Single-member LLC (disregarded entity)", "Yes", "Report under the owner's name and TIN as shown on the W-9"],
             ["LLC taxed as a partnership / partnership", "Yes", "Multi-member LLCs default to partnership"],
             ["LLC taxed as S corporation / S corporation", "Generally no (corporate exemption)", "Attorneys and medical payments still reported"],
             ["LLC taxed as C corporation / C corporation", "Generally no (corporate exemption)", "Attorneys and medical payments still reported"],
             ["Foreign person or company (gives W-8BEN / W-8BEN-E)", "No 1099-NEC", "Foreign-source services - see " + L("indc", "paying an Indian contractor")]])
         + ul("<strong>No W-9, no TIN?</strong> Backup withholding at 24% can apply - collect W-9s before paying - see " + L("w8w9", "W-8 vs W-9") + ".",
              "<strong>Rent and other payments</strong> (rents, prizes, some other income) go on Form 1099-MISC rather than 1099-NEC, subject to the same corporate exemption rules.",
              "<strong>Card and payment-app payments</strong> are excluded from 1099-NEC and 1099-MISC because the processor reports them on Form 1099-K.")),
        ("/ Filing the 1099s", "Deadlines, e-filing and the books.",
         ul("<strong>Deadline:</strong> Form 1099-NEC to the IRS and the recipient by 31 January; for 2026 payments, 1 February 2027.",
            "<strong>E-filing:</strong> required when you file 10 or more information returns in total; from 1 January 2027 the IRS IRIS system replaces FIRE - see " + L("iris", "IRIS for 1099 e-filing") + ".",
            "<strong>Your own LLC receiving 1099s:</strong> report the income on Schedule C, Form 1065 or the corporate return as applicable, whether or not a 1099 arrives - see " + L("smllc", "single-member LLC filing requirements") + ".",
            "<strong>Books first:</strong> vendor totals come from a reconciled ledger with vendors tagged for 1099 - see " + L("month", "monthly bookkeeping checklist") + " and " + L("qbo", "outsourced QuickBooks bookkeeping") + ".")
         + call_box("1099 review and filing", ["Vendor W-9 / W-8 review and tax classification", "Which vendors need 1099-NEC or 1099-MISC", "Excluding card and payment-app payments", "IRIS e-filing and recipient copies", "Ties to the books and the federal return"],
                    "Vendor payment report for the year, W-9s and W-8s, payment methods, last year 1099s if any.")
         + sources("IRS Instructions for Forms 1099-MISC and 1099-NEC (payments to corporations generally exempt; exceptions for medical and health care payments in 1099-MISC box 6, gross proceeds to attorneys in box 10 and legal services in 1099-NEC box 1; card and third-party network payments not reported; 1099-NEC due January 31); IRS - 10 or more returns: e-filing required; University of Missouri System 1099 reporting guide; Bizee, Tax1099 and UpCounsel guidance on LLC classification and W-9; Federal Register document 2026-07519 (USD 2,000 threshold for payments made after 31 December 2025).")),
    ],
    faqs=[
        ("Do LLCs get a 1099?", "It depends on tax classification. Single-member LLCs (disregarded) and LLCs taxed as partnerships generally do; LLCs taxed as C or S corporations generally do not, except for attorney and medical payments."),
        ("Does an LLC taxed as an S corporation get a 1099-NEC?", "Generally no, because payments to corporations are exempt - unless the payment is for legal services or medical and health care."),
        ("How do I know how an LLC is taxed?", "Ask for Form W-9 before paying. The vendor ticks its federal tax classification, including the LLC box with C, S or P."),
        ("What is the 1099-NEC threshold for 2026?", "USD 2,000 or more paid to a payee during the year, for payments made after 31 December 2025; it is indexed for inflation from 2027."),
        ("Do I send a 1099 if I paid by credit card or PayPal?", "No. Card and third-party network payments are reported by the processor on Form 1099-K, not by you on Form 1099-NEC."),
        ("How do I start?", C),
    ],
    related=[(P["w8w9"], "W-8 vs W-9 difference"), (P["iris"], "IRIS for 1099 e-filing"), (P["smllc"], "Single-member LLC filing"), (P["qbo"], "Outsourced QuickBooks bookkeeping")],
    cta_h="Get 1099s right before 31 January",
    cta_b="CA Durgesh Chavda's team reviews W-9s, prepares and e-files your 1099s and ties them to your books.",
    keywords="do llcs get a 1099, 1099 reporting llc partnership, 1099 misc for llc partnerships, does an s corp get a 1099, 1099 nec for llc, 1099 corporate exemption, attorney 1099 exception, 1099 threshold 2026, ca durgesh chavda",
    desc="Do LLCs get a 1099? 2026 rules: single-member and partnership LLCs yes, LLCs taxed as S or C corporations generally no except attorney and medical payments; W-9 classification, USD 2,000 threshold, 1099-K for card payments, IRIS.",
    howto={"name": "How to decide which vendors get a 1099", "description": "W-9, classify, exclude, file.", "steps": [
        {"name": "Collect W-9s", "text": "Get a Form W-9 from every US vendor before paying, or a W-8 from foreign vendors."},
        {"name": "Classify", "text": "Use the W-9 tax classification: individuals, disregarded LLCs and partnerships get 1099s; corporations generally do not, except attorneys and medical payments."},
        {"name": "Exclude card payments", "text": "Leave out payments made by card or payment app, which are reported on Form 1099-K."},
        {"name": "File", "text": "File Form 1099-NEC for payees at USD 2,000 or more by 31 January (1 February 2027 for 2026), e-filing if 10 or more returns."}]},
)]

for p in PAGES:
    html = page(slug=p["slug"], title=p["title"], description=p["desc"], keywords=p["keywords"], hero_kicker=p["kicker"],
                hero_title_html=f'{p["title"]}, <em>{p["em"]}</em>', hero_lead=p["lead"], sections=p["sections"], faqs=p["faqs"],
                related=[(h, "Related", t) for h, t in p["related"]], cta_headline=p["cta_h"], cta_body=p["cta_b"], howto=p["howto"])
    write_page(p["slug"], html)
print("Batch ZB4 complete")
