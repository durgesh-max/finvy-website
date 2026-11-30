# -*- coding: utf-8 -*-
"""Batch PZ (30 Nov 2026): Advance authorisation scheme under the Foreign Trade Policy 2023 - duty-free import (or domestic
procurement) of inputs physically incorporated in export products, plus fuel, oil, catalyst and packing material, based on standard
input-output norms (SION) or ad hoc norms; minimum value addition generally 15% (higher or lower for some items - check FTP chapter 4);
export obligation generally within 18 months from authorisation (extensions possible); actual user condition on inputs (transfer
allowed only as the FTP permits after EO); advance authorisation for annual requirement for regular exporters; IGST and compensation
cess exemption on imports under advance authorisation - the Supreme Court in Union of India v. Cosmo Films (28 April 2023) upheld the
'pre-import condition' attached to that exemption for imports between 13 October 2017 and 9 January 2019, and DGFT Trade Notice
07/2023-24 (8 June 2023) addressed those authorisations; the pre-import condition was removed for later imports (from 10 January 2019);
redemption through EODC after EO; default - duty saved with interest; difference from EPCG (capital goods) and DFIA (post-export,
transferable); domestic supplies to advance authorisation holders treated as deemed exports (site deemed exports page).
Demand: sweep ac321 (30 Nov 2026), all 7 markets: 'advance authorisation scheme', 'advance authorisation scheme dgft', 'advance
authorisation scheme code', 'advance authorisation scheme for gold' (coverage 0.33-0.50). Advance authorisation only mentioned on the
site's deemed exports page. Manufacturer-exporters need advice. User steer 26 Nov 2026.
Facts (verified by web search 30 Nov 2026 - Supreme Court judgment in Union of India v. Cosmo Films (28 April 2023, sci.gov.in /
LiveLaw), Taxmann, Lakshmikumaran and Sridharan, EY alert, Grant Thornton notes on the pre-import condition, Business Standard column,
Taxguru, Mumbai customs ruling (February 2026)). The 15% value addition and 18-month EO period follow the FTP chapter 4 framework and
are stated with 'check current text' because search did not re-confirm them; no government fees, no DGFT portal paths.
advisory_lib.contact() is not used."""
import advisory_lib as A
from advisory_lib import ul, table, call_box, sources
from build_lib import page, write_page

A.UPDATED = "Last updated: 30 November 2026."
SLUG = "advance-authorisation-scheme-india-ftp-2023-duty-free-inputs-sion-value-addition-export-obligation-igst-pre-import-condition-cosmo-films-2026"

C = ("WhatsApp +91 78018 87130 or email info@bharatquantumprospera.com with your export products, the inputs you import or buy, "
     "whether SION norms exist for your product, past exports, any existing advance authorisations and their status, and any "
     "IGST pre-import notice received. Or book a call directly.")
