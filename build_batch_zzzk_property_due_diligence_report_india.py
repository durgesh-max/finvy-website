# -*- coding: utf-8 -*-
"""Batch ZZZK (7 Dec 2026): Real estate / property due diligence report in India - what a report covers (title chain, encumbrance certificate, RERA,
occupancy, mutation, tax dues, litigation), how it is structured, and the NRI / FEMA and TDS checks - priority sweep ac395 (7 Dec) found 'real
estate due diligence report sample india' in all 7 markets (coverage 0.50); site has business due diligence pages but no property due diligence page
(user priority: due diligence; NRI).
Verified / sourced: title chain commonly traced back 13 to 30 years depending on the property (Global Law Experts; Aurum PropTech; practitioner
guides - range stated); encumbrance certificate shows registered mortgages, liens or claims - obtain independently and cross-check with bank loans;
verify RERA registration of the project and the occupancy certificate; check revenue records and mutation status, property tax and utility dues;
litigation search; a lawyer's title opinion is not legally mandatory but advisable for high-value or complex purchases; land is a state subject so
records and procedures differ by state (Bar and Bench; Square Yards; Godrej Properties; Housing.com; NoBroker; Mondaq). NRIs and OCIs cannot buy
agricultural land, plantation or farmhouse property, and buying from an NRI seller triggers TDS - per existing site pages. No fees."""
import advisory_lib as A
from advisory_lib import ul, table, call_box, sources
from build_lib import page, write_page

A.UPDATED = "Last updated: 7 December 2026."
SLUG = "real-estate-property-due-diligence-report-india-2026-title-chain-encumbrance-certificate-rera-occupancy-mutation-litigation-nri-fema-tds-checklist"

P = {
    "types": "types-of-due-diligence-india-financial-tax-legal-hr-commercial-forensic-esg-2026.html",
    "nriprop": "can-nri-buy-property-in-india-residential-commercial-fema-payment-home-loan-tds-2026.html",
    "agri": "nri-oci-agricultural-land-india-buy-inherit-sell-tax-fema-2026.html",
    "fromnri": "buying-property-from-nri-no-tan-form-141-from-1-october-2026.html",
    "ldc": "nri-property-tds-ldc-calculator.html",
    "rbi": "rbi-guidelines-for-nri-2026-kyc-updation-nre-nro-fcnr-accounts-property-home-loans-repatriation-returning-to-india-fema.html",
    "dd": "due-diligence-indian-company-foreign-buyer.html",
}
def L(k, t):
    return f'<a href="{P[k]}">{t}</a>'

C = ("WhatsApp +91 78018 87130 or email info@bharatquantumprospera.com with the property address and type, the seller's residential status, the "
     "documents you have (sale deed, encumbrance certificate, RERA number, occupancy certificate), and whether you are a resident, NRI or OCI. Or book a call directly.")
