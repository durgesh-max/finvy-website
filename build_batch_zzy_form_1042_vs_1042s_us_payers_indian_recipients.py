# -*- coding: utf-8 -*-
"""Batch ZZY (7 Dec 2026): Form 1042 vs Form 1042-S - for US companies paying dividends, interest or royalties to Indian shareholders, parents or
licensors - priority sweep ac392 (7 Dec) found 'form 1042 and 1042-s', 'difference between form 1042 and 1042 s', 'form 1042 vs 1042 s' in all 7
markets (coverage 0.50); site mentions 1042-S only in Indian FTC pages (user priority: US taxation).
Verified / sourced: Form 1042 is the withholding agent's annual return of tax withheld on US-source income paid to foreign persons; Form 1042-S is the
information return for each recipient and income type; both are due by 15 March of the year after payment (next business day if a weekend or
holiday); Form 7004 extends Form 1042 (not payment) and Form 8809 extends Forms 1042-S; electronic filing applies to withholding agents filing 10 or
more information returns from calendar year 2025 (tax year 2024), with Form 1042 e-filing rules phased in and foreign withholding agents exempt for
tax year 2024 (IRS 'Discussion of Form 1042, 1042-S and 1042-T'; IRS Instructions for Form 1042; Thomson Reuters; KPMG; EY; GHJ); mismatches between
1042 and 1042-S can trigger penalties (GHJ). Paper 1042-S filed with transmittal Form 1042-T - stated generally. Chapter 3 withholding generally 30%
on US-source FDAP to foreign persons unless reduced by treaty with valid W-8BEN / W-8BEN-E; India-US treaty rates per site page. Services performed
outside the US generally foreign-source - stated generally. No fees."""
import advisory_lib as A
from advisory_lib import ul, table, call_box, sources
from build_lib import page, write_page

A.UPDATED = "Last updated: 7 December 2026."
SLUG = "form-1042-vs-1042-s-difference-for-us-companies-paying-indian-shareholders-parents-licensors-2026-due-march-15-extensions-e-filing-w-8ben-treaty"

P = {
    "dtaa": "india-us-dtaa-withholding-rates.html",
    "w8": "what-is-form-w-8ben.html",
    "contractor": "us-company-paying-indian-contractor-w-8ben-no-1099-gst-lut-pe-risk-2026.html",
    "f7004": "irs-form-7004-extension-for-indian-owned-us-llc-and-c-corporation-2026-6-months-form-1120-5472-foreign-owned-de-fax-mail-does-not-extend-payment.html",
    "f8804": "irs-form-8804-8805-8813-section-1446-withholding-us-llc-partnership-with-indian-partners-2026-due-dates-installments-extension-mailing-address-credit.html",
    "ftc": "how-to-file-form-67-ftc-claim-india-step-by-step.html",
    "books": "us-bookkeeping-accounting-tax-compliance-for-indian-founders-2026-us-llc-c-corp-form-1120-5472-delaware-franchise-tax-quickbooks-month-end.html",
}
def L(k, t):
    return f'<a href="{P[k]}">{t}</a>'

C = ("WhatsApp +91 78018 87130 or email info@bharatquantumprospera.com with the US entity, the payments made to foreign persons during the year "
     "(type, amount, recipient country), the W-8 forms on file and any tax already withheld and deposited. Or book a call directly.")
