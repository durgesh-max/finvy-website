# -*- coding: utf-8 -*-
"""Batch RF (30 Nov 2026): GST on employer-employee items - notice pay recovery, canteen recoveries, gifts to employees, perquisites and
director remuneration - services by an employee to the employer in the course of employment are not supply (Schedule III); Circular
178/10/2022-GST (3 August 2022) - notice pay recovered for premature exit is not consideration for a supply, not taxable; Kerala High Court
(Manappuram Finance) applied it to earlier periods and refunds were allowed; Circular 172/04/2022-GST (6 July 2022) - perquisites provided
by the employer under the employment contract (for example canteen facilities, food, medical insurance) are not supply, and ITC on such
items is available only where the employer is bound to provide them under a law (section 17(5)(b) proviso) - recoveries from employees are
treated separately; Gujarat AAR (15 September 2022) - amounts recovered from employees for third-party canteen services not taxable, but
recovered from contractual workers taxable; canteen recoveries remain contested with conflicting rulings; gifts to employees - gifts up to
50,000 in value per employee in a year are not treated as supply under Schedule I (para 2 proviso) - and ITC on gifts is blocked (section
17(5)(h)); director remuneration - Circular 140/10/2020: remuneration to directors who are employees, booked as salary with TDS on salary,
is not taxable; the part not treated as salary (fees with TDS on professional fees) is taxable under reverse charge paid by the company;
independent / non-executive directors' sitting fees under reverse charge; corporate guarantees between related parties have specific
valuation rules (not covered in detail - see transfer pricing / GST pages).
Demand: sweep ac335 (30 Nov 2026), all 7 markets: 'gst on notice period recovery' (0.50), 'gst on diwali gifts to employees', 'gst input on
gifts to employees', 'is gst applicable on canteen services', 'gst on directors remuneration under reverse mechanism' (0.50); site covers
blocked credits, insurance claims and founder salary but no page on employee recoveries. HR, finance teams and CFOs need a CA.
User steer 26 Nov 2026.
Facts (verified by web search 30 Nov 2026 - GST Council copy of Circular 172/04/2022, ClearTax and Taxmann on employee perks circular,
Taxmann on Gujarat AAR canteen ruling, Conventus Law on canteen facilities, BDO and ClearTax on Circular 178/10/2022, Taxmann on High Court
no GST on notice pay, Taxguru on employee recoveries ambiguity); Circular 140/10/2020 and Schedule I gift proviso as stated in site pages /
statute. No prices or fees; no portal menu paths. advisory_lib.contact() is not used."""
import advisory_lib as A
from advisory_lib import ul, table, call_box, sources
from build_lib import page, write_page

A.UPDATED = "Last updated: 30 November 2026."
SLUG = "gst-on-notice-period-recovery-canteen-charges-gifts-to-employees-50000-perquisites-director-remuneration-reverse-charge-circular-178-172-140-2026"

C = ("WhatsApp +91 78018 87130 or email info@bharatquantumprospera.com with your employment contract terms on notice pay and perks, "
     "canteen arrangements and recoveries, employee gift policy and spend, director remuneration structure and TDS treatment, and any "
     "GST notice received. Or book a call directly.")