PAGES = [dict(
    slug=SLUG,
    title="Real Estate Due Diligence Report in India (2026): What a Property Due Diligence Report Covers - Title Chain, Encumbrance Certificate, RERA, Occupancy, Mutation, Litigation - and the NRI, FEMA and TDS Checks",
    em="the sale deed alone proves very little - a due diligence report tests title, approvals, dues and disputes before money moves.",
    kicker="/ Home buyers, NRIs and OCIs buying in India, companies acquiring property, lenders and investors &middot; Due diligence &middot; Updated 2026-12-07",
    lead=("<strong>A property due diligence report in India checks whether the seller can give clear title and whether the property is free of claims, approved for its use and up to date on dues. A typical report traces the chain of title back over many years (practitioners commonly cite 13 to 30 years, depending on the property), reviews an independently obtained encumbrance certificate for mortgages and claims, confirms RERA registration and the occupancy certificate for project property, checks mutation in revenue records, property tax and utility dues, and searches for litigation. "
          "A lawyer's title opinion is not legally mandatory but is advisable for high-value or complex purchases, and because land is a state subject, records and procedures differ from state to state. "
          "NRIs and OCIs also need FEMA checks - agricultural land, plantation and farmhouse property are not permitted - and a buyer paying an NRI seller must deduct TDS. "
          "CA Durgesh Chavda's team covers the tax, TDS, FEMA and payment side of property deals and works alongside the buyer's lawyer on title.</strong>"),
    sections=[
        ("/ What a property due diligence report covers", "As described in practitioner and industry guides.",
         table(["Area", "What is checked"], [
             ["Title chain", "Ownership history over many years (commonly 13 to 30), deeds and succession"],
             ["Encumbrance certificate", "Registered mortgages, liens and claims - obtained independently"],
             ["Approvals", "RERA registration, sanctioned plan, occupancy certificate"],
             ["Revenue records", "Mutation in the seller's name; land use"],
             ["Dues", "Property tax, utility bills, society dues"],
             ["Litigation", "Pending suits, attachments or disputes"],
             ["Tax and FEMA", "Buyer eligibility (NRI / OCI), TDS on payment, capital gains for the seller"]])
         + ul("<strong>Business due diligence:</strong> see " + L("types", "types of due diligence") + " and " + L("dd", "due diligence for foreign buyers") + ".",
              "<strong>NRI buyers:</strong> see " + L("nriprop", "can an NRI buy property in India") + " and " + L("rbi", "RBI guidelines for NRIs") + ".")),
        ("/ NRI, FEMA and TDS checks", "Where CA review matters most.",
         ul("<strong>Eligibility:</strong> NRIs and OCIs may buy residential and commercial property but not agricultural land, plantation or farmhouses - see " + L("agri", "NRI agricultural land rules") + ".",
            "<strong>Buying from an NRI seller:</strong> the buyer deducts TDS and deposits it - see " + L("fromnri", "buying property from an NRI") + ".",
            "<strong>Lower TDS:</strong> sellers can seek a lower deduction certificate - see the " + L("ldc", "NRI property TDS calculator") + ".",
            "<strong>Payment trail:</strong> keep payments through banking channels and in line with FEMA for NRI buyers.",
            "<strong>State rules:</strong> confirm local records, stamp duty and registration rules for the state.")
         + call_box("Property due diligence support", ["Tax, TDS and FEMA review of the deal",
                                                        "Coordination with the title lawyer",
                                                        "TDS deduction and certificates",
                                                        "Payment and repatriation planning for NRIs",
                                                        "Capital gains planning for NRI sellers"],
                    "Property, seller status, documents, buyer status.")
         + sources("Bar and Bench - legal due diligence checklist before buying a home in India; Global Law Experts - title due diligence and property due diligence in India; Square Yards, Godrej Properties, Housing.com and NoBroker guides; Mondaq - property purchase in Mumbai; site guides on NRI property rules and TDS.")),
    ],
    faqs=[("What is a property due diligence report?", "A review that tests whether the seller has clear title, the property is free of mortgages and disputes, approvals such as RERA and occupancy are in place, and taxes and dues are paid."),
          ("How many years of title should be checked?", "Practitioners commonly trace 13 to 30 years, depending on the property's age and history."),
          ("Is a lawyer's title opinion mandatory?", "Not legally, but it is advisable for high-value or complex purchases."),
          ("What extra checks apply to NRI buyers?", "FEMA eligibility (no agricultural land, plantation or farmhouses for NRIs and OCIs) and a proper banking payment trail."),
          ("What if the seller is an NRI?", "The buyer must deduct TDS on the payment and deposit it; the seller can seek a lower deduction certificate."),
          ("What should I send to start?", "WhatsApp +91 78018 87130 or email info@bharatquantumprospera.com with the property details and documents. Or book a call directly.")],
    related=[(P["types"], "Types of due diligence"),
             (P["nriprop"], "Can an NRI buy property in India"),
             (P["fromnri"], "Buying property from an NRI"),
             (P["agri"], "NRI agricultural land rules")],
    cta_h="Buying property in India?", cta_b=C,
    keywords="real estate due diligence report sample india, property due diligence report india, property due diligence checklist india, title search india 30 years, encumbrance certificate check, rera occupancy certificate check, property due diligence for nri, buying property from nri tds, legal due diligence before buying property india, property title verification india",
    desc="Real estate due diligence report in India (2026): title chain (commonly 13-30 years), encumbrance certificate, RERA and occupancy, mutation, dues and litigation, plus NRI / FEMA eligibility and TDS when buying from an NRI seller.",
    howto={"name": "How to run property due diligence in India", "description": "Collect, verify, review, close.", "steps": [
        {"name": "Collect", "text": "Collect title deeds, encumbrance certificate, RERA details, approvals and tax receipts."},
        {"name": "Verify", "text": "Verify records independently with registration, revenue and municipal offices."},
        {"name": "Review", "text": "Get a title opinion and a tax, TDS and FEMA review of the deal."},
        {"name": "Close", "text": "Pay through banking channels, deduct TDS where needed and register the deed."}]})]

for p in PAGES:
    html = page(slug=p["slug"], title=p["title"], description=p["desc"], keywords=p["keywords"], hero_kicker=p["kicker"],
                hero_title_html=f'{p["title"]}, <em>{p["em"]}</em>', hero_lead=p["lead"], sections=p["sections"], faqs=p["faqs"],
                related=[(h, "Related", t) for h, t in p["related"]], cta_headline=p["cta_h"], cta_body=p["cta_b"], howto=p["howto"])
    write_page(p["slug"], html)
print("Batch ZZZK complete")
