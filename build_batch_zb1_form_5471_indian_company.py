# -*- coding: utf-8 -*-
"""Batch ZB1 (8 Dec 2026): Form 5471 for an Indian company - who files (US citizens / green card holders owning an Indian private
limited company; US C-corp parents of Indian subsidiaries after a flip), filer categories 3 / 4 / 5, annual filing even if dormant,
penalties (USD 10,000 per form per year, continuation USD 10,000 per 30 days after 90 days from IRS notice, up to USD 50,000), the open
statute of limitations on the whole return (IRC 6501(c)(8)) vs the 3-year penalty statute, entity classification (Indian public limited
company per se; private limited default corporation, Form 8832), 2026 NCTI (post-OBBBA successor to GILTI) and Subpart F, and fixes.
Priority sweep ac419 (8 Dec) found 'form 5471 penalty statute of limitations' (0.40) in all 7 markets; the site has no Form 5471 page
(Glob 5471 returned nothing; 'Form 5471' appears only in passing on two pages). User priority: US taxation, startup advisory.
Sourced: IRS Instructions for Form 5471 (Rev. 12-2025; categories; annual filing); IRS IRM 20.1.9 International Penalties and IRS
international practice units (6038(b): USD 10,000 initial, USD 10,000 per 30-day period starting 90 days after notice, continuation capped
at USD 50,000; penalty statute 3 years after a substantially complete Form 5471; 6501(c)(8) keeps the related return open until the
information is furnished); The Tax Adviser (2021) on penalty relief; taxesforexpats / Treelife / SDO CPA on categories and NCTI from 2026.
No fees."""
import advisory_lib as A
from advisory_lib import ul, table, call_box, sources
from build_lib import page, write_page

A.UPDATED = "Last updated: 8 December 2026."
SLUG = "form-5471-for-indian-company-2026-us-citizen-green-card-owner-of-private-limited-us-parent-indian-subsidiary-categories-penalty-10000-statute-of-limitations-6501c8"

P = {
    "flip": "how-to-flip-indian-company-to-us.html",
    "tri": "triangular-structure-indian-founders-us-parent-indian-subsidiary-odi-schedule-iii-2026.html",
    "tp": "delaware-c-corp-indian-engineering-center-transfer-pricing-ca.html",
    "uscit": "us-citizen-living-in-india-taxes-2026-file-in-both-countries-feie-132900-foreign-tax-credit-fbar-fatca-pfic-schedule-fa-rnor.html",
    "sfcp": "streamlined-filing-compliance-procedures-2026-sfop-vs-sdop-us-citizens-green-card-holders-in-india-missed-fbar-form-14653-14654-330-days-delinquent-fbar-procedures-ended.html",
    "f5472": "file-form-5472-foreign-owned-us-llc.html",
    "f1116": "form-1116-foreign-tax-credit-for-indian-taxes-2026-who-must-file-300-600-election-passive-vs-general-india-april-march-year-mismatch-accrual-carryover-us-citizens-green-card.html",
    "nri": "can-nri-start-business-in-india-sole-proprietorship-partnership-opc-llp-company-2026.html",
}
def L(k, t):
    return f'<a href="{P[k]}">{t}</a>'

C = ("WhatsApp +91 78018 87130 or email info@bharatquantumprospera.com with the shareholding of the Indian company (who holds what, and "
     "their US status), its audited financials, and the US returns filed so far. Or book a call directly.")
