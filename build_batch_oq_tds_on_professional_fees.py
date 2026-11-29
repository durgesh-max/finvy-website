# -*- coding: utf-8 -*-
"""Batch OQ (29 Nov 2026): TDS on professional fees in India (2026) - old section 194J, now in the section 393 table of the
Income-tax Act, 2025 from 1 April 2026: 10% on fees for professional services, 2% on fees for technical services, call centre
payments and certain royalties; annual threshold 50,000 per category from FY 2025-26 (30,000 for FY 2024-25 and earlier);
director fees with no threshold; 20% where no PAN; individuals and HUFs not liable to tax audit generally outside 194J but covered
by the old section 194M (2% from 1 October 2024) above its limit; GST shown separately excluded from the TDS base; deposit and
quarterly return timelines; interest and late filing fee; lower deduction certificates.
Demand: sweep ac308 (29 Nov 2026), all 7 markets: 'tds on professional fees limit for fy 2025-26' (coverage 0.57), 'tds on
professional fees limit' (0.50), 'tds on professional fees limit for fy 2024-25' (0.43), 'tds on professional fees section'
(0.50). The site's TDS rate chart covers 194J in a table only. Businesses paying consultants and professionals receiving fees need
advice. User steer 26 Nov 2026.
Facts (site TDS rate chart FY 2026-27 page, already verified: old 194J threshold 50,000 in the year per category, 194JA 2% /
194JB 10%, director fees no threshold, no-PAN 20%, section 393 from 1 April 2026; standard rules stated generally: threshold 30,000
before 1 April 2025 (Budget 2025 raised it), 194M rate 2% from 1 October 2024, CBDT Circular 23/2017 on GST excluded from TDS base,
deposit by the 7th of the next month (30 April for March), quarterly returns, interest for late deduction / deposit, late filing
fee under the old section 234E). No new section sub-numbers invented. No prices or fees, no portal menu paths.
advisory_lib.contact() is not used."""
import advisory_lib as A
from advisory_lib import ul, table, call_box, sources
from build_lib import page, write_page

A.UPDATED = "Last updated: 29 November 2026."
SLUG = "tds-on-professional-fees-india-194j-section-393-limit-50000-fy-2025-26-10-percent-technical-2-percent-director-fees-gst-2026"

C = ("WhatsApp +91 78018 87130 or email info@bharatquantumprospera.com with whether you pay or receive professional fees, the "
     "nature of the services (professional, technical, royalty, director), the payer's status (company, firm, individual), "
     "amounts paid in the year, whether GST is charged separately, and any TDS notices or defaults. Or book a call directly.")
