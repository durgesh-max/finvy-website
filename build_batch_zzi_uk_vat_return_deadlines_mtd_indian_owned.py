# -*- coding: utf-8 -*-
"""Batch ZZI (7 Dec 2026): UK VAT returns for Indian-owned UK companies - deadlines, Making Tax Digital, late submission points - priority sweep ac383
(7 Dec) found 'uk vat return deadline', 'uk vat return dates', 'uk vat return submission deadline', 'uk vat return format' in all 7 markets (user
priority: UK incorporation).
Verified (2+ sources): VAT returns are due one calendar month and seven days after the end of the VAT period and are filed through Making Tax Digital
compatible software, with paper or other routes only for MTD exemptions (Sage; GOV.UK 'Send a VAT Return'); the points-based late submission regime
replaced the old VAT surcharge for late returns from January 2023 - a point for each missed deadline, a GBP 200 penalty once the threshold is reached
(4 points for quarterly filers) and GBP 200 for each further late return while at the threshold (GOV.UK 'Penalties for late submission'; Xero; ACCA;
QuickBooks); late payment penalties and interest are separate - stated generally; MTD for VAT applies to VAT-registered businesses unless exempt -
stated generally; nine-box detail NOT stated. Registration thresholds per site UK VAT page. No fees."""
import advisory_lib as A
from advisory_lib import ul, table, call_box, sources
from build_lib import page, write_page

A.UPDATED = "Last updated: 7 December 2026."
SLUG = "uk-vat-returns-for-indian-owned-uk-companies-2026-deadline-1-month-7-days-making-tax-digital-late-submission-points-200-penalty"

P = {
    "ukvat": "uk-vat-for-indian-companies-selling-digital-services-saas-to-uk-customers-2026-no-threshold-for-non-established-sellers-20-percent-b2b-reverse-charge.html",
    "comp": "uk-ltd-annual-accounts-corporation-tax-companies-house-compliance-for-indian-founders-2026-ct600-deadlines-19-25-percent-late-filing-penalties.html",
    "cs01": "uk-confirmation-statement-cs01-for-indian-owned-companies-2026-what-it-is-14-day-deadline-lawful-purpose-statement-registered-email-late-filing-risk.html",
    "form": "uk-incorporation-indian-founder.html",
    "outs": "outsourced-accounting-bookkeeping-for-uk-accountancy-practices-india.html",
}
def L(k, t):
    return f'<a href="{P[k]}">{t}</a>'

C = ("WhatsApp +91 78018 87130 or email info@bharatquantumprospera.com with your UK VAT number, VAT period dates, the software you use, the sales and "
     "purchase records for the period, and any HMRC penalty notices. Or book a call directly.")
