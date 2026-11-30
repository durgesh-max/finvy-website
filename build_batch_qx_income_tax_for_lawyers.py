# -*- coding: utf-8 -*-
"""Batch QX (30 Nov 2026): Income tax for lawyers and advocates in India - legal profession is a specified profession (old section
44AA(1)); presumptive taxation under old section 44ADA at 50% of gross receipts up to 50 lakh, or 75 lakh where cash receipts are within
5%, with option to declare higher; use 44ADA, not 44AD - Business Today (September 2025) reported scrutiny where 194J TDS appears but income
is offered under 44AD; outside presumptive scheme: books under 44AA and ITR-3, tax audit where professional receipts exceed the old
section 44AB limit; TDS on professional fees at 10% under old section 194J by payers required to deduct (individual / HUF clients not
liable to audit generally do not deduct) - threshold not quoted; full receipts must be reported whether or not TDS is deducted; match AIS /
26AS; advance tax (presumptive filers pay in one instalment by 15 March); expenses: chamber rent, clerk salary, library, travel,
professional subscriptions under regular method; GST: legal services by an individual advocate or firm to a business entity are taxed
under reverse charge (recipient pays) - Notification 13/2017-CT(Rate), with exemptions for individuals / smaller entities (see GST legal
services page); retainer from a law firm - check salary vs professional fee; architects, engineers, CAs and other specified professions
follow the same 44ADA framework; from Tax Year 2026-27 these provisions continue under new section numbers of the Income-tax Act, 2025.
Demand: sweep ac332 (30 Nov 2026), all 7 markets: 'tax for lawyers in india', 'taxation for lawyers in india' (0.50); site has GST on
legal services and income tax for doctors but no income tax page for lawyers. Advocates and law firm associates need a CA.
User steer 26 Nov 2026.
Facts (verified by web search 30 Nov 2026 - Income Tax Department pages on 44ADA, 194J and presumptive taxation, Motilal Oswal on 44ADA,
Business Today (September 2025) on 44AD vs 44ADA scrutiny, Business Standard on TDS section not deciding regime, Taxgarden, Taxclue and
Taxguru guides on income tax for lawyers). 194J threshold not quoted; no prices or fees; no portal menu paths. advisory_lib.contact() is
not used."""
import advisory_lib as A
from advisory_lib import ul, table, call_box, sources
from build_lib import page, write_page

A.UPDATED = "Last updated: 30 November 2026."
SLUG = "income-tax-for-lawyers-advocates-india-section-44ada-presumptive-50-percent-75-lakh-194j-tds-gst-reverse-charge-itr-4-itr-3-2026"

C = ("WhatsApp +91 78018 87130 or email info@bharatquantumprospera.com with your professional receipts for the year (with cash share), "
     "Form 26AS / AIS, chamber and practice expenses, any retainer or associate arrangement, last year's ITR and GST position. "
     "Or book a call directly.")
