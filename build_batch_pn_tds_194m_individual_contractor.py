# -*- coding: utf-8 -*-
"""Batch PN (30 Nov 2026): TDS on payment to a contractor or professional by an individual or HUF in India (old section 194M) -
individuals and HUFs who are not required to deduct under the contractor, commission or professional-fee TDS provisions (because
their business turnover is below the tax audit limit, or they pay for personal purposes) must deduct TDS at 2% when payments to a
resident for contract work, commission or professional services exceed 50 lakh in a financial year; rate cut from 5% to 2% from 1
October 2024; no TAN needed - deposit through the PAN-based challan-cum-statement (Form 26QD) and issue the TDS certificate (Form
16D); typical cases - house construction and renovation contractors, architects, interior designers, lawyers for personal matters;
sources differ on whether TDS applies to the full amount or only the excess once the 50 lakh limit is crossed - confirm before
deducting; continues in the TDS table of the Income-tax Act, 2025 from 1 April 2026 under new section numbers (not quoted).
Demand: sweep ac315 (30 Nov 2026), all 7 markets: 'tds on payment to contractor by individual' (coverage 0.50). 194M mentioned only
in passing on the site's TDS on professional fees page; no dedicated page. Homeowners building houses and HNIs paying professionals
need advice. User steer 26 Nov 2026.
Facts (verified by web search 30 Nov 2026 - Income Tax Department pages on section 194M and the tax calendar on filing the 194M
return (2% rate), Angel One, Bajaj Finserv (June 2025), India Briefing TDS rates FY 2025-26, ClearTax, 5paisa, Busy, Taxguru FAQs).
The 50 lakh threshold and 2% rate are statutory thresholds and rates (kept under the user's 27 Nov rule), not prices or fees.
Deposit timelines and form-filing steps beyond the form names are not quoted; no portal menu paths. advisory_lib.contact() is not
used."""
import advisory_lib as A
from advisory_lib import ul, table, call_box, sources
from build_lib import page, write_page

A.UPDATED = "Last updated: 30 November 2026."
SLUG = "tds-on-payment-to-contractor-by-individual-india-section-194m-50-lakh-2-percent-house-construction-architect-form-26qd-16d-no-tan-2026"

C = ("WhatsApp +91 78018 87130 or email info@bharatquantumprospera.com with what you are paying for (house construction, "
     "renovation, architect, interior designer, lawyer, commission), the contract value and payments made so far in the year, "
     "whether you run a business and its turnover, and the payee's PAN. Or book a call directly.")
