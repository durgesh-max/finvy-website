# -*- coding: utf-8 -*-
"""Batch XM (3 Dec 2026): customs advance ruling validity extended from three to five years - section 28J(2) of the Customs Act amended by
the Finance Act 2026 with effect from 30 March 2026. Verified from 2+ sources: Finance Bill 2026 proposed extending validity of customs advance
rulings from three to five years (Taxscan; Lakshmikumaran & Sridharan; ICAI journal; Taxmann); section 28J(2) amended with effect from 30 March
2026 when the Finance Act 2026 received assent (search summaries citing TaxGuru / Taxmann; Thomson Reuters) - date attributed; rulings in force
on that date can be extended so that they run five years from their original date, on the applicant's request (Taxscan; LKS) - attributed;
a ruling still ceases on a change in law or facts (Taxscan; LKS); Customs Authority for Advance Rulings decides questions listed in section
28H such as classification, valuation and applicability of notifications (statute; LKS) - stated generally. Application fee NOT stated.
Voluntary revision of entries regulations - separate topic, NOT covered. No fees."""
import advisory_lib as A
from advisory_lib import ul, table, call_box, sources
from build_lib import page, write_page

A.UPDATED = "Last updated: 3 December 2026."
SLUG = "customs-advance-ruling-india-validity-extended-three-to-five-years-section-28j-finance-act-2026-caar-classification-valuation-foreign-supplier-importer"

P = {
    "igst": "igst-on-import-of-goods-india-calculation-assessable-value-bcd-social-welfare-surcharge-can-i-claim-gst-credit-on-imports-bill-of-entry-2026.html",
    "gstaar": "gst-advance-ruling-aar-how-to-apply-ara-01-questions-section-97-90-days-binding-appeal-aaar-2026.html",
    "emi": "eligible-manufacturer-importer-emi-scheme-deferred-customs-duty-payment-india-2026-section-47-circular-08-2026-aeo-portal-monthly-payment-till-march-2028.html",
    "dbi": "doing-business-in-india-2026-guide-for-foreign-companies-entity-tax-fdi-compliance-repatriation.html",
}
def L(k, t):
    return f'<a href="{P[k]}">{t}</a>'

C = ("WhatsApp +91 78018 87130 or email info@bharatquantumprospera.com with your IEC (or the importer's), the product and its technical "
     "details, the classification or valuation question and any existing ruling. Or book a call directly.")
