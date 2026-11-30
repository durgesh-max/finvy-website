# -*- coding: utf-8 -*-
"""Batch RD (30 Nov 2026): Income tax for taxi, Uber / Ola drivers and gig workers in India - earnings from driving a taxi or working through
ride-hailing and delivery apps are business income for the driver / worker; old section 44AE presumptive scheme covers goods carriages
only (site 44AE page), so passenger taxi owners and app drivers use old section 44AD (8% / 6% of turnover within limits) or regular books
(fuel, maintenance, EMI interest, depreciation, platform commission, phone); platforms such as Uber and Ola are e-commerce operators and
deduct TDS under old section 194-O at 0.1% from 1 October 2024 (Income Tax Department section 194-O pages; TDSMan); drivers below the
taxable limit can give a declaration (old section 197A - per one source) - otherwise claim credit / refund by filing ITR; ITAT has held Ola
and Uber not liable to deduct under 194C on ride payments to drivers - platform an aggregator (Taxmann, LiveLaw, Taxscan); turnover - gross
fares vs payouts matters for 44AD (report on the basis supported by statements); GST - passenger transport by radio taxi / motor cab
through an e-commerce operator is taxed under section 9(5), so the platform pays GST; gig and platform workers are covered by the Code on
Social Security, 2020 - aggregators to contribute 1-2% of annual turnover for gig worker schemes (schemes awaited; site labour code page);
file ITR to get TDS refunds - ITR-4 for presumptive where eligible; from Tax Year 2026-27 these provisions continue under new section numbers
of the Income-tax Act, 2025.
Demand: sweep ac333 (30 Nov 2026), all 7 markets: 'income tax for taxi drivers', 'does uber driver pay tax', 'tax uber driver income',
'income tax for gig workers', 'do gig workers pay taxes' (0.50); site has 44AE (goods carriage), GST on rent-a-cab and e-commerce TDS pages,
but no page for cab drivers / gig workers. Drivers and delivery partners need help with refunds and ITR. User steer 26 Nov 2026.
Facts (verified by web search 30 Nov 2026 - Income Tax Department pages on section 194-O, TDSMan blog on 194-O, 5paisa, Taxmann and LiveLaw
on ITAT ruling Ola not liable under 194C, Taxscan on Uber interim relief, ITAT orders (ANI Technologies, Uber India Systems), ICMAI TDS
course material; 44AE goods-carriage limit and GST 9(5) cab rule as stated in site pages; aggregator contribution per site labour code page
(LKS tracker)). No prices or fees; no portal menu paths. advisory_lib.contact() is not used."""
import advisory_lib as A
from advisory_lib import ul, table, call_box, sources
from build_lib import page, write_page

A.UPDATED = "Last updated: 30 November 2026."
SLUG = "income-tax-for-taxi-uber-ola-drivers-gig-workers-delivery-partners-india-44ad-not-44ae-194-o-tds-0-1-percent-refund-itr-gst-9-5-2026"

C = ("WhatsApp +91 78018 87130 or email info@bharatquantumprospera.com with your app earnings statements (Uber, Ola, Rapido, Swiggy, "
     "Zomato or others), Form 26AS / AIS, vehicle ownership and loan details, fuel and maintenance records, and last year's ITR if "
     "any. Or book a call directly.")
