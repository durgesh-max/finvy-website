# -*- coding: utf-8 -*-
"""Batch XS (4 Dec 2026): e-invoicing for reverse charge self-invoices - document types RCMDOM (domestic RCM) and RCMIMP (import of services).
Verified from 2+ sources: GSTN advisory dated 17 November 2026 (reported as Advisory 688) - TaxGuru (three articles); corplawupdates; cacult;
Mohata; TaxGst.in; CAclubindia (article and notice); IRPs expected to enable RCMDOM and RCMIMP in production from 15 December 2026 - described
as proposed (TaxGst.in; Mohata; CAclubindia); voluntary IRN generation 15-31 December 2026 for genuine documents dated 15 December 2026 or
later (Mohata; TaxGst.in); mandatory from 1 January 2027 (TaxGuru; corplawupdates; CAclubindia; Mohata); advisory cautions against dummy
invoices in production (TaxGst.in summary); technical specifications on the NIC e-invoice API sandbox. Which taxpayers are covered - stated as
those already required to e-invoice, as commentary indicates (TaxGuru headline / CAclubindia) - attributed. No fees."""
import advisory_lib as A
from advisory_lib import ul, table, call_box, sources
from build_lib import page, write_page

A.UPDATED = "Last updated: 4 December 2026."
SLUG = "gst-e-invoicing-rcm-self-invoice-rcmdom-rcmimp-voluntary-15-december-2026-mandatory-1-january-2027-advisory-688-import-of-services"

P = {
    "einv": "gst-e-invoicing-applicability-5-crore-30-day-reporting-limit-irn-exemptions-cancellation-2026.html",
    "rcm": "gst-reverse-charge-import-of-services-india-rcm-self-invoice-itc-2026.html",
    "legal": "gst-on-legal-services-india-advocate-rcm-18-percent-business-entity-exemption-entry-45-senior-advocate-arbitral-tribunal-2026.html",
    "twofa": "e-way-bill-and-e-invoice-portal-two-factor-authentication-2fa-mandatory-april-2025-otp-nic-gst-shield-sub-users-transporters-2026.html",
}
def L(k, t):
    return f'<a href="{P[k]}">{t}</a>'

C = ("WhatsApp +91 78018 87130 or email info@bharatquantumprospera.com with your GSTIN, whether you already e-invoice, your ERP or billing "
     "software and the main RCM payments you make (imports of services, legal, GTA, rent). Or book a call directly.")
