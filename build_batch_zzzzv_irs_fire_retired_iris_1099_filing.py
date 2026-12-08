# -*- coding: utf-8 -*-
"""Batch ZZZZV (8 Dec 2026): IRS FIRE system retired - Information Returns Intake System (IRIS) for Form 1099 e-filing from 1 January 2027;
new IRIS TCC needed; foreign filer TCC route; what US businesses and Indian-owned US companies must do before the January 1099 deadline.
News check (8 Dec): IRS FIRE retirement page and newsroom reminder - beginning 1 January 2027 information returns, including prior-year
returns and corrections, must be e-filed through IRIS; a TCC issued for FIRE cannot be used in IRIS or AIR; last day to file through FIRE
was 19 November 2026 (IRS reminder); IRS e-News 2026-13 - prepare for Filing Season 2027: FIRE retirement and Foreign Filer TCC
Registration; IRS IRIS working group deck - no new FIRE IR TCC applications from 21 July 2026 (attributed); Thomson Reuters and Accounting
Today coverage. Earlier IRS notices gave a December 2026 target - superseded, attributed. Site had no IRIS / FIRE page (user priority: US
taxation and bookkeeping). 1099-NEC threshold USD 2,000 already verified. No software ranked; no fees."""
import advisory_lib as A
from advisory_lib import ul, table, call_box, sources
from build_lib import page, write_page

A.UPDATED = "Last updated: 8 December 2026."
SLUG = "irs-fire-system-retired-iris-for-1099-e-filing-2027-new-iris-tcc-from-1-january-2027-foreign-filer-tcc-indian-owned-us-company-1099-nec-deadline"

P = {
    "smllc": "single-member-llc-tax-filing-requirements-2026-us-owner-schedule-c-vs-foreign-owner-form-5472-pro-forma-1120-due-dates-form-7004-1099-nec-2000-boi-exempt.html",
    "month": "monthly-bookkeeping-checklist-us-small-business-2026-month-end-close-template-bank-reconciliation-accruals-payroll-tax-deposit-15th-sales-tax-1099-indian-owned-llc.html",
    "contr": "us-company-paying-indian-contractor-w-8ben-no-1099-gst-lut-pe-risk-2026.html",
    "usbk": "us-bookkeeping-accounting-tax-compliance-for-indian-founders-2026-us-llc-c-corp-form-1120-5472-delaware-franchise-tax-quickbooks-month-end.html",
    "season": "us-tax-season-2027-deadlines-cpa-firms-outsourcing-plan.html",
    "cpa": "outsourced-tax-preparation-accounting-for-us-cpa-firms-india.html",
    "amz": "accounting-for-amazon-fba-sellers-us-2026-bookkeeping-settlement-reports-cogs-inventory-sales-tax-marketplace-facilitator-1099-k-20000-indian-owned-llc-form-5472.html",
}
def L(k, t):
    return f'<a href="{P[k]}">{t}</a>'

C = ("WhatsApp +91 78018 87130 or email info@bharatquantumprospera.com with the US entity, how many 1099s you file, whether you used FIRE, software "
     "or a provider last year, and whether you file from outside the US. Or book a call directly.")