PAGES = [dict(
    slug=SLUG,
    title="Income Tax for Taxi, Uber / Ola Drivers and Gig Workers in India (2026): 44AD (Not 44AE), 0.1% TDS by Apps, Refunds, ITR and GST",
    em="the app deducts tax - file a return to get it back.",
    kicker="/ Taxi owners, Uber / Ola / Rapido drivers, delivery partners, gig workers &middot; Income tax &middot; Updated 2026-11-30",
    lead=("<strong>Earnings from driving a taxi or working through ride and delivery apps are business income. "
          "The truck-style presumptive scheme (44AE) covers goods carriages only, so cab drivers use section 44AD - 8% of cash and 6% of digital turnover within limits - or keep books for fuel, maintenance and loan interest. "
          "Apps deduct 0.1% TDS under section 194-O; filing a return is how you claim it back when your income is low.</strong>"),
    sections=[
        ("/ How drivers and gig workers are taxed", "Key points.",
         table(["Point", "Position"], [
             ["Nature of income", "Business income of the driver / worker"],
             ["Presumptive scheme", "44AD (8% / 6%) - 44AE is only for goods carriages"],
             ["TDS by apps", "0.1% under old section 194-O from 1 October 2024"],
             ["TDS under 194C", "ITAT held Ola / Uber not liable on ride payments - aggregator role"],
             ["GST on cab rides via apps", "Platform pays under section 9(5)"],
             ["Social security", "Gig workers covered by the Code on Social Security; aggregator schemes awaited"],
             ["From Tax Year 2026-27", "Continues under new section numbers of the Income-tax Act, 2025"]])
         + ul("<strong>Low income:</strong> if total income is below the taxable limit, a declaration may stop deduction; otherwise file a return to get the TDS refunded.",
              "<strong>Fleet owners:</strong> owners running several cabs with hired drivers should keep books - costs and depreciation matter.")),
        ("/ Practical points", "Keep it simple, claim your refund.",
         ul("<strong>Download statements:</strong> app earnings and TDS statements each month; match them with AIS / 26AS.",
            "<strong>Choose the method:</strong> 44AD for simplicity; books if fuel, EMI interest and maintenance are high.",
            "<strong>Vehicle loan:</strong> interest and depreciation are claimable under the regular method.",
            "<strong>File ITR every year:</strong> ITR-4 for presumptive income where eligible - it also builds an income record for loans.",
            "<strong>Multiple apps:</strong> add earnings from all platforms - each reports to the department.",
            "<strong>GST registration:</strong> drivers on app rides are usually covered by the platform paying GST; check if you run independent bookings.")
         + call_box("Driver and gig worker tax help", ["ITR-4 filing and TDS refund",
                                                       "AIS / app statement reconciliation",
                                                       "44AD vs books for fleet owners",
                                                       "Vehicle loan and depreciation claims",
                                                       "Notice replies"],
                    "App statements, AIS, vehicle and loan details, costs, last ITR.")
         + sources("Income-tax Act, 1961 and Income-tax Act, 2025; Income Tax Department section 194-O pages; TDSMan and 5paisa on 194-O; ITAT rulings on Ola (ANI Technologies) and Uber reported by Taxmann, LiveLaw and Taxscan; ICMAI TDS course material; CGST Act section 9(5); Code on Social Security, 2020; site section 44AE, GST rent-a-cab, e-commerce TDS and labour code pages.")),
    ],
    faqs=[("Do Uber and Ola drivers pay income tax?", "Yes, if total income crosses the taxable limit. Driving earnings are business income; many drivers use section 44AD and file ITR-4."),
          ("Can taxi drivers use section 44AE?", "No. 44AE covers goods carriages only. Passenger taxi owners and app drivers use 44AD or regular books."),
          ("How much TDS do Uber and Ola deduct?", "0.1% under old section 194-O from 1 October 2024. It appears in AIS / 26AS and can be claimed back by filing a return."),
          ("Do gig workers need to file ITR?", "Filing is required above the exemption limit and is the way to recover TDS deducted by apps even when income is lower."),
          ("Who pays GST on Uber or Ola rides?", "The platform, under section 9(5), for passenger transport by cab through an e-commerce operator."),
          ("What should I send to start?", "WhatsApp +91 78018 87130 or email info@bharatquantumprospera.com with app statements, AIS, vehicle and loan details, costs and last ITR. Or book a call directly.")],
    related=[("section-44ae-presumptive-taxation-transporters-goods-carriage-10-vehicles-1000-per-ton-7500-per-month-44ad-and-44ae-together-2026.html", "Section 44AE for goods carriages"),
             ("ecommerce-seller-tax-tds-194o-0-1-percent-gst-tcs-section-52-0-5-percent-gstr-8-claim-credit-2026.html", "E-commerce TDS under 194-O"),
             ("labour-code-compliance-checklist-for-employers-india-2026-four-labour-codes-50-percent-wages-appointment-letter-fixed-term-gratuity-central-state-rules.html", "Labour codes and gig workers"),
             ("itr-refund-delayed-2026-why-and-what-to-do.html", "ITR refund delayed")],
    cta_h="Driving or delivering through apps?", cta_b=C,
    keywords="income tax for taxi drivers, does uber driver pay tax, ola driver income tax, income tax for gig workers, delivery partner income tax, 194-o tds uber, taxi driver 44ad, 44ae taxi not allowed, gig worker itr refund, gst on uber rides 9(5)",
    desc="Income tax for taxi, Uber / Ola drivers and gig workers: business income; 44AE only for goods carriages - use 44AD or books; apps deduct 0.1% TDS under 194-O, ITAT held no 194C on rides; file ITR-4 to claim refunds; platform pays GST under 9(5); gig workers under the Code on Social Security.",
    howto={"name": "How app drivers and gig workers file income tax", "description": "Download, reconcile, compute, file.", "steps": [
        {"name": "Download statements", "text": "Earnings and TDS from every app for the year."},
        {"name": "Reconcile", "text": "Match with AIS / Form 26AS."},
        {"name": "Compute income", "text": "44AD at 8% / 6% or actual profit with books."},
        {"name": "File ITR-4", "text": "Claim TDS credit and any refund."}]})]

for p in PAGES:
    html = page(slug=p["slug"], title=p["title"], description=p["desc"], keywords=p["keywords"], hero_kicker=p["kicker"],
                hero_title_html=f'{p["title"]}, <em>{p["em"]}</em>', hero_lead=p["lead"], sections=p["sections"], faqs=p["faqs"],
                related=[(h, "Related", t) for h, t in p["related"]], cta_headline=p["cta_h"], cta_body=p["cta_b"], howto=p["howto"])
    write_page(p["slug"], html)
print("Batch RD complete")
