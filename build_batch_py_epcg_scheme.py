# -*- coding: utf-8 -*-
"""Batch PY (30 Nov 2026): EPCG (Export Promotion Capital Goods) scheme under the Foreign Trade Policy 2023 - import (or domestic
procurement) of capital goods for pre-production, production and post-production at zero customs duty against an export obligation
(EO) generally of six times the duties, taxes and cess saved, to be fulfilled within six years from authorisation (as in the FTP
chapter 5 framework; check the current FTP text); reduced EO for notified green technology products (FTP 2023 added items such as
rainwater harvesting systems / filters and green hydrogen; battery electric vehicles, vertical farming, wastewater treatment among
covered items); average export obligation to be maintained every financial year until EO is complete (dairy sector exempted under FTP
2023); authorisation validity extended to 24 months under FTP 2023; IGST and compensation cess on EPCG imports exempted by customs
notification subject to conditions (check current validity); domestic sourcing of capital goods allowed, with supplies to EPCG holders
treated as deemed exports (site deemed exports page); EO fulfilment proved by exports and redemption through the export obligation
discharge certificate (EODC); on default, the duty saved in proportion to unfulfilled EO is payable with interest (a one-time amnesty
under FTP 2023 closed on 30 September 2023); installation certificate for the capital goods within the specified time.
Demand: sweep ac321 (30 Nov 2026), all 7 markets: 'epcg scheme', 'epcg scheme benefits', 'epcg scheme for import of capital goods',
'epcg scheme gst exemption', 'epcg scheme full form' (coverage 0.33-0.50). EPCG only mentioned on the site's deemed exports page.
Manufacturer-exporters and service exporters need advice. User steer 26 Nov 2026.
Facts (verified by web search 30 Nov 2026 - EY alert on FTP 2023, Deloitte newsletter, Taxmann on key changes in FTP 2023 and overview,
ELP analysis, Khaitan Ergo note, Lakshmikumaran and Sridharan highlights, RSM India newsflash, Grant Thornton, Invest India page on FTP
2023, DGFT minutes). The six-times / six-year EO and IGST exemption are stated with 'check current text' since search did not
re-confirm them; block-wise percentages are not quoted. No government fees, no DGFT portal paths. advisory_lib.contact() is not used."""
import advisory_lib as A
from advisory_lib import ul, table, call_box, sources
from build_lib import page, write_page

A.UPDATED = "Last updated: 30 November 2026."
SLUG = "epcg-scheme-india-foreign-trade-policy-2023-zero-duty-capital-goods-export-obligation-6-times-6-years-igst-exemption-eodc-green-technology-2026"

C = ("WhatsApp +91 78018 87130 or email info@bharatquantumprospera.com with what capital goods you plan to import or buy, your "
     "products and export markets, past three years' exports, any existing EPCG authorisations and their export obligation status, "
     "and your IEC and GST details. Or book a call directly.")
