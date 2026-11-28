# -*- coding: utf-8 -*-
"""Batch MW (29 Nov 2026): Converting a private limited company into an LLP in India - eligibility under section 56 and the
Third Schedule of the LLP Act, 2008 (no subsisting security interest, all shareholders become partners), the MCA process (Form 18
with FiLLiP), and the income tax conditions for a tax-neutral conversion under section 47(xiiib) (turnover up to INR 60 lakh and
book assets up to INR 5 crore in each of the three preceding years, same proportion, 50% profit share for 5 years, no payout of
accumulated profits for 3 years), with the section 47A(4) clawback.
Demand: sweep ac290 (29 Nov 2026), all 7 markets: 'company to llp conversion rules' (coverage 0.50). The site has an LLP-to-company
conversion page but nothing on company-to-LLP. Small companies wanting lower compliance and founders winding down need advice.
User steer 26 Nov 2026: more call bookings.
Facts (verified by web search 29 Nov 2026 - Taxmann conversion FAQs, TaxGuru, IndiaFilings, PKC India; LLP Act section 56 and
Third Schedule; Income-tax Act, 1961 sections 47(xiiib) and 47A(4)): a private company may convert if there is no security interest
subsisting or in force on its assets and all its shareholders, and no one else, become partners; the application is Form 18 filed
with Form FiLLiP; pending annual filings should be up to date and charges satisfied first; section 47(xiiib) exempts the transfer of
assets and shares on conversion if all assets and liabilities pass to the LLP, all shareholders become partners with capital and
profit share in the same proportion as their shareholding, they receive no consideration other than profit share and capital
contribution, their aggregate profit share stays at least 50% for 5 years, the company's turnover / gross receipts did not exceed
INR 60 lakh and the book value of total assets did not exceed INR 5 crore in any of the three preceding previous years, and no
amount is paid to any partner out of the company's accumulated profits for 3 years; breach makes the exempt gains taxable in the
LLP's hands under section 47A(4). The same concept continues in the Income-tax Act, 2025 under new section numbers. No fees, no
portal menu paths. advisory_lib.contact() is not used."""
import advisory_lib as A
from advisory_lib import ul, table, call_box, sources
from build_lib import page, write_page

A.UPDATED = "Last updated: 29 November 2026."
SLUG = "convert-private-limited-company-to-llp-india-rules-form-18-section-47-xiiib-tax-free-conditions-60-lakh-5-crore-2026"

C = ("WhatsApp +91 78018 87130 or email info@bharatquantumprospera.com with the company name or CIN, turnover and total assets "
     "for the last three years, the shareholding pattern, any charges or loans secured on company assets, whether annual filings "
     "are up to date, accumulated profits and losses, and why you want to convert. Or book a call directly.")
