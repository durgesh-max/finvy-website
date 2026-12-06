# -*- coding: utf-8 -*-
"""Batch ZS (6 Dec 2026): is compensation taxable in India - demand sweep ac373 (6 Dec) found 'do you get taxed on compensation money', 'do you
get taxed on compensation' in all 7 markets; site has separate pages on land acquisition, VRS, redevelopment and GST on damages, but no hub for
the income-tax question across kinds of compensation.
Verified (2+ sources): Finance Act 2018 made compensation at or in connection with termination or modification of a business contract taxable as
business income (old section 28(ii)(e)) and compensation in connection with termination or modification of employment taxable as other income
(old section 56(2)(xi)) - start date differs between sources (Income Tax Department page; TaxGuru; Lakshmikumaran and Sridharan) - attributed; an
ITAT ruling held non-renewal of a contract is not termination, so compensation was a capital receipt (Deloitte alert) - stated as one ruling;
motor accident compensation is commonly treated as a capital receipt, and several High Courts (Gujarat, Punjab and Haryana, Bombay, Madhya
Pradesh) held interest awarded by the MACT up to the award date is part of compensation and not taxable, while a Rajasthan High Court reference
to a larger bench (November 2026) shows the TDS / taxability question is not fully settled (LiveLaw; TaxGuru; court orders) - attributed; interest
on compensation or enhanced compensation is taxed in the year of receipt with a 50% deduction under the Act, though rulings treat it as part of
compensation in some cases (site land acquisition page). New-Act section numbers NOT stated. No fees."""
import advisory_lib as A
from advisory_lib import ul, table, call_box, sources
from build_lib import page, write_page

A.UPDATED = "Last updated: 6 December 2026."
SLUG = "is-compensation-taxable-in-india-2026-accident-mact-interest-employment-termination-business-contract-land-acquisition-vrs-capital-receipt"

P = {
    "land": "tax-on-land-acquisition-compensation-india-government-nhai-rfctlarr-section-96-agricultural-land-exempt-interest-enhanced-compensation-2026.html",
    "vrs": "vrs-compensation-tax-india-5-lakh-exemption-section-10-10c-commuted-pension-gratuity-retirement-benefits-2026.html",
    "redev": "income-tax-on-housing-society-redevelopment-india-hardship-corpus-compensation-rent-from-builder-new-flat-capital-gains-section-54-2026.html",
    "gstld": "gst-on-liquidated-damages-compensation-penalty-forfeiture-of-earnest-money-cheque-bounce-late-payment-interest-cancellation-charges-circular-178-2022.html",
    "goodwill": "is-goodwill-taxable-in-india-2026-sale-of-goodwill-capital-gains-self-generated-nil-cost-no-depreciation-from-2021-gst-going-concern.html",
}
def L(k, t):
    return f'<a href="{P[k]}">{t}</a>'

C = ("WhatsApp +91 78018 87130 or email info@bharatquantumprospera.com with what the compensation is for, who paid it, the order or agreement, "
     "the amount band, any interest component and any TDS deducted. Or book a call directly.")
