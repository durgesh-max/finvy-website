# -*- coding: utf-8 -*-
"""Batch ZW (6 Dec 2026): US bookkeeping, accounting and tax compliance for US companies owned by Indian and foreign founders - user priority
(6 Dec 2026: US taxation, US accounting / bookkeeping, US incorporation); site had US incorporation, Form 5472, Form 1120 explainer and
outsourcing-for-CPA pages, but no service guide on keeping books and staying compliant for a founder-owned US entity.
Verified (2+ sources): a foreign-owned US single-member LLC (disregarded entity) must file Form 5472 with a pro forma Form 1120 for each year with
reportable transactions with its foreign owner, even with no taxable income, and failure to file or a substantially incomplete form carries a
USD 25,000 penalty (IRS Form 5472 instructions; Loeb; RSM; CPA Practice Advisor); Form 1120 is due by the 15th day of the fourth month after
year-end with a six-month extension on Form 7004, federal corporate rate 21% (IRS; site Form 1120 page); Delaware corporations file the annual
report and franchise tax by 1 March and Delaware LLCs pay annual tax by 1 June (Delaware Division of Corporations; site franchise tax page) - no
amounts stated; foreign contractors give Form W-8BEN and do not get Form 1099 (site W-8BEN / contractor page). India-side ODI, FBAR, Schedule FA
linked to site pages. No fees."""
import advisory_lib as A
from advisory_lib import ul, table, call_box, sources
from build_lib import page, write_page

A.UPDATED = "Last updated: 6 December 2026."
SLUG = "us-bookkeeping-accounting-tax-compliance-for-indian-founders-2026-us-llc-c-corp-form-1120-5472-delaware-franchise-tax-quickbooks-month-end"

P = {
    "f5472": "file-form-5472-foreign-owned-us-llc.html",
    "f1120": "what-is-form-1120.html",
    "de": "delaware-franchise-tax-calculator.html",
    "w8": "us-company-paying-indian-contractor-w-8ben-no-1099-gst-lut-pe-risk-2026.html",
    "odi": "best-ca-fema-odi-us-subsidiary-india.html",
    "fbar": "file-fbar-from-india-indian-founder.html",
    "inc": "us-company-registration-from-india-2026.html",
    "pay": "how-to-pay-us-taxes-from-india.html",
}
def L(k, t):
    return f'<a href="{P[k]}">{t}</a>'

C = ("WhatsApp +91 78018 87130 or email info@bharatquantumprospera.com with your US entity type (LLC or C-corp), state, formation date, bank and "
     "payment accounts, who the owners are and where they live, and which past returns were filed. Or book a call directly.")
