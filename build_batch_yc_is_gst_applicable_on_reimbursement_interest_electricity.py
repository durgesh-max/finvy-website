# -*- coding: utf-8 -*-
"""Batch YC (6 Dec 2026): 'Is GST applicable on ...' quick answers - demand sweep ac346 (6 Dec) found 'is gst applicable on reimbursement of
expenses / interest on loan / electricity bill / labour charges' in 5-6 markets; twin of the TDS applicability page (batch YB).
Verified: reimbursements outside the value of supply only if all pure agent conditions in Rule 33 of the CGST Rules are met (CBIC Rule 33 text;
TaxGuru; CAclubindia; ClearTax; Gujarat AAR); electricity recovered by real estate owners / RWAs / developers as a pure agent at actual is not part
of value, but bundled with rent or maintenance is a composite supply taxed at the rate of the main supply (Circular 206/18/2023-GST dated
31 Oct 2023; EY; Business Today; LiveLaw; CAclubindia); interest on loans, deposits and advances exempt (Notification 12/2017-CT(Rate)
entry 27), credit card interest excluded, processing fees taxable (ClearTax; TaxGuru; CAclubindia); interest / late fee / penalty for delayed
payment of consideration is included in value (section 15(2)(d) CGST Act; AAR via Studycafe; TaxGuru). Labour charges: generally taxable,
rate depends on the service - no rate stated. No fees."""
import advisory_lib as A
from advisory_lib import ul, table, call_box, sources
from build_lib import page, write_page

A.UPDATED = "Last updated: 6 December 2026."
SLUG = "is-gst-applicable-on-reimbursement-of-expenses-pure-agent-interest-on-loan-electricity-charges-rent-late-payment-interest-labour-charges-2026"

P = {
    "consult": "gst-for-consultants-professionals-india-registration-threshold-18-percent-export-lut-reimbursement-pure-agent-2026.html",
    "rent": "gst-on-rent-residential-commercial-property-reverse-charge-18-percent-registered-tenant-landlord-2026.html",
    "ld": "gst-on-liquidated-damages-compensation-penalty-forfeiture-of-earnest-money-cheque-bounce-late-payment-interest-cancellation-charges-circular-178-2022.html",
    "reg": "is-gst-registration-mandatory-for-startup-new-small-business-threshold-2026.html",
    "tds": "is-tds-applicable-on-freight-transport-hotel-room-rent-electricity-insurance-premium-reimbursement-partner-remuneration-section-393-2026.html",
}
def L(k, t):
    return f'<a href="{P[k]}">{t}</a>'

C = ("WhatsApp +91 78018 87130 or email info@bharatquantumprospera.com with the charge in question, how it is billed, the contract or invoice "
     "wording and your GST registration status. Or book a call directly.")