PAGES = [dict(
    slug=SLUG,
    title="GST on Notice Period Recovery, Canteen Charges, Gifts to Employees and Director Remuneration (2026): Circulars 178, 172 and 140 Explained",
    em="most employment items are outside GST - a few are not.",
    kicker="/ CFOs, HR and payroll teams, finance managers &middot; GST &middot; Updated 2026-11-30",
    lead=("<strong>Services by an employee to the employer are outside GST, and CBIC circulars have taken many employment items out of the net: notice pay recovery is not taxable, and perquisites given under the employment contract are not a supply. "
          "Gifts up to 50,000 per employee a year are not a supply either, though ITC on gifts is blocked. "
          "Director pay booked as salary is outside GST, but fees to directors outside salary are taxed under reverse charge - and canteen recoveries remain contested.</strong>"),
    sections=[
        ("/ Item-by-item position", "What CBIC and rulings say.",
         table(["Item", "GST position"], [
             ["Notice pay recovered from an exiting employee", "Not taxable - Circular 178/10/2022; Kerala HC allowed refunds"],
             ["Perquisites under the employment contract", "Not a supply - Circular 172/04/2022"],
             ["ITC on canteen, food, insurance for employees", "Only where the employer is bound by law to provide them"],
             ["Canteen recoveries from employees", "Contested - Gujarat AAR: employees not taxable, contract workers taxable"],
             ["Gifts to employees", "Up to 50,000 per employee a year not a supply; ITC on gifts blocked"],
             ["Director remuneration as salary", "Not taxable - Circular 140/10/2020"],
             ["Director fees outside salary / sitting fees", "Taxable under reverse charge - company pays"]])
         + ul("<strong>Contract matters:</strong> whether a perk is 'under the contract' drives both the supply question and ITC - document it in appointment letters and policies.",
              "<strong>Refunds:</strong> businesses that paid GST on notice pay earlier have claimed refunds based on the circular and the Kerala High Court ruling.")),
        ("/ Practical points", "Clean up payroll GST.",
         ul("<strong>Notice pay:</strong> stop charging GST on recoveries; review past payments for refund options.",
            "<strong>Canteen:</strong> separate employer-borne and employee-recovered portions; treat contract-worker recoveries carefully.",
            "<strong>Diwali gifts:</strong> track value per employee; above the limit, GST on the gift becomes relevant and ITC stays blocked.",
            "<strong>Directors:</strong> align GST with TDS - salary under TDS on salary is outside GST; fees under TDS on professional fees attract reverse charge.",
            "<strong>Reverse charge filings:</strong> pay RCM in cash and report it in GSTR-3B; claim ITC where eligible.",
            "<strong>Notices:</strong> audits often raise these items - reply with circulars and contract terms.")
         + call_box("Employee GST help", ["Payroll GST review",
                                          "Notice pay refund claims",
                                          "Canteen and perquisite structuring",
                                          "Director remuneration RCM compliance",
                                          "Replies to GST audit observations"],
                    "Contracts, canteen setup, gift policy, director pay, notices.")
         + sources("CGST Act Schedules I and III, section 17(5); CBIC Circulars 178/10/2022-GST, 172/04/2022-GST and 140/10/2020-GST; Kerala High Court (Manappuram Finance) as reported by Taxmann and Vatupdate; Gujarat AAR on canteen recoveries (Taxmann); BDO, ClearTax, Conventus Law and Taxguru analyses; site blocked credits, insurance claim GST, founder salary and Diwali bonus pages.")),
    ],
    faqs=[("Is GST payable on notice period recovery?", "No. Circular 178/10/2022 treats notice pay recovered from an exiting employee as not consideration for a supply. The Kerala High Court has applied it to earlier periods."),
          ("Is GST applicable on canteen charges recovered from employees?", "It is contested. A Gujarat AAR held recoveries from employees for third-party canteen services not taxable but recoveries from contract workers taxable."),
          ("Is GST payable on Diwali gifts to employees?", "Gifts up to 50,000 per employee in a year are not treated as a supply. ITC on gifts is blocked regardless."),
          ("Can a company claim ITC on employee perks?", "Only where the employer is bound to provide them under a law, such as statutory canteens. Otherwise ITC on food, canteen and similar items is blocked."),
          ("Is GST payable on director remuneration?", "Remuneration to directors booked as salary with TDS on salary is outside GST. Fees outside salary, including sitting fees, are taxable under reverse charge paid by the company."),
          ("What should I send to start?", "WhatsApp +91 78018 87130 or email info@bharatquantumprospera.com with contract terms, canteen setup, gift policy, director pay and any notice. Or book a call directly.")],
    related=[("gst-blocked-credits-section-17-5-itc-on-car-food-insurance-construction-csr-gifts-exceptions-2026.html", "GST blocked credits"),
             ("gst-on-insurance-claim-received-india-not-a-supply-motor-repair-circular-217-2024-itc-stock-loss-reversal-section-17-5-h-2026.html", "GST on insurance claims and compensation"),
             ("founder-salary-vs-dividend-india-private-limited-company-tax-director-remuneration-deemed-dividend-nri-founder-2026.html", "Director remuneration and founder salary"),
             ("diwali-2026-bonus-perquisite-tax-india.html", "Diwali bonus and perquisite tax")],
    cta_h="Payroll items and GST?", cta_b=C,
    keywords="gst on notice period recovery, gst on notice pay, circular 178/10/2022, gst on canteen charges recovered from employees, gst on gifts to employees 50000, gst input on diwali gifts, circular 172/04/2022 perquisites, gst on director remuneration reverse charge, circular 140/10/2020, gst on employee recoveries",
    desc="GST on employee items: notice pay recovery not taxable (Circular 178/10/2022, Kerala HC refunds); contractual perquisites not supply (Circular 172/04/2022), ITC only if legally bound; canteen recoveries contested (Gujarat AAR); gifts up to 50,000 per employee not supply, ITC blocked; director salary outside GST, fees under RCM (Circular 140/10/2020).",
    howto={"name": "How to review GST on employee items", "description": "List, classify, align, fix.", "steps": [
        {"name": "List items", "text": "Notice pay, canteen, gifts, perks, director pay."},
        {"name": "Classify", "text": "Apply Circulars 178, 172 and 140 and the gift limit."},
        {"name": "Align with payroll", "text": "Match GST treatment with contracts and TDS sections."},
        {"name": "Fix and claim", "text": "Pay RCM where due; claim refunds where GST was paid wrongly."}]})]

for p in PAGES:
    html = page(slug=p["slug"], title=p["title"], description=p["desc"], keywords=p["keywords"], hero_kicker=p["kicker"],
                hero_title_html=f'{p["title"]}, <em>{p["em"]}</em>', hero_lead=p["lead"], sections=p["sections"], faqs=p["faqs"],
                related=[(h, "Related", t) for h, t in p["related"]], cta_headline=p["cta_h"], cta_body=p["cta_b"], howto=p["howto"])
    write_page(p["slug"], html)
print("Batch RF complete")