PAGES = [dict(
    slug=SLUG,
    title="IRS FIRE System Retired: Filing Forms 1099 Through IRIS in 2027 - What US Businesses and Indian-Owned US Companies Must Do",
    em="the old upload site is gone, and last year's filer code will not work in the new one.",
    kicker="/ US businesses, Indian founders with US companies, CPA firms &middot; US taxation and bookkeeping &middot; Updated 2026-12-08",
    lead=("<strong>The IRS has retired its FIRE system for electronically filing information returns. Beginning 1 January 2027, Forms 1099 and other information returns - including prior-year returns and corrections - must be e-filed through the Information Returns Intake System (IRIS); the IRS listed 19 November 2026 as the last day to file through FIRE. "
          "A Transmitter Control Code (TCC) issued for FIRE cannot be used in IRIS, so anyone who filed directly through FIRE needs an IRIS TCC before the January 1099 deadline, and filers based outside the United States have a separate foreign filer TCC registration route. Businesses that file through accounting software or a provider should confirm the provider has moved to IRIS. "
          "With the Form 1099-NEC threshold now USD 2,000 for payments made after 31 December 2025, the first IRIS season is also the first under the higher threshold. CA Durgesh Chavda's team prepares and files Forms 1099 for US businesses and Indian-owned US companies and helps CPA firms through the switch.</strong>"),
    sections=[
        ("/ What changed and what to do now", "FIRE to IRIS in one table.",
         table(["Item", "Before", "From the 2027 filing season"], [
             ["E-filing system", "FIRE", "IRIS (portal or software connection)"],
             ["Filer code", "FIRE TCC", "IRIS TCC - FIRE codes do not carry over"],
             ["Prior-year returns and corrections", "Through FIRE", "Through IRIS from 1 January 2027"],
             ["Filers outside the US", "FIRE TCC application", "Foreign filer TCC registration route"],
             ["Form 1099-NEC threshold", "USD 600", "USD 2,000 for payments made after 31 December 2025"]])
         + ul("<strong>Act early:</strong> TCC applications take time, so apply for an IRIS TCC well before the January deadline if you file directly.",
              "<strong>Using software or a provider?</strong> confirm it files through IRIS and that your payee data (names, TINs, addresses) is complete.",
              "<strong>Timing note:</strong> earlier IRS notices gave a December 2026 target for retiring FIRE; later IRS reminders gave 19 November 2026 as the last FIRE filing day.")),
        ("/ Getting the 1099s right for an Indian-owned US company", "Who gets a 1099, and what to keep monthly.",
         ul("<strong>US contractors:</strong> collect Form W-9 at onboarding and issue Form 1099-NEC where payments reach the threshold.",
            "<strong>Indian contractors:</strong> they give Form W-8BEN instead and do not get a 1099-NEC - see " + L("contr", "paying an Indian contractor") + ".",
            "<strong>Build it into the month:</strong> track contractor payments in the monthly close - see " + L("month", "monthly bookkeeping checklist") + ".",
            "<strong>The wider return:</strong> see " + L("smllc", "single-member LLC tax filing requirements") + " and " + L("usbk", "US bookkeeping for Indian founders") + "; marketplace sellers see " + L("amz", "Amazon FBA accounting and Form 1099-K") + ".",
            "<strong>CPA firms:</strong> see " + L("season", "the 2027 US tax season plan") + " and " + L("cpa", "outsourced tax preparation for US CPA firms") + ".")
         + call_box("1099 and IRIS help", ["IRIS TCC readiness check",
                                          "W-9 and W-8BEN collection",
                                          "Form 1099-NEC and 1099-MISC preparation",
                                          "Filing through IRIS",
                                          "Corrections and prior-year returns"],
                    "Entity, number of 1099s, where you file from.")
         + sources("IRS - FIRE system retirement page; IRS newsroom - information return e-file system transitioning to a new platform; IRS e-News 2026-13, Prepare for Filing Season 2027: FIRE System Retirement and Foreign Filer TCC Registration; IRS IRIS working group materials; Thomson Reuters and Accounting Today coverage; One, Big, Beautiful Bill section 70433 summaries (RSM, Crowe).")),
    ],
    faqs=[("Is the IRS FIRE system still available?", "No. The IRS listed 19 November 2026 as the last day to file through FIRE, and from 1 January 2027 information returns must be e-filed through IRIS."),
          ("Can I use my FIRE TCC in IRIS?", "No. The IRS says a TCC issued for FIRE cannot be used in IRIS, so direct filers need an IRIS TCC."),
          ("Do corrections and prior-year 1099s also go through IRIS?", "Yes. From 1 January 2027 the IRS requires current-year returns, prior-year returns and corrections to be e-filed through IRIS."),
          ("We file from India for our US company - what changes?", "Filers outside the United States use the IRS foreign filer TCC registration route; many companies instead file through software or a provider that already uses IRIS."),
          ("What is the Form 1099-NEC threshold for 2026 payments?", "USD 2,000 for payments made after 31 December 2025, indexed for inflation from 2027."),
          ("What should I send to start?", "WhatsApp +91 78018 87130 or email info@bharatquantumprospera.com with the entity, number of 1099s and how you filed last year. Or book a call directly.")],
    related=[(P["smllc"], "Single-member LLC tax filing requirements"),
             (P["month"], "Monthly bookkeeping checklist"),
             (P["contr"], "Paying an Indian contractor"),
             (P["season"], "US tax season 2027 plan")],
    cta_h="Filing 1099s this January?", cta_b=C,
    keywords="irs fire system retired, irs iris 1099 filing, information returns intake system, iris tcc, fire tcc iris, file 1099 electronically 2027, irs fire shutdown november 2026, foreign filer tcc, 1099-nec 2000 threshold, 1099 filing indian owned us company",
    desc="IRS FIRE system retired: from 1 January 2027 Forms 1099 and other information returns, including corrections, must be e-filed through IRIS; FIRE TCCs do not carry over, foreign filer TCC route, 1099-NEC at USD 2,000, and what Indian-owned US companies should do.",
    howto={"name": "How to move your 1099 filing from FIRE to IRIS", "description": "Check, apply, collect, file.", "steps": [
        {"name": "Check", "text": "Find out whether you filed directly through FIRE or through software or a provider."},
        {"name": "Apply", "text": "If you file directly, apply for an IRIS TCC; filers outside the US use the foreign filer route."},
        {"name": "Collect", "text": "Confirm W-9 details for US payees and W-8BEN forms for foreign contractors."},
        {"name": "File", "text": "Prepare Forms 1099 and file through IRIS by the January deadline."}]})]

for p in PAGES:
    html = page(slug=p["slug"], title=p["title"], description=p["desc"], keywords=p["keywords"], hero_kicker=p["kicker"],
                hero_title_html=f'{p["title"]}, <em>{p["em"]}</em>', hero_lead=p["lead"], sections=p["sections"], faqs=p["faqs"],
                related=[(h, "Related", t) for h, t in p["related"]], cta_headline=p["cta_h"], cta_body=p["cta_b"], howto=p["howto"])
    write_page(p["slug"], html)
print("Batch ZZZZV complete")