PAGES = [dict(
    slug=SLUG,
    title="Is GST Applicable On Reimbursement of Expenses, Interest on Loan, Electricity Charges, Late Payment Interest and Labour Charges? Quick Answers for 2026",
    em="the charges that sit around the main invoice - and where pure agent rules decide the answer.",
    kicker="/ Small businesses, consultants, landlords and accounts teams &middot; GST &middot; Updated 2026-12-06",
    lead=("<strong>Reimbursements stay out of GST only when every pure agent condition in Rule 33 of the CGST Rules is met - otherwise they are added to the value of your main supply. "
          "Electricity recovered by a landlord, society or developer at actual cost as a pure agent is not taxed, but electricity bundled into rent or maintenance is taxed with that supply (Circular 206/18/2023-GST). "
          "Interest on loans, deposits and advances is exempt, except credit card interest, while processing fees are taxable. "
          "Interest or a late fee charged for delayed payment of an invoice is added to the value of the supply and taxed with it. "
          "The answer turns on how the charge is billed and what the contract says - which is where most notices start.</strong>"),
    sections=[
        ("/ Quick answers", "As commonly applied - check the billing and the contract.",
         table(["Charge", "GST?"], [
             ["Reimbursement of expenses", "Out of value only if all Rule 33 pure agent conditions are met; otherwise taxed with the main supply"],
             ["Electricity recovered at actual by landlord / society / developer", "Not part of value where recovered as a pure agent"],
             ["Electricity bundled with rent or maintenance", "Composite supply - taxed at the rate of the main supply"],
             ["Interest on loans, deposits, advances", "Exempt - except credit card interest"],
             ["Loan processing fees", "Taxable"],
             ["Interest or late fee on a delayed invoice", "Added to the value of the supply and taxed with it"],
             ["Labour charges", "Generally a taxable service - the rate depends on the type of work"]])
         + ul("<strong>Pure agent rules for consultants:</strong> see " + L("consult", "GST for consultants and professionals") + ".",
              "<strong>Rent and electricity together:</strong> see " + L("rent", "GST on rent of residential and commercial property") + ".",
              "<strong>Penalties and compensation:</strong> see " + L("ld", "GST on liquidated damages and late payment interest") + ".")),
        ("/ Getting it right", "Practical points.",
         ul("<strong>Bill reimbursements separately:</strong> at actual cost, in the client's name where possible, with supporting bills.",
            "<strong>Document authority:</strong> the contract should say the client authorises you to pay on their behalf.",
            "<strong>Do not mark up:</strong> any profit element takes a charge out of pure agent treatment.",
            "<strong>Separate electricity:</strong> landlords and societies should show electricity at actual separately from rent or maintenance.",
            "<strong>Check registration first:</strong> see " + L("reg", "whether GST registration is mandatory") + ".",
            "<strong>Deducting TDS too?</strong> see " + L("tds", "is TDS applicable on common payments") + ".")
         + call_box("GST questions", ["Charge-by-charge GST review",
                                      "Pure agent documentation and invoices",
                                      "Rent and electricity billing for landlords",
                                      "GST returns and reconciliation",
                                      "Notice replies on reimbursements"],
                    "Charge, billing method, contract wording.")
         + sources("CGST Act 2017 section 15 (value of supply); CGST Rules 2017 Rule 33 (pure agent); Circular 206/18/2023-GST dated 31 October 2023; Notification 12/2017-Central Tax (Rate) entry 27; EY; TaxGuru; CAclubindia; ClearTax; Business Today; LiveLaw; Studycafe; Gujarat AAR rulings.")),
    ],
    faqs=[("Is GST applicable on reimbursement of expenses?", "Only if the pure agent conditions in Rule 33 are not all met - then the reimbursement is added to the value of the main supply and taxed with it."),
          ("Is GST applicable on interest on loan?", "No - interest on loans, deposits and advances is exempt, except credit card interest; processing fees are taxable."),
          ("Is GST applicable on electricity charges collected by a landlord?", "Not where recovered at actual cost as a pure agent; if bundled with rent or maintenance it is taxed at the rate of that supply."),
          ("Is GST applicable on late payment interest?", "Yes - interest, late fee or penalty for delayed payment of an invoice is added to the value of the supply."),
          ("Is GST applicable on labour charges?", "Labour charges are generally a taxable service; the rate depends on the type of work and how it is contracted."),
          ("What should I send to start?", "WhatsApp +91 78018 87130 or email info@bharatquantumprospera.com with the charge and invoice wording. Or book a call directly.")],
    related=[(P["consult"], "GST for consultants and pure agent rules"),
             (P["rent"], "GST on rent of property"),
             (P["ld"], "GST on liquidated damages and late payment interest"),
             (P["tds"], "Is TDS applicable on common payments")],
    cta_h="Not sure whether a charge attracts GST?", cta_b=C,
    keywords="is gst applicable on reimbursement of expenses, is gst applicable on interest on loan, is gst applicable on electricity bill, is gst applicable on electricity charges collected by landlord, is gst applicable on labour charges, is gst applicable on late payment interest, gst pure agent rule 33, circular 206/18/2023 electricity, gst on processing fees loan, gst applicability list india",
    desc="Is GST applicable on reimbursements, interest on loan, electricity, late payment interest and labour charges? Reimbursements out of value only under Rule 33 pure agent conditions; electricity at actual not taxed, bundled with rent taxed (Circular 206/18/2023); loan interest exempt except credit cards.",
    howto={"name": "How to decide whether GST applies to a charge", "description": "Nature, pure agent test, billing, contract.", "steps": [
        {"name": "Nature", "text": "Identify what the charge is - reimbursement, interest, electricity, labour or late fee."},
        {"name": "Pure agent test", "text": "For pass-through costs, check every Rule 33 condition."},
        {"name": "Billing", "text": "Bill pass-through costs separately at actual, without mark-up."},
        {"name": "Contract", "text": "Make sure the contract supports the treatment before invoicing."}]})]

for p in PAGES:
    html = page(slug=p["slug"], title=p["title"], description=p["desc"], keywords=p["keywords"], hero_kicker=p["kicker"],
                hero_title_html=f'{p["title"]}, <em>{p["em"]}</em>', hero_lead=p["lead"], sections=p["sections"], faqs=p["faqs"],
                related=[(h, "Related", t) for h, t in p["related"]], cta_headline=p["cta_h"], cta_body=p["cta_b"], howto=p["howto"])
    write_page(p["slug"], html)
print("Batch YC complete")
