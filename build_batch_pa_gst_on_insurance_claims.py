# -*- coding: utf-8 -*-
"""Batch PA (30 Nov 2026): GST on insurance claims in India (2026) - an insurance claim received by the insured is compensation
for loss, not consideration for a supply, so no GST is charged on the claim amount (consistent with CBIC Circular 178/10/2022 on
compensation); motor vehicle repair claims - Circular 217/11/2024-GST (26 June 2024): in reimbursement mode, the insurer can claim
input tax credit on repair expenses up to the approved claim; insurers may decline to reimburse GST where a registered insured can
take credit; goods lost, stolen or destroyed - credit on those goods must be reversed (section 17(5)(h)) even if an insurance
claim is received; health insurance and hospital bills - individual health and life premiums exempt from 22 September 2025;
healthcare services exempt (room rent covered on the healthcare page).
Demand: sweep ac310 (30 Nov 2026), all 7 markets: 'gst on insurance claim received', 'gst on hospital bed charges' (coverage
0.50). No insurance-claim GST page on the site. Businesses with motor, stock or fire claims, garages and policyholders need advice.
User steer 26 Nov 2026.
Facts (verified by web search 30 Nov 2026 - Circular 217/11/2024-GST published by the GST Council, CAclubindia and ITATonline
digests on ITC for repairs by insurers, ClearTax on motor insurance claims, Acko on when insurers can refuse GST reimbursement):
reimbursement-mode credit for insurers up to approved claim; cashless-mode position stated as per the circular's reasoning only
generally. Claim-not-a-supply (Circular 178/10/2022 principles) and section 17(5)(h) reversal stated generally. Room-rent threshold
rate not quoted (unverified on the healthcare page too). No prices or fees, no portal menu paths. advisory_lib.contact() is not
used."""
import advisory_lib as A
from advisory_lib import ul, table, call_box, sources
from build_lib import page, write_page

A.UPDATED = "Last updated: 30 November 2026."
SLUG = "gst-on-insurance-claim-received-india-not-a-supply-motor-repair-circular-217-2024-itc-stock-loss-reversal-section-17-5-h-2026"

C = ("WhatsApp +91 78018 87130 or email info@bharatquantumprospera.com with the type of claim (motor, stock, fire, machinery, "
     "health), whether settlement is cashless or reimbursement, whether you are registered for GST, what was lost or repaired, "
     "and how the claim has been recorded in your books. Or book a call directly.")
