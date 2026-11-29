# -*- coding: utf-8 -*-
"""Batch NM (29 Nov 2026): GST on manpower supply and labour contractor services in India - 18% under forward charge for
staffing / manpower supply; reverse charge only for security services supplied by a person other than a body corporate to a
registered person (entry 14 of Notification 13/2017-CT(R), from 1 January 2019); value includes salaries and statutory dues
recovered; exemptions only where a specific entry applies (pure services to government / local bodies for functions entrusted to
panchayats or municipalities; security, cleaning and housekeeping for schools up to higher secondary under the education entry);
supplies to hospitals generally taxable; TDS under section 194C.
Demand: sweep ac299 (29 Nov 2026), all 7 markets: 'gst on manpower supply services under rcm', 'gst on manpower supply rcm',
'gst on manpower supply to hospital', 'gst on manpower supply to school', 'gst on labour supply contractor' (coverage 0.50). No
manpower GST page on the site. Staffing agencies, facility management firms and businesses using contract labour need advice.
User steer 26 Nov 2026.
Facts (verified by web search 29 Nov 2026 - Taxscan and ClearTax on RCM for security services, TaxGuru, taxclue guides on
manpower and labour contractor GST, AAR ruling on manpower supply to a state university reported by Taxmanagementindia):
ordinary manpower supply is a forward-charge supply at 18%; entry 14 of Notification 13/2017-CT(R), inserted by Notification
29/2018 from 1 January 2019, puts security services supplied by any person other than a body corporate to a registered person
under reverse charge at 18%; a company or LLP security agency charges GST itself; an AAR held a state university was not liable
under reverse charge for manpower supply, with the supplier paying 18% under forward charge. A claim in one guide that general
labour from proprietors falls under reverse charge was not confirmed and is not used. Education entry (security, cleaning and
housekeeping to schools up to higher secondary) and pure services to government for panchayat / municipal functions are stated
generally from the exemption notification; the site's education exemption page is linked. TDS rates under section 194C (1% for
individuals / HUFs, 2% for others) are standard. No fees, no portal menu paths. advisory_lib.contact() is not used."""
import advisory_lib as A
from advisory_lib import ul, table, call_box, sources
from build_lib import page, write_page

A.UPDATED = "Last updated: 29 November 2026."
SLUG = "gst-on-manpower-supply-labour-contractor-india-18-percent-rcm-security-services-hospital-school-government-194c-tds-2026"

C = ("WhatsApp +91 78018 87130 or email info@bharatquantumprospera.com with whether you supply or use manpower, the type of "
     "services (staffing, housekeeping, security, labour for works), the supplier's constitution (proprietor, firm, company or "
     "LLP), who the customers are (businesses, government, schools, hospitals), how invoices show salaries and statutory dues, "
     "and your GST registration. Or book a call directly.")