PAGES = [dict(
    slug=SLUG,
    title="Is Compensation Taxable in India (2026)? Accident and MACT Awards, Interest on Compensation, Job Termination, Business Contract Termination, Land Acquisition and VRS",
    em="it depends on what the money replaces - income is taxed, a lost capital asset or injury usually is not.",
    kicker="/ Accident claimants and families, employees, businesses, landowners and anyone receiving damages &middot; Income tax &middot; Updated 2026-12-06",
    lead=("<strong>Whether compensation is taxable in India depends on what it is for. Compensation for injury, death or loss of a capital asset is generally a capital receipt and not taxed as income - motor accident compensation is the common example, and several High Courts have held that interest awarded by the claims tribunal up to the award date is part of that compensation and not taxable, though a larger-bench reference in Rajasthan shows the TDS question is not fully settled. "
          "Compensation linked to income is taxed: since the Finance Act 2018, money received on termination or modification of a business contract is business income, and money received on termination or modification of employment is taxable too. "
          "Land acquisition, VRS and housing redevelopment each have their own rules. Read the order or agreement first, then classify.</strong>"),
    sections=[
        ("/ Common types of compensation", "As commonly applied.",
         table(["Compensation", "Tax position"], [
             ["Motor accident (MACT) compensation", "Generally a capital receipt - not taxable"],
             ["Interest awarded by MACT up to the award", "Held not taxable by several High Courts; TDS issue referred to a larger bench in Rajasthan (2026)"],
             ["Interest on compensation / enhanced compensation generally", "Taxed in the year of receipt with a 50% deduction, though rulings differ"],
             ["Compensation on termination or modification of employment", "Taxable (Finance Act 2018 rule)"],
             ["Compensation on termination or modification of a business contract", "Taxable as business income (Finance Act 2018 rule)"],
             ["Contract simply not renewed", "One ITAT ruling held it is not termination - capital receipt"],
             ["Compulsory land acquisition", "Special rules and exemptions - see the land acquisition guide"],
             ["Voluntary retirement compensation", "Partial exemption - see the VRS guide"]])
         + ul("<strong>Land acquisition:</strong> see " + L("land", "tax on land acquisition compensation") + ".",
              "<strong>VRS:</strong> see " + L("vrs", "VRS compensation tax") + ".",
              "<strong>Society redevelopment:</strong> see " + L("redev", "hardship and corpus compensation") + ".")),
        ("/ Practical steps", "Before filing the return.",
         ul("<strong>Read the order or agreement:</strong> it shows what the money compensates - income, an asset, an injury or a breach.",
            "<strong>Split the amount:</strong> separate principal compensation, interest, costs and any non-compete or goodwill element.",
            "<strong>TDS deducted?</strong> claim credit and, where the receipt is not taxable, explain the position in the return.",
            "<strong>Disclose correctly:</strong> exempt capital receipts should still be shown where the return asks for exempt income.",
            "<strong>Business payers:</strong> GST on damages is a separate question - see " + L("gstld", "GST on liquidated damages") + ".",
            "<strong>Sale of a business:</strong> amounts for goodwill or non-compete follow different rules - see " + L("goodwill", "is goodwill taxable") + ".")
         + call_box("compensation tax", ["Classification of the receipt",
                                         "Return disclosure and TDS credit",
                                         "MACT interest and refund claims",
                                         "Employment and contract settlements",
                                         "Replies to notices on compensation"],
                    "Order or agreement, payer, amount band, interest, TDS.")
         + sources("Income Tax Department page on business income including compensation on contract termination; Finance Act 2018 amendments (TaxGuru, Lakshmikumaran and Sridharan); Deloitte alert on non-renewal ITAT ruling; High Court rulings on MACT interest (Gujarat, Punjab and Haryana, Bombay, Madhya Pradesh) and the Rajasthan High Court larger-bench reference (LiveLaw, TaxGuru); site guides on land acquisition, VRS and redevelopment.")),
    ],
    faqs=[("Is compensation money taxable in India?", "It depends on what it is for - compensation for injury, death or loss of a capital asset is generally not taxable, while compensation linked to income, employment or business contracts is taxable."),
          ("Is motor accident claim compensation taxable?", "Generally no - it is treated as a capital receipt, and several High Courts have held MACT interest up to the award date is also not taxable."),
          ("Is compensation on termination of employment taxable?", "Yes. Since the Finance Act 2018, compensation in connection with termination or modification of employment is taxable."),
          ("Is compensation for cancellation of a business contract taxable?", "Yes, as business income, under the rule added by the Finance Act 2018; simple non-renewal has been treated differently in one tribunal ruling."),
          ("Is interest on compensation taxable?", "The law taxes interest on compensation in the year of receipt with a 50% deduction, but courts have treated some interest, such as MACT interest up to the award, as part of exempt compensation."),
          ("What should I send to start?", "WhatsApp +91 78018 87130 or email info@bharatquantumprospera.com with the order or agreement and amounts. Or book a call directly.")],
    related=[(P["land"], "Tax on land acquisition compensation"),
             (P["vrs"], "VRS compensation tax"),
             (P["redev"], "Society redevelopment compensation"),
             (P["gstld"], "GST on liquidated damages")],
    cta_h="Received compensation and unsure of the tax?", cta_b=C,
    keywords="is compensation taxable in india, do you get taxed on compensation money, motor accident compensation taxable, mact interest taxable, interest on compensation income tax, compensation on termination of employment taxable, compensation termination of business contract taxable, capital receipt compensation india, compensation tax return disclosure, tds on mact interest",
    desc="Is compensation taxable in India (2026)? Injury, death and capital-loss compensation is generally not taxed (MACT awards and, per several High Courts, MACT interest up to the award); compensation on termination of employment or business contracts is taxable since the Finance Act 2018.",
    howto={"name": "How to work out whether compensation is taxable", "description": "Read, classify, split, report.", "steps": [
        {"name": "Read", "text": "Read the order or agreement to see what the compensation replaces."},
        {"name": "Classify", "text": "Decide whether it is a capital receipt or linked to income, employment or business."},
        {"name": "Split", "text": "Separate principal, interest and any other components."},
        {"name": "Report", "text": "Report taxable and exempt parts correctly and claim credit for any TDS."}]})]

for p in PAGES:
    html = page(slug=p["slug"], title=p["title"], description=p["desc"], keywords=p["keywords"], hero_kicker=p["kicker"],
                hero_title_html=f'{p["title"]}, <em>{p["em"]}</em>', hero_lead=p["lead"], sections=p["sections"], faqs=p["faqs"],
                related=[(h, "Related", t) for h, t in p["related"]], cta_headline=p["cta_h"], cta_body=p["cta_b"], howto=p["howto"])
    write_page(p["slug"], html)
print("Batch ZS complete")
