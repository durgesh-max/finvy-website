# -*- coding: utf-8 -*-
"""Batch SM (1 Dec 2026): MSME Form 1 - half-yearly return of outstanding payments to micro and small enterprise suppliers, under the
Specified Companies (Furnishing of information about payment to micro and small enterprise suppliers) Order, 2019 (Companies Act section
405), amended with effect from 15 July 2024 (S.O. 2751(E)) - KPMG First Notes Aug 2024, Taxmann, TaxGuru, Mondaq, Fox Mandal, Tally,
KNN India, StudyCafe. Applicability after the amendment: specified companies with payments pending to any micro or small enterprise for
more than 45 days from acceptance / deemed acceptance of goods or services (KPMG). Due dates: 31 October (April-September) and 30 April
(October-March) - consistent (ClearTax, Bajaj, IndiaFilings, TaxGuru, Legalwiz, Tally). Revised form adds ageing of dues and details of
amounts paid, including within 45 days / via TReDS (KPMG, other sources); TaxGuru questions whether the paid-within-45-days table fits the
order - noted. Link to the income-tax rule allowing deduction for MSE dues only when paid within the MSMED Act limit (site 43B(h) page;
continues under the Income-tax Act, 2025 - no new section number asserted). Penalties not asserted. Demand: companies buying from MSEs,
foreign-owned subsidiaries; half-yearly recurring compliance. User steer 26 Nov 2026. No fees."""
import advisory_lib as A
from advisory_lib import ul, table, call_box, sources
from build_lib import page, write_page

A.UPDATED = "Last updated: 1 December 2026."
SLUG = "msme-form-1-half-yearly-return-outstanding-payments-micro-small-enterprises-45-days-due-31-october-30-april-revised-form-2024-ageing"

C = ("WhatsApp +91 78018 87130 or email info@bharatquantumprospera.com with your supplier list with Udyam status, open invoices with "
     "acceptance dates, payments made in the half-year, and your last MSME Form 1 filing. Or book a call directly.")
