# -*- coding: utf-8 -*-
"""Batch TY (1 Dec 2026): GST hub for small businesses - one page linking the site's GST basics guides. Facts repeated only from site page
titles / slugs (each built from statute text or 2+ sources): composition limit INR 1.5 crore, service providers at 6%; GST 2.0 rates 5%, 18%
and 40% from 22 September 2025; returns GSTR-1, GSTR-3B, QRMP, CMP-08, GSTR-9 and the 3-year filing bar; blocked credits under section 17(5);
e-invoicing applicability at INR 5 crore with 30-day reporting; registration amendment within 15 days (REG-14); rejected / suspended
registration; cancellation REG-16 and GSTR-10, revocation REG-21; e-way bill detention section 129; LUT for exports and refunds; e-commerce
TCS 0.5% under section 52; residential rent reverse charge for registered tenants; ITC mismatch notices DRC-01C / DRC-01B; GST litigation
hub. No new facts; no fees."""
import advisory_lib as A
from advisory_lib import ul, table, call_box, sources
from build_lib import page, write_page

A.UPDATED = "Last updated: 1 December 2026."
SLUG = "gst-hub-small-business-india-2026-registration-composition-1-5-crore-rates-returns-gstr-1-3b-itc-17-5-e-invoice-cancellation-notices"

P = {
    "rates": "gst-2-0-new-gst-rates-22-september-2025-5-18-40-percent-cars-cement-medicines-insurance-gym-what-changed-for-businesses-2026.html",
    "comp": "gst-composition-scheme-turnover-limit-1-5-crore-rates-service-providers-6-percent-rules-2026.html",
    "ret": "gst-return-filing-2026-due-dates-gstr-1-gstr-3b-qrmp-cmp-08-gstr-9-process-late-fee.html",
    "175": "gst-blocked-credits-section-17-5-itc-on-car-food-insurance-construction-csr-gifts-exceptions-2026.html",
    "einv": "gst-e-invoicing-applicability-5-crore-30-day-reporting-limit-irn-exemptions-cancellation-2026.html",
    "amend": "gst-registration-amendment-core-non-core-fields-reg-14-15-days-change-address-add-place-of-business-2026.html",
    "rej": "gst-registration-rejected-or-suspended-reg-03-reg-05-rule-21a-reg-31-what-to-do-2026.html",
    "cancel": "gst-registration-cancellation-reg-16-reg-19-gstr-10-revocation-reg-21-certificate-download-2026.html",
    "ewb": "e-way-bill-expired-extension-goods-detained-section-129-mov-07-penalty-release-2026.html",
    "lut": "is-lut-mandatory-for-export-of-goods-gst-rfd-11-rule-96a-export-without-igst-vs-igst-refund-3-months-sez-eligibility-2026.html",
    "refund": "gst-refund-for-exporters-igst-paid-or-lut-unused-itc-rfd-01-shipping-bill-time-limit-documents-2026.html",
    "ecom": "ecommerce-seller-tax-tds-194o-0-1-percent-gst-tcs-section-52-0-5-percent-gstr-8-claim-credit-2026.html",
    "rent": "gst-on-rent-residential-commercial-property-reverse-charge-18-percent-registered-tenant-landlord-2026.html",
    "drc": "gst-drc-01c-drc-01b-notice-reply-itc-mismatch-gstr-2b-3b-liability-mismatch-gstr-1-3b-rule-88c-88d-2026.html",
    "lit": "gst-notices-and-litigation-hub-india-2026-drc-01c-asmt-10-audit-summons-74a-drc-07-128a-appeal-apl-01-gstat-stage-by-stage-guide.html",
}
def L(k, t):
    return f'<a href="{P[k]}">{t}</a>'

C = ("WhatsApp +91 78018 87130 or email info@bharatquantumprospera.com with your GSTIN (or business details if not registered), turnover, "
     "the goods or services you supply and any GST notice. Or book a call directly.")
