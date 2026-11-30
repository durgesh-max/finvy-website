# -*- coding: utf-8 -*-
"""Batch RA (30 Nov 2026): Income tax for restaurant, cafe and cloud kitchen owners in India - a restaurant can be an eligible business for
presumptive taxation under old section 44AD (ITAT Mumbai, reported by Taxscan), so small restaurants within the 44AD turnover limits can
declare 8% (6% for digital receipts) of turnover, else regular books and audit; turnover for food delivered through aggregators is the gross
order value, not the net settlement - matters for the limit and the presumptive rate; aggregators (Swiggy, Zomato) deduct TDS under old
section 194-O at 0.1% from 1 October 2024 (base disputed - gross amount per CBDT Circular 20/2023 vs gross sales facilitated) - claim credit
via Form 26AS / AIS; reports in October 2026 said the department is examining a gap of about 25,000 crore between restaurant turnover in
filings and platform TDS data - reconcile; GST: restaurant services through e-commerce operators (other than specified premises) taxed under
section 9(5) from 1 January 2022 - platform pays GST; restaurants at 5% without ITC; specified premises 18% (see GST hotels and restaurants
page); platform commission bears GST; staff: salary TDS above exemption, ESI / PF where applicable; TDS on rent and contractor payments if
the restaurant is liable to deduct; cash: receipt of 2 lakh or more from a person barred (old 269ST); from Tax Year 2026-27 these provisions
continue under new section numbers of the Income-tax Act, 2025.
Demand: sweep ac332 (30 Nov 2026), all 7 markets: 'tax deductions for restaurant owners', 'how much tax does a restaurant charge' (0.50);
site has GST on hotels and restaurants and generic food sector pages, but no income tax page for restaurant owners. Restaurant, cafe and
cloud kitchen owners need a CA - especially with platform data matching. User steer 26 Nov 2026.
Facts (verified by web search 30 Nov 2026 - Taxscan on ITAT ruling that restaurant business is eligible for 44AD, Taxgarden on income tax for
restaurant and cafe owners AY 2026-27, Taxguru notes on 194-O and section 9(5), IndiaFilings on Zomato / Swiggy partners, Kanakkupillai on
TDS refunds from aggregators, GoCredit and NewsBytes (October 2026) on the 25,000 crore restaurant tax gap, Income Tax Department page on
44AD). No prices or fees; no portal menu paths. advisory_lib.contact() is not used."""
import advisory_lib as A
from advisory_lib import ul, table, call_box, sources
from build_lib import page, write_page

A.UPDATED = "Last updated: 30 November 2026."
SLUG = "income-tax-for-restaurant-cafe-cloud-kitchen-owners-india-44ad-swiggy-zomato-194-o-tds-0-1-percent-gross-order-value-gst-9-5-2026"

C = ("WhatsApp +91 78018 87130 or email info@bharatquantumprospera.com with your sales register or POS report, Swiggy / Zomato "
     "settlement statements, Form 26AS / AIS, GST returns, rent and staff details, and last year's ITR. Or book a call directly.")