PAGES = [dict(
    slug=SLUG,
    title="Form 1042 vs Form 1042-S (2026): The Difference for US Companies Paying Indian Shareholders, Parents and Licensors - Due 15 March, Extensions, E-Filing, W-8BEN and Treaty Rates",
    em="Form 1042 is the payer's annual return; Form 1042-S is the slip each foreign recipient gets - you usually need both.",
    kicker="/ US subsidiaries of Indian groups, Indian-owned US C corporations, US companies paying Indian licensors or lenders &middot; US tax &middot; Updated 2026-12-07",
    lead=("<strong>When a US company pays US-source income such as dividends, interest or royalties to a foreign person - an Indian parent company, an Indian-resident shareholder or an Indian licensor - it acts as a withholding agent. Tax is generally withheld at 30%, or at the reduced India-US treaty rate if the recipient has given a valid Form W-8BEN or W-8BEN-E. "
          "Form 1042 is the withholding agent's annual return summarising the tax withheld and deposited; Form 1042-S is the information return issued for each recipient and income type, with copies to the IRS and the recipient. Both are due by 15 March of the following year. Form 7004 extends Form 1042 (not payment) and Form 8809 extends Forms 1042-S. Withholding agents filing 10 or more information returns must file electronically. "
          "Mismatches between the 1042 totals and the 1042-S slips are a common penalty trigger. The Indian recipient uses the 1042-S to claim foreign tax credit in India. "
          "CA Durgesh Chavda's team handles the W-8 review, treaty rate, deposits and both forms - and the Indian credit claim on the other side.</strong>"),
    sections=[
        ("/ Form 1042 vs Form 1042-S", "As described in the IRS instructions.",
         table(["Point", "Form 1042", "Form 1042-S"], [
             ["What it is", "Annual withholding tax return of the withholding agent", "Information return per recipient and income type"],
             ["Who receives it", "IRS", "IRS and the foreign recipient"],
             ["Due", "15 March of the following year", "15 March of the following year"],
             ["Extension", "Form 7004 (does not extend payment)", "Form 8809"],
             ["E-filing", "Electronic filing rules apply", "Required for 10 or more information returns"]])
         + ul("<strong>Treaty rates for Indian recipients:</strong> see " + L("dtaa", "India-US DTAA withholding rates") + ".",
              "<strong>W-8BEN and W-8BEN-E:</strong> see " + L("w8", "what is Form W-8BEN") + ".",
              "<strong>Paper filing:</strong> paper Forms 1042-S are sent with transmittal Form 1042-T.")),
        ("/ Practical points for US companies with Indian recipients", "Avoid the usual mismatches.",
         ul("<strong>Collect W-8s first:</strong> without a valid W-8BEN or W-8BEN-E, withhold at the full rate.",
            "<strong>Deposit on time:</strong> withheld tax is deposited during the year; extensions do not delay payment.",
            "<strong>Reconcile:</strong> make Form 1042 totals match the sum of the 1042-S slips and the deposits.",
            "<strong>Services from India:</strong> fees for services performed outside the US are generally foreign-source - see " + L("contractor", "US company paying an Indian contractor") + ".",
            "<strong>Partnerships:</strong> US LLCs taxed as partnerships with Indian partners use section 1446 - see " + L("f8804", "Forms 8804 and 8805") + ".",
            "<strong>Indian credit:</strong> the recipient claims US tax as foreign tax credit in India - see " + L("ftc", "Form 67 FTC claim") + "; extensions in general - see " + L("f7004", "Form 7004") + ".")
         + call_box("US withholding compliance", ["W-8BEN / W-8BEN-E review and treaty rate",
                                                   "Withholding deposits",
                                                   "Form 1042 and Forms 1042-S (e-file)",
                                                   "Reconciliation and penalty prevention",
                                                   "Indian Form 67 credit for the recipient"],
                    "Entity, payments, W-8s, deposits.")
         + sources("IRS - Discussion of Form 1042, Form 1042-S and Form 1042-T; IRS - Instructions for Form 1042; Thomson Reuters, KPMG, EY and GHJ updates on Form 1042 and 1042-S reporting and the 10-return e-filing threshold; site guides on India-US treaty rates and Form W-8BEN.")),
    ],
    faqs=[("What is the difference between Form 1042 and Form 1042-S?", "Form 1042 is the withholding agent's annual return of tax withheld; Form 1042-S is the information return issued for each foreign recipient and income type."),
          ("When are Forms 1042 and 1042-S due?", "By 15 March of the year after the payments, or the next business day if 15 March falls on a weekend or holiday."),
          ("How do I extend Form 1042 or 1042-S?", "Form 7004 extends Form 1042 (not the payment); Form 8809 extends Forms 1042-S."),
          ("Do I have to e-file Forms 1042-S?", "Yes, if you are required to file 10 or more information returns in the year."),
          ("Does a US company paying an Indian contractor issue a 1042-S?", "Usually not for services performed outside the US, which are generally foreign-source; payments of US-source income such as dividends, interest or royalties are reported on 1042-S."),
          ("What should I send to start?", "WhatsApp +91 78018 87130 or email info@bharatquantumprospera.com with the payments made to foreign persons and the W-8s on file. Or book a call directly.")],
    related=[(P["dtaa"], "India-US DTAA withholding rates"),
             (P["w8"], "What is Form W-8BEN"),
             (P["contractor"], "US company paying an Indian contractor"),
             (P["f8804"], "Forms 8804 and 8805")],
    cta_h="Paying Indian shareholders or licensors from the US?", cta_b=C,
    keywords="form 1042 and 1042-s, difference between form 1042 and 1042-s, form 1042 vs 1042-s, form 1042 due date, form 1042-s extension form 8809, form 1042 extension 7004, 1042-s e-file 10 returns, us dividend to indian parent withholding, royalty to india 1042-s, w-8ben-e treaty rate india",
    desc="Form 1042 vs 1042-S (2026) for US companies paying Indian shareholders, parents and licensors: annual return vs per-recipient slip, both due 15 March, Form 7004 and 8809 extensions, e-filing at 10 returns, 30% or treaty rate with W-8BEN, and the Indian credit.",
    howto={"name": "How a US company reports payments to Indian recipients", "description": "Document, withhold, report, reconcile.", "steps": [
        {"name": "Document", "text": "Collect valid W-8BEN or W-8BEN-E forms and confirm the treaty rate."},
        {"name": "Withhold", "text": "Withhold and deposit tax on US-source payments during the year."},
        {"name": "Report", "text": "File Forms 1042-S for each recipient and Form 1042 by 15 March (e-file if 10 or more)."},
        {"name": "Reconcile", "text": "Match 1042 totals to the 1042-S slips and deposits, and send recipients their copies."}]})]

for p in PAGES:
    html = page(slug=p["slug"], title=p["title"], description=p["desc"], keywords=p["keywords"], hero_kicker=p["kicker"],
                hero_title_html=f'{p["title"]}, <em>{p["em"]}</em>', hero_lead=p["lead"], sections=p["sections"], faqs=p["faqs"],
                related=[(h, "Related", t) for h, t in p["related"]], cta_headline=p["cta_h"], cta_body=p["cta_b"], howto=p["howto"])
    write_page(p["slug"], html)
print("Batch ZZY complete")
