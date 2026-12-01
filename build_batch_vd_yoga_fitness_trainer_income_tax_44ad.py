# -*- coding: utf-8 -*-
"""Batch VD (1 Dec 2026): Income tax for yoga instructors, personal trainers and online fitness coaches. Verified: section 44ADA applies only to
professions referred to in section 44AA(1) - legal, medical, engineering, architecture, accountancy, technical consultancy, interior decoration
and notified professions (statute text; Income Tax Department section 44ADA page); yoga / fitness training is not listed, so most guides use
section 44AD (Tax Garden AY 2026-27 guide; CAclubindia forum; ITAT Online Q&A on yoga classes); TaxBuddy says trainers can use 44ADA -
attributed as a conflicting view. 44AD rates and limits per site shop owner page (6% digital / 8% cash; INR 2 crore / INR 3 crore if cash
within 5%), now under new section numbers in the Income-tax Act, 2025. GST on gym / yoga / fitness services 5% without ITC from
22 September 2025 (site GST salon-gym page); GST registration threshold for services INR 20 lakh (site UPI notice page); export of services
with LUT (site export page). TDS section for gym payments NOT stated (unverified). No fees."""
import advisory_lib as A
from advisory_lib import ul, table, call_box, sources
from build_lib import page, write_page

A.UPDATED = "Last updated: 1 December 2026."
SLUG = "income-tax-for-yoga-instructors-personal-trainers-fitness-coaches-india-2026-44ad-not-44ada-online-classes-foreign-students-gst-5-percent-itr-4"

P = {
    "gst": "gst-on-salon-spa-gym-yoga-services-india-5-percent-without-itc-22-september-2025-beauty-parlour-fitness-composition-registration-2026.html",
    "shop": "income-tax-for-shop-owners-small-traders-india-section-44ad-8-percent-6-percent-digital-3-crore-limit-itr-4-upi-notice-gst-2026.html",
    "exp": "gst-on-export-of-services-lut-without-lut-invoice-format-refund-freelancer-startup-2026.html",
    "free": "freelancer-consultant-tax-india-2026-complete.html",
    "books": "books-of-accounts-for-sole-proprietorship-india-section-44aa-limits-2-5-lakh-25-lakh-specified-profession-rule-6f-retention-penalty-271a-2026.html",
    "tutor": "do-tutors-need-to-pay-tax-income-tax-on-home-tuition-coaching-income-india-44ad-vs-44ada-salaried-teacher-itr-4-itr-3-gst-2026.html",
    "biz": "business-owner-professional-tax-hub-india-2026-presumptive-44ad-44ada-44ae-books-44aa-tax-audit-form-26-doctors-lawyers-shop-owners.html",
    "upi": "gst-notice-for-upi-transactions-small-traders-bank-receipts-registration-threshold-exempt-goods-how-to-reply-2026.html",
}
def L(k, t):
    return f'<a href="{P[k]}">{t}</a>'

C = ("WhatsApp +91 78018 87130 or email info@bharatquantumprospera.com with your yearly receipts (classes, gyms, studios, online students, "
     "brand deals), bank or UPI statements, Form 26AS / AIS and any notice received. Or book a call directly.")