PAGES = [dict(
    slug=SLUG,
    title="Income Tax for Restaurant, Cafe and Cloud Kitchen Owners in India (2026): Section 44AD, Swiggy / Zomato TDS at 0.1%, Gross Order Value and GST",
    em="your platform data already tells the tax department your turnover.",
    kicker="/ Restaurant, cafe, bakery and cloud kitchen owners &middot; Income tax &middot; Updated 2026-11-30",
    lead=("<strong>Small restaurants can use the presumptive scheme under section 44AD - a tribunal has held a restaurant to be an eligible business - declaring 8% of turnover (6% for digital receipts) within the turnover limits. "
          "For orders through Swiggy or Zomato, turnover is the gross order value, not the payout you receive, and the platforms deduct 0.1% TDS that shows in your AIS. "
          "Reports in October 2026 said the tax department is examining a large gap between restaurant turnover and platform data, so reconciliation matters.</strong>"),
    sections=[
        ("/ How restaurant income is taxed", "Key points.",
         table(["Point", "Position"], [
             ["Presumptive scheme", "Restaurant held eligible for 44AD; 8% cash / 6% digital turnover within limits"],
             ["Turnover via aggregators", "Gross order value, not net settlement"],
             ["Aggregator TDS (old 194-O)", "0.1% from 1 October 2024; claim credit from AIS / 26AS"],
             ["Above limits or lower profit", "Regular books, actual expenses and tax audit"],
             ["GST on aggregator orders", "Platform pays GST under section 9(5) (not specified premises)"],
             ["From Tax Year 2026-27", "Continues under new section numbers of the Income-tax Act, 2025"]])
         + ul("<strong>Data matching:</strong> platform TDS returns and GST filings report your sales - ITR turnover that is lower invites notices.",
              "<strong>TDS base dispute:</strong> sources differ on whether 194-O is on gross amount payable or gross sales facilitated - check your statements.")),
        ("/ Practical points", "Run the kitchen, keep the tax clean.",
         ul("<strong>Reconcile monthly:</strong> POS sales, platform statements, bank credits, GST returns and AIS should match.",
            "<strong>Choose the method:</strong> presumptive suits small outlets; high rent and staff costs may make regular books cheaper.",
            "<strong>Staff compliance:</strong> salary TDS, ESI and PF where thresholds apply - see the ESIC page.",
            "<strong>Rent and contractors:</strong> deduct TDS on rent and contract payments where the restaurant is liable to deduct.",
            "<strong>Cash:</strong> avoid receiving 2 lakh or more in cash from one person; large cash parties need care.",
            "<strong>GST rate:</strong> 5% without ITC for most restaurants; 18% in specified premises - see the GST restaurant page.")
         + call_box("Restaurant tax help", ["Turnover reconciliation with platforms and AIS",
                                            "44AD vs regular books decision",
                                            "ITR filing and TDS refund",
                                            "GST returns and section 9(5) review",
                                            "Staff payroll, ESI and PF"],
                    "POS report, platform statements, AIS, GST returns, rent, staff, last ITR.")
         + sources("Income-tax Act, 1961 and Income-tax Act, 2025; Income Tax Department page on section 44AD; ITAT ruling on restaurants and 44AD as reported by Taxscan; Taxgarden, Taxguru, IndiaFilings and Kanakkupillai notes on restaurant tax and aggregator TDS; GoCredit and NewsBytes (October 2026) on the restaurant tax gap; CGST Act section 9(5); site GST on hotels and restaurants, e-commerce seller TDS, shop owners and ESIC pages.")),
    ],
    faqs=[("Can a restaurant use section 44AD?", "Yes. A tribunal has held a restaurant to be an eligible business for 44AD, so small restaurants within the turnover limits can declare 8% of turnover (6% for digital receipts) as income."),
          ("Is Swiggy / Zomato income the payout or the order value?", "Turnover is the gross order value, not the net settlement after commission. Use it for the 44AD limit and the presumptive rate."),
          ("What TDS do Swiggy and Zomato deduct?", "0.1% under old section 194-O from 1 October 2024. The credit appears in AIS / Form 26AS and is claimed in your return."),
          ("Who pays GST on food ordered through apps?", "For restaurant services through e-commerce operators (other than specified premises), the platform pays GST under section 9(5)."),
          ("Why are restaurants getting tax notices?", "Platform TDS and GST data report sales; where ITR turnover is lower, notices follow. Reports in October 2026 pointed to a large turnover gap under review."),
          ("What should I send to start?", "WhatsApp +91 78018 87130 or email info@bharatquantumprospera.com with POS reports, platform statements, AIS, GST returns, rent, staff details and last ITR. Or book a call directly.")],
    related=[("gst-on-hotel-rooms-and-restaurants-india-7500-tariff-5-percent-18-percent-specified-premises-itc-gst-2-0-22-september-2025.html", "GST on hotels and restaurants"),
             ("ecommerce-seller-tax-tds-194o-0-1-percent-gst-tcs-section-52-0-5-percent-gstr-8-claim-credit-2026.html", "E-commerce seller TDS and TCS"),
             ("income-tax-for-shop-owners-small-traders-india-section-44ad-8-percent-6-percent-digital-3-crore-limit-itr-4-upi-notice-gst-2026.html", "Section 44AD for small businesses"),
             ("esic-registration-employer-2026-applicability-10-employees-21000-wage-limit-contribution-3-25-0-75-process.html", "ESIC registration for employers")],
    cta_h="Running a restaurant or cloud kitchen?", cta_b=C,
    keywords="income tax for restaurant owners, restaurant income tax india, cafe owner tax, cloud kitchen income tax, 44ad restaurant, swiggy zomato tds 194-o, restaurant turnover gross order value, gst 9(5) restaurant, restaurant tax notice, tax deductions for restaurant owners",
    desc="Income tax for restaurant, cafe and cloud kitchen owners: restaurant eligible for 44AD (8% / 6%) within limits; aggregator turnover is gross order value; Swiggy / Zomato TDS 0.1% under 194-O; platform pays GST under 9(5); data matching and October 2026 restaurant tax gap reports; staff, rent and cash points.",
    howto={"name": "How restaurant owners should file income tax", "description": "Collect, reconcile, compute, file.", "steps": [
        {"name": "Collect data", "text": "POS reports, platform statements, bank credits, GST returns."},
        {"name": "Reconcile", "text": "Match gross order value and TDS with AIS / 26AS."},
        {"name": "Compute income", "text": "44AD at 8% / 6% or regular books with actual costs."},
        {"name": "File and claim", "text": "File the ITR and claim platform TDS credit."}]})]

for p in PAGES:
    html = page(slug=p["slug"], title=p["title"], description=p["desc"], keywords=p["keywords"], hero_kicker=p["kicker"],
                hero_title_html=f'{p["title"]}, <em>{p["em"]}</em>', hero_lead=p["lead"], sections=p["sections"], faqs=p["faqs"],
                related=[(h, "Related", t) for h, t in p["related"]], cta_headline=p["cta_h"], cta_body=p["cta_b"], howto=p["howto"])
    write_page(p["slug"], html)
print("Batch RA complete")
