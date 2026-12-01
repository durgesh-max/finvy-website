# -*- coding: utf-8 -*-
"""Batch TX (1 Dec 2026): Business owner and professional tax hub - one page linking the site's presumptive tax, books, audit and
profession-wise guides. Facts repeated only from site page titles / slugs (each built from statute text or 2+ sources): 44AD at 8% or 6% for
digital receipts with the INR 3 crore limit (shop owners page); 44ADA at 50% with the INR 75 lakh limit for specified professions (doctors,
lawyers, architects pages); 44AE for goods carriages up to 10 vehicles; 44AA books limits (books page); commission agents cannot use 44AD
(insurance / real estate agents page); photographers use 44AD not 44ADA; cab drivers and gig workers use 44AD not 44AE; tax audit under
section 63 with Form 26 (builder tf); site states 44AD = section 58 and 44AB = section 63 of the 2025 Act. No new facts; no fees."""
import advisory_lib as A
from advisory_lib import ul, table, call_box, sources
from build_lib import page, write_page

A.UPDATED = "Last updated: 1 December 2026."
SLUG = "business-owner-professional-tax-hub-india-2026-presumptive-44ad-44ada-44ae-books-44aa-tax-audit-form-26-doctors-lawyers-shop-owners"

P = {
    "shop": "income-tax-for-shop-owners-small-traders-india-section-44ad-8-percent-6-percent-digital-3-crore-limit-itr-4-upi-notice-gst-2026.html",
    "doc": "income-tax-for-doctors-india-2026-section-44ada-presumptive-50-percent-75-lakh-tax-audit-books-44aa-consultant-tds-salaried-doctor-itr.html",
    "law": "income-tax-for-lawyers-advocates-india-section-44ada-presumptive-50-percent-75-lakh-194j-tds-gst-reverse-charge-itr-4-itr-3-2026.html",
    "arch": "income-tax-for-architects-interior-designers-india-specified-profession-44ada-50-percent-75-lakh-194j-tds-gst-18-percent-itr-2026.html",
    "photo": "income-tax-for-photographers-videographers-event-managers-india-44ad-not-44ada-wedding-photography-tds-194c-194j-gst-18-percent-2026.html",
    "agent": "income-tax-for-insurance-agents-and-real-estate-agents-india-commission-income-44ad-not-allowed-194d-2-percent-194h-tds-expenses-itr-3-2026.html",
    "rest": "income-tax-for-restaurant-cafe-cloud-kitchen-owners-india-44ad-swiggy-zomato-194-o-tds-0-1-percent-gross-order-value-gst-9-5-2026.html",
    "taxi": "income-tax-for-taxi-uber-ola-drivers-gig-workers-delivery-partners-india-44ad-not-44ae-194-o-tds-0-1-percent-refund-itr-gst-9-5-2026.html",
    "tutor": "do-tutors-need-to-pay-tax-income-tax-on-home-tuition-coaching-income-india-44ad-vs-44ada-salaried-teacher-itr-4-itr-3-gst-2026.html",
    "44ae": "section-44ae-presumptive-taxation-transporters-goods-carriage-10-vehicles-1000-per-ton-7500-per-month-44ad-and-44ae-together-2026.html",
    "books": "books-of-accounts-for-sole-proprietorship-india-section-44aa-limits-2-5-lakh-25-lakh-specified-profession-rule-6f-retention-penalty-271a-2026.html",
    "f26": "form-26-tax-audit-report-income-tax-act-2025-section-63-replaces-form-3ca-3cb-3cd-44ab-rule-47-tax-year-2026-27.html",
    "free": "freelancer-tax-calculator-india-2026-27-section-44ada-new-old-regime-87a-advance-tax.html",
    "plan": "tax-planning-for-business-owners-india-fy-2026-27-presumptive-44ad-44ada-regime-switch-family-salary-partnership-llp-company-115baa.html",
    "aud": "audit-applicability-india-company-llp-partnership-proprietorship-trust-statutory-tax-audit-limits-2026.html",
}
def L(k, t):
    return f'<a href="{P[k]}">{t}</a>'

C = ("WhatsApp +91 78018 87130 or email info@bharatquantumprospera.com with your profession or business, yearly receipts, how much "
     "comes in digitally, TDS deducted on your receipts, and last year's return. Or book a call directly.")
