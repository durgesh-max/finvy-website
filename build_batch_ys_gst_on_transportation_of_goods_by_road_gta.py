# -*- coding: utf-8 -*-
"""Batch YS (6 Dec 2026): GST on transportation of goods by road (GTA) - demand sweep ac353 (6 Dec) found 'gst on transportation of goods by road',
'... by truck', 'gst on transportation', 'gst on transportation of household goods' in all 7 markets; site had GTA only inside the agri-produce
page and a 44AE transporter page.
Verified (2+ sources): from 22 September 2025 a goods transport agency (GTA) pays or bears GST at 5% without input tax credit, or 18% with full
input tax credit under forward charge; the earlier 12% forward-charge option is gone (EY; Lakshmikumaran & Sridharan / Mondaq; TaxGuru; CAclubindia;
Studycafe; GST Council FAQ); default is 5% reverse charge paid by specified recipients (factories, companies, registered persons, firms and similar)
under the reverse charge notification; to pay under forward charge the GTA files Annexure V for the financial year - deadline cited as 31 March
of the preceding year after a 2023 change, some sources still say 15 March - attributed; invoices under forward charge carry the Annexure III
declaration (Studycafe; Patron); transport by road by someone who is not a GTA or courier is generally exempt; agricultural produce and small
consignments have exemptions (site agri page; Studycafe) - thresholds NOT stated. Household goods / packers and movers - NOT stated (unverified).
TDS on freight per site TDS page. No fees."""
import advisory_lib as A
from advisory_lib import ul, table, call_box, sources
from build_lib import page, write_page

A.UPDATED = "Last updated: 6 December 2026."
SLUG = "gst-on-transportation-of-goods-by-road-gta-2026-5-percent-rcm-18-percent-forward-charge-annexure-v-who-pays-exemptions-truck-owner"

P = {
    "tds": "is-tds-applicable-on-freight-transport-hotel-room-rent-electricity-insurance-premium-reimbursement-partner-remuneration-section-393-2026.html",
    "ae": "section-44ae-presumptive-taxation-transporters-goods-carriage-10-vehicles-1000-per-ton-7500-per-month-44ad-and-44ae-together-2026.html",
    "agri": "gst-on-agricultural-produce-india-farm-produce-exemption-warehousing-storage-transport-gta-definition-processing-agriculturist-2026.html",
    "ewb": "e-way-bill-number-14-digits-from-1-january-2027-consolidated-11-digits-advisory-687-metro-rail-mode-advisory-689-erp-transporters.html",
    "rcm": "gst-reverse-charge-import-of-services-india-rcm-self-invoice-itc-2026.html",
}
def L(k, t):
    return f'<a href="{P[k]}">{t}</a>'

C = ("WhatsApp +91 78018 87130 or email info@bharatquantumprospera.com with whether you run a transport business or pay freight, who issues the "
     "consignment note, your GST registration and whether Annexure V has been filed. Or book a call directly.")