PAGES = [dict(
    slug=SLUG,
    title="Income Tax for Lawyers and Advocates in India (2026): Section 44ADA at 50%, the 75 Lakh Limit, TDS Under 194J, GST Reverse Charge and Which ITR",
    em="a specified profession with a simple route - if you use the right section.",
    kicker="/ Advocates, law firm associates, legal consultants &middot; Income tax &middot; Updated 2026-11-30",
    lead=("<strong>Legal practice is a specified profession, so advocates can declare 50% of gross receipts as income under section 44ADA when receipts are within 50 lakh - or 75 lakh where cash receipts are within 5% - without detailed books or audit. "
          "Use 44ADA, not 44AD: returns showing 194J TDS but income under 44AD have drawn scrutiny. "
          "GST on legal services to business entities is usually paid by the client under reverse charge.</strong>"),
    sections=[
        ("/ How advocates are taxed", "Key rules.",
         table(["Point", "Position"], [
             ["Profession type", "Specified profession (books rules under old section 44AA)"],
             ["Presumptive option", "50% of gross receipts under old section 44ADA - receipts up to 50 lakh, or 75 lakh with cash up to 5%"],
             ["Regular method", "Books, actual expenses, ITR-3; tax audit above the statutory receipts limit"],
             ["TDS on fees", "10% under old section 194J by payers required to deduct"],
             ["GST", "Reverse charge on services to business entities - client pays"],
             ["From Tax Year 2026-27", "Continues under new section numbers of the Income-tax Act, 2025"]])
         + ul("<strong>Report all receipts:</strong> fees from individual clients often carry no TDS but are still income.",
              "<strong>Other specified professions:</strong> architects, engineers, chartered accountants, interior designers and similar professionals follow the same 44ADA framework.")),
        ("/ Practical points", "Avoid notices, pay the right tax.",
         ul("<strong>Choose the method:</strong> presumptive suits low-expense practices; chambers with staff and rent may pay less on actual profit with books.",
            "<strong>Match AIS / 26AS:</strong> receipts with 194J TDS must be offered as professional income - mismatches trigger notices.",
            "<strong>Advance tax:</strong> presumptive filers can pay advance tax in one instalment by 15 March; others pay quarterly.",
            "<strong>Associates and retainers:</strong> check whether the arrangement is salary or professional fee - it changes TDS and deductions.",
            "<strong>GST registration:</strong> usually not needed when all clients pay under reverse charge, but check forward-charge situations.",
            "<strong>Regime choice:</strong> compare old and new regimes; switching rules are stricter for professional income.")
         + call_box("Lawyer tax help", ["44ADA vs regular method comparison",
                                        "ITR-4 / ITR-3 filing",
                                        "AIS and 194J TDS reconciliation",
                                        "Advance tax planning",
                                        "GST position review"],
                    "Receipts, AIS, expenses, retainer terms, last ITR, GST.")
         + sources("Income-tax Act, 1961 and Income-tax Act, 2025; Income Tax Department pages on section 44ADA, presumptive taxation and section 194J; Business Today (September 2025) on 44AD vs 44ADA scrutiny; Business Standard on TDS and tax regime; Motilal Oswal, Taxgarden, Taxclue and Taxguru notes; CGST rate notification 13/2017 on reverse charge; site GST on legal services, income tax for doctors and books of accounts pages.")),
    ],
    faqs=[("Can lawyers use presumptive taxation?", "Yes. Legal practice is a specified profession, so advocates can declare 50% of gross receipts as income under section 44ADA within the receipts limit (50 lakh, or 75 lakh where cash receipts are within 5%)."),
          ("Should an advocate use 44AD or 44ADA?", "44ADA. Professional income does not belong under 44AD, and returns showing 194J TDS with income under 44AD have faced scrutiny."),
          ("What is the TDS rate on lawyers' fees?", "10% under old section 194J, deducted by payers who are required to deduct. Individual clients not liable to audit generally do not deduct."),
          ("Do lawyers pay GST?", "Legal services by an advocate or firm to a business entity are taxed under reverse charge, so the client pays GST. Other situations need checking."),
          ("Which ITR should a lawyer file?", "ITR-4 under the presumptive scheme where eligible, otherwise ITR-3 with books of account."),
          ("What should I send to start?", "WhatsApp +91 78018 87130 or email info@bharatquantumprospera.com with receipts, AIS, expenses, retainer terms, last ITR and GST position. Or book a call directly.")],
    related=[("gst-on-legal-services-india-advocate-rcm-18-percent-business-entity-exemption-entry-45-senior-advocate-arbitral-tribunal-2026.html", "GST on legal services"),
             ("income-tax-for-doctors-india-2026-section-44ada-presumptive-50-percent-75-lakh-tax-audit-books-44aa-consultant-tds-salaried-doctor-itr.html", "Income tax for doctors"),
             ("books-of-accounts-for-sole-proprietorship-india-section-44aa-limits-2-5-lakh-25-lakh-specified-profession-rule-6f-retention-penalty-271a-2026.html", "Books of accounts and specified professions"),
             ("freelancer-tax-calculator-india-2026-27-section-44ada-new-old-regime-87a-advance-tax.html", "Section 44ADA tax calculator")],
    cta_h="Practising law and filing taxes?", cta_b=C,
    keywords="income tax for lawyers in india, taxation for lawyers in india, advocate income tax, 44ada for advocates, lawyer presumptive taxation, 194j tds on legal fees, gst reverse charge advocate, itr for lawyers, 44ad vs 44ada lawyer, tax for architects india",
    desc="Income tax for lawyers and advocates: specified profession; 44ADA presumptive at 50% of receipts up to 50 lakh (75 lakh with cash up to 5%); use 44ADA not 44AD; regular books and ITR-3 otherwise; 10% TDS under 194J; GST reverse charge for business clients; advance tax and regime points.",
    howto={"name": "How advocates should file income tax", "description": "Total, choose, reconcile, file.", "steps": [
        {"name": "Total receipts", "text": "All fees, with and without TDS; note cash share."},
        {"name": "Choose the method", "text": "44ADA at 50% or regular books with actual expenses."},
        {"name": "Reconcile TDS", "text": "Match 194J TDS in AIS / 26AS with receipts."},
        {"name": "File the right ITR", "text": "ITR-4 for presumptive, ITR-3 otherwise; pay advance tax."}]})]

for p in PAGES:
    html = page(slug=p["slug"], title=p["title"], description=p["desc"], keywords=p["keywords"], hero_kicker=p["kicker"],
                hero_title_html=f'{p["title"]}, <em>{p["em"]}</em>', hero_lead=p["lead"], sections=p["sections"], faqs=p["faqs"],
                related=[(h, "Related", t) for h, t in p["related"]], cta_headline=p["cta_h"], cta_body=p["cta_b"], howto=p["howto"])
    write_page(p["slug"], html)
print("Batch QX complete")
