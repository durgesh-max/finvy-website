# -*- coding: utf-8 -*-
"""Batch QZ (30 Nov 2026): Do tutors need to pay tax - income tax on home tuition and coaching income in India - tuition receipts are taxable
income (generally business / professional income, not exempt); the presumptive route is debated: many advisers and forum answers suggest
44ADA at 50%, but 44ADA covers professions listed in old section 44AA(1) or notified, and teaching is not on that list in the statute - so
some treat private tuition under 44AD (presumptive business) or under the regular method with books; coaching centres run as a business
are generally business income; salaried teachers with private tuition report tuition separately (ITR-4 allows salary plus presumptive
income where eligible; otherwise ITR-3); declaring tuition as 'other sources' (ITR-1 / ITR-2) is suggested by some but sources mostly
prefer business / professional head - expenses can be claimed only under the business head; TDS under 194J may apply on fees from payers
required to deduct (threshold not quoted); online tutors on platforms may see TDS / TCS under e-commerce rules; government teachers -
service rules on private tuition (not tax) - check; advance tax; GST: commercial coaching is a taxable service unless an education
exemption applies - registration above the services threshold (see GST education exemption page); from Tax Year 2026-27 these provisions
continue under new section numbers of the Income-tax Act, 2025.
Demand: sweep ac332 (30 Nov 2026), all 7 markets: 'do tutors need to pay tax', 'tax tutors' (0.50); site has GST education exemption and
edtech pages, but no income tax page for tutors. Tutors, teachers with side tuition and coaching centre owners need a CA. User steer 26
Nov 2026.
Facts (verified by web search 30 Nov 2026 - TaxTMI forum and blog, Upstox Q&A on home tuition income in ITR, Taxclue guides on income tax
for teachers and tuition income, TaxBuddy on teachers with freelance plus salary, CAclubindia forum threads, Moneylife tax help, Income Tax
Department ITR-4 FAQ, Business Standard on ITR-3 / ITR-4 for professionals). The 44AD / 44ADA question presented as unsettled. No prices
or fees; no portal menu paths. advisory_lib.contact() is not used."""
import advisory_lib as A
from advisory_lib import ul, table, call_box, sources
from build_lib import page, write_page

A.UPDATED = "Last updated: 30 November 2026."
SLUG = "do-tutors-need-to-pay-tax-income-tax-on-home-tuition-coaching-income-india-44ad-vs-44ada-salaried-teacher-itr-4-itr-3-gst-2026"

C = ("WhatsApp +91 78018 87130 or email info@bharatquantumprospera.com with your yearly tuition or coaching receipts (cash and bank / "
     "UPI), whether you also have a salary, any platform statements, expenses (rent, materials, staff), Form 26AS / AIS and last "
     "year's ITR. Or book a call directly.")
