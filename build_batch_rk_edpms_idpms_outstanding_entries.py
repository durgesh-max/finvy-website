# -*- coding: utf-8 -*-
"""Batch RK (30 Nov 2026): EDPMS and IDPMS outstanding entries - how exporters and importers close them under the FEMA (Export and Import of
Goods and Services) Regulations, 2026 (Notification FEMA 23(R)/2026-RB dated 13 January 2026, in force 1 October 2026; RBI consolidated text
read 30 Nov 2026): EDPMS (Export Data Processing and Monitoring System) tracks shipping bills / export invoices until proceeds are realised;
IDPMS (Import Data Processing and Monitoring System) tracks bills of entry / import remittances until payment is matched; export proceeds
must be realised within nine months from shipment (goods) or invoice date (services), twelve months where invoiced or settled in INR - the
fifteen / eighteen months originally notified were substituted by Notification FEMA 23(R)/(1)/2026-RB dated 22 September 2026 (reg 5(1),
per RBI consolidated text footnotes); project exports per contract; AD bank may extend on request; import payment within the period in the
underlying contract (reg 9) - the old fixed six-month window is gone, AD bank may extend; AD banks close or update EDPMS / IDPMS entries when
crediting export proceeds or debiting import payments (Taxmann); AD banks may close entries for advances where no export / import
materialised, if refund is not possible and request is bona fide (EY); for export value up to INR 10 lakh per shipping bill / invoice, AD bank
may allow reduction / non-realisation on exporter's self-declaration (EY, NDA; site page); earlier write-off percentage caps replaced by a
principles-based approach (NDA); the 2 November 2026 amendment (FEMA 23(R)/(2)/2026-RB) - IDPMS entry for import of services only for
non-individuals above INR 10 lakh, and deemed EDF for resident individuals / small remittances (site page); unresolved old entries can lead
to bank follow-up and FEMA contravention risk - compounding or late submission route (site pages). Caution-list mechanics not stated.
Demand: sweep ac336 (30 Nov 2026), all 7 markets: 'edpms portal', 'idpms portal', 'idpms status', 'idpms rbi', 'idpms boe status' (0.33-0.50);
site mentions EDPMS only on export-rules pages and IDPMS only on the 2 Nov amendment page. Exporters and importers with outstanding
entries need a CA / FEMA adviser. User steer 19 and 26 Nov 2026.
Facts (verified 30 Nov 2026 - RBI consolidated text of Notification FEMA 23(R)/2026-RB with footnotes on the 22 September and 2 November 2026
amendments; Taxmann, EY and Nishith Desai alerts on the EXIM Regulations, 2026; Rödl, KSandK, Majmudar and Mondaq notes). No prices or fees;
no portal menu paths. advisory_lib.contact() is not used."""
import advisory_lib as A
from advisory_lib import ul, table, call_box, sources
from build_lib import page, write_page

A.UPDATED = "Last updated: 30 November 2026."
SLUG = "edpms-idpms-outstanding-entries-how-to-close-export-realisation-9-months-import-payment-per-contract-10-lakh-self-declaration-fema-2026"

C = ("WhatsApp +91 78018 87130 or email info@bharatquantumprospera.com with the list of outstanding EDPMS or IDPMS entries from your bank "
     "(shipping bill / bill of entry numbers, dates, values), proof of realisation or payment, contracts and any bank or RBI letters. "
     "Or book a call directly.")