PAGES = [dict(
    slug=SLUG,
    title="Advance Authorisation Scheme in India (2026): Duty-Free Inputs Under FTP 2023, SION Norms, Value Addition, Export Obligation and the IGST Pre-Import Condition",
    em="duty-free inputs - if they go into what you export.",
    kicker="/ Manufacturer-exporters and merchant exporters with supporting manufacturers &middot; Foreign trade incentives &middot; Updated 2026-11-30",
    lead=("<strong>An advance authorisation lets an exporter import or buy, without duty, the inputs that are physically incorporated in export products - plus fuel, oil, catalyst and packing - based on standard input-output norms (SION) or ad hoc norms. "
          "It comes with a minimum value addition (generally 15%) and an export obligation (generally within 18 months). "
          "For the IGST exemption, the Supreme Court in Cosmo Films (April 2023) upheld the pre-import condition for imports between 13 October 2017 and 9 January 2019 - many exporters still face demands for that period.</strong>"),
    sections=[
        ("/ How the scheme works", "Benefit, norms and obligation.",
         table(["Point", "Position"], [
             ["Benefit", "Duty-free import or domestic procurement of inputs physically incorporated in export products, plus fuel, oil, catalyst and packing"],
             ["Norms", "Standard input-output norms (SION) or ad hoc norms where no SION exists"],
             ["Minimum value addition", "Generally 15% (different for some items - check FTP chapter 4)"],
             ["Export obligation period", "Generally 18 months from authorisation, with extensions possible"],
             ["Actual user condition", "Inputs to be used by the holder or supporting manufacturer; transfer only as the FTP permits"],
             ["IGST on imports", "Exempt subject to conditions; pre-import condition upheld for 13 October 2017 - 9 January 2019 imports (Cosmo Films, 2023)"]])
         + ul("<strong>Annual requirement:</strong> regular exporters can take an advance authorisation for their annual requirement based on past exports.",
              "<strong>Domestic suppliers:</strong> supplies to advance authorisation holders are deemed exports - see the deemed exports page.")),
        ("/ Practical points", "Using it well and staying compliant.",
         ul("<strong>Pre-import period demands:</strong> for the 2017-2019 window, review DGFT Trade Notice 07/2023-24 and the customs process to regularise with IGST and interest, and claim credit where allowed.",
            "<strong>Match norms to production:</strong> keep consumption records that match SION or ad hoc norms; wastage beyond norms is not covered.",
            "<strong>Track exports:</strong> link shipping bills and realisation to the authorisation; plan extension requests before the period ends.",
            "<strong>Redemption:</strong> after meeting the obligation, close the authorisation through the export obligation discharge certificate (EODC).",
            "<strong>Default:</strong> unfulfilled obligation means paying the duty saved with interest on the shortfall inputs.",
            "<strong>Compare schemes:</strong> EPCG is for capital goods; DFIA is a post-export transferable authorisation - choose by business model.")
         + call_box("Advance authorisation help", ["Scheme choice: AA, DFIA or EPCG",
                                                   "Norms and application support",
                                                   "Consumption and export tracking",
                                                   "EODC redemption",
                                                   "Pre-import IGST demand review"],
                    "Products, inputs, norms, exports, existing authorisations, notices.")
         + sources("Foreign Trade Policy 2023, chapter 4; Supreme Court in Union of India v. Cosmo Films Ltd (28 April 2023); DGFT Trade Notice 07/2023-24 (8 June 2023); Taxmann, Lakshmikumaran and Sridharan, EY, Grant Thornton, Business Standard and Taxguru notes; site deemed exports, EPCG, IGST on imports and export business pages.")),
    ],
    faqs=[("What is the advance authorisation scheme?", "A Foreign Trade Policy scheme allowing duty-free import or domestic procurement of inputs physically incorporated in export products, plus fuel, oil, catalyst and packing, based on SION or ad hoc norms."),
          ("What is the export obligation under advance authorisation?", "Generally to be fulfilled within 18 months from authorisation, with a minimum value addition generally of 15%. Check FTP chapter 4 for your product."),
          ("Is IGST exempt on imports under advance authorisation?", "Yes, subject to conditions. For imports between 13 October 2017 and 9 January 2019, the Supreme Court in Cosmo Films upheld the pre-import condition, so IGST may be payable with interest where it was not met."),
          ("What is the difference between advance authorisation and EPCG?", "Advance authorisation covers inputs used in export products; EPCG covers capital goods against a longer export obligation."),
          ("Can domestic suppliers benefit from an advance authorisation?", "Yes. Supplies to advance authorisation holders are treated as deemed exports for the supplier."),
          ("What should I send to start?", "WhatsApp +91 78018 87130 or email info@bharatquantumprospera.com with export products, inputs, norms, past exports, existing authorisations and any notices. Or book a call directly.")],
    related=[("epcg-scheme-india-foreign-trade-policy-2023-zero-duty-capital-goods-export-obligation-6-times-6-years-igst-exemption-eodc-green-technology-2026.html", "EPCG scheme"),
             ("deemed-exports-under-gst-notification-48-2017-refund-advance-authorisation-eou-epcg-0-1-percent-merchant-export-2026.html", "Deemed exports"),
             ("igst-on-import-of-goods-india-calculation-assessable-value-bcd-social-welfare-surcharge-can-i-claim-gst-credit-on-imports-bill-of-entry-2026.html", "IGST on import of goods"),
             ("how-to-start-export-business-india-iec-gst-lut-rcmc-ad-code-documents-payment-realisation-2026.html", "How to start an export business")],
    cta_h="Importing inputs for exports?", cta_b=C,
    keywords="advance authorisation scheme, advance authorisation scheme dgft, advance authorization sion, advance authorisation value addition 15 percent, advance authorisation export obligation 18 months, pre-import condition igst, cosmo films supreme court, advance authorisation eodc, advance authorisation vs epcg, advance authorisation for annual requirement",
    desc="Advance authorisation scheme under FTP 2023: duty-free inputs incorporated in exports on SION / ad hoc norms; value addition generally 15%; export obligation generally 18 months; IGST pre-import condition upheld for 2017-2019 imports (Cosmo Films); EODC; default.",
    howto={"name": "How to use an advance authorisation", "description": "Norms, apply, import, export, redeem.", "steps": [
        {"name": "Check the norms", "text": "Find SION for your product or plan an ad hoc norm application."},
        {"name": "Apply and import", "text": "Obtain the authorisation and import or procure inputs duty-free."},
        {"name": "Export within the period", "text": "Meet value addition and export obligation, generally within 18 months."},
        {"name": "Redeem", "text": "Close the authorisation with the EODC; regularise any shortfall."}]})]

for p in PAGES:
    html = page(slug=p["slug"], title=p["title"], description=p["desc"], keywords=p["keywords"], hero_kicker=p["kicker"],
                hero_title_html=f'{p["title"]}, <em>{p["em"]}</em>', hero_lead=p["lead"], sections=p["sections"], faqs=p["faqs"],
                related=[(h, "Related", t) for h, t in p["related"]], cta_headline=p["cta_h"], cta_body=p["cta_b"], howto=p["howto"])
    write_page(p["slug"], html)
print("Batch PZ complete")
