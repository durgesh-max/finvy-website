# -*- coding: utf-8 -*-
"""Batch ZZZP (7 Dec 2026): IRS notices for Indian-owned US companies and NRIs - CP14, CP501 / CP503 / CP504, CP161, CP2100 / CP2100A and B
notices, CP575 - what they mean and how to respond from India - priority sweep ac399 (7 Dec) found 42 gaps across 'irs cp14 notice', 'irs notice
cp504 meaning / scam / payment', 'irs notice cp161 response / phone / address', 'irs notice cp2100 / cp2100a', 'backup withholding b notice',
'irs notice cp575b' in all 7 markets (coverage 0.25-0.50); site has no IRS notice guide (user priority: US taxation).
Verified / sourced: CP14 explains the balance owed and how to pay; respond by paying or arranging a plan, or call if you disagree (IRS 'Understanding
your CP14 notice'; TaxAct); the IRS sends a series of collection notices (CP501, CP503, CP504) until the liability is resolved, and ignoring them can
lead to a Notice of Federal Tax Lien and levy (Taxpayer Advocate Service, July 2025); CP2100 / CP2100A tell payers of information returns with
missing or incorrect TINs - CP2100A when fewer than 50 returns have errors; payers send B notices to payees and must begin backup withholding (24%)
if no corrected W-9 arrives, with timing set out by the IRS (IRS backup withholding B program; IRS CP2100 page; KPMG) - deadline wording differs
between sources, so 'within the time on the IRS notice'; CP575 is the EIN assignment notice (site Letter 147C page). CP161 described generally as a
business balance-due notice - read the reason stated on it (practitioner source groups it with penalty notices) - not over-specified. Scam caution:
verify notices against IRS.gov or your IRS online account - stated generally. No fees."""
import advisory_lib as A
from advisory_lib import ul, table, call_box, sources
from build_lib import page, write_page

A.UPDATED = "Last updated: 7 December 2026."
SLUG = "irs-notices-for-indian-owned-us-companies-and-nris-2026-cp14-cp504-cp161-cp2100-cp2100a-b-notice-cp575-what-they-mean-how-to-respond-from-india"

P = {
    "abate": "form-5472-penalty-abatement-reasonable-cause-form-843-foreign-owned-us-llc-2026.html",
    "l147c": "irs-letter-147c-lost-cp-575-how-to-get-ein-verification-letter-from-india-2026-phone-fax-business-tax-account-us-llc-corporation.html",
    "pay": "how-to-pay-us-taxes-from-india.html",
    "f1042": "form-1042-vs-1042-s-difference-for-us-companies-paying-indian-shareholders-parents-licensors-2026-due-march-15-extensions-e-filing-w-8ben-treaty.html",
    "w8": "what-is-form-w-8ben.html",
    "books": "us-bookkeeping-accounting-tax-compliance-for-indian-founders-2026-us-llc-c-corp-form-1120-5472-delaware-franchise-tax-quickbooks-month-end.html",
    "f7004": "irs-form-7004-extension-for-indian-owned-us-llc-and-c-corporation-2026-6-months-form-1120-5472-foreign-owned-de-fax-mail-does-not-extend-payment.html",
}
def L(k, t):
    return f'<a href="{P[k]}">{t}</a>'

C = ("WhatsApp +91 78018 87130 or email info@bharatquantumprospera.com with a scan of the IRS notice (both sides), the entity name and EIN, the tax "
     "year it refers to, and any payments or filings already made. Or book a call directly - do it before the response date on the notice.")