PAGES = [dict(
    slug=SLUG,
    title="Tax for Business Owners and Professionals in India (2026): A Hub for Presumptive Tax (44AD, 44ADA, 44AE), Books of Accounts, Tax Audit and Profession-Wise Guides",
    em="the right presumptive scheme can replace a full audit - the wrong one invites a notice.",
    kicker="/ Shop owners, traders, doctors, lawyers, architects, freelancers, agents and drivers &middot; Income tax &middot; Updated 2026-12-01",
    lead=("<strong>Small businesses and professionals can often declare income on a presumptive basis instead of keeping full books: 44AD at 8% of turnover (6% for digital receipts) up to INR 3 crore, 44ADA at 50% of receipts up to INR 75 lakh for specified professions, and 44AE per vehicle for transporters. "
          "Not everyone qualifies - commission agents cannot use 44AD, and photographers and gig drivers fall under 44AD rather than 44ADA or 44AE. "
          "This hub maps each profession and scheme to a detailed guide.</strong>"),
    sections=[
        ("/ By profession", "Find your guide.",
         table(["Who", "Scheme (as on the linked guide)", "Guide"], [
             ["Shop owners and traders", "44AD - 8% / 6% digital, INR 3 crore limit", L("shop", "Shop owners")],
             ["Doctors", "44ADA - 50%, INR 75 lakh limit", L("doc", "Doctors")],
             ["Lawyers and advocates", "44ADA - 50%, INR 75 lakh limit", L("law", "Lawyers")],
             ["Architects and interior designers", "44ADA as a specified profession", L("arch", "Architects")],
             ["Photographers and event managers", "44AD, not 44ADA", L("photo", "Photographers")],
             ["Insurance and real estate agents", "44AD not allowed for commission", L("agent", "Agents")],
             ["Restaurants and cloud kitchens", "44AD; platform TDS", L("rest", "Restaurants")],
             ["Cab drivers and gig workers", "44AD, not 44AE", L("taxi", "Drivers and gig workers")],
             ["Tutors and coaching", "44AD vs 44ADA", L("tutor", "Tutors")],
             ["Transporters", "44AE - up to 10 goods carriages", L("44ae", "Section 44AE")],
             ["Freelancers", "44ADA vs actual profit", L("free", "Freelancer calculator")]])
         + ul("<strong>Books of accounts:</strong> limits under 44AA - see " + L("books", "books of accounts") + ".",
              "<strong>Tax audit:</strong> now section 63 with Form 26 - see " + L("f26", "Form 26") + " and " + L("aud", "audit applicability") + ".")),
        ("/ Choosing well", "Practical points.",
         ul("<strong>Check eligibility:</strong> the scheme depends on the activity, not just the turnover.",
            "<strong>Digital receipts:</strong> the lower 44AD rate applies only to qualifying digital receipts.",
            "<strong>Switching out:</strong> moving away from a presumptive scheme can have consequences in later years.",
            "<strong>TDS on receipts:</strong> match TDS credits with Form 26AS and AIS.",
            "<strong>Advance tax:</strong> presumptive taxpayers have their own instalment rule.",
            "<strong>Structure:</strong> firm, LLP or company may suit growing businesses - see " + L("plan", "tax planning for business owners") + ".")
         + call_box("business and professional tax", ["Scheme eligibility review",
                                                      "Books and audit applicability",
                                                      "TDS reconciliation",
                                                      "Advance tax",
                                                      "Return filing and notices"],
                    "Profession, receipts, digital share, TDS, last return.")
         + sources("Income-tax Act, 1961 sections 44AA, 44AB, 44AD, 44ADA and 44AE and Income-tax Act, 2025 equivalents as summarised on the linked Bharat Quantum Prospera guides (each built from statute text, Department material or two or more sources).")),
    ],
    faqs=[("What is the 44AD presumptive rate?", "8% of turnover, or 6% for qualifying digital receipts, up to the INR 3 crore limit described in the shop owners guide."),
          ("Who can use 44ADA?", "Specified professionals such as doctors, lawyers and architects, at 50% of receipts up to INR 75 lakh."),
          ("Can insurance or real estate agents use 44AD?", "No. Commission income is excluded, as the agents guide explains."),
          ("Which scheme applies to photographers?", "44AD, not 44ADA, as the photographers guide explains."),
          ("Which section replaced 44AB for tax audit?", "Section 63 of the Income-tax Act, 2025, with the audit report in Form 26."),
          ("What should I send to start?", "WhatsApp +91 78018 87130 or email info@bharatquantumprospera.com with your profession, receipts and TDS. Or book a call directly.")],
    related=[(P["shop"], "Income tax for shop owners"),
             (P["doc"], "Income tax for doctors"),
             (P["books"], "Books of accounts - 44AA"),
             (P["f26"], "Form 26 tax audit")],
    cta_h="Running a business or practice?", cta_b=C,
    keywords="presumptive taxation india, 44ad 8 percent 6 percent, 44ada 50 percent 75 lakh, 44ae transporters, books of accounts 44aa, tax audit form 26, income tax for doctors, income tax for lawyers, income tax for shop owners, professional tax hub india",
    desc="Tax for business owners and professionals in India: hub for presumptive schemes 44AD (8% / 6%, INR 3 crore), 44ADA (50%, INR 75 lakh), 44AE, books under 44AA, tax audit (section 63, Form 26) and guides for shop owners, doctors, lawyers, architects, photographers, agents, drivers and tutors.",
    howto={"name": "How to choose a presumptive tax scheme", "description": "Activity, limits, records, file.", "steps": [
        {"name": "Identify activity", "text": "Business, specified profession or transport."},
        {"name": "Check limits", "text": "Turnover or receipts against the scheme limit."},
        {"name": "Keep records", "text": "Books under 44AA where required; digital receipts."},
        {"name": "File", "text": "Correct ITR, TDS match and advance tax."}]})]

for p in PAGES:
    html = page(slug=p["slug"], title=p["title"], description=p["desc"], keywords=p["keywords"], hero_kicker=p["kicker"],
                hero_title_html=f'{p["title"]}, <em>{p["em"]}</em>', hero_lead=p["lead"], sections=p["sections"], faqs=p["faqs"],
                related=[(h, "Related", t) for h, t in p["related"]], cta_headline=p["cta_h"], cta_body=p["cta_b"], howto=p["howto"])
    write_page(p["slug"], html)
print("Batch TX complete")
