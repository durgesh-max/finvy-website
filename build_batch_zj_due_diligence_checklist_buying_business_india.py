# -*- coding: utf-8 -*-
"""Batch ZJ (6 Dec 2026): due diligence checklist for buying a business in India - demand sweep ac368 (6 Dec, founder / corporate-action seeds)
found 'due diligence checklist for buying a business', 'due diligence checklist for buying a small business', 'due diligence checklist for
acquisition of a private company' in all 7 markets; site due diligence pages are written for foreign buyers and by DD type, none is a buyer
checklist for a small business or private company.
Verified (2+ sources): transfer of a going concern, as a whole or an independent part, is exempt from GST under entry 2 of Notification
12/2017-Central Tax (Rate), while asset-wise transfers attract GST by nature of goods or services (GST Council AAR orders; TaxGuru; ClearTax;
CAclubindia); unutilised ITC moves on sale / merger / amalgamation only with liabilities, via Form GST ITC-02 with a practising CA or CMA
certificate, apportioned by asset value, and not for the electronic cash ledger (Section 18(3) and Rule 41 CGST; ClearTax; TaxGuru; Haryana AAR
2021 summary). Share purchase vs business purchase - general (liabilities stay with the company in a share deal) - linked to site slump sale
page; no stamp duty rates, no income-tax section numbers. Checklist items are procedural. No fees."""
import advisory_lib as A
from advisory_lib import ul, table, call_box, sources
from build_lib import page, write_page

A.UPDATED = "Last updated: 6 December 2026."
SLUG = "due-diligence-checklist-for-buying-a-business-india-2026-small-business-private-company-financial-tax-gst-legal-hr-share-vs-business-purchase"

P = {
    "types": "types-of-due-diligence-india-financial-tax-legal-hr-commercial-forensic-esg-2026.html",
    "slump": "slump-sale-india-tax-section-50b-net-worth-form-3cea-rule-11uae-going-concern-gst-exemption-vs-share-sale-2026.html",
    "prop": "convert-proprietorship-to-private-limited-company-india-business-transfer-section-47-xiv-gst-itc-02-2026.html",
    "acquire": "how-to-acquire-a-company-in-india-foreign-buyer-process-fema-cci-tax-2026.html",
    "vdd": "vendor-due-diligence.html",
    "sell": "sell-side-due-diligence-india-selling-indian-company-to-foreign-buyer-2026.html",
}
def L(k, t):
    return f'<a href="{P[k]}">{t}</a>'

C = ("WhatsApp +91 78018 87130 or email info@bharatquantumprospera.com with the target (proprietorship, partnership, LLP or company), its sector "
     "and size band, whether you are buying shares or the business, the timeline to signing, and what the seller has shared so far. Or book a call directly.")