PAGES = [dict(
    slug=SLUG,
    title="MSME Form 1 (2026): Half-Yearly Return for Dues to Micro and Small Suppliers over 45 Days, Due 31 October and 30 April, Revised Form with Ageing",
    em="a ROC filing that now mirrors your MSME payment discipline.",
    kicker="/ Companies buying from MSEs, startups and foreign-owned subsidiaries in India &middot; Company law compliance &middot; Updated 2026-12-01",
    lead=("<strong>Companies that owe micro or small enterprise suppliers for more than 45 days from acceptance of goods or services must file MSME Form 1 with the Registrar of Companies twice a year - by 31 October for April-September and by 30 April for October-March. "
          "Since 15 July 2024 the revised form asks for the ageing of outstanding dues and details of payments made. "
          "The same 45-day discipline drives the income-tax rule that allows a deduction for MSE dues only when paid on time.</strong>"),
    sections=[
        ("/ The filing", "MSME Form 1 at a glance.",
         table(["Point", "Position (as reported)"], [
             ["Basis", "Specified Companies Order, 2019 under section 405 of the Companies Act"],
             ["Who files", "Companies with payments to micro or small suppliers pending over 45 days"],
             ["April - September", "File by 31 October"],
             ["October - March", "File by 30 April"],
             ["Revised form", "From 15 July 2024 - ageing of dues and payment details"],
             ["Suppliers covered", "Micro and small enterprises only"]])
         + ul("<strong>45 days:</strong> counted from acceptance or deemed acceptance of the goods or services.",
              "<strong>Scope debate:</strong> the revised form also asks about payments made within 45 days; one commentator questions whether that fits the order.",
              "<strong>Not covered here:</strong> penalty amounts were not consistently stated in the sources reviewed.")),
        ("/ Company checklist", "Getting it right every half-year.",
         ul("<strong>Tag suppliers:</strong> record Udyam status and category (micro, small, medium) in the vendor master.",
            "<strong>Track acceptance dates:</strong> the 45-day clock runs from acceptance, not the invoice date alone.",
            "<strong>Run the ageing:</strong> list dues over 45 days at each half-year end.",
            "<strong>File on time:</strong> 31 October and 30 April.",
            "<strong>Align with tax:</strong> dues to MSEs not paid in time can also cost the income-tax deduction - see the linked guide.",
            "<strong>Recovery exposure:</strong> suppliers can seek interest through MSEFC / Samadhan - see the linked guide.")
         + call_box("MSME Form 1 and MSE payments", ["Vendor MSME classification",
                                                     "Half-yearly ageing and filing",
                                                     "43B(h) tax impact review",
                                                     "Samadhan claim responses",
                                                     "Payment process fixes"],
                    "Supplier list, open invoices, acceptance dates, payments, last filing.")
         + sources("Specified Companies (Furnishing of information about payment to micro and small enterprise suppliers) Order, 2019 and amendment of 15 July 2024 (S.O. 2751(E)); Companies Act, 2013 section 405; MSMED Act, 2006; KPMG First Notes (August 2024), Taxmann, TaxGuru, Mondaq, Fox Mandal, Tally, KNN India, StudyCafe, ClearTax, IndiaFilings, Legalwiz; site 43B(h) and MSME delayed payment pages.")),
    ],
    faqs=[("Who must file MSME Form 1?", "Companies with payments to micro or small enterprise suppliers pending for more than 45 days from acceptance of goods or services."),
          ("What are the MSME Form 1 due dates?", "31 October for April-September and 30 April for October-March."),
          ("What changed in MSME Form 1 in 2024?", "From 15 July 2024 the revised form asks for the ageing of outstanding dues and details of payments made."),
          ("Are medium enterprises covered by MSME Form 1?", "No. It covers dues to micro and small enterprises only."),
          ("How does MSME Form 1 relate to section 43B(h)?", "Both turn on paying MSEs within the MSMED Act limit; late dues can also cost the income-tax deduction."),
          ("What should I send to start?", "WhatsApp +91 78018 87130 or email info@bharatquantumprospera.com with supplier list, open invoices and acceptance dates. Or book a call directly.")],
    related=[("section-43b-h-year-2-impact-buyers-mse-india.html", "Section 43B(h) - impact on buyers"),
             ("msme-delayed-payment-recovery-samadhan-msefc-45-days-section-15-16-interest-3x-bank-rate-2026.html", "MSME delayed payment recovery"),
             ("company-annual-filing-india-2026-aoc-4-mgt-7-due-date-fee-waiver-circular-05-2026-ccfs-status-check.html", "Company annual filing"),
             ("company-secretarial-services-india-remote.html", "Company secretarial services")],
    cta_h="Owe MSE suppliers past 45 days?", cta_b=C,
    keywords="msme form 1, msme form 1 due date, msme 1 half yearly return, msme form 1 31 october, msme form 1 30 april, revised msme form 1 2024, msme form 1 ageing, specified companies order msme, payment to micro small enterprises 45 days, msme form 1 applicability",
    desc="MSME Form 1 (2026): half-yearly ROC return for dues to micro and small suppliers pending over 45 days - due 31 October (April-September) and 30 April (October-March); revised form from 15 July 2024 with ageing and payment details; link to 43B(h) and MSEFC recovery.",
    howto={"name": "How to file MSME Form 1", "description": "Tag, track, age, file.", "steps": [
        {"name": "Tag suppliers", "text": "Udyam category in the vendor master."},
        {"name": "Track acceptance", "text": "Record acceptance dates for each invoice."},
        {"name": "Run ageing", "text": "Dues over 45 days at half-year end."},
        {"name": "File", "text": "By 31 October and 30 April."}]})]

for p in PAGES:
    html = page(slug=p["slug"], title=p["title"], description=p["desc"], keywords=p["keywords"], hero_kicker=p["kicker"],
                hero_title_html=f'{p["title"]}, <em>{p["em"]}</em>', hero_lead=p["lead"], sections=p["sections"], faqs=p["faqs"],
                related=[(h, "Related", t) for h, t in p["related"]], cta_headline=p["cta_h"], cta_body=p["cta_b"], howto=p["howto"])
    write_page(p["slug"], html)
print("Batch SM complete")