PAGES = [dict(
    slug=SLUG,
    title="TDS on Professional Fees in India (2026): Old Section 194J Now in Section 393, Limit of 50,000 From FY 2025-26, 10% and 2% Rates, Director Fees and GST",
    em="10% above the limit - but check whether it is technical, professional or a director's fee.",
    kicker="/ Businesses paying consultants, professionals receiving fees, and directors &middot; TDS &middot; Updated 2026-11-29",
    lead=("<strong>TDS on professional fees (old section 194J) is 10% for professional services and 2% for technical services, call centre payments and certain royalties. "
          "From FY 2025-26 the annual threshold is 50,000 for each category (30,000 earlier), director fees have no threshold, and the rate is 20% if the payee has no PAN. "
          "From 1 April 2026 these payments continue in the section 393 table of the Income-tax Act, 2025, with the same rates and thresholds. GST shown separately on the invoice is excluded from the TDS base.</strong>"),
    sections=[
        ("/ Rates and limits", "By type of payment.",
         table(["Payment", "TDS position"], [
             ["Fees for professional services (old 194JB)", "10% above 50,000 in the year"],
             ["Fees for technical services, call centres, certain royalties (old 194JA)", "2% above 50,000 in the year"],
             ["Director fees, commission or sitting fees (not salary)", "10% - no threshold"],
             ["Payee without PAN", "20%"],
             ["Threshold for FY 2024-25 and earlier", "30,000 per category"],
             ["From 1 April 2026", "Same rates in the section 393 table of the Income-tax Act, 2025"]])
         + ul("<strong>Separate limits:</strong> the 50,000 limit applies to each category separately - professional fees and technical fees are counted apart.",
              "<strong>GST:</strong> where GST is shown separately on the invoice, TDS applies to the fee excluding GST.")),
        ("/ Who deducts and compliance", "Payers, individuals and deadlines.",
         ul("<strong>Who must deduct:</strong> companies, firms, LLPs and individuals or HUFs liable to tax audit deduct under this provision when paying above the limit.",
            "<strong>Individuals and HUFs not under audit:</strong> they are generally outside this provision but must deduct under the old section 194M (2% from 1 October 2024) when payments to a resident for professional services cross its annual limit.",
            "<strong>Deposit and returns:</strong> deposit TDS by the 7th of the following month (30 April for March deductions) and file quarterly TDS returns; issue certificates to payees.",
            "<strong>Defaults:</strong> late deduction or deposit attracts interest, late returns attract a late filing fee, and expenses may be disallowed until TDS is paid.",
            "<strong>Lower deduction:</strong> professionals with low tax liability can apply for a lower or nil deduction certificate and give it to payers.",
            "<strong>Payees:</strong> check that TDS appears in your tax credit statement, and claim it in your return; mismatches lead to notices.")
         + call_box("TDS on professional fees", ["Classification: professional, technical or director",
                                                 "Threshold tracking and deduction",
                                                 "TDS returns and certificates",
                                                 "Default notices and corrections",
                                                 "Lower deduction certificates"],
                    "Role, nature of services, payer status, amounts, GST, notices.")
         + sources("Income-tax Act, 1961 (old sections 194J and 194M) and Income-tax Act, 2025 (section 393 table from 1 April 2026); Finance Act, 2025 (threshold increase); CBDT Circular 23/2017 on GST and TDS; site TDS rate chart FY 2026-27, TDS return and TDS default pages.")),
    ],
    faqs=[("What is the TDS limit on professional fees for FY 2025-26?", "50,000 in the year for each category - professional fees and technical fees counted separately. Director fees have no threshold."),
          ("What was the TDS limit on professional fees for FY 2024-25?", "30,000 in the year per category. Budget 2025 raised it to 50,000 from FY 2025-26."),
          ("What is the TDS rate on professional fees?", "10% for professional services and director fees; 2% for technical services, call centre payments and certain royalties; 20% where the payee has no PAN."),
          ("Under which section is TDS on professional fees deducted now?", "Old section 194J. From 1 April 2026, these payments continue in the section 393 table of the Income-tax Act, 2025, with the same rates and thresholds."),
          ("Is TDS deducted on the GST amount?", "No, where GST is shown separately on the invoice, TDS is deducted on the fee excluding GST."),
          ("What should I send to start?", "WhatsApp +91 78018 87130 or email info@bharatquantumprospera.com with your role, the nature of services, the payer's status, amounts, GST treatment and any notices. Or book a call directly.")],
    related=[("tds-rate-chart-fy-2026-27-section-393-income-tax-act-2025-old-sections-194c-194j-194i-thresholds.html", "TDS rate chart FY 2026-27"),
             ("gst-for-consultants-professionals-india-registration-threshold-18-percent-export-lut-reimbursement-pure-agent-2026.html", "GST for consultants and professionals"),
             ("section-194q-tds-purchase-goods-india.html", "TDS on purchase of goods"),
             ("gst-on-legal-services-india-advocate-rcm-18-percent-business-entity-exemption-entry-45-senior-advocate-arbitral-tribunal-2026.html", "GST on legal services")],
    cta_h="Paying or receiving professional fees?", cta_b=C,
    keywords="tds on professional fees, tds on professional fees limit, tds on professional fees limit for fy 2025-26, tds on professional fees limit for fy 2024-25, tds on professional fees section, section 194j limit 50000, section 393 income tax act 2025, tds on technical fees 2 percent, tds on director fees, tds on gst component",
    desc="TDS on professional fees: old section 194J, now in the section 393 table from 1 April 2026 - 10% professional, 2% technical; limit 50,000 per category from FY 2025-26 (30,000 earlier); director fees no limit; 20% without PAN; GST excluded; 194M for individuals.",
    howto={"name": "How to deduct TDS on professional fees", "description": "Classify, check limit, deduct, file.", "steps": [
        {"name": "Classify the payment", "text": "Professional (10%), technical / call centre / certain royalty (2%) or director fee (10%, no limit)."},
        {"name": "Track the limit", "text": "Deduct once payments to a payee cross 50,000 in the year per category."},
        {"name": "Deduct on the fee", "text": "Exclude GST shown separately; apply 20% if no PAN."},
        {"name": "Deposit and file", "text": "Deposit by the 7th, file quarterly returns and issue certificates."}]})]

for p in PAGES:
    html = page(slug=p["slug"], title=p["title"], description=p["desc"], keywords=p["keywords"], hero_kicker=p["kicker"],
                hero_title_html=f'{p["title"]}, <em>{p["em"]}</em>', hero_lead=p["lead"], sections=p["sections"], faqs=p["faqs"],
                related=[(h, "Related", t) for h, t in p["related"]], cta_headline=p["cta_h"], cta_body=p["cta_b"], howto=p["howto"])
    write_page(p["slug"], html)
print("Batch OQ complete")