PAGES = [dict(
    slug=SLUG,
    title="Form 5471 for an Indian Company (2026): US Owners of a Private Limited, US Parents of Indian Subsidiaries, Penalties and the Open Statute",
    em="every year, for every Indian company the US owner controls - even a dormant one.",
    kicker="/ US citizens and green card holders with Indian companies, Delaware parents of Indian subsidiaries &middot; US taxation &middot; Updated 2026-12-08",
    lead=("<strong>Form 5471 is the IRS information return a US person files for a foreign corporation they own or control - including an Indian private limited company owned by a US citizen or green card holder, and an Indian subsidiary owned by a Delaware C-corporation after a flip. "
          "A US person who controls the Indian company (more than 50% of vote or value) is a Category 4 filer, and a 10% US shareholder of a controlled foreign corporation is Category 5; both file every year with the income tax return, even if the company is dormant, and Category 3 covers certain acquisitions and dispositions of 10% stakes. "
          "The penalty for a late, missing or substantially incomplete form is USD 10,000 per form per year, plus USD 10,000 for each 30-day period that the failure continues starting 90 days after IRS notice, up to a further USD 50,000. "
          "Under IRC 6501(c)(8), the statute of limitations on the whole related US return stays open until the required information is furnished. From 2026, net CFC tested income (the successor to GILTI) and Subpart F can create US tax on the Indian company's profits even without dividends. "
          "CA Durgesh Chavda's team prepares Form 5471 from the Indian company's audited accounts, maps Ind AS or Indian GAAP figures to the US schedules, and keeps FEMA, Indian tax and US filings consistent.</strong>"),
    sections=[
        ("/ Who files for an Indian company, and what is at stake", "Categories, timing, penalties and the statute.",
         table(["Point", "Rule", "Indian example"], [
             ["Category 4", "US person controlling the foreign corporation (more than 50% of vote or value)", "US citizen founder holding 60% of an Indian private limited"],
             ["Category 5", "10% or more US shareholder of a controlled foreign corporation", "Delaware parent owning 99.99% of an Indian subsidiary after a flip"],
             ["Category 3", "Certain acquisitions or dispositions of 10% stakes, or becoming a US person while holding one", "Green card holder buying 15% of a family company"],
             ["When", "Attached to the US income tax return, by its due date including extensions", "Form 1040 for individuals, Form 1120 for a US parent"],
             ["Penalty", "USD 10,000 per form per year; USD 10,000 per 30 days after 90 days from IRS notice, continuation capped at USD 50,000", "Applies per company, per year"],
             ["Statute", "IRC 6501(c)(8): the related return stays open until the information is furnished", "An old year can be reopened if Form 5471 was never filed"]])
         + ul("<strong>Entity classification:</strong> an Indian public limited company is a per se corporation for US tax; a private limited company is a corporation by default, and a single US owner can in some cases elect different treatment on Form 8832, which changes the reporting form.",
              "<strong>Dormant still files:</strong> Category 4 and 5 filers file every year for each company, even with no activity.",
              "<strong>Penalty statute:</strong> the IRS practice unit says the statute for assessing the Form 5471 penalty itself ends 3 years after a substantially complete form is filed - separate from the open return statute.")),
        ("/ US tax on Indian profits, flips and fixing missed years", "The schedules behind the form.",
         ul("<strong>NCTI and Subpart F:</strong> from 2026, US shareholders of a controlled foreign corporation can have net CFC tested income (the successor to GILTI) or Subpart F inclusions on the Indian company's profits; Indian corporate tax paid may support a foreign tax credit - see " + L("f1116", "Form 1116 foreign tax credit") + ".",
            "<strong>After a flip:</strong> the Delaware parent files Form 5471 for the Indian subsidiary every year, alongside transfer pricing for cross-border services - see " + L("flip", "how to flip an Indian company to the US") + ", " + L("tri", "US parent with Indian subsidiary structures") + " and " + L("tp", "transfer pricing for an Indian engineering centre") + ".",
            "<strong>US citizens and green card holders in India</strong> who run Indian companies: see " + L("uscit", "US citizen living in India taxes") + " and " + L("nri", "can an NRI start a business in India") + ".",
            "<strong>Missed years:</strong> non-willful individuals may bring returns and Form 5471 current through " + L("sfcp", "Streamlined procedures") + "; otherwise late forms are filed with a reasonable-cause statement. Penalty relief is not automatic.",
            "<strong>The reverse case:</strong> a foreign-owned US company files Form 5472, not 5471 - see " + L("f5472", "Form 5472 for foreign-owned US LLCs") + ".")
         + call_box("Form 5471 for an Indian company", ["Which category applies to each owner", "Mapping Indian audited accounts to Form 5471 schedules", "NCTI / Subpart F and foreign tax credit", "Missed years and reasonable cause", "Flip structures and transfer pricing"],
                    "Shareholding pattern, audited financials of the Indian company, US returns filed so far.")
         + sources("IRS Instructions for Form 5471 (Rev. 12-2025) - filer categories, annual filing with the income tax return; IRS IRM 20.1.9 International Penalties and IRS international practice units on IRC 6038(b) (USD 10,000 per form per year, USD 10,000 per 30-day period starting 90 days after notice, continuation capped at USD 50,000; penalty statute 3 years after a substantially complete Form 5471) and IRC 6501(c)(8) (related return open until information furnished); The Tax Adviser (2021) on penalty relief for Forms 5471, 5472 and 8865; taxesforexpats, Treelife and SDO CPA guides on categories for Indian companies and net CFC tested income from 2026; Treas. Reg. 301.7701-2(b)(8) per se list (India - public limited company).")),
    ],
    faqs=[
        ("Do I need to file Form 5471 for my Indian private limited company?", "If you are a US citizen, green card holder or US resident and you control the company (more than 50% of vote or value) or are a 10% shareholder of a controlled foreign corporation, you generally file Form 5471 every year with your US return."),
        ("Does a Delaware parent file Form 5471 for its Indian subsidiary?", "Yes. A US C-corporation that owns an Indian subsidiary after a flip is a US shareholder of a controlled foreign corporation and files Form 5471 with its Form 1120 each year."),
        ("What is the penalty for not filing Form 5471?", "USD 10,000 per form per year, plus USD 10,000 for each 30-day period the failure continues starting 90 days after IRS notice, with the continuation penalty capped at USD 50,000."),
        ("What is the statute of limitations if Form 5471 was not filed?", "Under IRC 6501(c)(8), the statute of limitations on the related US return stays open until the required information is furnished. The statute for the Form 5471 penalty itself runs 3 years from filing a substantially complete form."),
        ("Is there US tax on my Indian company's profits?", "Possibly. From 2026, net CFC tested income (successor to GILTI) and Subpart F rules can tax US shareholders on a controlled foreign corporation's income even without dividends, with possible credit for Indian tax."),
        ("How do I start?", C),
    ],
    related=[(P["flip"], "Flip an Indian company to the US"), (P["uscit"], "US citizen living in India taxes"), (P["sfcp"], "Streamlined procedures"), (P["f5472"], "Form 5472 for foreign-owned US LLCs")],
    cta_h="File Form 5471 before the penalty letter",
    cta_b="CA Durgesh Chavda's team prepares Form 5471 from Indian audited accounts and aligns US, Indian and FEMA reporting.",
    keywords="form 5471, form 5471 indian company, form 5471 penalty, form 5471 statute of limitations, 6501(c)(8), us citizen owns indian private limited company, delaware parent indian subsidiary form 5471, category 4 category 5 filer, ncti gilti india, ca durgesh chavda",
    desc="Form 5471 for an Indian company 2026: who files (US owners of a private limited, Delaware parents of Indian subsidiaries), categories 3-5, the USD 10,000 penalty, the open statute under IRC 6501(c)(8), NCTI and fixing missed years.",
    howto={"name": "How to file Form 5471 for an Indian company", "description": "Classify, gather, prepare, file.", "steps": [
        {"name": "Classify", "text": "Confirm the Indian entity's US classification and each US owner's filer category (3, 4 or 5)."},
        {"name": "Gather", "text": "Collect the shareholding, audited financial statements, related-party transactions and Indian tax paid."},
        {"name": "Prepare", "text": "Convert the accounts to US dollars, complete the required schedules and compute any NCTI or Subpart F inclusion."},
        {"name": "File", "text": "Attach Form 5471 to the US return by its due date, and bring any missed years current with a reasonable-cause or Streamlined approach."}]},
)]

for p in PAGES:
    html = page(slug=p["slug"], title=p["title"], description=p["desc"], keywords=p["keywords"], hero_kicker=p["kicker"],
                hero_title_html=f'{p["title"]}, <em>{p["em"]}</em>', hero_lead=p["lead"], sections=p["sections"], faqs=p["faqs"],
                related=[(h, "Related", t) for h, t in p["related"]], cta_headline=p["cta_h"], cta_body=p["cta_b"], howto=p["howto"])
    write_page(p["slug"], html)
print("Batch ZB1 complete")
