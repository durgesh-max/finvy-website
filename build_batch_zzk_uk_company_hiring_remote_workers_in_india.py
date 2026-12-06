# -*- coding: utf-8 -*-
"""Batch ZZK (7 Dec 2026): UK companies hiring remote workers in India - employee vs contractor vs EOR vs Indian subsidiary, PE risk, UK PAYE / NIC
and the UK-India Double Contributions Convention - priority sweep ac384 (7 Dec) found 'uk companies hiring remote workers in india' in all 7
markets (coverage 0.40); site has a generic foreign-company page but nothing UK-specific (foreign client / UK priority).
Verified / sourced: a remote worker's activities or home office may create a permanent establishment for the employer in the host country -
facts and circumstances; dependent agent risk where contracts are habitually concluded (Lewis Silkin 'Remote working overseas'; Tax Adviser
magazine); Employer of Record model where a local EOR employs the worker in India while the UK entity directs the work (Tax Adviser magazine
'The Employer of Record model', using a UK company and Indian worker example); UK PAYE obligations are tied to UK work and UK tax presence -
stated generally, no blanket rule asserted for a worker who never works in the UK; UK-India Double Contributions Convention in force from 15 July
2026 for assignments starting on or after that date, keeping home-country social security for posted workers; it does not cover benefits such
as State Pension (GOV.UK DCC explainer; ICAEW; CIPP; KPMG; WTW) - maximum period NOT stated (sources differ: 36 vs 60 months); salary for work
done in India taxable in India per site page; India-UK DTAA PE per site page. No fees."""
import advisory_lib as A
from advisory_lib import ul, table, call_box, sources
from build_lib import page, write_page

A.UPDATED = "Last updated: 7 December 2026."
SLUG = "uk-companies-hiring-remote-workers-in-india-2026-employee-vs-contractor-vs-eor-vs-subsidiary-permanent-establishment-paye-uk-india-double-contributions-convention"

P = {
    "generic": "foreign-company-remote-employee-india-pe-risk-eor-contractor-subsidiary-2026.html",
    "ssa": "india-social-security-agreements-list-2026-uk-double-contributions-convention-us-totalization-certificate-of-coverage.html",
    "dtaa": "india-uk-tax-treaty-dtaa.html",
    "eor": "employer-of-record-india-hire-from-abroad.html",
    "salary": "salary-from-foreign-employer-while-living-in-india-tax-2026-remote-employee-advance-tax-no-tds-foreign-tax-credit-rsu-schedule-fa.html",
    "entry": "india-entry-structure-chooser-subsidiary-llp-branch-liaison-eor-foreign-company-2026.html",
    "ceta": "india-uk-ceta-implementation-operational-2026.html",
    "ukclients": "indian-ca-for-clients-in-uk.html",
}
def L(k, t):
    return f'<a href="{P[k]}">{t}</a>'

C = ("WhatsApp +91 78018 87130 or email info@bharatquantumprospera.com with the role, where the person will live and work, whether they will sign "
     "contracts or meet Indian customers, the expected headcount, and how long you plan to stay in India. Or book a call directly.")
