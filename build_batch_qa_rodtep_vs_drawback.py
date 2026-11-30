# -*- coding: utf-8 -*-
"""Batch QA (30 Nov 2026): RoDTEP vs duty drawback for exporters - RoDTEP (Remission of Duties and Taxes on Exported Products) refunds
embedded central, state and local duties and taxes not otherwise refunded (such as fuel taxes, electricity duty, mandi tax), at notified
rates as a percentage of FOB value with value caps per unit (Appendix 4R for DTA, 4RE for AA / SEZ / EOU), credited as transferable
electronic duty credit scrips usable to pay basic customs duty; the scheme was extended to 31 December 2026 with rates and caps as on 30
September 2026 unchanged (All India Radio / NewKerala, October 2026), after earlier extensions to March and September 2026; covers
exports by DTA units, advance authorisation holders, SEZ units and EOUs; a longer five-year extension was reported as likely but not
notified (not asserted); duty drawback refunds customs (and residual central excise) duties on inputs at all-industry rates notified by
CBIC, generally revised periodically, or at a brand rate where the all-industry rate is insufficient; RoDTEP and all-industry drawback
cover different levies and are commonly claimed together; both are claimed through declarations in the shipping bill; export proceeds
must be realised within the FEMA period or benefits are recovered; reported RoDTEP rates in 2026 ranged roughly 0.3%-3.9% (not quoted
on page as a table).
Demand: sweep ac321 (30 Nov 2026), all 7 markets: 'rodtep rates', 'rodtep rates as per hsn code', 'drawback rates', 'drawback rates as
per hs code', 'drawback rates for exports' (coverage 0.33-0.50). No RoDTEP / drawback page on the site. Exporters need advice. User
steer 26 Nov 2026.
Facts (verified by web search 30 Nov 2026 - All India Radio News on extension to 31 December 2026, NewKerala (October 2026), Business
Standard and IBEF on extension to March 2026, Free Press Journal / Outlook Business on extension to September 2026, Angel One, Drishti
IAS on coverage of DTA / AA / SEZ / EOU, 5paisa on a likely five-year extension). No rate tables, no government fees, no portal paths.
advisory_lib.contact() is not used."""
import advisory_lib as A
from advisory_lib import ul, table, call_box, sources
from build_lib import page, write_page

A.UPDATED = "Last updated: 30 November 2026."
SLUG = "rodtep-vs-duty-drawback-india-exporters-rodtep-rates-extended-31-december-2026-e-scrips-all-industry-drawback-rates-brand-rate-shipping-bill-2026"

C = ("WhatsApp +91 78018 87130 or email info@bharatquantumprospera.com with your export products and HS codes, whether you export "
     "from DTA, under advance authorisation, from an SEZ or as an EOU, how you claim RoDTEP and drawback today, unutilised scrips, "
     "and any recovery notice. Or book a call directly.")