PAGES = [dict(
    slug=SLUG,
    title="Customs Advance Ruling in India Now Valid for Five Years (2026): Section 28J Amended by the Finance Act 2026 - Classification, Valuation and Existing Rulings",
    em="one ruling now gives five years of certainty on classification and valuation.",
    kicker="/ Foreign suppliers, importers, manufacturers in India &middot; Customs advance rulings &middot; Updated 2026-12-03",
    lead=("<strong>The Finance Act 2026 amended section 28J(2) of the Customs Act to extend the validity of a customs advance ruling from three years to five years, reported as effective from 30 March 2026. "
          "Rulings already in force can, on the applicant's request, be extended so that they run for five years from their original date. A ruling still stops applying if the law or the facts change. "
          "Advance rulings from the Customs Authority for Advance Rulings settle questions such as classification, valuation and the applicability of exemption notifications before goods arrive. "
          "For foreign suppliers and Indian importers planning long product cycles, a five-year ruling cuts dispute risk at the port.</strong>"),
    sections=[
        ("/ The change at a glance", "What applies now.",
         table(["Point", "Position"], [
             ["Provision", "Section 28J(2), Customs Act 1962"],
             ["Change", "Validity of a customs advance ruling extended from three to five years"],
             ["Effective", "30 March 2026, as reported, with the Finance Act 2026"],
             ["Existing rulings", "Can be extended to five years from the original date on request, as reported"],
             ["Still ends if", "The law or the facts change"],
             ["Authority", "Customs Authority for Advance Rulings"],
             ["Typical questions", "Classification, valuation, applicability of notifications and others listed in section 28H"]])
         + ul("<strong>Duty on imports:</strong> see " + L("igst", "IGST on import of goods") + ".",
              "<strong>GST rulings:</strong> see " + L("gstaar", "GST advance ruling") + ".",
              "<strong>Manufacturer-importers:</strong> see " + L("emi", "EMI deferred customs duty") + ".")),
        ("/ When to seek a ruling", "Practical points.",
         ul("<strong>New products:</strong> seek a ruling before the first shipment where classification is unclear.",
            "<strong>Related-party pricing:</strong> valuation questions for group imports are worth settling early.",
            "<strong>Exemption claims:</strong> confirm a notification applies before you price on it.",
            "<strong>Existing rulings:</strong> check whether to request the extension to five years.",
            "<strong>Keep facts stable:</strong> document the product specification - a change can end the ruling.",
            "<strong>Foreign companies:</strong> see the " + L("dbi", "doing business in India guide") + ".")
         + call_box("customs advance rulings", ["Question framing and application",
                                               "Product and valuation documentation",
                                               "Extension requests for existing rulings",
                                               "Representation before the authority",
                                               "Post-ruling compliance"],
                    "IEC, product details, question, existing ruling.")
         + sources("Customs Act 1962 sections 28H and 28J as amended by the Finance Act 2026; Finance Bill 2026 memorandum; Taxscan, Lakshmikumaran & Sridharan, ICAI journal, Taxmann, Thomson Reuters, TaxGuru.")),
    ],
    faqs=[("How long is a customs advance ruling valid in India now?", "Five years, after the Finance Act 2026 amended section 28J(2) of the Customs Act; earlier it was three years."),
          ("From when does five-year validity apply?", "From 30 March 2026, as reported, when the Finance Act 2026 took effect."),
          ("Can an existing ruling get five years?", "Reportedly yes - on the applicant's request it can run five years from its original date."),
          ("When does a ruling stop applying?", "When the law or the facts on which it was given change."),
          ("What questions can a customs advance ruling cover?", "Questions listed in section 28H such as classification, valuation and applicability of notifications."),
          ("What should I send to start?", "WhatsApp +91 78018 87130 or email info@bharatquantumprospera.com with the product details and your question. Or book a call directly.")],
    related=[(P["igst"], "IGST on import of goods"),
             (P["gstaar"], "GST advance ruling"),
             (P["emi"], "EMI deferred customs duty"),
             (P["dbi"], "Doing business in India guide")],
    cta_h="Unsure how customs will classify or value your goods?", cta_b=C,
    keywords="customs advance ruling validity five years, section 28j amendment 2026, caar advance ruling india, customs advance ruling finance act 2026, customs classification ruling india, customs valuation advance ruling, extend existing customs advance ruling, customs authority for advance rulings 2026, foreign supplier customs ruling india, advance ruling three to five years customs",
    desc="Customs advance ruling in India now valid for five years: the Finance Act 2026 amended section 28J(2) (reported effective 30 March 2026); existing rulings can be extended to five years on request; rulings end if law or facts change; CAAR decides classification, valuation and notification questions.",
    howto={"name": "How to use a customs advance ruling", "description": "Frame, document, apply, maintain.", "steps": [
        {"name": "Frame", "text": "Define the classification, valuation or notification question."},
        {"name": "Document", "text": "Prepare product specifications and transaction facts."},
        {"name": "Apply", "text": "Apply to the Customs Authority for Advance Rulings."},
        {"name": "Maintain", "text": "Keep facts unchanged and track the five-year validity."}]})]

for p in PAGES:
    html = page(slug=p["slug"], title=p["title"], description=p["desc"], keywords=p["keywords"], hero_kicker=p["kicker"],
                hero_title_html=f'{p["title"]}, <em>{p["em"]}</em>', hero_lead=p["lead"], sections=p["sections"], faqs=p["faqs"],
                related=[(h, "Related", t) for h, t in p["related"]], cta_headline=p["cta_h"], cta_body=p["cta_b"], howto=p["howto"])
    write_page(p["slug"], html)
print("Batch XM complete")