PAGES = [dict(
    slug=SLUG,
    title="GST for Small Businesses in India (2026): A Hub for Registration, Composition (INR 1.5 Crore), Rates, Returns, Input Tax Credit, E-Invoicing, Cancellation and Notices",
    em="most GST trouble starts with a missed return or a wrong credit - here is the whole map.",
    kicker="/ Shop owners, traders, service providers, exporters, online sellers and startups &middot; GST &middot; Updated 2026-12-01",
    lead=("<strong>For a small business, GST comes down to a handful of decisions and routines: whether to opt for composition (turnover up to INR 1.5 crore, 6% for service providers), which rate applies under the GST 2.0 structure of 5%, 18% and 40%, filing GSTR-1 and GSTR-3B on time, claiming only eligible input tax credit, and handling registration changes, cancellation and notices. "
          "This hub maps each topic to a detailed guide.</strong>"),
    sections=[
        ("/ Topic by topic", "Find your answer.",
         table(["Topic", "Key point (as on the linked guide)", "Guide"], [
             ["Rates", "GST 2.0: 5%, 18% and 40% from 22 September 2025", L("rates", "GST 2.0 rates")],
             ["Composition", "Up to INR 1.5 crore; service providers 6%", L("comp", "Composition scheme")],
             ["Returns", "GSTR-1, GSTR-3B, QRMP, CMP-08, GSTR-9; 3-year filing bar", L("ret", "GST return filing")],
             ["Input tax credit", "Blocked credits under section 17(5)", L("175", "Blocked credits")],
             ["E-invoicing", "Applicability at INR 5 crore; 30-day reporting", L("einv", "E-invoicing")],
             ["Registration changes", "Amendment within 15 days", L("amend", "Registration amendment")],
             ["Registration rejected / suspended", "Replies and reinstatement", L("rej", "Rejected or suspended")],
             ["Cancellation", "REG-16, GSTR-10; revocation REG-21", L("cancel", "Cancellation")],
             ["E-way bills", "Goods detained under section 129", L("ewb", "E-way bill")],
             ["Exports", "LUT and refunds", L("lut", "LUT") + " &middot; " + L("refund", "Refunds")],
             ["Online sellers", "TCS 0.5% under section 52", L("ecom", "E-commerce sellers")],
             ["Rent", "Reverse charge for registered tenants", L("rent", "GST on rent")]])
         + ul("<strong>Got a mismatch notice?</strong> See " + L("drc", "DRC-01C / DRC-01B replies") + ".",
              "<strong>Disputes and appeals:</strong> see the " + L("lit", "GST notices and litigation hub") + ".")),
        ("/ Habits that keep GST clean", "Monthly and yearly.",
         ul("<strong>Reconcile monthly:</strong> purchases against GSTR-2B before filing GSTR-3B.",
            "<strong>File on time:</strong> late returns block credit for your buyers and invite notices.",
            "<strong>Check credit eligibility:</strong> cars, food and certain items are blocked.",
            "<strong>Keep registration current:</strong> report address and business changes promptly.",
            "<strong>Annual return:</strong> plan GSTR-9 well before the deadline.",
            "<strong>Respond to notices quickly:</strong> most can be closed at the first reply.")
         + call_box("GST compliance", ["Registration and composition advice",
                                       "Monthly returns and reconciliation",
                                       "ITC review",
                                       "Annual return",
                                       "Notice replies"],
                    "GSTIN or business details, turnover, supplies, notices.")
         + sources("CGST Act, 2017 and rules as summarised on the linked Bharat Quantum Prospera guides (each built from statute text, CBIC material or two or more sources).")),
    ],
    faqs=[("What is the composition scheme limit?", "INR 1.5 crore turnover, with service providers at 6%, as the composition guide explains."),
          ("What are the GST rates now?", "Under GST 2.0, from 22 September 2025, the main rates are 5%, 18% and 40%."),
          ("Which returns does a regular taxpayer file?", "GSTR-1 and GSTR-3B (monthly or quarterly under QRMP), plus GSTR-9 annually where applicable."),
          ("Can I claim GST on a car purchase?", "Usually not - motor vehicles are among the blocked credits under section 17(5), with exceptions."),
          ("How do I cancel GST registration?", "Apply in REG-16 and file the final return GSTR-10."),
          ("What should I send to start?", "WhatsApp +91 78018 87130 or email info@bharatquantumprospera.com with your GSTIN, turnover and supplies. Or book a call directly.")],
    related=[(P["ret"], "GST return filing"),
             (P["comp"], "Composition scheme"),
             (P["175"], "Blocked credits - section 17(5)"),
             (P["lit"], "GST notices and litigation hub")],
    cta_h="Need help with GST?", cta_b=C,
    keywords="gst for small business india, gst hub, gst composition scheme 1.5 crore, gst rates 2026, gst return filing gstr-1 gstr-3b, input tax credit blocked 17(5), e-invoicing 5 crore, gst registration cancellation, gst notice reply, gst compliance checklist",
    desc="GST for small businesses in India: hub for GST 2.0 rates (5%, 18%, 40%), composition (INR 1.5 crore, 6% services), returns, blocked credits, e-invoicing (INR 5 crore), registration changes, cancellation, e-way bills, exports, online sellers, rent and notices.",
    howto={"name": "How to stay GST compliant as a small business", "description": "Register, file, reconcile, respond.", "steps": [
        {"name": "Register right", "text": "Regular or composition, correct details."},
        {"name": "File on time", "text": "GSTR-1 and GSTR-3B each period."},
        {"name": "Reconcile", "text": "GSTR-2B against purchases; drop blocked credits."},
        {"name": "Respond", "text": "Reply to notices promptly."}]})]

for p in PAGES:
    html = page(slug=p["slug"], title=p["title"], description=p["desc"], keywords=p["keywords"], hero_kicker=p["kicker"],
                hero_title_html=f'{p["title"]}, <em>{p["em"]}</em>', hero_lead=p["lead"], sections=p["sections"], faqs=p["faqs"],
                related=[(h, "Related", t) for h, t in p["related"]], cta_headline=p["cta_h"], cta_body=p["cta_b"], howto=p["howto"])
    write_page(p["slug"], html)
print("Batch TY complete")