PAGES = [dict(
    slug=SLUG,
    title="RoDTEP vs Duty Drawback for Exporters (2026): RoDTEP Extended to 31 December 2026, E-Scrips, All-Industry Drawback Rates, Brand Rate and Claiming Both",
    em="two different refunds - most exporters can claim both.",
    kicker="/ Exporters of goods from DTA, SEZ, EOU and advance authorisation &middot; Export incentives &middot; Updated 2026-11-30",
    lead=("<strong>RoDTEP refunds embedded taxes that are not otherwise refunded - such as taxes on fuel and electricity duty - as a percentage of FOB value, credited as transferable e-scrips that pay basic customs duty. "
          "It has been extended to 31 December 2026 with existing rates and value caps unchanged, and covers DTA, advance authorisation, SEZ and EOU exports. "
          "Duty drawback separately refunds customs duty on inputs at all-industry rates or a brand rate - and the two are commonly claimed together through the shipping bill.</strong>"),
    sections=[
        ("/ RoDTEP and drawback compared", "What each refunds and how.",
         table(["Point", "RoDTEP", "Duty drawback"], [
             ["What it refunds", "Embedded central, state and local taxes not otherwise refunded", "Customs duty (and residual central excise) on inputs"],
             ["Rate basis", "Notified % of FOB with value caps per unit", "All-industry rates by CBIC, or a brand rate"],
             ["Form of benefit", "Transferable e-scrips to pay basic customs duty", "Credited to the exporter's bank account"],
             ["Who can claim", "DTA, advance authorisation, SEZ and EOU exports (separate rate appendices)", "Exporters meeting drawback conditions"],
             ["Status", "Extended to 31 December 2026, rates unchanged", "Rates notified and revised periodically"],
             ["How to claim", "Declaration in the shipping bill", "Declaration in the shipping bill"]])
         + ul("<strong>Both together:</strong> RoDTEP and all-industry drawback cover different levies, so exporters commonly claim both on the same shipment where eligible.",
              "<strong>Longer extension:</strong> a five-year continuation has been reported as likely but not yet notified - watch DGFT notifications after December 2026.")),
        ("/ Practical points", "Claiming fully and safely.",
         ul("<strong>Declare in the shipping bill:</strong> missing the RoDTEP or drawback declaration at export usually means losing the benefit for that shipment.",
            "<strong>Check the HS code rate:</strong> rates and caps differ by tariff line and by DTA vs AA / SEZ / EOU appendix.",
            "<strong>Use or sell scrips:</strong> RoDTEP scrips can pay basic customs duty or be transferred; track expiry and accounting.",
            "<strong>Brand rate:</strong> if the all-industry drawback rate is far below actual duties paid, apply for a brand rate with cost data.",
            "<strong>Realisation:</strong> export proceeds must be realised within the FEMA period or RoDTEP and drawback are recovered.",
            "<strong>Accounting and tax:</strong> export incentives are taxable income when received or accrued - book them correctly.")
         + call_box("Export incentive help", ["RoDTEP and drawback eligibility check",
                                              "Shipping bill declaration review",
                                              "Scrip utilisation and transfer",
                                              "Brand rate application support",
                                              "Recovery and realisation issues"],
                    "Products and HS codes, export route, current claims, scrips, notices.")
         + sources("Foreign Trade Policy 2023 and DGFT notifications on RoDTEP (Appendix 4R / 4RE); Customs and Central Excise Duties Drawback Rules; All India Radio and NewKerala (October 2026), Business Standard, IBEF, Free Press Journal, Outlook Business, Angel One, Drishti IAS and 5paisa reports; site export business, LUT, advance authorisation, EPCG and IGST on imports pages.")),
    ],
    faqs=[("What is RoDTEP?", "Remission of Duties and Taxes on Exported Products - it refunds embedded taxes not otherwise refunded, as a percentage of FOB value with caps, through transferable e-scrips usable to pay basic customs duty."),
          ("Is RoDTEP extended?", "Yes. It was extended to 31 December 2026 with existing rates and value caps unchanged. A longer extension has been reported as likely but not yet notified."),
          ("Can I claim RoDTEP and duty drawback together?", "Generally yes. RoDTEP covers embedded taxes not otherwise refunded and all-industry drawback covers customs duty on inputs, so both are commonly claimed on the same shipment where eligible."),
          ("Is RoDTEP available for SEZ, EOU and advance authorisation exports?", "Yes. The scheme covers exports by DTA units, advance authorisation holders, SEZ units and EOUs, with separate rate appendices."),
          ("What is a brand rate of drawback?", "A drawback rate fixed for an exporter's specific product on actual duty data, where the all-industry rate does not adequately cover the duties paid."),
          ("What should I send to start?", "WhatsApp +91 78018 87130 or email info@bharatquantumprospera.com with products and HS codes, export route, current claims, scrips and any notices. Or book a call directly.")],
    related=[("how-to-start-export-business-india-iec-gst-lut-rcmc-ad-code-documents-payment-realisation-2026.html", "How to start an export business"),
             ("advance-authorisation-scheme-india-ftp-2023-duty-free-inputs-sion-value-addition-export-obligation-igst-pre-import-condition-cosmo-films-2026.html", "Advance authorisation scheme"),
             ("epcg-scheme-india-foreign-trade-policy-2023-zero-duty-capital-goods-export-obligation-6-times-6-years-igst-exemption-eodc-green-technology-2026.html", "EPCG scheme"),
             ("is-lut-mandatory-for-export-of-goods-gst-rfd-11-rule-96a-export-without-igst-vs-igst-refund-3-months-sez-eligibility-2026.html", "LUT for export of goods")],
    cta_h="Exporting goods?", cta_b=C,
    keywords="rodtep rates, rodtep scheme extended december 2026, rodtep vs drawback, drawback rates, all industry rate drawback, brand rate drawback, rodtep e-scrip, rodtep for sez eou advance authorisation, can i claim rodtep and drawback together, rodtep rates as per hsn code",
    desc="RoDTEP vs duty drawback: RoDTEP refunds embedded taxes as % of FOB via transferable e-scrips, extended to 31 December 2026 with rates unchanged, covering DTA, AA, SEZ and EOU exports; drawback refunds customs duty on inputs at all-industry or brand rates; both claimed via the shipping bill.",
    howto={"name": "How to claim RoDTEP and drawback", "description": "Check, declare, use, realise.", "steps": [
        {"name": "Check rates", "text": "Find the RoDTEP and drawback rates for your HS code and export route."},
        {"name": "Declare in the shipping bill", "text": "Make both declarations at the time of export."},
        {"name": "Use the benefits", "text": "Use or transfer RoDTEP scrips; receive drawback in the bank."},
        {"name": "Realise proceeds", "text": "Realise export proceeds within the FEMA period to keep the benefits."}]})]

for p in PAGES:
    html = page(slug=p["slug"], title=p["title"], description=p["desc"], keywords=p["keywords"], hero_kicker=p["kicker"],
                hero_title_html=f'{p["title"]}, <em>{p["em"]}</em>', hero_lead=p["lead"], sections=p["sections"], faqs=p["faqs"],
                related=[(h, "Related", t) for h, t in p["related"]], cta_headline=p["cta_h"], cta_body=p["cta_b"], howto=p["howto"])
    write_page(p["slug"], html)
print("Batch QA complete")
