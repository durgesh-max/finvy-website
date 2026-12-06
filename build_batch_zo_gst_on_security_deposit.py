# -*- coding: utf-8 -*-
"""Batch ZO (6 Dec 2026): GST on security deposit - demand sweep ac372 (6 Dec, GST transaction seeds) found 'gst on security deposit for rent',
'gst on security deposit forfeited', 'gst on refundable security deposit', 'gst applicable on security deposit' in all 7 markets; no site GST page
mentions security deposits (liquidated damages page covers earnest money forfeiture under Circular 178).
Verified (2+ sources): proviso to section 2(31) of the CGST Act - a deposit given in respect of a supply is not payment for that supply unless the
supplier applies it as consideration (Indian Kanoon reproduction of section 2(31); TaxGuru commentary; tribunal discussion of applied vs held
deposits); Circular 178/10/2022-GST (3 August 2022) - amounts retained or forfeited for allowing a customer to cancel an intended supply (example:
security deposit or earnest money forfeited when a customer fails to avail travel or hotel services) are consideration for the principal supply
and taxed like it, while genuine compensation for breach is generally not consideration (KPMG flash news; Khaitan Ergo; BDO; Bar and Bench;
site Circular 178 page). Rent GST rates and RCM linked to site rent page, not restated. No fees."""
import advisory_lib as A
from advisory_lib import ul, table, call_box, sources
from build_lib import page, write_page

A.UPDATED = "Last updated: 6 December 2026."
SLUG = "gst-on-security-deposit-india-2026-refundable-rent-deposit-not-taxable-until-applied-section-2-31-adjusted-forfeited-deposit-circular-178"

P = {
    "rent": "gst-on-rent-residential-commercial-property-reverse-charge-18-percent-registered-tenant-landlord-2026.html",
    "ld": "gst-on-liquidated-damages-compensation-penalty-forfeiture-of-earnest-money-cheque-bounce-late-payment-interest-cancellation-charges-circular-178-2022.html",
    "adv": "gst-on-advance-received-services-goods-time-of-supply-receipt-voucher-refund-voucher-gstr-1-table-11-2026.html",
    "hub": "gst-notices-and-litigation-hub-india-2026-drc-01c-asmt-10-audit-summons-74a-drc-07-128a-appeal-apl-01-gstat-stage-by-stage-guide.html",
}
def L(k, t):
    return f'<a href="{P[k]}">{t}</a>'

C = ("WhatsApp +91 78018 87130 or email info@bharatquantumprospera.com with the agreement clause on the deposit, the amount band, whether it was "
     "refunded, adjusted or forfeited and why, and how it was shown in your books and returns. Or book a call directly.")
