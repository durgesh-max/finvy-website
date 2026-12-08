# -*- coding: utf-8 -*-
"""Batch ZZZZO (8 Dec 2026): Form 173B and Rule 281B (CBDT Notification 156/2026, Income-tax (Tenth Amendment) Rules, 2026) - annual form
for non-resident individuals claiming the Schedule IV Sl. No. 13B exemption on income arising outside India while visiting India to render
services under a Government-notified scheme.
News check 8 Dec: site mentions Form 173B only in the December news round-up; Form 173A has its own page (foreign experts / expat audience,
foreign cluster + doing-business row).
Sourced: CBDT Notification 156/2026 (G.S.R. 1020(E)), dated 30 November 2026, in force on publication in the Official Gazette (reported as
1 December 2026) - inserts Rule 281B and Form 173B (TaxGuru, SAG Infotech, CAclubindia, TaxGST, Taxscan, Patron Accounting). Form 173B to be
furnished electronically for every tax year on or before the return due date under section 263(1)(c) of the Income-tax Act, 2025. Exemption
covers income arising outside India (not income accruing / arising or deemed to accrue / arise in India) of an eligible non-resident
individual visiting India to render services under a notified scheme; reported condition - non-resident for five consecutive tax years
before the first visit under the scheme; form asks for the tax year of first visit, the tax year of exemption, residential status details for
the preceding five tax years and services rendered (Taxscan, TaxGuru, Patron). Filing does not by itself create the exemption (TaxGuru
commentary). Duration of the exemption, digital signature mode and scheme list not stated (not confirmed from primary text). No fees."""
import advisory_lib as A
from advisory_lib import ul, table, call_box, sources
from build_lib import page, write_page

A.UPDATED = "Last updated: 8 December 2026."
SLUG = "form-173b-rule-281b-non-resident-exemption-foreign-income-schedule-iv-13b-income-tax-act-2025-notification-156-2026-due-date-who-files"

P = {
    "173a": "form-173a-rule-281a-government-securities-exemption-schedule-iv-13d-13e-income-tax-act-2025-notification-137-2026.html",
    "41": "cbdt-notification-161-2026-rule-75-substituted-form-41-new-form-41a-dtaa-benefit-non-residents-pre-april-2017-investments-trc.html",
    "expat": "expat-tax-india-foreign-employee-residency-rnor-salary-pf-dtaa-2026.html",
    "rs": "nri-residential-status-rnor-india.html",
    "news": "india-tax-nri-cross-border-news-december-2026.html",
    "reloc": "are-relocation-expenses-taxable-in-india-2026-transfer-allowance-exempt-actual-cost-new-regime-hotel-15-days-lump-sum-taxable-expats.html",
    "dbg": "doing-business-in-india-2026-guide-for-foreign-companies-entity-tax-fdi-compliance-repatriation.html",
}
def L(k, t):
    return f'<a href="{P[k]}">{t}</a>'

C = ("WhatsApp +91 78018 87130 or email info@bharatquantumprospera.com with the scheme under which you visit India, your travel dates for the "
     "last six tax years, where your income arises and whether you have a PAN. Or book a call directly.")