PAGES = [dict(
    slug=SLUG,
    title="US Bookkeeping, Accounting and Tax Compliance for Indian Founders (2026): US LLC and C-Corp Books, Form 1120 and Form 5472, Delaware Franchise Tax, and the India-Side Filings",
    em="clean monthly books are what make the US filings - and the Indian ones - cheap and safe.",
    kicker="/ Indian and foreign founders with a Delaware or Wyoming LLC or C-corp, SaaS, D2C and agency owners &middot; US accounting and tax &middot; Updated 2026-12-06",
    lead=("<strong>Once you own a US company, you need books that a US return can be built from, every year, whether or not the company made money. "
          "A foreign-owned single-member US LLC must file Form 5472 with a pro forma Form 1120 for each year it has reportable transactions with its owner - even with no taxable income - and missing it carries a USD 25,000 penalty. "
          "A C-corporation files Form 1120 by the 15th day of the fourth month after year-end (with a six-month extension on Form 7004) and pays federal tax at 21%. "
          "Delaware adds its annual report and franchise tax (1 March for corporations, 1 June for LLCs), and if you live in India, the same company triggers ODI reporting, FBAR and Schedule FA at home. "
          "CA Durgesh Chavda's team keeps US books month by month and coordinates the US and Indian filings from one set of numbers.</strong>"),
    sections=[
        ("/ What a founder-owned US company must file", "As commonly applied.",
         table(["Entity / item", "Filing", "Timing"], [
             ["Foreign-owned single-member LLC", "Form 5472 with pro forma Form 1120", "Each year with reportable transactions; USD 25,000 penalty if missed"],
             ["C-corporation", "Form 1120 (21% federal rate)", "15th day of the 4th month after year-end; Form 7004 extends six months"],
             ["Delaware corporation", "Annual report and franchise tax", "By 1 March"],
             ["Delaware LLC", "Annual tax", "By 1 June"],
             ["US contractors", "Form 1099-NEC", "Annually"],
             ["Foreign (Indian) contractors", "Form W-8BEN collected - no 1099", "Before payment"],
             ["Indian-resident owners", "ODI reporting, FBAR, Schedule FA", "As each rule requires"]])
         + ul("<strong>Form 5472 step by step:</strong> see " + L("f5472", "filing Form 5472 for a foreign-owned US LLC") + ".",
              "<strong>C-corp return basics:</strong> see " + L("f1120", "what is Form 1120") + ".",
              "<strong>Delaware franchise tax:</strong> see the " + L("de", "Delaware franchise tax calculator") + ".")),
        ("/ Monthly bookkeeping that holds up", "What we keep in order.",
         ul("<strong>Bank and card reconciliation:</strong> every US bank, Stripe, PayPal and card account matched monthly.",
            "<strong>Owner transactions:</strong> capital put in, loans and drawings recorded cleanly - these drive Form 5472 reporting.",
            "<strong>Revenue and expenses:</strong> categorised in QuickBooks Online or Xero, with receipts attached.",
            "<strong>Contractors:</strong> W-8BEN for Indian contractors, 1099 for US contractors - see " + L("w8", "paying Indian contractors from a US company") + ".",
            "<strong>Year-end:</strong> trial balance, financial statements and tax-ready workpapers for the US return.",
            "<strong>India side:</strong> " + L("odi", "ODI and FEMA reporting") + ", " + L("fbar", "FBAR from India") + " and " + L("pay", "paying US taxes from India") + ".")
         + call_box("US books and tax for founders", ["Monthly US bookkeeping (QuickBooks / Xero)",
                                                     "Form 5472 and pro forma 1120",
                                                     "Form 1120 for C-corps",
                                                     "Delaware annual report and franchise tax",
                                                     "ODI, FBAR and Schedule FA in India"],
                    "Entity, state, accounts, owners, past filings.")
         + sources("IRS - Instructions for Form 5472 and Form 1120, Form 7004; Treasury Regulations on foreign-owned disregarded entities (Loeb, RSM, CPA Practice Advisor commentary); Delaware Division of Corporations annual report and tax deadlines; site guides on Form 5472, W-8BEN, ODI and FBAR.")),
    ],
    faqs=[("Does a US LLC owned by an Indian founder need to file a tax return?", "Yes. A foreign-owned single-member LLC must file Form 5472 with a pro forma Form 1120 for each year with reportable transactions, even with no income; the penalty for missing it is USD 25,000."),
          ("When is Form 1120 due for a C-corp?", "By the 15th day of the fourth month after the year-end - 15 April for a calendar year - with a six-month extension available on Form 7004."),
          ("What are the Delaware deadlines?", "Delaware corporations file the annual report and franchise tax by 1 March; Delaware LLCs pay annual tax by 1 June."),
          ("Do I need US bookkeeping if the company has little activity?", "Yes. Even low-activity companies need records of owner funding, payments and bank activity to file Form 5472 or Form 1120 correctly."),
          ("Can an Indian CA firm keep my US company books?", "Yes - CA Durgesh Chavda's team keeps US books in QuickBooks Online or Xero and coordinates the US filings and Indian ODI, FBAR and Schedule FA."),
          ("What should I send to start?", "WhatsApp +91 78018 87130 or email info@bharatquantumprospera.com with entity, state and owner details. Or book a call directly.")],
    related=[(P["f5472"], "File Form 5472 for a foreign-owned US LLC"),
             (P["inc"], "US company registration from India"),
             (P["de"], "Delaware franchise tax calculator"),
             (P["odi"], "ODI for a US subsidiary")],
    cta_h="Need your US books and filings handled?", cta_b=C,
    keywords="us bookkeeping for indian founders, us accounting services for foreign owned llc, us llc tax return indian owner, form 5472 and pro forma 1120, form 1120 due date c corp, delaware franchise tax annual report deadline, quickbooks bookkeeping us company india, us company accounting from india, us tax compliance for non resident founders, us bookkeeping and tax india ca",
    desc="US bookkeeping and tax compliance for Indian founders (2026): foreign-owned LLCs file Form 5472 with pro forma 1120 (USD 25,000 penalty if missed); C-corps file Form 1120 by the 15th day of the 4th month; Delaware 1 March / 1 June; ODI, FBAR and Schedule FA in India.",
    howto={"name": "How to keep a founder-owned US company compliant", "description": "Books, owner records, returns, India side.", "steps": [
        {"name": "Books", "text": "Reconcile US bank, card and payment accounts every month in QuickBooks or Xero."},
        {"name": "Owner records", "text": "Record capital, loans and drawings between the owner and the company."},
        {"name": "Returns", "text": "File Form 5472 with pro forma 1120 or Form 1120, plus Delaware annual filings."},
        {"name": "India side", "text": "Complete ODI reporting, FBAR and Schedule FA for Indian-resident owners."}]})]

for p in PAGES:
    html = page(slug=p["slug"], title=p["title"], description=p["desc"], keywords=p["keywords"], hero_kicker=p["kicker"],
                hero_title_html=f'{p["title"]}, <em>{p["em"]}</em>', hero_lead=p["lead"], sections=p["sections"], faqs=p["faqs"],
                related=[(h, "Related", t) for h, t in p["related"]], cta_headline=p["cta_h"], cta_body=p["cta_b"], howto=p["howto"])
    write_page(p["slug"], html)
print("Batch ZW complete")
