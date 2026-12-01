# -*- coding: utf-8 -*-
"""Batch VA (1 Dec 2026): Is disability pension of armed forces personnel taxable in 2026? Verified from 2+ sources: government Lok Sabha
reply dated 23 March 2026 - no discontinuation of the disability pension exemption; Finance Bill 2026 proposed an explicit exemption for
disability pension under the Income-tax Act, 2025 (Taxscan; StaffNews; taxguru); scope as reported - armed forces personnel invalided out of
service on account of bodily disability attributable to or aggravated by service, covering both service element and disability element,
from tax year 2026-27, and reported to extend to paramilitary personnel (Taxscan Budget 2026 report; taxguru; taxheal); contested reading -
some outlets report personnel who retire on superannuation with a disability lose the exemption (Free Press Journal; Tribune; Moneylife) -
attributed as a dispute. Enacted text of the Schedule III entry and any CBDT circular not confirmed - stated. General pension tax per site
pension page. No fees; no amounts."""
import advisory_lib as A
from advisory_lib import ul, table, call_box, sources
from build_lib import page, write_page

A.UPDATED = "Last updated: 1 December 2026."
SLUG = "is-disability-pension-taxable-armed-forces-2026-income-tax-act-2025-exemption-invalided-out-service-element-disability-element-superannuation-dispute"

P = {
    "pen": "is-income-tax-applicable-on-pension-india-2026-standard-deduction-commuted-pension-exemption-family-pension-senior-citizen-75-no-itr.html",
    "ret": "retirement-tax-hub-india-2026-gratuity-leave-encashment-vrs-pension-pf-withdrawal-superannuation-senior-citizen-75-no-itr.html",
    "dis": "disability-medical-tax-deductions-india-2026-80u-now-section-154-80dd-now-127-80ddb-now-128-75000-125000-severe-disability-specified-diseases-old-regime.html",
    "ref": "itr-refund-delayed-2026-why-and-what-to-do.html",
    "rect": "rectification-under-section-154-income-tax-now-section-287-time-limit-online-request-format-2026.html",
}
def L(k, t):
    return f'<a href="{P[k]}">{t}</a>'

C = ("WhatsApp +91 78018 87130 or email info@bharatquantumprospera.com with your pension payment order, disability and invaliding or "
     "retirement documents, Form 130 or pension slips and any notice received. Or book a call directly.")