PAGES = [dict(
    slug=SLUG,
    title="Income Tax for Yoga Instructors, Personal Trainers and Online Fitness Coaches in India 2026: 44AD vs 44ADA, Online Classes for Foreign Students, GST and ITR",
    em="fitness is not a specified profession - most trainers use 44AD, not 44ADA.",
    kicker="/ Yoga teachers, personal trainers, Zumba and online fitness coaches &middot; Income tax and GST &middot; Updated 2026-12-01",
    lead=("<strong>Yoga instructors, personal trainers and online fitness coaches in India are taxed on their fees as business or professional income. "
          "The 44ADA presumptive scheme covers only specified professions (legal, medical, engineering, architecture, accountancy, technical consultancy, interior decoration and notified professions), and fitness training is not on that list, so most advisers use section 44AD instead - 6% of digital receipts and 8% of cash receipts treated as profit, now under new section numbers in the Income-tax Act, 2025. "
          "GST on yoga and fitness services is 5% without input tax credit from 22 September 2025, with registration needed once receipts cross INR 20 lakh in most states; classes for students abroad can be zero-rated exports with an LUT.</strong>"),
    sections=[
        ("/ The rules at a glance", "How trainers are taxed.",
         table(["Topic", "Position for trainers"], [
             ["Nature of income", "Business or professional income from fees"],
             ["44ADA", "Only for specified professions - fitness training is not listed"],
             ["44AD", "6% of digital / 8% of cash receipts as profit; limit INR 2 crore, or INR 3 crore if cash is within 5%"],
             ["Conflicting view", "Some guides say trainers can use 44ADA - check before filing"],
             ["Return", "ITR-4 under presumptive tax; ITR-3 with regular books"],
             ["GST rate", "Yoga, gym and fitness services 5% without input tax credit from 22 September 2025"],
             ["GST registration", "Receipts above INR 20 lakh a year for services in most states"],
             ["Students abroad", "Can be export of services - zero-rated with an LUT"]])
         + ul("<strong>GST details:</strong> see " + L("gst", "GST on gym and yoga services") + ".",
              "<strong>Exports:</strong> see " + L("exp", "export of services and LUT") + ".",
              "<strong>Similar case:</strong> tutors face the same 44AD vs 44ADA question - see " + L("tutor", "tax on tuition income") + ".")),
        ("/ What trainers should do", "Practical points.",
         ul("<strong>Total every source:</strong> private clients, gyms, studios, corporate sessions, online subscriptions and brand deals.",
            "<strong>Check AIS and Form 26AS:</strong> tax deducted by gyms or platforms appears there and can be claimed.",
            "<strong>Choose presumptive or books:</strong> 44AD avoids full books; if profit is lower than presumed, " + L("books", "maintain books") + ".",
            "<strong>Foreign clients:</strong> keep invoices and bank remittance proof; see the " + L("free", "freelancer tax guide") + ".",
            "<strong>UPI receipts:</strong> reconcile with your return - see " + L("upi", "GST notices on UPI receipts") + ".",
            "<strong>Pay advance tax:</strong> presumptive taxpayers pay by 15 March.")
         + call_box("fitness trainer tax", ["44AD vs 44ADA review",
                                            "ITR-4 or ITR-3 filing",
                                            "GST registration and returns",
                                            "Export invoices and LUT",
                                            "Notice replies"],
                    "Receipts summary, bank or UPI statements, AIS, notices.")
         + sources("Income-tax Act, 1961 sections 44AA, 44AD, 44ADA and Income-tax Act, 2025; Income Tax Department guidance on presumptive taxation; GST rate changes effective 22 September 2025; Tax Garden, TaxBuddy, CAclubindia, ITAT Online.")),
    ],
    faqs=[("Can a yoga instructor use section 44ADA?", "Generally no. 44ADA covers only specified professions, and yoga or fitness training is not listed; most advisers use 44AD. Some guides take a different view, so check your case."),
          ("How much tax does a personal trainer pay under 44AD?", "6% of digital receipts and 8% of cash receipts are treated as profit and taxed at your slab rate; higher profit can be declared."),
          ("Which ITR should a fitness trainer file?", "ITR-4 under presumptive tax, or ITR-3 if you keep regular books."),
          ("What is the GST rate on yoga and gym services?", "5% without input tax credit from 22 September 2025."),
          ("Is GST payable on online classes for foreign students?", "They can qualify as export of services, zero-rated when supplied under an LUT."),
          ("What should I send to start?", "WhatsApp +91 78018 87130 or email info@bharatquantumprospera.com with your receipts summary and bank statements. Or book a call directly.")],
    related=[(P["gst"], "GST on gym and yoga services"),
             (P["shop"], "Presumptive tax under 44AD"),
             (P["exp"], "Export of services and LUT"),
             (P["biz"], "Business owner tax hub")],
    cta_h="Yoga or fitness trainer filing your taxes?", cta_b=C,
    keywords="yoga instructor income tax india, personal trainer income tax, fitness coach tax india, yoga teacher 44ad or 44ada, gym trainer itr, online fitness coach tax, zumba instructor tax, yoga classes gst 5 percent, foreign students online yoga gst, fitness trainer itr 4",
    desc="Income tax for yoga instructors, personal trainers and online fitness coaches in India 2026: fitness is not a specified profession, so most use 44AD (6% digital / 8% cash) rather than 44ADA; ITR-4; GST 5% without ITC from 22 September 2025; INR 20 lakh threshold; classes for students abroad as exports with LUT.",
    howto={"name": "How a fitness trainer can file taxes", "description": "Total, check, choose, file.", "steps": [
        {"name": "Total", "text": "Add up receipts from all clients, gyms and platforms."},
        {"name": "Check", "text": "Match with AIS and Form 26AS."},
        {"name": "Choose", "text": "Pick 44AD presumptive tax or regular books."},
        {"name": "File", "text": "File ITR-4 or ITR-3 and handle GST if registered."}]})]

for p in PAGES:
    html = page(slug=p["slug"], title=p["title"], description=p["desc"], keywords=p["keywords"], hero_kicker=p["kicker"],
                hero_title_html=f'{p["title"]}, <em>{p["em"]}</em>', hero_lead=p["lead"], sections=p["sections"], faqs=p["faqs"],
                related=[(h, "Related", t) for h, t in p["related"]], cta_headline=p["cta_h"], cta_body=p["cta_b"], howto=p["howto"])
    write_page(p["slug"], html)
print("Batch VD complete")