PAGES = [dict(
    slug=SLUG,
    title="Form 173B and Rule 281B (2026): Non-Resident Exemption for Foreign Income Under Schedule IV Sl. No. 13B",
    em="A new yearly form for non-residents who come to India under a notified scheme and claim their foreign income is exempt.",
    kicker="/ Foreign experts and non-resident individuals working in India under notified schemes, and the companies hosting them &middot; India tax &middot; Updated 2026-12-08",
    lead=("<strong>Form 173B is the form a non-resident individual must file for every tax year in which they claim the exemption in Schedule IV, Sl. No. 13B of the Income-tax Act, 2025. CBDT Notification 156/2026 (Income-tax (Tenth Amendment) Rules, 2026, dated 30 November 2026) inserted Rule 281B and Form 173B, in force from publication in the Official Gazette. "
          "The exemption, as reported by tax commentators, covers income arising outside India of an eligible non-resident individual who visits India to render services under a Central Government-notified scheme; income earned or deemed to arise in India stays taxable, and the person must reportedly have been non-resident for the five consecutive tax years before the first visit under the scheme. "
          "Form 173B is filed electronically on or before the return due date under section 263(1)(c) for that tax year, with details of the first visit, the year of exemption, residential status for the earlier years and the services rendered. Filing the form does not by itself make income exempt. "
          "CA Durgesh Chavda's team checks eligibility, residential status and day counts, and files Form 173B and the return for foreign experts and their host companies.</strong>"),
    sections=[
        ("/ Form 173B at a glance", "From Notification 156/2026 as summarised by tax commentators - check the notified text for your case.",
         table(["Point", "What it says"], [
             ["Who files", "A non-resident individual claiming the Schedule IV, Sl. No. 13B exemption"],
             ["What is exempt", "Income arising outside India - not income earned or deemed to arise in India"],
             ["Reported condition", "Non-resident for five consecutive tax years before the first visit under the notified scheme"],
             ["How often", "Every tax year the exemption is claimed"],
             ["Due date", "On or before the return due date under section 263(1)(c) of the Income-tax Act, 2025"],
             ["Legal basis", "Rule 281B, inserted by CBDT Notification 156/2026 (Tenth Amendment Rules, 2026)"]])
         + ul("<strong>Related exemption form:</strong> Form 173A under Rule 281A covers a different Schedule IV item - see " + L("173a", "Form 173A") + ".",
              "<strong>Treaty relief is separate:</strong> DTAA claims use the revised Form 41 or new Form 41A - see " + L("41", "Notification 161/2026") + ".",
              "<strong>This month's changes:</strong> see " + L("news", "December 2026 cross-border tax news") + ".")),
        ("/ Getting it right", "Where claims tend to fail - and what to keep.",
         ul("<strong>Residential status first:</strong> the exemption is for non-residents, so count days carefully every year - see " + L("rs", "residential status and RNOR") + ".",
            "<strong>Evidence:</strong> keep passports, immigration stamps, tickets and a travel calendar to support the day count and the five-year history.",
            "<strong>Indian income is still taxed:</strong> salary or fees for services in India, Indian interest and similar income are outside this exemption - see " + L("expat", "expat tax in India") + ".",
            "<strong>Scheme proof:</strong> keep the documents showing the visit is under the notified scheme and what services were rendered.",
            "<strong>Host companies:</strong> withholding, relocation benefits and permanent establishment questions remain - see " + L("reloc", "relocation expenses") + " and " + L("dbg", "doing business in India") + ".",
            "<strong>File on time:</strong> the form is due by the return due date, so plan it with the return, not after.")
         + call_box("Form 173B help", ["Eligibility and scheme check",
                                      "Residential status and day count",
                                      "Form 173B preparation and filing",
                                      "Return of income for non-residents",
                                      "Host company withholding review"],
                    "Scheme, travel dates, income sources.")
         + sources("CBDT Notification 156/2026 - Income-tax (Tenth Amendment) Rules, 2026 (Rule 281B, Form 173B); TaxGuru, SAG Infotech, CAclubindia, TaxGST, Taxscan and Patron Accounting summaries; site guides on Form 173A, Form 41 / 41A and residential status.")),
    ],
    faqs=[("What is Form 173B?", "The annual form a non-resident individual files to claim the Schedule IV, Sl. No. 13B exemption on income arising outside India while visiting India under a notified scheme. It was inserted with Rule 281B by CBDT Notification 156/2026."),
          ("Who has to file Form 173B?", "Any non-resident individual claiming the Sl. No. 13B exemption, for every tax year in which it is claimed."),
          ("What is the due date for Form 173B?", "On or before the due date for the return of income for that tax year under section 263(1)(c) of the Income-tax Act, 2025."),
          ("Is income earned in India exempt under Sl. No. 13B?", "No. The exemption is for income arising outside India; income earned or deemed to arise in India remains taxable."),
          ("Does filing Form 173B make my foreign income exempt?", "Not by itself. The conditions of Sl. No. 13B and the notified scheme must be met, and the claim should be supported with residence and scheme evidence."),
          ("What should I send to start?", "WhatsApp +91 78018 87130 or email info@bharatquantumprospera.com with the scheme, travel dates and income sources. Or book a call directly.")],
    related=[(P["173a"], "Form 173A and Rule 281A"),
             (P["41"], "Form 41 and Form 41A for DTAA relief"),
             (P["expat"], "Expat tax in India"),
             (P["rs"], "Residential status and RNOR")],
    cta_h="Working in India under a notified scheme?", cta_b=C,
    keywords="form 173b, rule 281b, form 173b income tax, notification 156/2026, income-tax tenth amendment rules 2026, schedule iv 13b exemption, non-resident foreign income exemption india, foreign expert tax exemption india, form 173b due date, section 263(1)(c) due date",
    desc="Form 173B and Rule 281B (2026): who files (non-residents claiming the Schedule IV Sl. No. 13B exemption on foreign income under a notified scheme), due date with the return, conditions and evidence - CBDT Notification 156/2026.",
    howto={"name": "How to claim the Sl. No. 13B exemption with Form 173B", "description": "Check, count, file, keep.", "steps": [
        {"name": "Check", "text": "Confirm the visit is under a notified scheme and the income arises outside India."},
        {"name": "Count", "text": "Confirm non-resident status for the year and the five earlier tax years with travel records."},
        {"name": "File", "text": "File Form 173B electronically by the return due date, with the return of income."},
        {"name": "Keep", "text": "Keep passports, tickets, scheme documents and service records for any enquiry."}]})]

for p in PAGES:
    html = page(slug=p["slug"], title=p["title"], description=p["desc"], keywords=p["keywords"], hero_kicker=p["kicker"],
                hero_title_html=f'{p["title"]}, <em>{p["em"]}</em>', hero_lead=p["lead"], sections=p["sections"], faqs=p["faqs"],
                related=[(h, "Related", t) for h, t in p["related"]], cta_headline=p["cta_h"], cta_body=p["cta_b"], howto=p["howto"])
    write_page(p["slug"], html)
print("Batch ZZZZO complete")