PAGES = [dict(
    slug=SLUG,
    title="UK Companies Hiring Remote Workers in India (2026): Employee vs Contractor vs Employer of Record vs Indian Subsidiary, Permanent Establishment Risk, UK PAYE and the UK-India Double Contributions Convention",
    em="the hiring route decides who runs payroll, who carries the tax risk, and whether the UK company becomes taxable in India.",
    kicker="/ UK companies, UK founders and UK accounting practices hiring people based in India &middot; Cross-border hiring &middot; Updated 2026-12-07",
    lead=("<strong>A UK company can engage someone in India in four main ways: as an independent contractor, as a direct employee of the UK company, through an Employer of Record (EOR) in India that employs the person while the UK company directs the work, or through its own Indian subsidiary. "
          "The choice matters on both sides. In India, salary for work done in India is taxable there, Indian labour and payroll rules may apply, and a worker who concludes contracts or works from a fixed place for the UK business can create a permanent establishment, making part of the UK company's profit taxable in India under the India-UK tax treaty. "
          "In the UK, PAYE and National Insurance follow UK work and UK tax presence, so a fully India-based worker needs a specific review. "
          "For employees posted between the two countries, the UK-India Double Contributions Convention, in force from 15 July 2026, lets assignments starting on or after that date stay in the home social security scheme. "
          "CA Durgesh Chavda's team helps UK businesses pick the route, check the permanent establishment exposure and run Indian payroll or the subsidiary compliance.</strong>"),
    sections=[
        ("/ The four routes compared", "General position - the facts of each role decide.",
         table(["Route", "Who employs and pays", "Main points"], [
             ["Independent contractor", "Person invoices the UK company", "Simple; misclassification and dependent agent risk if the role looks like employment or sales"],
             ["Direct employee of the UK company", "UK company, without an Indian entity", "Indian tax on salary, payroll and labour rules; higher permanent establishment risk"],
             ["Employer of Record", "Indian EOR employs; UK company directs", "Indian payroll handled locally; permanent establishment risk reduced but not removed"],
             ["Indian subsidiary", "Indian company of the UK group", "Full Indian payroll and compliance; transfer pricing on charges to the UK parent; scales best"]])
         + ul("<strong>Permanent establishment:</strong> a home office used for the business, or a worker who habitually concludes contracts, can create one - see the " + L("dtaa", "India-UK tax treaty") + ".",
              "<strong>Worker's own tax:</strong> see " + L("salary", "salary from a foreign employer while living in India") + ".",
              "<strong>All foreign employers:</strong> see " + L("generic", "foreign company with remote employees in India") + ".")),
        ("/ UK-side points and social security", "Checks before the first payslip.",
         ul("<strong>UK PAYE and NIC:</strong> these follow UK workdays and UK tax presence - confirm the position for a worker who never works in the UK, and for any UK visits.",
            "<strong>Posted workers:</strong> the UK-India Double Contributions Convention applies from 15 July 2026 to assignments starting on or after that date; it does not cover benefits such as the State Pension - see " + L("ssa", "India social security agreements") + ".",
            "<strong>EOR contracts:</strong> check IP assignment, data protection and who signs with customers - see " + L("eor", "Employer of Record in India") + ".",
            "<strong>Growing headcount:</strong> compare a subsidiary, LLP or branch - see the " + L("entry", "India entry structure chooser") + ".",
            "<strong>Trade deal context:</strong> see " + L("ceta", "India-UK CETA implementation") + ".",
            "<strong>UK firms working with an Indian CA:</strong> see " + L("ukclients", "Indian CA for UK clients") + ".")
         + call_box("UK hiring in India", ["Route choice and permanent establishment review",
                                            "Contractor agreements and classification checks",
                                            "Indian subsidiary set-up and payroll",
                                            "Transfer pricing for intercompany charges",
                                            "Social security coverage for posted staff"],
                    "Role, location, contracts, headcount, timeline.")
         + sources("Lewis Silkin - Remote working overseas (permanent establishment and home office risk); Tax Adviser magazine - The Employer of Record model and fully remote working; GOV.UK - UK-India Double Contributions Convention explainer; ICAEW and CIPP on the convention in force from 15 July 2026; KPMG and WTW alerts; site guides on the India-UK tax treaty and remote employees.")),
    ],
    faqs=[("Can a UK company hire an employee in India without an Indian entity?", "Yes, it can employ directly, but it then faces Indian tax, payroll and labour obligations and a higher permanent establishment risk; many use an Employer of Record or a subsidiary instead."),
          ("Does a remote worker in India create a permanent establishment for a UK company?", "It can - for example where the person works from a fixed place used for the business or habitually concludes contracts for the UK company. It depends on the facts and the India-UK tax treaty."),
          ("Is an Employer of Record safer than direct employment?", "An EOR runs Indian payroll and employment compliance, which reduces some risks, but permanent establishment risk can remain if the worker sells or signs contracts for the UK company."),
          ("Does UK PAYE apply to a worker based in India?", "PAYE follows UK work and UK tax presence; a worker who never works in the UK needs a specific review, including any UK visits."),
          ("What changed on 15 July 2026 for social security?", "The UK-India Double Contributions Convention came into force, letting employees posted between the countries on assignments starting from that date stay in their home scheme."),
          ("What should I send to start?", "WhatsApp +91 78018 87130 or email info@bharatquantumprospera.com with the role, location and expected headcount. Or book a call directly.")],
    related=[(P["generic"], "Foreign company with remote employees in India"),
             (P["eor"], "Employer of Record in India"),
             (P["dtaa"], "India-UK tax treaty"),
             (P["ssa"], "India social security agreements")],
    cta_h="Hiring in India from the UK?", cta_b=C,
    keywords="uk companies hiring remote workers in india, uk company hire employee in india, uk company employer of record india, uk company permanent establishment india, uk paye employee working in india, uk india double contributions convention, uk company contractor india, uk company india subsidiary payroll, hire indian developers uk company, uk ltd remote employee india tax",
    desc="UK companies hiring remote workers in India (2026): contractor vs direct employee vs Employer of Record vs Indian subsidiary, permanent establishment risk under the India-UK treaty, UK PAYE checks, and the UK-India Double Contributions Convention in force from 15 July 2026.",
    howto={"name": "How a UK company should hire in India", "description": "Define, assess, choose, set up.", "steps": [
        {"name": "Define", "text": "Define the role, location, duration and whether the person deals with customers or contracts."},
        {"name": "Assess", "text": "Assess permanent establishment, classification and UK PAYE exposure."},
        {"name": "Choose", "text": "Choose contractor, direct employment, Employer of Record or an Indian subsidiary."},
        {"name": "Set up", "text": "Put contracts, Indian payroll or entity compliance and transfer pricing in place."}]})]

for p in PAGES:
    html = page(slug=p["slug"], title=p["title"], description=p["desc"], keywords=p["keywords"], hero_kicker=p["kicker"],
                hero_title_html=f'{p["title"]}, <em>{p["em"]}</em>', hero_lead=p["lead"], sections=p["sections"], faqs=p["faqs"],
                related=[(h, "Related", t) for h, t in p["related"]], cta_headline=p["cta_h"], cta_body=p["cta_b"], howto=p["howto"])
    write_page(p["slug"], html)
print("Batch ZZK complete")