PAGES = [dict(
    slug=SLUG,
    title="GST on Security Deposit in India (2026): Refundable Rent Deposits Are Not Taxed Until Applied, Deposits Adjusted Against Dues, and Forfeited Deposits under Circular 178",
    em="holding a deposit is not a supply - using it as payment is.",
    kicker="/ Landlords, tenants, equipment lessors, service providers and businesses taking deposits &middot; GST &middot; Updated 2026-12-06",
    lead=("<strong>A refundable security deposit - for a rented property, equipment, a dealership or a service contract - is not taxed under GST when it is received. The proviso to section 2(31) of the CGST Act says a deposit given in respect of a supply is not payment for that supply unless the supplier applies it as consideration. "
          "GST becomes relevant when the deposit is used: if it is adjusted against unpaid rent or service charges, GST applies to the adjusted amount as payment for that supply. "
          "If it is forfeited, Circular 178/10/2022-GST draws the line: an amount kept for letting the customer cancel an intended supply is consideration and taxed like the main supply, while genuine compensation for a breach is generally not consideration. "
          "Clear agreement wording and correct accounting decide which side of the line you are on.</strong>"),
    sections=[
        ("/ When GST applies to a deposit", "As commonly applied.",
         table(["Situation", "GST position"], [
             ["Refundable deposit received and held", "Not consideration - no GST on receipt (section 2(31) proviso)"],
             ["Deposit refunded in full at the end", "No GST"],
             ["Deposit adjusted against unpaid rent or service charges", "Applied as consideration - GST on the adjusted amount at the rate of that supply"],
             ["Deposit kept for allowing cancellation of a booking or contract", "Consideration for the principal supply - taxed like it (Circular 178)"],
             ["Deposit forfeited as compensation for a genuine breach", "Generally not consideration under Circular 178 - facts and wording matter"],
             ["Deposit adjusted for damage to property", "Depends on whether it compensates loss or pays for a service - review the facts"]])
         + ul("<strong>GST on rent itself:</strong> see " + L("rent", "GST on residential and commercial rent") + ".",
              "<strong>Liquidated damages and earnest money:</strong> see " + L("ld", "Circular 178 on damages and forfeiture") + ".",
              "<strong>Deposit or advance?</strong> advances for a supply are taxed differently - see " + L("adv", "GST on advances") + ".")),
        ("/ Getting it right in practice", "Agreements, books and returns.",
         ul("<strong>Agreement wording:</strong> describe the deposit as refundable security, say when it can be adjusted and why it can be forfeited.",
            "<strong>Accounting:</strong> keep deposits as a liability, not income, until refunded, adjusted or forfeited.",
            "<strong>On adjustment:</strong> raise a tax invoice for the adjusted amount and report it in the return for that period.",
            "<strong>On forfeiture:</strong> record the reason - cancellation of a supply or compensation for breach - with supporting correspondence.",
            "<strong>Large interest-free deposits:</strong> keep the commercial reasons on record, as valuation questions can arise in audits.",
            "<strong>Notices:</strong> if a notice treats deposits as taxable, see the " + L("hub", "GST notices hub") + ".")
         + call_box("GST on deposits", ["Agreement clause review",
                                        "Treatment of adjusted and forfeited deposits",
                                        "Invoice and return corrections",
                                        "Replies to audit points and notices",
                                        "Rent and lease GST health check"],
                    "Agreement clause, amount band, what happened to it.")
         + sources("CGST Act section 2(31) and its proviso on deposits (as reproduced on Indian Kanoon); CBIC Circular 178/10/2022-GST dated 3 August 2022 on liquidated damages, compensation and forfeiture; KPMG, Khaitan, BDO and Bar and Bench commentary; TaxGuru; site guides on GST on rent and Circular 178.")),
    ],
    faqs=[("Is GST applicable on security deposit?", "Not on a refundable security deposit when received or refunded - under the section 2(31) proviso it is not payment for the supply unless the supplier applies it as consideration."),
          ("Is GST payable on a rent deposit adjusted against unpaid rent?", "Yes. The adjusted amount is applied as consideration for the rent, so GST applies to it at the rate for that rental, where the rent is taxable."),
          ("Is GST payable on a forfeited security deposit?", "If it is kept for allowing cancellation of a supply, it is taxed like the main supply under Circular 178; genuine compensation for a breach is generally not consideration."),
          ("Should a security deposit be shown as income?", "No - keep it as a liability until it is refunded, adjusted or forfeited, and account for GST at that point if applicable."),
          ("Is a deposit the same as an advance under GST?", "No. An advance is payment for a future supply; a refundable deposit is security and is not consideration until applied."),
          ("What should I send to start?", "WhatsApp +91 78018 87130 or email info@bharatquantumprospera.com with the agreement clause and what happened to the deposit. Or book a call directly.")],
    related=[(P["rent"], "GST on rent"),
             (P["ld"], "GST on liquidated damages and forfeiture"),
             (P["adv"], "GST on advances received"),
             (P["hub"], "GST notices and litigation hub")],
    cta_h="Holding or forfeiting deposits?", cta_b=C,
    keywords="gst on security deposit, gst on security deposit for rent, gst on refundable security deposit, gst on forfeited security deposit, gst on rental security deposit, section 2(31) proviso deposit, circular 178/10/2022 forfeiture, security deposit adjusted against rent gst, is gst applicable on security deposit, gst on deposit received",
    desc="GST on security deposit (2026): refundable deposits are not consideration until applied (section 2(31) proviso); deposits adjusted against rent or dues attract GST on the adjusted amount; forfeited deposits follow Circular 178 - cancellation charge taxable, breach compensation generally not.",
    howto={"name": "How to treat a security deposit under GST", "description": "Classify, hold, apply, record.", "steps": [
        {"name": "Classify", "text": "Check the agreement: refundable security, advance, or charge for cancellation."},
        {"name": "Hold", "text": "Keep a refundable deposit as a liability with no GST on receipt."},
        {"name": "Apply", "text": "On adjustment against dues, invoice and pay GST on the adjusted amount."},
        {"name": "Record", "text": "On forfeiture, record the reason and apply Circular 178 to decide taxability."}]})]

for p in PAGES:
    html = page(slug=p["slug"], title=p["title"], description=p["desc"], keywords=p["keywords"], hero_kicker=p["kicker"],
                hero_title_html=f'{p["title"]}, <em>{p["em"]}</em>', hero_lead=p["lead"], sections=p["sections"], faqs=p["faqs"],
                related=[(h, "Related", t) for h, t in p["related"]], cta_headline=p["cta_h"], cta_body=p["cta_b"], howto=p["howto"])
    write_page(p["slug"], html)
print("Batch ZO complete")