PAGES = [dict(
    slug=SLUG,
    title="GST on Manpower Supply and Labour Contractor Services in India (2026): 18% Forward Charge, When RCM Applies (Security Services), Supply to Hospitals, Schools and Government, Value and TDS",
    em="18% forward charge, with a few specific exceptions.",
    kicker="/ Staffing agencies, facility management and security firms, and businesses using contract labour &middot; GST on manpower &middot; Updated 2026-11-29",
    lead=("<strong>Manpower supply and labour contractor services are taxed at 18% GST, normally under forward charge - the supplier charges GST on the full invoice, including salaries and statutory dues recovered. "
          "Reverse charge applies to security services when supplied by a person other than a body corporate (such as a proprietor or partnership firm) to a registered person. "
          "Exemptions apply only where a specific entry covers the service, such as security, cleaning and housekeeping for schools up to higher secondary, or pure services to government bodies for panchayat or municipal functions.</strong>"),
    sections=[
        ("/ How GST applies to manpower and labour supply", "Rates, reverse charge and exemptions.",
         table(["Situation", "GST position"], [
             ["Staffing, housekeeping or labour supply to a business", "18%, forward charge - supplier charges GST"],
             ["Security services by a company or LLP", "18%, forward charge - supplier charges GST"],
             ["Security services by a proprietor, firm or other non-body corporate to a registered person", "18%, reverse charge - recipient pays GST"],
             ["Security, cleaning or housekeeping for a school (up to higher secondary)", "Exempt under the education entry"],
             ["Pure services to government or local bodies for panchayat / municipal functions", "Exempt where the specific entry applies"],
             ["Manpower supplied to hospitals", "No general exemption - generally 18%"],
             ["Manpower to a government university or department", "Generally 18% under forward charge unless a specific exemption applies"]])
         + ul("<strong>Reverse charge source:</strong> entry 14 of Notification 13/2017-Central Tax (Rate), effective 1 January 2019, covers security services from non-body-corporate suppliers; general staffing is not on the reverse charge list.",
              "<strong>Check the entry:</strong> exemptions are narrow and depend on the recipient and the exact service; schools above higher secondary and most private recipients do not qualify.")),
        ("/ Value, invoicing, credit and TDS", "Common mistakes in manpower billing.",
         ul("<strong>Value includes salaries:</strong> GST applies to the whole consideration, including wages, PF, ESI and other amounts recovered from the client - not just the agency's margin; pure agent treatment rarely fits staffing contracts.",
            "<strong>Invoices:</strong> show the GST on the full value, the client's GSTIN for business credit, and whether reverse charge applies for security services.",
            "<strong>Credit for the client:</strong> a business using manpower for taxable supplies can generally claim credit of the GST charged, or paid under reverse charge.",
            "<strong>TDS under section 194C:</strong> clients deduct TDS on payments to contractors - 1% for individual or HUF contractors and 2% for others - on the amount excluding GST where shown separately.",
            "<strong>Labour law overlap:</strong> contract labour licences, PF and ESI compliance sit alongside GST; mismatches between payroll and GST invoices draw notices.",
            "<strong>Government contracts:</strong> check whether the department deducts TDS under GST and whether any exemption entry truly applies before quoting a tax-free rate.")
         + call_box("GST for manpower and labour contractors", ["Rate and RCM review by service type",
                                                               "Exemption checks for schools and government",
                                                               "Invoice and value structuring",
                                                               "Section 194C TDS and GST TDS",
                                                               "Notices on manpower billing"],
                    "Supplier or user, service type, supplier constitution, customers, invoice format, registration.")
         + sources("CGST Act, 2017; Notification 13/2017-Central Tax (Rate) as amended (entry 14 inserted by Notification 29/2018, effective 1 January 2019); Notification 12/2017-Central Tax (Rate) exemption entries; Income-tax Act provisions on TDS on contractors (section 194C); Taxscan, ClearTax, TaxGuru and taxclue guides; AAR ruling on manpower supply to a state university; site education exemption, consultants and reverse charge pages.")),
    ],
    faqs=[("What is the GST rate on manpower supply services?", "18%. Manpower and labour supply are normally taxed under forward charge, so the supplier charges GST on the full invoice value, including salaries and statutory dues recovered from the client."),
          ("Is manpower supply under reverse charge (RCM)?", "General staffing and labour supply are not on the reverse charge list. Reverse charge applies to security services supplied by a person other than a body corporate, such as a proprietor or partnership firm, to a registered person (entry 14 of Notification 13/2017, from 1 January 2019)."),
          ("Is GST charged on manpower supplied to a school?", "Security, cleaning and housekeeping services provided to a school up to higher secondary level are exempt under the education entry. Other manpower services, and supplies to higher education institutions, are generally taxable."),
          ("Is GST charged on manpower supplied to a hospital?", "There is no general exemption for staffing services supplied to hospitals, so such supplies are generally taxable at 18% even though the hospital's own healthcare services are exempt."),
          ("Is GST charged on the salary portion of a manpower invoice?", "Yes. GST applies to the whole consideration, including wages and statutory contributions recovered from the client, not only the agency's service charge."),
          ("What should I send to start?", "WhatsApp +91 78018 87130 or email info@bharatquantumprospera.com with whether you supply or use manpower, the services, the supplier's constitution, customers, invoice format and registration. Or book a call directly.")],
    related=[("gst-exemption-educational-institutions-notification-12-2017-entry-66-schools-coaching-edtech-2026.html", "GST exemption for educational institutions"),
             ("gst-on-healthcare-services-india-doctors-clinics-hospitals-dentists-entry-74-exemption-cosmetic-surgery-room-rent-2026.html", "GST on healthcare services"),
             ("gst-reverse-charge-import-of-services-india-rcm-self-invoice-itc-2026.html", "GST reverse charge"),
             ("payroll-outsourcing-services-india-tds-salary-form-138-pf-esi-professional-tax-payslips-foreign-subsidiary-2026.html", "Payroll, PF, ESI and professional tax")],
    cta_h="Supplying or using contract manpower?", cta_b=C,
    keywords="gst on manpower supply, gst on manpower supply rcm, gst on manpower supply services under rcm, gst on manpower supply to hospital, gst on manpower supply to school, gst on labour supply contractor, gst on security services rcm, manpower supply gst rate 18, gst on salary reimbursement manpower, 194c tds manpower",
    desc="GST on manpower supply in India: 18% under forward charge on the full invoice including salaries; reverse charge only for security services by non-body-corporate suppliers to registered persons; school and government exemptions only under specific entries; hospitals generally taxable; section 194C TDS.",
    howto={"name": "How to apply GST on a manpower contract", "description": "Service, supplier, recipient, value.", "steps": [
        {"name": "Identify the service", "text": "Staffing, housekeeping, security or labour for works."},
        {"name": "Check the supplier", "text": "Security from a non-body corporate to a registered person is under reverse charge."},
        {"name": "Check the recipient", "text": "Schools up to higher secondary and specified government functions may be exempt."},
        {"name": "Bill the full value", "text": "GST on salaries and dues recovered; TDS under section 194C by the client."}]})]

for p in PAGES:
    html = page(slug=p["slug"], title=p["title"], description=p["desc"], keywords=p["keywords"], hero_kicker=p["kicker"],
                hero_title_html=f'{p["title"]}, <em>{p["em"]}</em>', hero_lead=p["lead"], sections=p["sections"], faqs=p["faqs"],
                related=[(h, "Related", t) for h, t in p["related"]], cta_headline=p["cta_h"], cta_body=p["cta_b"], howto=p["howto"])
    write_page(p["slug"], html)
print("Batch NM complete")