PAGES = [dict(
    slug=SLUG,
    title="EDPMS and IDPMS Outstanding Entries (2026): How to Close Them - Export Realisation in 9 Months, Import Payment per Contract, INR 10 Lakh Self-Declaration",
    em="your bank's open entries are an RBI compliance list with your name on it.",
    kicker="/ Exporters, importers, software and service companies, CFOs &middot; FEMA / RBI &middot; Updated 2026-11-30",
    lead=("<strong>EDPMS tracks every export until the proceeds are realised, and IDPMS tracks every import until the payment is matched. Entries stay open until your bank closes them. "
          "Under the FEMA Export and Import Regulations, 2026, export proceeds are due within nine months (twelve months for INR invoices) after a 22 September 2026 amendment, and import payments follow the contract. "
          "Banks can now close small export entries up to INR 10 lakh on your self-declaration and close advance entries where no trade happened.</strong>"),
    sections=[
        ("/ The rules from 1 October 2026", "What decides whether an entry closes.",
         table(["Point", "Position"], [
             ["Export realisation (goods / services)", "Nine months from shipment / invoice date; twelve months if invoiced or settled in INR"],
             ["Change during 2026", "Originally fifteen / eighteen months; substituted by the 22 September 2026 amendment"],
             ["Import payment", "Within the period in the underlying contract; bank may extend"],
             ["Closing entries", "Bank closes or updates EDPMS / IDPMS when crediting proceeds or debiting payments"],
             ["Advances with no trade", "Bank may close if refund is not possible and the request is bona fide"],
             ["Small export entries", "Up to INR 10 lakh per shipping bill / invoice - reduction or non-realisation on self-declaration"],
             ["Import of services (2 November 2026 amendment)", "IDPMS entry only for non-individuals above INR 10 lakh"]])
         + ul("<strong>Source:</strong> RBI's consolidated text of Notification FEMA 23(R)/2026-RB as amended - earlier commentaries quoting fifteen months predate the September amendment.",
              "<strong>Extensions:</strong> the AD bank can extend realisation or payment periods on request with reasons.")),
        ("/ How to clear outstanding entries", "A practical clean-up plan.",
         ul("<strong>Get the list:</strong> ask your AD bank for open EDPMS / IDPMS entries with shipping bill or bill of entry numbers.",
            "<strong>Match receipts:</strong> link each inward remittance (FIRA) or outward payment to its entry - wrong purpose codes and part-payments are common causes.",
            "<strong>Small values:</strong> use the INR 10 lakh self-declaration route for genuine short-realisations.",
            "<strong>Advances:</strong> document why no shipment or import happened and why refund is not possible.",
            "<strong>Extensions:</strong> apply before the period ends, with buyer correspondence and reasons.",
            "<strong>Old contraventions:</strong> long-pending entries can be FEMA contraventions - consider the compounding route.")
         + call_box("EDPMS / IDPMS help", ["Outstanding entry reconciliation",
                                           "Bank requests for closure or extension",
                                           "Self-declaration and advance closure files",
                                           "FIRA / purpose code corrections",
                                           "FEMA compounding where needed"],
                    "Open entries list, realisation / payment proof, contracts, bank letters.")
         + sources("FEMA (Export and Import of Goods and Services) Regulations, 2026 - RBI consolidated text with amendments of 22 September 2026 (FEMA 23(R)/(1)/2026-RB) and 2 November 2026 (FEMA 23(R)/(2)/2026-RB); A.P. (DIR Series) Circular No. 20 dated 16 January 2026; Taxmann, EY and Nishith Desai alerts; Rödl, KSandK, Majmudar and Mondaq notes; site export rules, EDF relief, export business and FEMA compounding pages.")),
    ],
    faqs=[("What is EDPMS?", "The Export Data Processing and Monitoring System, where banks track each shipping bill or export invoice until the export proceeds are realised and the entry is closed."),
          ("What is IDPMS?", "The Import Data Processing and Monitoring System, where banks track bills of entry and import payments until they are matched and closed."),
          ("What is the export realisation period in 2026?", "Nine months from shipment or invoice date, twelve months for INR-invoiced exports, after the 22 September 2026 amendment to the FEMA Export and Import Regulations, 2026."),
          ("What is the time limit for import payments now?", "The period in the underlying contract. The old fixed six-month window was removed from 1 October 2026; the bank can extend."),
          ("How do I close small outstanding export entries?", "For export value up to INR 10 lakh per shipping bill or invoice, the bank may allow reduction or non-realisation on your self-declaration."),
          ("What should I send to start?", "WhatsApp +91 78018 87130 or email info@bharatquantumprospera.com with the open entries list, proof of realisation or payment, contracts and bank letters. Or book a call directly.")],
    related=[("fema-export-rules-1-october-2026-nine-month-realisation-edf-services.html", "FEMA export rules from 1 October 2026"),
             ("fema-services-export-edf-relief-freelancers-10-lakh-rbi-amendment-2-november-2026.html", "EDF relief - 2 November 2026 amendment"),
             ("how-to-start-export-business-india-iec-gst-lut-rcmc-ad-code-documents-payment-realisation-2026.html", "How to start an export business"),
             ("fema-penalty-india-2026-section-13-violation-compounding-late-submission-fee-nri-company.html", "FEMA penalties and compounding")],
    cta_h="Open EDPMS or IDPMS entries?", cta_b=C,
    keywords="edpms, idpms, edpms outstanding entries, idpms outstanding bill of entry, how to close edpms entry, idpms closure, export realisation 9 months 2026, import payment time limit fema 2026, edpms 10 lakh self declaration, fema export import regulations 2026",
    desc="EDPMS and IDPMS outstanding entries: export proceeds within nine months (twelve for INR) after the 22 September 2026 amendment; import payment per contract; banks close entries on realisation / payment, close advance entries with no trade, and allow reduction up to INR 10 lakh on self-declaration; clean-up steps.",
    howto={"name": "How to clear outstanding EDPMS and IDPMS entries", "description": "List, match, apply, document.", "steps": [
        {"name": "Get the list", "text": "Ask your AD bank for open entries with references and dates."},
        {"name": "Match", "text": "Link each FIRA or outward payment to its entry; fix purpose codes."},
        {"name": "Apply", "text": "Use self-declaration (up to INR 10 lakh), advance closure or extension requests."},
        {"name": "Document", "text": "Keep contracts, buyer correspondence and bank confirmations; consider compounding for old cases."}]})]

for p in PAGES:
    html = page(slug=p["slug"], title=p["title"], description=p["desc"], keywords=p["keywords"], hero_kicker=p["kicker"],
                hero_title_html=f'{p["title"]}, <em>{p["em"]}</em>', hero_lead=p["lead"], sections=p["sections"], faqs=p["faqs"],
                related=[(h, "Related", t) for h, t in p["related"]], cta_headline=p["cta_h"], cta_body=p["cta_b"], howto=p["howto"])
    write_page(p["slug"], html)
print("Batch RK complete")