PAGES = [dict(
    slug=SLUG,
    title="UK VAT Returns for Indian-Owned UK Companies (2026): Deadline of One Month and Seven Days, Making Tax Digital Software, Late Submission Points and the GBP 200 Penalty",
    em="once registered, every period needs a digital return - even when there is nothing to pay.",
    kicker="/ Indian founders and groups with a VAT-registered UK Ltd, and Indian sellers registered for UK VAT &middot; UK VAT &middot; Updated 2026-12-07",
    lead=("<strong>Once a business is registered for UK VAT, it must file a VAT return for every VAT period - usually quarterly - by one calendar month and seven days after the period ends, and pay any VAT due by the same date. "
          "Returns are filed through Making Tax Digital compatible software, with other routes only for businesses exempt from MTD. "
          "Since January 2023, late returns earn penalty points: a quarterly filer that reaches 4 points pays a GBP 200 penalty, and another GBP 200 for each further late return while at the threshold; late payment penalties and interest are charged separately. "
          "For an Indian-owned company the practical risks are records kept outside MTD software and periods missed because nobody in the UK is watching the calendar. "
          "CA Durgesh Chavda's team keeps the VAT records and files returns alongside the UK accounts and corporation tax.</strong>"),
    sections=[
        ("/ UK VAT return essentials", "As commonly applied.",
         table(["Point", "Position"], [
             ["How often", "Usually quarterly; some businesses file monthly or annually"],
             ["Deadline", "One calendar month and seven days after the end of the VAT period"],
             ["Payment", "Due by the same deadline"],
             ["How to file", "Making Tax Digital compatible software (exemptions aside)"],
             ["Late submission (from January 2023)", "Penalty points; quarterly threshold is 4 points"],
             ["At the threshold", "GBP 200 penalty, and GBP 200 for each further late return"],
             ["Late payment", "Separate penalties and interest"]])
         + ul("<strong>Do you need to register?</strong> see " + L("ukvat", "UK VAT for Indian digital sellers") + ".",
              "<strong>Accounts and corporation tax:</strong> see " + L("comp", "UK Ltd accounts and corporation tax") + ".",
              "<strong>Confirmation statement:</strong> see " + L("cs01", "UK confirmation statement") + ".")),
        ("/ Practical points from India", "Keeping returns on time.",
         ul("<strong>Digital records:</strong> keep sales and purchase records in the MTD software, not only in spreadsheets sent at quarter end.",
            "<strong>Calendar:</strong> track each period end and the one month and seven days deadline, including nil returns.",
            "<strong>Reverse charge and imports:</strong> record B2B services from abroad and imported goods correctly on the return.",
            "<strong>Reconcile:</strong> match the VAT account in the books to the return every period.",
            "<strong>Points expire:</strong> keep filing on time to let points expire under the HMRC rules.",
            "<strong>UK practices outsourcing to India:</strong> see " + L("outs", "outsourced accounting for UK practices") + ".")
         + call_box("UK VAT compliance", ["VAT records in MTD software",
                                          "Quarterly VAT returns and payment reminders",
                                          "Reverse charge and import VAT entries",
                                          "Penalty point and appeal handling",
                                          "VAT alongside accounts and CT600"],
                    "VAT number, periods, software, records.")
         + sources("GOV.UK - Send a VAT Return (deadlines, Making Tax Digital, late returns and payment); GOV.UK - Penalties for late submission (points-based regime); Sage, Xero, QuickBooks and ACCA guides on MTD for VAT and penalty reform (January 2023); site guides on UK VAT registration and UK company compliance.")),
    ],
    faqs=[("When is a UK VAT return due?", "One calendar month and seven days after the end of the VAT period, with payment due by the same date."),
          ("Do I have to use Making Tax Digital software?", "Yes, VAT returns are filed through MTD-compatible software unless the business has an exemption from Making Tax Digital for VAT."),
          ("What is the penalty for a late UK VAT return?", "Under the points system from January 2023, each late return earns a point; at the threshold (4 points for quarterly filers) a GBP 200 penalty applies, plus GBP 200 for each further late return."),
          ("Is late payment penalised separately?", "Yes - late payment penalties and interest are separate from the late submission points."),
          ("Do I need to file if there is no VAT to pay?", "Yes - a return is due for every period while registered, even if it shows nothing to pay."),
          ("What should I send to start?", "WhatsApp +91 78018 87130 or email info@bharatquantumprospera.com with your VAT number and period dates. Or book a call directly.")],
    related=[(P["ukvat"], "UK VAT for Indian digital sellers"),
             (P["comp"], "UK Ltd accounts and corporation tax"),
             (P["cs01"], "UK confirmation statement"),
             (P["form"], "UK company formation from India")],
    cta_h="UK VAT returns due?", cta_b=C,
    keywords="uk vat return deadline, uk vat return dates, uk vat return submission deadline, making tax digital vat, late vat return penalty points, vat penalty 200 uk, uk vat return for indian company, mtd for vat software, uk vat return quarterly, vat late submission penalty 2023",
    desc="UK VAT returns for Indian-owned companies (2026): due one month and seven days after each VAT period, filed through Making Tax Digital software; points-based late submission penalties since January 2023 (GBP 200 at the threshold, 4 points for quarterly filers); late payment penalised separately.",
    howto={"name": "How to keep UK VAT returns on time from India", "description": "Record, reconcile, file, pay.", "steps": [
        {"name": "Record", "text": "Keep sales and purchase records in MTD-compatible software."},
        {"name": "Reconcile", "text": "Reconcile the VAT account and reverse charge entries each period."},
        {"name": "File", "text": "Submit the return within one month and seven days of the period end."},
        {"name": "Pay", "text": "Pay any VAT due by the same deadline to avoid late payment penalties."}]})]

for p in PAGES:
    html = page(slug=p["slug"], title=p["title"], description=p["desc"], keywords=p["keywords"], hero_kicker=p["kicker"],
                hero_title_html=f'{p["title"]}, <em>{p["em"]}</em>', hero_lead=p["lead"], sections=p["sections"], faqs=p["faqs"],
                related=[(h, "Related", t) for h, t in p["related"]], cta_headline=p["cta_h"], cta_body=p["cta_b"], howto=p["howto"])
    write_page(p["slug"], html)
print("Batch ZZI complete")