PAGES = [dict(
    slug=SLUG,
    title="Do Tutors Need to Pay Tax in India? (2026): Income Tax on Home Tuition and Coaching Income, 44AD vs 44ADA, Salaried Teachers, Which ITR and GST",
    em="yes - tuition income is taxable, and the right section matters.",
    kicker="/ Home tutors, teachers with private tuition, coaching centre owners, online tutors &middot; Income tax &middot; Updated 2026-11-30",
    lead=("<strong>Tuition and coaching fees are taxable income, whether received in cash or by UPI. "
          "Many advisers suggest the 50% presumptive route under section 44ADA, but that section covers listed professions and teaching is not on the statutory list - so some treat tuition under 44AD or the regular method with books. "
          "Salaried teachers must report tuition separately, and UPI receipts appear in AIS - so under-reporting is easy to spot.</strong>"),
    sections=[
        ("/ How tuition income is taxed", "Key points.",
         table(["Situation", "Usual treatment"], [
             ["Home tutor, tuition only", "Business / professional income; presumptive or regular method"],
             ["44ADA (50%) route", "Widely suggested, but teaching is not a listed profession - debated"],
             ["44AD route or regular books", "Used by some for tuition as a business; regular method allows actual expenses"],
             ["Salaried teacher with tuition", "Salary plus tuition income; ITR-4 where eligible, else ITR-3"],
             ["Coaching centre", "Business income; books, audit and GST as applicable"],
             ["From Tax Year 2026-27", "Continues under new section numbers of the Income-tax Act, 2025"]])
         + ul("<strong>Why it matters:</strong> the section decides how much income is presumed and which ITR fits - get the choice right before filing.",
              "<strong>Other sources head:</strong> some report tuition as other income, but that denies expense claims and is not the preferred treatment for regular tuition.")),
        ("/ Practical points", "File correctly and keep records.",
         ul("<strong>Track receipts:</strong> keep a simple register of fees, especially cash - UPI and bank credits show in AIS.",
            "<strong>Expenses:</strong> under the regular method, claim rent, materials, internet and staff costs with records.",
            "<strong>Advance tax:</strong> pay if the year's tax crosses the threshold - presumptive filers can pay in one instalment by 15 March.",
            "<strong>Platforms and institutes:</strong> fees from coaching institutes or platforms may carry TDS - match it in AIS / 26AS.",
            "<strong>GST:</strong> commercial coaching is a taxable service unless an education exemption applies; registration is needed above the threshold - see the GST education page.",
            "<strong>Government teachers:</strong> check service rules on private tuition separately from tax.")
         + call_box("Tutor tax help", ["Choosing the right section and ITR",
                                       "Salary plus tuition filing",
                                       "AIS / UPI reconciliation",
                                       "Coaching centre accounts and GST",
                                       "Notice replies on tuition income"],
                    "Receipts, salary, platform statements, expenses, AIS, last ITR.")
         + sources("Income-tax Act, 1961 and Income-tax Act, 2025 (presumptive taxation, specified professions); Income Tax Department ITR-4 FAQ; TaxTMI, Upstox, Taxclue, TaxBuddy, CAclubindia and Moneylife guidance on tuition income; Business Standard on ITR-3 / ITR-4 for professionals; site GST education exemption, shop owners and lawyers tax pages.")),
    ],
    faqs=[("Do tutors need to pay tax in India?", "Yes. Tuition and coaching fees are taxable income, whether received in cash or online, once total income crosses the exemption limit."),
          ("Can a home tutor use section 44ADA?", "It is widely suggested, but 44ADA covers listed professions and teaching is not on the statutory list. Some use 44AD or the regular method instead - get advice before filing."),
          ("How should a salaried teacher show tuition income?", "Report salary and tuition separately - ITR-4 where eligible for presumptive income, otherwise ITR-3 with the tuition as business / professional income."),
          ("Can I show tuition income under other sources?", "Some do, but it denies expense claims and is not the preferred treatment for regular tuition."),
          ("Do coaching classes need GST registration?", "Commercial coaching is a taxable service unless an education exemption applies; registration is needed once turnover crosses the threshold."),
          ("What should I send to start?", "WhatsApp +91 78018 87130 or email info@bharatquantumprospera.com with receipts, salary details, platform statements, expenses, AIS and last ITR. Or book a call directly.")],
    related=[("gst-exemption-educational-institutions-notification-12-2017-entry-66-schools-coaching-edtech-2026.html", "GST on education and coaching"),
             ("income-tax-for-shop-owners-small-traders-india-section-44ad-8-percent-6-percent-digital-3-crore-limit-itr-4-upi-notice-gst-2026.html", "Section 44AD for small businesses"),
             ("income-tax-for-lawyers-advocates-india-section-44ada-presumptive-50-percent-75-lakh-194j-tds-gst-reverse-charge-itr-4-itr-3-2026.html", "Section 44ADA for professions"),
             ("best-ca-edtech-india-2026.html", "CA for edtech businesses")],
    cta_h="Earning from tuition or coaching?", cta_b=C,
    keywords="do tutors need to pay tax, income tax on tuition income, home tuition income tax india, tuition income 44ad or 44ada, private tuition teacher tax, salaried teacher tuition income itr, coaching centre income tax, tuition income itr 4, online tutor tax india, gst on coaching classes",
    desc="Do tutors need to pay tax: tuition and coaching fees are taxable; 44ADA widely suggested but teaching is not a listed profession - 44AD or regular books used by some; salaried teachers report tuition separately (ITR-4 or ITR-3); AIS / UPI tracking; advance tax; GST on commercial coaching.",
    howto={"name": "How tutors should file income tax", "description": "Record, choose, reconcile, file.", "steps": [
        {"name": "Record fees", "text": "Total cash and online tuition receipts for the year."},
        {"name": "Choose the method", "text": "Presumptive section or regular books - take advice on 44AD vs 44ADA."},
        {"name": "Reconcile", "text": "Match receipts and any TDS with AIS / 26AS."},
        {"name": "File the ITR", "text": "ITR-4 where eligible, else ITR-3; pay advance tax if due."}]})]

for p in PAGES:
    html = page(slug=p["slug"], title=p["title"], description=p["desc"], keywords=p["keywords"], hero_kicker=p["kicker"],
                hero_title_html=f'{p["title"]}, <em>{p["em"]}</em>', hero_lead=p["lead"], sections=p["sections"], faqs=p["faqs"],
                related=[(h, "Related", t) for h, t in p["related"]], cta_headline=p["cta_h"], cta_body=p["cta_b"], howto=p["howto"])
    write_page(p["slug"], html)
print("Batch QZ complete")