PAGES = [dict(
    slug=SLUG,
    title="EPCG Scheme in India (2026): Zero-Duty Capital Goods Under the Foreign Trade Policy 2023, Export Obligation, IGST Exemption, EODC and Default",
    em="zero duty on machinery today, export obligation for years after.",
    kicker="/ Manufacturer-exporters, service exporters and project companies &middot; Foreign trade incentives &middot; Updated 2026-11-30",
    lead=("<strong>The EPCG scheme lets exporters import or domestically buy capital goods at zero customs duty against an export obligation - generally six times the duties and taxes saved, to be met within six years from authorisation. "
          "The Foreign Trade Policy 2023 extended authorisation validity to 24 months, widened reduced-obligation green technology items, and kept the average export obligation that must be met every year. "
          "Miss the obligation and the duty saved becomes payable with interest - so planning and tracking matter as much as the saving.</strong>"),
    sections=[
        ("/ How the scheme works", "Benefit and obligation.",
         table(["Point", "Position"], [
             ["Benefit", "Zero customs duty on capital goods for pre-production, production and post-production; domestic sourcing allowed"],
             ["Export obligation (EO)", "Generally six times the duties, taxes and cess saved, within six years from authorisation (check current FTP text)"],
             ["Average export obligation", "To be maintained every financial year until EO is completed (dairy sector exempted under FTP 2023)"],
             ["Green technology products", "Reduced EO; FTP 2023 added items such as rainwater harvesting systems and green hydrogen"],
             ["Authorisation validity", "24 months under FTP 2023 (earlier 18 months)"],
             ["GST on imports", "IGST and compensation cess exemption on EPCG imports by customs notification, subject to conditions - check current validity"]])
         + ul("<strong>Domestic suppliers:</strong> supplies of capital goods to EPCG holders are deemed exports - see the deemed exports page.",
              "<strong>Redemption:</strong> once EO is met, the authorisation is redeemed through the export obligation discharge certificate (EODC).")),
        ("/ Practical points", "Getting it right over six years.",
         ul("<strong>Plan the obligation:</strong> model realistic exports against the EO and the yearly average before importing; over-optimistic plans lead to defaults.",
            "<strong>Installation:</strong> install the capital goods and obtain the installation certificate within the specified time.",
            "<strong>Track every year:</strong> link shipping bills and realisation to the authorisation and keep an EO tracker.",
            "<strong>Default:</strong> unfulfilled EO means paying the duty saved in proportion with interest; the 2023 amnesty window closed on 30 September 2023.",
            "<strong>Accounting and GST:</strong> capitalise the goods correctly, reflect any contingent liability, and handle GST on domestic procurement under deemed export rules.",
            "<strong>Restructuring:</strong> mergers, sale of units and insolvency affect EPCG obligations - take advice before any change.")
         + call_box("EPCG help", ["Eligibility and EO planning",
                                  "Authorisation application support",
                                  "EO tracking and yearly average",
                                  "EODC redemption",
                                  "Default and regularisation"],
                    "Capital goods, products, exports, existing authorisations, IEC.")
         + sources("Foreign Trade Policy 2023, chapter 5 (EPCG); EY, Deloitte, Taxmann, ELP, Khaitan, Lakshmikumaran and Sridharan, RSM India and Grant Thornton notes on FTP 2023; Invest India page on FTP 2023; DGFT meeting minutes; site deemed exports, IGST on imports and export business pages.")),
    ],
    faqs=[("What is the EPCG scheme?", "Export Promotion Capital Goods - it allows import or domestic purchase of capital goods at zero customs duty against an export obligation, under the Foreign Trade Policy 2023."),
          ("What is the export obligation under EPCG?", "Generally six times the duties, taxes and cess saved, to be fulfilled within six years from authorisation, along with an average export obligation each year. Check the current FTP text for your case."),
          ("Is IGST exempt on EPCG imports?", "IGST and compensation cess exemption has been provided on EPCG imports by customs notification, subject to conditions - check its current validity."),
          ("What happens if the export obligation is not met?", "The duty saved, in proportion to the unfulfilled obligation, becomes payable with interest. The one-time amnesty under FTP 2023 closed on 30 September 2023."),
          ("Can capital goods be bought in India under EPCG?", "Yes. Domestic sourcing is allowed, and supplies to EPCG holders are treated as deemed exports for the supplier."),
          ("What should I send to start?", "WhatsApp +91 78018 87130 or email info@bharatquantumprospera.com with capital goods plans, products and markets, past exports, existing authorisations and IEC. Or book a call directly.")],
    related=[("deemed-exports-under-gst-notification-48-2017-refund-advance-authorisation-eou-epcg-0-1-percent-merchant-export-2026.html", "Deemed exports, EPCG and advance authorisation"),
             ("igst-on-import-of-goods-india-calculation-assessable-value-bcd-social-welfare-surcharge-can-i-claim-gst-credit-on-imports-bill-of-entry-2026.html", "IGST on import of goods"),
             ("how-to-start-export-business-india-iec-gst-lut-rcmc-ad-code-documents-payment-realisation-2026.html", "How to start an export business"),
             ("high-sea-sales-under-gst-india-igst-only-at-customs-circular-33-2017-schedule-iii-non-supply-final-buyer-itc-reporting-gstr-1-gstr-9-2026.html", "High sea sales under GST")],
    cta_h="Importing machinery for exports?", cta_b=C,
    keywords="epcg scheme, epcg scheme benefits, epcg scheme for import of capital goods, epcg scheme gst exemption, epcg export obligation six times, epcg full form, epcg eodc, epcg green technology reduced export obligation, epcg average export obligation, foreign trade policy 2023 epcg",
    desc="EPCG scheme under FTP 2023: zero-duty capital goods against export obligation of generally six times duty saved within six years; average yearly obligation; 24-month validity; green technology reduced EO; IGST exemption by notification; EODC redemption; default with interest.",
    howto={"name": "How to use the EPCG scheme", "description": "Plan, apply, install, export, redeem.", "steps": [
        {"name": "Plan the obligation", "text": "Model exports against six times the duty saved and the yearly average."},
        {"name": "Apply and import", "text": "Obtain the authorisation and import or procure the capital goods duty-free."},
        {"name": "Install and export", "text": "Install within time and link exports to the authorisation every year."},
        {"name": "Redeem", "text": "Obtain the EODC once the obligation is met."}]})]

for p in PAGES:
    html = page(slug=p["slug"], title=p["title"], description=p["desc"], keywords=p["keywords"], hero_kicker=p["kicker"],
                hero_title_html=f'{p["title"]}, <em>{p["em"]}</em>', hero_lead=p["lead"], sections=p["sections"], faqs=p["faqs"],
                related=[(h, "Related", t) for h, t in p["related"]], cta_headline=p["cta_h"], cta_body=p["cta_b"], howto=p["howto"])
    write_page(p["slug"], html)
print("Batch PY complete")