PAGES = [dict(
    slug=SLUG,
    title="GST on Insurance Claims in India (2026): No GST on Claim Received, Motor Repair Claims Under Circular 217/2024, Credit Reversal on Stock Loss, and Health Claims",
    em="the claim is not taxed - but credit on lost goods must be reversed.",
    kicker="/ Businesses with motor, stock, fire or machinery claims, garages and policyholders &middot; GST on insurance claims &middot; Updated 2026-11-30",
    lead=("<strong>An insurance claim received is compensation for a loss, not payment for a supply, so GST is not charged on the claim amount. "
          "For motor repair claims, CBIC Circular 217/11/2024-GST clarified that in reimbursement mode the insurer can claim credit on repair expenses up to the approved claim. "
          "Where goods are lost, stolen or destroyed, the business must reverse input tax credit on those goods even if the insurer pays the claim.</strong>"),
    sections=[
        ("/ How GST applies to claims", "Insured, insurer and garage.",
         table(["Situation", "GST position"], [
             ["Insurance claim received by the insured", "Not a supply - no GST on the claim amount"],
             ["Motor repair, reimbursement mode", "Insurer can claim credit up to the approved claim (Circular 217/11/2024-GST)"],
             ["Garage invoice above the approved claim", "Excess is the insured's own cost; credit follows who bears it"],
             ["Registered insured eligible for credit", "Insurer may not reimburse the GST portion"],
             ["Stock or assets lost, stolen or destroyed", "Reverse credit on those goods (section 17(5)(h))"],
             ["Individual health and life insurance premiums", "Exempt from 22 September 2025"]])
         + ul("<strong>Salvage:</strong> where the insurer takes salvage and sells it, the sale is the insurer's supply; where the insured keeps and sells damaged goods, the sale is the insured's taxable supply.",
              "<strong>Hospital bills:</strong> healthcare services are exempt; room rent treatment is covered on our healthcare GST page.")),
        ("/ Practical points", "For businesses and policyholders.",
         ul("<strong>Stock loss claims:</strong> record the loss, reverse credit on the destroyed goods in the return for that period, and keep surveyor reports and claim documents.",
            "<strong>Fire and machinery claims:</strong> credit on capital goods destroyed is reversed as required; replacement assets bought later carry fresh credit.",
            "<strong>Motor claims for business vehicles:</strong> credit on motor vehicles and their repair is generally blocked unless the vehicle falls in an exception; insurer reimbursement does not change that.",
            "<strong>Garages:</strong> invoice repair work clearly, split approved and unapproved amounts, and bill the insured and insurer correctly.",
            "<strong>Accounting:</strong> show claim receipts as income or reduction of loss in books; they are outside GST turnover.",
            "<strong>Income tax:</strong> insurance claims on assets and stock affect income computation and block of assets - plan with the books.")
         + call_box("GST on insurance claims", ["Credit reversal on stock and asset loss",
                                                "Motor claim invoicing and credit",
                                                "Salvage treatment",
                                                "Documentation for audits",
                                                "Income tax impact of claims"],
                    "Claim type, settlement mode, registration, loss details, accounting.")
         + sources("CBIC Circular 217/11/2024-GST (26 June 2024) on input tax credit for motor vehicle repair expenses of insurers; CBIC Circular 178/10/2022-GST on compensation and liquidated damages; CGST Act, 2017 (section 17(5)); ClearTax, CAclubindia, ITATonline and Acko notes; site healthcare GST, commission agents and blocked credits pages.")),
    ],
    faqs=[("Is GST payable on an insurance claim received?", "No. An insurance claim is compensation for a loss, not consideration for a supply, so GST is not charged on the claim amount."),
          ("Can an insurance company claim GST credit on vehicle repairs?", "Yes, in reimbursement mode, up to the approved claim amount, as clarified by CBIC Circular 217/11/2024-GST of 26 June 2024."),
          ("Do I need to reverse input tax credit if my stock is destroyed and insured?", "Yes. Credit on goods lost, stolen or destroyed must be reversed under section 17(5)(h), even if the insurer pays the claim."),
          ("Will the insurer reimburse GST on my repair bill?", "Usually yes for approved repairs, but insurers may decline the GST portion where a registered insured can claim credit, or for items outside the approved claim."),
          ("Is GST charged on hospital bills paid by health insurance?", "Healthcare services are exempt, and individual health insurance premiums are exempt from 22 September 2025. Room rent treatment is explained on our healthcare GST page."),
          ("What should I send to start?", "WhatsApp +91 78018 87130 or email info@bharatquantumprospera.com with the claim type, settlement mode, GST registration, loss details and accounting treatment. Or book a call directly.")],
    related=[("gst-on-healthcare-services-india-doctors-clinics-hospitals-dentists-entry-74-exemption-cosmetic-surgery-room-rent-2026.html", "GST on healthcare services"),
             ("gst-on-commission-agents-india-insurance-agent-lic-rcm-mutual-fund-distributor-18-percent-agriculture-commission-section-24-2026.html", "GST on insurance agent commission"),
             ("gst-blocked-credits-section-17-5-itc-on-car-food-insurance-construction-csr-gifts-exceptions-2026.html", "Blocked credits under section 17(5)"),
             ("gst-on-two-wheelers-bicycles-india-22-september-2025-bikes-up-to-350cc-18-percent-above-40-percent-ev-5-percent-spare-parts-service-2026.html", "GST on two-wheelers and insurance")],
    cta_h="Dealing with an insurance claim?", cta_b=C,
    keywords="gst on insurance claim received, gst on insurance claim, gst on hospital bed charges, insurance claim not a supply gst, circular 217/11/2024, itc on vehicle repair insurance claim, itc reversal stock destroyed, section 17(5)(h), gst on salvage, motor insurance claim gst",
    desc="GST on insurance claims in India: no GST on the claim received (compensation, not a supply); motor repair claims - insurer credit up to approved claim (Circular 217/11/2024); credit reversal on lost or destroyed goods (section 17(5)(h)); salvage; health claims and exempt premiums.",
    howto={"name": "How to handle GST on an insurance claim", "description": "Classify, reverse, invoice, record.", "steps": [
        {"name": "Treat the claim as compensation", "text": "No GST on the claim amount received."},
        {"name": "Reverse credit on lost goods", "text": "Reverse credit on goods lost, stolen or destroyed under section 17(5)(h)."},
        {"name": "Invoice repairs correctly", "text": "Garages split approved and unapproved amounts; insurer credit follows Circular 217/11/2024."},
        {"name": "Record and document", "text": "Keep surveyor reports and claim papers; record claims outside GST turnover."}]})]

for p in PAGES:
    html = page(slug=p["slug"], title=p["title"], description=p["desc"], keywords=p["keywords"], hero_kicker=p["kicker"],
                hero_title_html=f'{p["title"]}, <em>{p["em"]}</em>', hero_lead=p["lead"], sections=p["sections"], faqs=p["faqs"],
                related=[(h, "Related", t) for h, t in p["related"]], cta_headline=p["cta_h"], cta_body=p["cta_b"], howto=p["howto"])
    write_page(p["slug"], html)
print("Batch PA complete")