PAGES = [dict(
    slug=SLUG,
    title="IRS Notices for Indian-Owned US Companies and NRIs (2026): CP14, CP504, CP161, CP2100 / CP2100A and B Notices, CP575 - What Each Means and How to Respond from India",
    em="every IRS notice has a reason, an amount or action, and a response date - read all three before doing anything.",
    kicker="/ Indian founders of US LLCs and C corporations, NRIs with US filings, finance teams paying US contractors &middot; US tax &middot; Updated 2026-12-07",
    lead=("<strong>IRS notices arrive by post at the address the IRS has on file - for many Indian-owned US companies, the registered agent or a US mail address - so they are often seen late. Each notice states its number, the tax year, the reason, any amount and a response date. "
          "A CP14 is a balance-due notice: pay by the due date, arrange a payment plan, or call the number on the notice if you disagree. If a balance stays unpaid, the IRS sends further collection notices (CP501, CP503, CP504), and ignoring them can lead to a federal tax lien and a levy. A CP161 is a business balance-due notice - read the reason it gives, as it can relate to tax or penalties. "
          "A CP2100 or CP2100A tells a payer that information returns had missing or incorrect taxpayer numbers (CP2100A where fewer than 50 returns have errors); the payer must send 'B' notices to the payees and start backup withholding at 24% if a corrected W-9 does not arrive in time. A CP575 is simply the notice assigning an EIN. "
          "Verify any notice against IRS.gov or your IRS online account before paying. CA Durgesh Chavda's team reads notices, replies on time and fixes the underlying filings.</strong>"),
    sections=[
        ("/ Common notices at a glance", "As described by the IRS, the Taxpayer Advocate Service and practitioner guides.",
         table(["Notice", "What it means", "What to do"], [
             ["CP14", "Balance due", "Pay, set up a payment plan, or call if you disagree"],
             ["CP501 / CP503 / CP504", "Follow-up collection notices", "Act now - unresolved balances can lead to lien and levy"],
             ["CP161", "Business balance due (tax or penalties)", "Check the reason stated; pay, or respond if wrong"],
             ["CP2100 / CP2100A", "Payer filed returns with missing or wrong TINs", "Send B notices; backup withholding (24%) if no corrected W-9"],
             ["CP575", "EIN assigned", "Keep it safe; if lost, request Letter 147C"]])
         + ul("<strong>Lost EIN notice:</strong> see " + L("l147c", "IRS Letter 147C") + ".",
              "<strong>Paying from India:</strong> see " + L("pay", "how to pay US taxes from India") + ".",
              "<strong>Penalty notices for Form 5472:</strong> see " + L("abate", "Form 5472 penalty abatement") + ".")),
        ("/ Responding from India", "Practical points.",
         ul("<strong>Check it is real:</strong> compare the notice with your IRS online account or call the IRS on the number listed on IRS.gov - not a number from an email or text.",
            "<strong>Diary the response date:</strong> post to India adds days; reply by fax or online where the notice allows.",
            "<strong>Fix the cause:</strong> a balance notice often traces back to a late return, a missed payment or a missing form - see " + L("books", "US bookkeeping and tax compliance") + " and " + L("f7004", "Form 7004 extension") + ".",
            "<strong>Payers and contractors:</strong> collect W-9s from US payees and W-8BEN / W-8BEN-E from foreign payees - see " + L("w8", "Form W-8BEN") + " and " + L("f1042", "Form 1042 vs 1042-S") + ".",
            "<strong>Keep the trail:</strong> copies of the notice, your reply, proof of payment or fax confirmation.")
         + call_box("IRS notice response", ["Notice review and authenticity check",
                                             "Reply letters and payment arrangements",
                                             "Penalty abatement requests",
                                             "B notices and backup withholding set-up",
                                             "Fixing the underlying returns"],
                    "Notice scan, entity, EIN, tax year.")
         + sources("IRS - Understanding your CP14 notice; IRS - Understanding your CP2100 or CP2100A notice and the backup withholding B program; Taxpayer Advocate Service - responding to IRS collection notices (July 2025); KPMG backup withholding notice summary; TaxAct notice guides; site guides on Letter 147C and Form 5472 penalty abatement.")),
    ],
    faqs=[("What is an IRS CP14 notice?", "A balance-due notice explaining how much is owed and how to pay; pay by the due date, set up a payment plan, or call the number on the notice if you disagree."),
          ("What does an IRS CP504 notice mean?", "It is one of the later collection notices in the CP501, CP503 and CP504 series; leaving the balance unresolved can lead to a federal tax lien and a levy."),
          ("What is a CP161 notice?", "A balance-due notice on a business account - read the reason stated on it, which can relate to tax or penalties, and pay or respond if it is wrong."),
          ("What is a CP2100 or CP2100A notice?", "A notice to a payer that information returns had missing or incorrect taxpayer numbers; the payer sends B notices to payees and starts 24% backup withholding if no corrected W-9 arrives in time."),
          ("How do I know an IRS notice is genuine?", "Compare it with your IRS online account or call the IRS on a number listed on IRS.gov - never on a number from an email or text message."),
          ("What should I send to start?", "WhatsApp +91 78018 87130 or email info@bharatquantumprospera.com with a scan of the notice and your entity details. Or book a call directly.")],
    related=[(P["abate"], "Form 5472 penalty abatement"),
             (P["l147c"], "IRS Letter 147C"),
             (P["pay"], "How to pay US taxes from India"),
             (P["books"], "US bookkeeping and tax compliance")],
    cta_h="Received an IRS notice?", cta_b=C,
    keywords="irs cp14 notice, irs notice cp504 meaning, irs cp504 notice, irs notice cp161 response, irs notice cp161, irs notice cp2100, irs notice cp2100a, backup withholding b notice, irs notice cp575b, irs notice for foreign owned llc",
    desc="IRS notices for Indian-owned US companies and NRIs (2026): CP14 balance due, CP501/503/504 collection series and lien/levy risk, CP161 business balance due, CP2100/CP2100A and B notices with 24% backup withholding, CP575 EIN - what each means and how to respond from India.",
    howto={"name": "How to respond to an IRS notice from India", "description": "Verify, read, respond, fix.", "steps": [
        {"name": "Verify", "text": "Check the notice against your IRS online account or an IRS.gov phone number."},
        {"name": "Read", "text": "Note the notice number, tax year, reason, amount and response date."},
        {"name": "Respond", "text": "Pay, arrange a plan, or reply with evidence before the response date."},
        {"name": "Fix", "text": "Correct the underlying return, payment or form so the issue does not repeat."}]})]

for p in PAGES:
    html = page(slug=p["slug"], title=p["title"], description=p["desc"], keywords=p["keywords"], hero_kicker=p["kicker"],
                hero_title_html=f'{p["title"]}, <em>{p["em"]}</em>', hero_lead=p["lead"], sections=p["sections"], faqs=p["faqs"],
                related=[(h, "Related", t) for h, t in p["related"]], cta_headline=p["cta_h"], cta_body=p["cta_b"], howto=p["howto"])
    write_page(p["slug"], html)
print("Batch ZZZP complete")