PAGES = [dict(
    slug=SLUG,
    title="GST on Transportation of Goods by Road (2026): GTA at 5% Reverse Charge or 18% Forward Charge, Annexure V, Who Pays, and When Truck Freight Is Exempt",
    em="the GST on freight depends on who carries it, who issues the consignment note and who pays.",
    kicker="/ Transporters, manufacturers, traders and companies paying freight &middot; GST &middot; Updated 2026-12-06",
    lead=("<strong>GST on road freight turns on whether the carrier is a goods transport agency (GTA) - a business that issues a consignment note - or an individual truck operator, whose road transport is generally exempt. "
          "Since 22 September 2025 GTA services are taxed at 5% without input tax credit, or at 18% with full credit if the GTA opts for forward charge; the old 12% option has gone. "
          "By default the 5% is paid by the recipient under reverse charge when the recipient is a factory, company, registered person, firm or similar specified person. "
          "A GTA that wants to charge GST itself files Annexure V for the year and puts a declaration on its invoices. "
          "Getting it wrong means tax paid twice, tax not paid at all, or credit denied in an audit.</strong>"),
    sections=[
        ("/ Who pays, and at what rate", "As commonly applied from 22 September 2025.",
         table(["Situation", "GST position"], [
             ["GTA, recipient is a specified person (company, factory, registered person, firm)", "5% reverse charge paid by the recipient"],
             ["GTA opts for forward charge at 5%", "GTA charges 5%, no input tax credit for the GTA"],
             ["GTA opts for forward charge at 18%", "GTA charges 18% with full input tax credit"],
             ["Old 12% forward charge option", "No longer available"],
             ["Individual truck operator, no consignment note", "Road transport generally exempt"],
             ["Agricultural produce and small consignments", "Specific exemptions apply"],
             ["Forward charge set-up", "Annexure V for the year; Annexure III declaration on invoices"]])
         + ul("<strong>Reverse charge basics:</strong> see " + L("rcm", "GST reverse charge and self-invoicing") + ".",
              "<strong>Farm produce:</strong> see " + L("agri", "GST on agricultural produce and GTA") + ".",
              "<strong>E-way bills:</strong> see " + L("ewb", "the e-way bill changes from 1 January 2027") + ".")),
        ("/ Practical points", "For transporters and for businesses paying freight.",
         ul("<strong>Recipients:</strong> check every freight bill - who is the GTA, is GST charged, or must you pay under reverse charge.",
            "<strong>Transporters choosing forward charge:</strong> file Annexure V before the year starts (deadline cited as 31 March; some sources still say 15 March).",
            "<strong>Invoice wording:</strong> forward-charge invoices need the prescribed declaration.",
            "<strong>Credit:</strong> reverse charge paid by the recipient is usually available as input tax credit if used for business.",
            "<strong>TDS on freight:</strong> see " + L("tds", "is TDS applicable on freight") + ".",
            "<strong>Transporter income tax:</strong> see " + L("ae", "presumptive tax for transporters") + ".")
         + call_box("transport and freight GST", ["GTA status and rate choice",
                                                  "Annexure V and invoice declarations",
                                                  "Reverse charge on freight - review and returns",
                                                  "E-way bills and TDS on freight",
                                                  "Audit and notice replies"],
                    "Business type, consignment notes, registration.")
         + sources("GST Council 56th meeting and CBIC rate notifications effective 22 September 2025; reverse charge notification for GTA; EY; Lakshmikumaran &amp; Sridharan (Mondaq); TaxGuru; CAclubindia; Studycafe; Patron Accounting; GST Council FAQ.")),
    ],
    faqs=[("What is the GST rate on transportation of goods by road?", "For a goods transport agency, 5% without input tax credit or 18% with full credit under forward charge, from 22 September 2025; road transport by someone who is not a GTA or courier is generally exempt."),
          ("Who pays GST on GTA services?", "By default the recipient pays 5% under reverse charge when it is a company, factory, registered person, firm or other specified person; the GTA pays if it has opted for forward charge."),
          ("Is the 12% GST option for GTA still available?", "No - from 22 September 2025 the forward-charge choice is 5% without credit or 18% with credit."),
          ("What is Annexure V?", "The declaration a GTA files to pay GST under forward charge for a financial year; the deadline is cited as 31 March of the preceding year, though some sources still say 15 March."),
          ("Is GST payable if I hire a truck directly from an owner?", "Road transport by an individual operator who does not issue a consignment note is generally exempt."),
          ("What should I send to start?", "WhatsApp +91 78018 87130 or email info@bharatquantumprospera.com with your business type and freight set-up. Or book a call directly.")],
    related=[(P["rcm"], "GST reverse charge and self-invoicing"),
             (P["tds"], "Is TDS applicable on freight"),
             (P["agri"], "GST on agricultural produce and GTA"),
             (P["ae"], "Presumptive tax for transporters")],
    cta_h="Freight bills or a transport business?", cta_b=C,
    keywords="gst on transportation of goods by road, gst on gta, gta gst rate 2026, gst on transportation of goods by truck, gta 5 percent rcm 18 percent forward charge, annexure v gta, who pays gst on freight, gst on transport services, truck owner gst exempt, gst on freight charges",
    desc="GST on transportation of goods by road (2026): GTA at 5% (no ITC) or 18% (full ITC) from 22 September 2025, old 12% option removed; default 5% reverse charge on specified recipients; Annexure V for forward charge; individual truck operators generally exempt.",
    howto={"name": "How to handle GST on road freight", "description": "Carrier, recipient, rate, paperwork.", "steps": [
        {"name": "Carrier", "text": "Check whether the carrier is a GTA issuing a consignment note or an individual operator."},
        {"name": "Recipient", "text": "Check whether you are a specified recipient liable under reverse charge."},
        {"name": "Rate", "text": "Apply 5% reverse charge, or the GTA's forward-charge rate of 5% or 18%."},
        {"name": "Paperwork", "text": "Keep Annexure V, invoice declarations and reverse charge entries in returns."}]})]

for p in PAGES:
    html = page(slug=p["slug"], title=p["title"], description=p["desc"], keywords=p["keywords"], hero_kicker=p["kicker"],
                hero_title_html=f'{p["title"]}, <em>{p["em"]}</em>', hero_lead=p["lead"], sections=p["sections"], faqs=p["faqs"],
                related=[(h, "Related", t) for h, t in p["related"]], cta_headline=p["cta_h"], cta_body=p["cta_b"], howto=p["howto"])
    write_page(p["slug"], html)
print("Batch YS complete")