PAGES = [dict(
    slug=SLUG,
    title="Due Diligence Checklist for Buying a Business in India (2026): Small Business or Private Company - Financial, Tax, GST, Legal, Employees, and Share vs Business Purchase",
    em="the checklist changes with what you are buying - shares carry the history, a business transfer carries only what you agree to take.",
    kicker="/ Buyers of shops, firms, startups and private companies, investors and family offices &middot; Transactions &middot; Updated 2026-12-06",
    lead=("<strong>Before buying a business in India, decide first what you are buying. Buying the shares of a private company means you inherit its whole history - tax demands, GST notices, loans, charges and disputes stay with the company. "
          "Buying the business itself (a business transfer or slump sale, or the assets of a proprietorship) lets you pick what you take, and a transfer as a going concern - the whole business or an independent part - is exempt from GST, while a sale of individual assets attracts GST. "
          "Unused GST input tax credit moves to the buyer only if liabilities move too, through Form GST ITC-02 with a CA or CMA certificate. "
          "A practical checklist then covers five areas: financial, tax, GST, legal and corporate, and people.</strong>"),
    sections=[
        ("/ The checklist", "What to ask for and check.",
         table(["Area", "Ask for", "What to check"], [
             ["Financial", "Three years of financial statements, monthly MIS, bank statements, debtor and creditor ageing", "Quality of earnings, cash vs book profit, related-party dealings, one-off items"],
             ["Income tax", "Returns, tax audit reports, AIS / Form 26AS, TDS returns, notices and orders", "Pending demands and proceedings, TDS defaults, open scrutiny years"],
             ["GST", "Registrations, returns, e-way bills, ITC ledgers, notices", "Return gaps, ITC mismatches, unpaid tax, open audits and show cause notices"],
             ["Legal and corporate", "Incorporation papers, statutory registers, MCA filings, charges, key contracts, licences, property papers", "Filing defaults, charges on assets, change-of-control clauses, title of property"],
             ["People", "Employee list, salary register, PF / ESI records, gratuity provision, appointment letters", "Unpaid dues, contractor arrangements, key-person dependence"],
             ["Commercial", "Customer and supplier concentration, pricing, pipeline", "Whether revenue survives the change of owner"]])
         + ul("<strong>Types of review explained:</strong> see " + L("types", "types of due diligence") + ".",
              "<strong>Buying from abroad:</strong> see " + L("acquire", "how a foreign buyer acquires an Indian company") + ".",
              "<strong>Seller preparing for a sale:</strong> see " + L("vdd", "vendor due diligence") + " and " + L("sell", "sell-side due diligence") + ".")),
        ("/ Share purchase or business purchase", "How the choice changes the risk.",
         ul("<strong>Share purchase:</strong> all past liabilities stay inside the company - rely on due diligence, warranties, indemnities and escrow or holdbacks.",
            "<strong>Business transfer or slump sale:</strong> you choose assets and liabilities; tax and GST treatment depends on structure - see " + L("slump", "slump sale tax and GST") + ".",
            "<strong>Going concern and GST:</strong> the whole business or an independent part is exempt; individual assets attract GST at their own rates.",
            "<strong>GST credit:</strong> unused ITC transfers only with liabilities, through Form GST ITC-02 with a CA or CMA certificate; the cash ledger does not move.",
            "<strong>Proprietorships:</strong> a proprietorship has no separate legal identity - you buy assets and contracts, and registrations usually need to be taken afresh; see " + L("prop", "business transfer from a proprietorship") + ".",
            "<strong>Pending tax matters:</strong> check for open proceedings before signing, as transfers during pending proceedings can face challenge.")
         + call_box("buy-side due diligence", ["Financial and quality of earnings review",
                                               "Income-tax and GST health check",
                                               "MCA, charges and statutory records",
                                               "Deal structure - shares or business",
                                               "Conditions, warranties and closing checklist"],
                    "Target type, deal type, size band, timeline.")
         + sources("Notification 12/2017-Central Tax (Rate), entry 2 (transfer of a going concern); Section 18(3) of the CGST Act and Rule 41 of the CGST Rules (Form GST ITC-02); GST advance rulings on going-concern transfers; ClearTax, TaxGuru and CAclubindia commentary; site guides on due diligence types, slump sale and business transfer.")),
    ],
    faqs=[("What is included in a due diligence checklist for buying a business?", "Financial statements and MIS, income-tax and GST records and notices, MCA filings and charges, key contracts and licences, property papers, and employee and PF / ESI records."),
          ("Is it better to buy shares or the business?", "Buying shares brings the company with all its history; buying the business lets you choose assets and liabilities. The right choice depends on risk, tax and licences."),
          ("Is GST payable when buying a business?", "Transfer of a going concern - the whole business or an independent part - is exempt from GST; buying individual assets attracts GST at their rates."),
          ("Can the seller's GST input credit be transferred to the buyer?", "Yes, if liabilities are transferred too, by filing Form GST ITC-02 with a CA or CMA certificate; the cash ledger balance does not transfer."),
          ("What about buying a proprietorship?", "A proprietorship has no separate legal identity, so you buy its assets and contracts; registrations and licences usually have to be taken in the buyer's name."),
          ("What should I send to start?", "WhatsApp +91 78018 87130 or email info@bharatquantumprospera.com with the target type and deal type. Or book a call directly.")],
    related=[(P["types"], "Types of due diligence in India"),
             (P["slump"], "Slump sale - tax and GST"),
             (P["acquire"], "How to acquire a company in India"),
             (P["vdd"], "Vendor due diligence")],
    cta_h="Buying a business?", cta_b=C,
    keywords="due diligence checklist for buying a business, due diligence checklist for buying a small business india, due diligence checklist for acquisition of private company, buy side due diligence india, share purchase vs business purchase india, transfer of going concern gst exemption, itc-02 transfer of credit, buying a proprietorship business india, business acquisition checklist india 2026, financial due diligence checklist",
    desc="Due diligence checklist for buying a business in India (2026): financial, income-tax, GST, legal and corporate, and people checks; share purchase carries all history, business transfer lets you choose; going-concern transfer is GST-exempt; ITC moves via ITC-02.",
    howto={"name": "How to run due diligence before buying a business", "description": "Structure, request, review, protect.", "steps": [
        {"name": "Structure", "text": "Decide whether you are buying shares or the business and assets."},
        {"name": "Request", "text": "Send the checklist covering financial, tax, GST, legal and employee records."},
        {"name": "Review", "text": "Review findings for liabilities, defaults and risks to revenue."},
        {"name": "Protect", "text": "Price findings in and cover them with warranties, indemnities and closing conditions."}]})]

for p in PAGES:
    html = page(slug=p["slug"], title=p["title"], description=p["desc"], keywords=p["keywords"], hero_kicker=p["kicker"],
                hero_title_html=f'{p["title"]}, <em>{p["em"]}</em>', hero_lead=p["lead"], sections=p["sections"], faqs=p["faqs"],
                related=[(h, "Related", t) for h, t in p["related"]], cta_headline=p["cta_h"], cta_body=p["cta_b"], howto=p["howto"])
    write_page(p["slug"], html)
print("Batch ZJ complete")