PAGES = [dict(
    slug=SLUG,
    title="TDS on Payment to a Contractor by an Individual in India (2026): Section 194M, the 50 Lakh Limit, 2% Rate, House Construction and Architects, Form 26QD Without TAN",
    em="building a house or paying big fees? You may have to deduct TDS.",
    kicker="/ Homeowners, HNIs and small business owners &middot; TDS by individuals &middot; Updated 2026-11-30",
    lead=("<strong>Individuals and HUFs who are not otherwise required to deduct TDS on contractor, commission or professional payments must still deduct TDS at 2% once payments to a resident for contract work, commission or professional services cross 50 lakh in a financial year. "
          "This catches homeowners paying house construction contractors, architects and interior designers, and people paying large legal fees for personal matters. "
          "No TAN is needed - TDS is deposited through a PAN-based challan-cum-statement and a certificate is issued to the payee.</strong>"),
    sections=[
        ("/ When the rule applies", "Who deducts, on what, and how.",
         table(["Point", "Position"], [
             ["Who must deduct", "Individuals and HUFs not required to deduct under the regular contractor, commission or professional-fee TDS rules (for example, personal payments or business turnover below the audit limit)"],
             ["Payments covered", "Contract work, commission and professional fees paid to a resident"],
             ["Threshold", "Payments in a financial year exceeding 50 lakh"],
             ["Rate", "2% (cut from 5% from 1 October 2024); higher rate if the payee has no PAN"],
             ["TAN", "Not needed"],
             ["Deposit and certificate", "PAN-based challan-cum-statement (Form 26QD); TDS certificate to the payee (Form 16D)"]])
         + ul("<strong>Full amount or excess:</strong> guides differ on whether TDS applies to the whole payment or only the part above 50 lakh once the limit is crossed - confirm the position before deducting.",
              "<strong>Law in force:</strong> FY 2025-26 is under the Income-tax Act, 1961; from 1 April 2026 the rule continues in the TDS table of the Income-tax Act, 2025 under new section numbers.")),
        ("/ Practical points", "For homeowners and payers.",
         ul("<strong>House construction:</strong> a single builder or contractor contract for building a home often crosses 50 lakh - track payments from the first instalment.",
            "<strong>Several payees:</strong> the limit is checked payee by payee for the year; architects, interior designers and contractors are counted separately.",
            "<strong>Buying a flat is different:</strong> buying property from a builder attracts the separate 1% TDS on purchase of immovable property, not this rule.",
            "<strong>Business owners:</strong> if your business turnover crossed the tax audit limit in the previous year, the regular contractor and professional TDS rules apply instead.",
            "<strong>Consequences of missing it:</strong> interest, penalty and late fee for the statement can apply, and the payee's credit is delayed.",
            "<strong>GST on the bill:</strong> TDS is generally computed on the value excluding GST where GST is shown separately.")
         + call_box("TDS help for individuals", ["Check whether TDS applies",
                                                 "Deposit through Form 26QD",
                                                 "Issue Form 16D to the payee",
                                                 "Fix missed deductions",
                                                 "Property purchase TDS review"],
                    "What you pay for, contract value, payments so far, business turnover, payee PAN.")
         + sources("Income-tax Act, 1961 and Income-tax Act, 2025; Income Tax Department pages on TDS by individuals on contractor and professional payments and the tax calendar; Angel One, Bajaj Finserv, India Briefing, ClearTax, 5paisa, Busy and Taxguru notes; site TDS on professional fees, TDS rate chart and property purchase TDS pages.")),
    ],
    faqs=[("Do individuals have to deduct TDS on payment to contractors?", "Yes, if the individual is not covered by the regular contractor TDS rules and payments to a resident contractor exceed 50 lakh in a financial year. TDS is then deducted at 2%."),
          ("Is TDS required when I pay a contractor to build my house?", "Yes, once your payments to that contractor exceed 50 lakh in the financial year. Deduct 2% and deposit it through Form 26QD - no TAN is needed."),
          ("Does this apply to architects and interior designers?", "Yes. Professional fees paid by an individual to a resident professional are covered once they exceed 50 lakh in the year."),
          ("Do I need a TAN to deduct this TDS?", "No. The TDS is deposited through a PAN-based challan-cum-statement (Form 26QD), and a certificate (Form 16D) is issued to the payee."),
          ("Is this the same as TDS on buying a flat?", "No. Buying property from a builder or seller attracts the separate 1% TDS on purchase of immovable property."),
          ("What should I send to start?", "WhatsApp +91 78018 87130 or email info@bharatquantumprospera.com with what you pay for, contract value, payments so far, business turnover and the payee's PAN. Or book a call directly.")],
    related=[("tds-on-professional-fees-india-194j-section-393-limit-50000-fy-2025-26-10-percent-technical-2-percent-director-fees-gst-2026.html", "TDS on professional fees"),
             ("tds-rate-chart-fy-2026-27-section-393-income-tax-act-2025-old-sections-194c-194j-194i-thresholds.html", "TDS rate chart FY 2026-27"),
             ("gst-on-architect-interior-design-services-india-18-percent-sac-99832-itc-architect-fees-section-17-5-d-works-contract-export-2026.html", "GST on architect and interior design"),
             ("books-of-accounts-for-sole-proprietorship-india-section-44aa-limits-2-5-lakh-25-lakh-specified-profession-rule-6f-retention-penalty-271a-2026.html", "Books of accounts")],
    cta_h="Paying a contractor or professional?", cta_b=C,
    keywords="tds on payment to contractor by individual, section 194m, 194m tds 2 percent, 194m 50 lakh limit, tds on house construction contractor, tds on architect fees individual, form 26qd, form 16d, tds without tan individual, 194m new income tax act",
    desc="TDS on payment to a contractor by an individual in India: section 194M - individuals and HUFs outside regular TDS rules deduct 2% once payments to a resident contractor or professional exceed 50 lakh in a year; house construction, architects; Form 26QD, Form 16D, no TAN.",
    howto={"name": "How an individual deducts TDS on contractor payments", "description": "Check, deduct, deposit, certify.", "steps": [
        {"name": "Check the limit", "text": "Add up payments to each resident contractor or professional in the year; TDS applies above 50 lakh."},
        {"name": "Deduct 2%", "text": "Deduct at 2% (higher without PAN), on value excluding separately shown GST."},
        {"name": "Deposit with Form 26QD", "text": "Use the PAN-based challan-cum-statement - no TAN needed."},
        {"name": "Issue Form 16D", "text": "Give the payee the TDS certificate so they get credit."}]})]

for p in PAGES:
    html = page(slug=p["slug"], title=p["title"], description=p["desc"], keywords=p["keywords"], hero_kicker=p["kicker"],
                hero_title_html=f'{p["title"]}, <em>{p["em"]}</em>', hero_lead=p["lead"], sections=p["sections"], faqs=p["faqs"],
                related=[(h, "Related", t) for h, t in p["related"]], cta_headline=p["cta_h"], cta_body=p["cta_b"], howto=p["howto"])
    write_page(p["slug"], html)
print("Batch PN complete")