PAGES = [dict(
    slug=SLUG,
    title="E-Invoicing for RCM Self-Invoices (RCMDOM and RCMIMP): Voluntary From 15 December 2026, Mandatory From 1 January 2027 - GSTN Advisory",
    em="self-invoices for reverse charge and imported services now need an IRN.",
    kicker="/ E-invoicing businesses, importers of services, Indian arms of foreign groups &middot; GST compliance &middot; Updated 2026-12-04",
    lead=("<strong>A GSTN advisory dated 17 November 2026 brings reverse charge self-invoices into e-invoicing through two new document types: RCMDOM for self-invoices on reverse charge purchases from unregistered suppliers, and RCMIMP for import of services. "
          "The invoice registration portals are expected to accept these documents in production from 15 December 2026, with IRN generation voluntary until 31 December 2026 for genuine documents dated on or after 15 December, and mandatory from 1 January 2027. "
          "Commentary indicates the requirement applies to taxpayers already required to e-invoice (aggregate turnover above INR 5 crore in any year since 2017-18). "
          "Businesses that pay foreign group companies or overseas SaaS vendors, or buy RCM services from unregistered suppliers, should update their ERP and test before January.</strong>"),
    sections=[
        ("/ The change at a glance", "What applies and when.",
         table(["Point", "Position"], [
             ["Source", "GSTN advisory dated 17 November 2026 (reported as Advisory 688)"],
             ["New document types", "RCMDOM - RCM purchases from unregistered suppliers; RCMIMP - import of services"],
             ["Production on IRPs", "From 15 December 2026, as reported (described as proposed)"],
             ["Voluntary window", "15 to 31 December 2026, for genuine documents dated 15 December 2026 or later"],
             ["Mandatory", "From 1 January 2027"],
             ["Who", "Taxpayers already required to e-invoice (turnover above INR 5 crore in any year since 2017-18), as commentary indicates"],
             ["Watch", "Commentary warns RCM ITC may depend on a valid IRN for covered taxpayers - confirm against the rules"],
             ["Caution", "No dummy invoices in production; test on the NIC sandbox"]])
         + ul("<strong>E-invoicing basics:</strong> see " + L("einv", "e-invoicing applicability and the 30-day limit") + ".",
              "<strong>RCM on imports:</strong> see " + L("rcm", "RCM on import of services and self-invoice") + ".",
              "<strong>Portal access:</strong> see " + L("twofa", "two-factor authentication on the e-invoice portal") + ".")),
        ("/ Getting ready before January", "Practical points.",
         ul("<strong>List self-invoice flows:</strong> imports of services and RCM purchases from unregistered suppliers - these need a self-invoice and now an IRN.",
            "<strong>Update the ERP:</strong> add RCMDOM and RCMIMP document types and the self-invoice numbering series.",
            "<strong>Test first:</strong> use the NIC sandbox; use the voluntary window only for real documents.",
            "<strong>Timing:</strong> keep the self-invoice date and time of supply aligned with when tax becomes payable.",
            "<strong>Reconcile:</strong> match IRN data with GSTR-3B reverse charge reporting and ITC.",
            "<strong>Advocates and RCM:</strong> see " + L("legal", "GST on legal services") + ".")
         + call_box("RCM e-invoicing readiness", ["RCM transaction mapping",
                                                  "Self-invoice process review",
                                                  "ERP and IRP testing support",
                                                  "GSTR-3B and ITC reconciliation",
                                                  "Import of services compliance"],
                    "GSTIN, e-invoicing status, ERP, RCM payments.")
         + sources("CGST Act section 9(3) and 9(4); IGST Act section 5(3); CGST Rules rule 48(4); GSTN advisory on e-invoicing for RCM self-invoices (17 November 2026); NIC e-invoice API sandbox; TaxGuru, corplawupdates, CAclubindia, Mohata, TaxGst.in, cacult.")),
    ],
    faqs=[("What are RCMDOM and RCMIMP?", "New e-invoice document types for reverse charge self-invoices - RCMDOM for purchases from unregistered suppliers under reverse charge and RCMIMP for import of services."),
          ("When does e-invoicing of RCM self-invoices start?", "Production is expected from 15 December 2026 on a voluntary basis, and it becomes mandatory from 1 January 2027."),
          ("Can I report self-invoices dated before 15 December 2026?", "Reportedly no - the live system accepts RCMDOM and RCMIMP documents dated 15 December 2026 or later."),
          ("Who has to comply?", "Commentary indicates taxpayers already required to e-invoice - aggregate turnover above INR 5 crore in any year since 2017-18."),
          ("Can I test in production?", "No - the advisory cautions against dummy invoices in production; use the NIC sandbox."),
          ("What should I send to start?", "WhatsApp +91 78018 87130 or email info@bharatquantumprospera.com with your e-invoicing status and RCM payments. Or book a call directly.")],
    related=[(P["einv"], "E-invoicing applicability"),
             (P["rcm"], "RCM on import of services"),
             (P["legal"], "GST on legal services"),
             (P["twofa"], "E-invoice portal 2FA")],
    cta_h="Paying GST under reverse charge and already e-invoicing?", cta_b=C,
    keywords="rcm e-invoicing 2027, rcmdom rcmimp, e-invoice self invoice reverse charge, gstn advisory 688, rcm e-invoice 15 december 2026, rcm e-invoice mandatory 1 january 2027, import of services e-invoice, self invoice irn, rcm self invoice e-invoicing india, e-invoicing reverse charge supplies",
    desc="E-invoicing for reverse charge self-invoices: GSTN advisory (17 November 2026) adds document types RCMDOM (RCM purchases from unregistered suppliers) and RCMIMP (import of services); voluntary on IRPs from 15 December 2026 for documents dated from then, mandatory from 1 January 2027 for taxpayers already e-invoicing.",
    howto={"name": "How to prepare for RCM e-invoicing", "description": "Map, configure, test, go live.", "steps": [
        {"name": "Map", "text": "List every reverse charge payment and import of services."},
        {"name": "Configure", "text": "Add RCMDOM and RCMIMP document types to the ERP."},
        {"name": "Test", "text": "Test on the NIC sandbox, not in production."},
        {"name": "Go live", "text": "Generate IRNs for self-invoices from 1 January 2027 at the latest."}]})]

for p in PAGES:
    html = page(slug=p["slug"], title=p["title"], description=p["desc"], keywords=p["keywords"], hero_kicker=p["kicker"],
                hero_title_html=f'{p["title"]}, <em>{p["em"]}</em>', hero_lead=p["lead"], sections=p["sections"], faqs=p["faqs"],
                related=[(h, "Related", t) for h, t in p["related"]], cta_headline=p["cta_h"], cta_body=p["cta_b"], howto=p["howto"])
    write_page(p["slug"], html)
print("Batch XS complete")