PAGES = [dict(
    slug=SLUG,
    title="Is Disability Pension Taxable for Armed Forces Personnel in 2026? Exemption under the Income-tax Act 2025, Invalided-Out vs Superannuation and What Veterans Should Check",
    em="the exemption continues for those invalided out - but retirees with disability should check their case.",
    kicker="/ Armed forces veterans, paramilitary personnel and their families &middot; Income tax &middot; Updated 2026-12-01",
    lead=("<strong>Disability pension for armed forces personnel remains exempt for those invalided out of service because of a disability attributable to or aggravated by service. "
          "In a Lok Sabha reply on 23 March 2026 the government said there is no discontinuation of the exemption, and the Finance Bill 2026 proposed an explicit exemption under the Income-tax Act, 2025, covering both the service element and the disability element, from tax year 2026-27, as reported. "
          "Some reports say personnel who retire on superannuation with a disability fall outside the exemption - that reading is disputed, so check your own pension order.</strong>"),
    sections=[
        ("/ The position at a glance", "As reported.",
         table(["Point", "Position"], [
             ["Government statement", "Lok Sabha reply, 23 March 2026 - no discontinuation of the exemption"],
             ["Finance Bill 2026", "Explicit disability pension exemption under the Income-tax Act 2025"],
             ["Who is covered", "Personnel invalided out due to disability attributable to or aggravated by service"],
             ["What is covered", "Service element and disability element of the pension"],
             ["From", "Tax year 2026-27 (1 April 2026)"],
             ["Paramilitary", "Reported to be covered as well"],
             ["Disputed", "Retirement on superannuation with a disability - some reports say not covered"]])
         + ul("<strong>Enacted text:</strong> confirm the final Schedule entry and any CBDT circular before filing.",
              "<strong>Other pension:</strong> ordinary pension is taxable as salary - see " + L("pen", "pension tax") + ".",
              "<strong>Personal disability deduction:</strong> a separate deduction may apply in the old regime - see " + L("dis", "disability deductions") + ".")),
        ("/ What veterans should do", "Practical points.",
         ul("<strong>Read your pension order:</strong> note whether you were invalided out and how the disability element is described.",
            "<strong>Check TDS:</strong> make sure the pension disbursing authority applies the exemption correctly.",
            "<strong>Excess TDS:</strong> claim a refund through the return - see " + L("ref", "refund delays") + ".",
            "<strong>Wrong demand:</strong> mistakes in processing can be fixed by " + L("rect", "rectification") + ".",
            "<strong>Retirement planning:</strong> see the " + L("ret", "retirement tax hub") + ".",
            "<strong>Keep documents:</strong> invaliding board findings, pension payment order and correspondence.")
         + call_box("disability pension tax", ["Exemption eligibility review",
                                               "TDS and Form 130 check",
                                               "Return filing with exemption",
                                               "Refund claims",
                                               "Notice replies"],
                    "Pension order, disability documents, pension slips, notices.")
         + sources("Lok Sabha reply (23 March 2026) on disability pension exemption; Finance Bill 2026 / Income-tax Act 2025; Taxscan, StaffNews, taxguru, taxheal, Free Press Journal, The Tribune, Moneylife.")),
    ],
    faqs=[("Is disability pension of armed forces personnel taxable in 2026?", "It remains exempt for personnel invalided out due to service-attributable disability, as reported; check your pension order."),
          ("Did the government withdraw the disability pension exemption?", "In a Lok Sabha reply on 23 March 2026 the government said there is no discontinuation."),
          ("Does the exemption cover both service and disability elements?", "As reported for those invalided out, yes - both elements are covered."),
          ("What about those who retired on superannuation with a disability?", "Some reports say they are not covered - the position is disputed, so take advice on your case."),
          ("Does the exemption apply to paramilitary personnel?", "It is reported to extend to paramilitary personnel as well."),
          ("What should I send to start?", "WhatsApp +91 78018 87130 or email info@bharatquantumprospera.com with your pension order and pension slips. Or book a call directly.")],
    related=[(P["pen"], "Is pension taxable?"),
             (P["ret"], "Retirement tax hub"),
             (P["dis"], "Disability and medical deductions"),
             (P["rect"], "Rectification of demands")],
    cta_h="Veteran with a disability pension?", cta_b=C,
    keywords="disability pension taxable 2026, armed forces disability pension income tax, disability pension exemption income tax act 2025, invalided out disability pension tax, superannuation disability pension tax, war injury pension tax, paramilitary disability pension tax, lok sabha disability pension exemption, veterans pension tax india, disability element service element tax",
    desc="Disability pension for armed forces personnel in 2026: exemption continues for those invalided out due to service-attributable disability (government Lok Sabha reply, 23 March 2026; Finance Bill 2026 explicit exemption under the 2025 Act), covering service and disability elements; superannuation cases disputed.",
    howto={"name": "How veterans can check disability pension tax", "description": "Read, check, file, fix.", "steps": [
        {"name": "Read", "text": "Check your pension order for invaliding and disability details."},
        {"name": "Check", "text": "Confirm TDS treatment with the disbursing authority."},
        {"name": "File", "text": "Claim the exemption correctly in your return."},
        {"name": "Fix", "text": "Claim refunds or rectify wrong demands."}]})]

for p in PAGES:
    html = page(slug=p["slug"], title=p["title"], description=p["desc"], keywords=p["keywords"], hero_kicker=p["kicker"],
                hero_title_html=f'{p["title"]}, <em>{p["em"]}</em>', hero_lead=p["lead"], sections=p["sections"], faqs=p["faqs"],
                related=[(h, "Related", t) for h, t in p["related"]], cta_headline=p["cta_h"], cta_body=p["cta_b"], howto=p["howto"])
    write_page(p["slug"], html)
print("Batch VA complete")