PAGES = [dict(
    slug=SLUG,
    title="How to Convert a Private Limited Company into an LLP in India (2026): Rules, Eligibility, Form 18 With FiLLiP, and the Section 47(xiiib) Tax-Free Conditions (INR 60 Lakh Turnover, INR 5 Crore Assets)",
    em="lower compliance, if the company fits the tests.",
    kicker="/ Small private companies, founders and family businesses wanting lower compliance &middot; Company to LLP conversion &middot; Updated 2026-11-29",
    lead=("<strong>A private limited company can convert into an LLP under section 56 and the Third Schedule of the LLP Act, 2008 if no security interest is subsisting on its assets and all its shareholders - and no one else - become partners. "
          "The application is made in Form 18 along with the LLP incorporation form (FiLLiP). "
          "The conversion is tax-free under section 47(xiiib) only for small companies: turnover up to INR 60 lakh and book assets up to INR 5 crore in each of the three preceding years, plus conditions on profit share and payouts that run for several years after conversion.</strong>"),
    sections=[
        ("/ Eligibility and the tax-free conditions", "LLP Act, 2008 (section 56, Third Schedule) and Income-tax Act section 47(xiiib).",
         table(["Condition", "What it requires"], [
             ["Security interest", "No charge or other security interest subsisting on company assets when applying"],
             ["Partners", "All shareholders become partners, and no one else"],
             ["Assets and liabilities", "All pass to the LLP on conversion"],
             ["Same proportion", "Partners' capital and profit share in the same proportion as their shareholding"],
             ["No other consideration", "Shareholders receive nothing except their profit share and capital contribution"],
             ["Size test", "Turnover or gross receipts up to INR 60 lakh and book value of total assets up to INR 5 crore in each of the three preceding years"],
             ["Five-year lock", "Former shareholders' aggregate profit share stays at least 50% for 5 years"],
             ["Three-year payout bar", "No payment to any partner out of the company's accumulated profits for 3 years"]])
         + ul("<strong>Clawback:</strong> if a condition is breached later, the gains that were exempt become taxable in the LLP's hands under section 47A(4).",
              "<strong>New Act:</strong> the same conditions continue in the Income-tax Act, 2025 under new section numbers.")),
        ("/ Process and practical points", "Before you file Form 18.",
         ul("<strong>Clean up first:</strong> satisfy charges on company assets, bring annual returns and financial statements up to date, and obtain any creditor and regulator consents needed.",
            "<strong>Board and shareholder approval:</strong> pass resolutions approving the conversion and the draft LLP agreement.",
            "<strong>File Form 18 with FiLLiP:</strong> the LLP name, designated partners and the conversion statement are filed together; on registration the company is treated as dissolved and its assets, liabilities and contracts vest in the LLP.",
            "<strong>After conversion:</strong> file the LLP agreement, update bank accounts, PAN, GST and other registrations, and inform customers and lenders.",
            "<strong>Tax points to check:</strong> carry-forward of losses, unabsorbed depreciation, MAT credit and accumulated profits each need review before conversion, not after.",
            "<strong>Bigger companies:</strong> where the size test fails, conversion can still be done under company law, but capital gains on the transfer need to be worked out first.")
         + call_box("company to LLP conversion", ["Eligibility and size-test review",
                                                    "Section 47(xiiib) tax analysis",
                                                    "Charge satisfaction and pending filings",
                                                    "Form 18 and LLP agreement",
                                                    "Post-conversion registrations"],
                    "CIN, three years' turnover and assets, shareholding, charges, filing status, profits and losses, reason.")
         + sources("Limited Liability Partnership Act, 2008 (section 56 and Third Schedule) and LLP Rules (Form 18); Income-tax Act, 1961 (sections 47(xiiib) and 47A(4)) and the corresponding provisions of the Income-tax Act, 2025; Taxmann and TaxGuru conversion explainers; site LLP-to-company conversion, LLP registration and Pvt Ltd vs LLP pages.")),
    ],
    faqs=[("Can a private limited company be converted into an LLP?", "Yes. Under section 56 and the Third Schedule of the LLP Act, 2008, a private company can convert if no security interest is subsisting on its assets and all its shareholders, and no one else, become partners. The application is filed in Form 18 along with FiLLiP."),
          ("Is conversion of a company into an LLP tax-free?", "Only if the section 47(xiiib) conditions are met: turnover or gross receipts up to INR 60 lakh and book assets up to INR 5 crore in each of the three preceding years, all assets and liabilities pass to the LLP, shareholders become partners in the same proportion, their profit share stays at least 50% for 5 years, and no accumulated profits are paid to partners for 3 years."),
          ("What happens if the conditions are breached after conversion?", "The capital gains that were exempt on conversion become taxable in the LLP's hands in the year of the breach under section 47A(4)."),
          ("Can a company with a bank loan convert into an LLP?", "Not while a security interest such as a charge on its assets is subsisting. The charge must be satisfied, or the lender's position resolved, before Form 18 is filed."),
          ("Why do companies convert into LLPs?", "Mainly to reduce compliance - LLPs have no board meetings or statutory audit below the audit thresholds - and for flexibility in withdrawing profits. The trade-offs include fewer options for raising equity and the conditions that must be watched for several years."),
          ("What should I send to start?", "WhatsApp +91 78018 87130 or email info@bharatquantumprospera.com with the CIN, three years' turnover and assets, shareholding, charges, filing status, profits and losses, and why you want to convert. Or book a call directly.")],
    related=[("convert-llp-to-private-limited-company-india-tax-free-conditions-section-47-xiii-capital-gains-losses-2026.html", "Convert an LLP into a private limited company"),
             ("pvt-ltd-vs-llp.html", "Private limited vs LLP"),
             ("llp-registration-india-2026-process-documents-fillip-designated-partner-nri-foreign-partner.html", "LLP registration in India"),
             ("llp-annual-filing-form-11-form-8-due-date-fees-late-fee-first-year-status-2026.html", "LLP annual filing: Form 11 and Form 8")],
    cta_h="Thinking of converting your company into an LLP?", cta_b=C,
    keywords="company to llp conversion, convert private limited company to llp, company to llp conversion rules, form 18 llp conversion, section 47(xiiib), conversion of company into llp tax free, 60 lakh turnover 5 crore assets, section 47a(4), third schedule llp act",
    desc="Convert a private limited company into an LLP in India: Third Schedule eligibility (no security interest, all shareholders become partners), Form 18 with FiLLiP, and section 47(xiiib) tax-free conditions - INR 60 lakh turnover, INR 5 crore assets, 50% profit share for 5 years, no payout for 3 years.",
    howto={"name": "How to convert a private company into an LLP", "description": "Test, clean up, approve, file, update.", "steps": [
        {"name": "Test eligibility", "text": "No subsisting charge, all shareholders as partners, and the section 47(xiiib) size test."},
        {"name": "Clean up", "text": "Satisfy charges and bring annual filings up to date."},
        {"name": "Approve", "text": "Board and shareholder resolutions and the draft LLP agreement."},
        {"name": "File and update", "text": "Form 18 with FiLLiP, then the LLP agreement and all registrations."}]})]

for p in PAGES:
    html = page(slug=p["slug"], title=p["title"], description=p["desc"], keywords=p["keywords"], hero_kicker=p["kicker"],
                hero_title_html=f'{p["title"]}, <em>{p["em"]}</em>', hero_lead=p["lead"], sections=p["sections"], faqs=p["faqs"],
                related=[(h, "Related", t) for h, t in p["related"]], cta_headline=p["cta_h"], cta_body=p["cta_b"], howto=p["howto"])
    write_page(p["slug"], html)
print("Batch MW complete")
