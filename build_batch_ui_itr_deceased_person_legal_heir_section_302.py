# -*- coding: utf-8 -*-
"""Batch UI (1 Dec 2026): Filing the income tax return of a deceased person - legal heir registration and liability. Verified from 2+
sources: legal representative liable to pay tax the deceased would have paid, deemed an assessee, liability limited to the extent of the
estate inherited (old section 159; Income Tax Department section 159 pages; Business Standard; Outlook Business; Taxscan; Morningstar);
proceedings started in the person's lifetime can continue against the legal representative (old 159); Income-tax Act, 2025 section 302
'Legal representative' in Chapter XVII (Income Tax Department section 302 page; taxmann commentary: 302(1) similar to old 159); legal heir
must register on the e-filing portal before filing; documents commonly listed: deceased's PAN, death certificate, heir's PAN, proof of legal
heirship such as a legal heir certificate from a court or local revenue authority, registered will or family pension certificate (ITD
e-filing legal heir user manual; Outlook Business; Taxscan; StudyCafe); estate may need its own PAN if it keeps earning income. Portal menu
paths NOT stated (sources differ). No fees; no amounts."""
import advisory_lib as A
from advisory_lib import ul, table, call_box, sources
from build_lib import page, write_page

A.UPDATED = "Last updated: 1 December 2026."
SLUG = "how-to-file-itr-of-deceased-person-india-2026-legal-heir-registration-documents-section-159-now-section-302-liability-limited-to-estate-refund"

P = {
    "inh": "inherited-property-india-rules-rights-sale-tax-nri-resident-2026.html",
    "ref": "itr-refund-delayed-2026-why-and-what-to-do.html",
    "will": "nri-will-india-probate-not-mandatory-mumbai-chennai-kolkata-succession-legal-heir-certificate-2026.html",
    "fsa": "family-settlement-agreement-india-income-tax-implications-not-transfer-section-56-2-x-relative-stamp-duty-registration-nri-2026.html",
    "pen": "is-income-tax-applicable-on-pension-india-2026-standard-deduction-commuted-pension-exemption-family-pension-senior-citizen-75-no-itr.html",
    "late": "belated-itr-31-december-2026-section-139-4-india.html",
}
def L(k, t):
    return f'<a href="{P[k]}">{t}</a>'

C = ("WhatsApp +91 78018 87130 or email info@bharatquantumprospera.com with the death certificate, the deceased's PAN and Form 26AS / AIS, "
     "proof of legal heirship and details of any notice or pending refund. Or book a call directly.")
PAGES = [dict(
    slug=SLUG,
    title="How to File the ITR of a Deceased Person in India (2026): Legal Heir Registration, Documents, Section 159 (Now Section 302) and Liability Limited to the Estate",
    em="the return still has to be filed - and the legal heir signs it.",
    kicker="/ Families, legal heirs, executors and nominees &middot; Income tax &middot; Updated 2026-12-01",
    lead=("<strong>When a taxpayer dies, the income earned up to the date of death must still be reported, and the legal heir files that return. "
          "The legal representative is treated as the assessee for the deceased's tax, but liability is limited to the value of the estate inherited (old section 159, now section 302 of the Income-tax Act, 2025). "
          "Before filing, the legal heir must register on the income tax e-filing portal with the death certificate, the deceased's PAN, their own PAN and proof of legal heirship.</strong>"),
    sections=[
        ("/ The rules at a glance", "Who files and what.",
         table(["Point", "Position (as reported)"], [
             ["Who files", "The legal heir or legal representative"],
             ["Law", "Old section 159; section 302 (Legal representative) of the Income-tax Act, 2025"],
             ["Liability", "Limited to the value of the estate inherited"],
             ["Income covered", "From the start of the year up to the date of death"],
             ["Income after death", "Taxed in the hands of heirs or the estate, not the deceased"],
             ["Pending notices", "Proceedings can continue against the legal representative"],
             ["Registration", "Legal heir registration on the e-filing portal before filing"]])
         + ul("<strong>Documents commonly needed:</strong> deceased's PAN, death certificate, the heir's PAN and proof of heirship.",
              "<strong>Proof of heirship:</strong> a legal heir certificate from a court or revenue authority, a registered will or a family pension certificate, as reported.",
              "<strong>Portal steps:</strong> menu paths change - follow the current e-filing screens for legal heir registration.")),
        ("/ Practical steps", "From registration to refund.",
         ul("<strong>Collect records:</strong> Form 26AS, AIS, bank and pension statements up to the date of death.",
            "<strong>Pick the right ITR:</strong> based on the income the deceased had in that part of the year.",
            "<strong>Refunds:</strong> TDS refunds can be claimed through the return - see " + L("ref", "refund delays") + ".",
            "<strong>Missed deadlines:</strong> see " + L("late", "belated returns") + ".",
            "<strong>Assets passing to heirs:</strong> see " + L("inh", "inherited property") + " and " + L("fsa", "family settlements") + ".",
            "<strong>Estate income:</strong> if the estate keeps earning before distribution, it may need its own PAN and return.")
         + call_box("filing for a deceased family member", ["Legal heir registration",
                                                            "Final return of the deceased",
                                                            "Pending notices and demands",
                                                            "Refund claims",
                                                            "Estate and inherited asset tax"],
                    "Death certificate, PAN, 26AS / AIS, heirship proof, notices.")
         + sources("Income-tax Act, 1961 section 159; Income-tax Act, 2025 section 302 (Income Tax Department section page; taxmann); Income Tax Department e-filing legal heir registration user manual; Business Standard, Outlook Business, Taxscan, Morningstar, StudyCafe, taxguru.")),
    ],
    faqs=[("Is it mandatory to file ITR for a deceased person?", "Yes, where the income up to the date of death requires a return; the legal heir files it."),
          ("Who is liable for the tax of a deceased person?", "The legal representative, but only up to the value of the estate inherited (old section 159, now section 302)."),
          ("What documents are needed to register as legal heir?", "Typically the death certificate, the deceased's PAN, the heir's PAN and proof of legal heirship."),
          ("Can a refund of the deceased be claimed?", "Yes. The legal heir can file the return and claim the TDS refund."),
          ("What happens to income earned after death?", "It is taxed in the hands of the heirs or the estate, not in the deceased's return."),
          ("What should I send to start?", "WhatsApp +91 78018 87130 or email info@bharatquantumprospera.com with the death certificate, PAN and heirship proof. Or book a call directly.")],
    related=[(P["inh"], "Inherited property rules and tax"),
             (P["will"], "Wills, probate and legal heir certificates"),
             (P["ref"], "ITR refund delayed"),
             (P["pen"], "Pension and family pension tax")],
    cta_h="Filing for a family member who has passed away?", cta_b=C,
    keywords="itr for deceased person, how to file itr of deceased, legal heir registration income tax, section 159 legal representative, section 302 income tax act 2025, deceased tax refund legal heir, documents for legal heir registration, tax liability of legal heir, estate pan india, death certificate income tax",
    desc="How to file the ITR of a deceased person in India: legal heir registers on the e-filing portal with death certificate, PANs and heirship proof; legal representative liable only up to the estate (old section 159, now section 302); income up to date of death; refunds claimable.",
    howto={"name": "How to file the return of a deceased person", "description": "Register, collect, file, close.", "steps": [
        {"name": "Register", "text": "Register as legal heir on the e-filing portal."},
        {"name": "Collect", "text": "26AS, AIS and statements up to the date of death."},
        {"name": "File", "text": "File and verify the return as legal representative."},
        {"name": "Close", "text": "Deal with notices, refunds and estate income."}]})]

for p in PAGES:
    html = page(slug=p["slug"], title=p["title"], description=p["desc"], keywords=p["keywords"], hero_kicker=p["kicker"],
                hero_title_html=f'{p["title"]}, <em>{p["em"]}</em>', hero_lead=p["lead"], sections=p["sections"], faqs=p["faqs"],
                related=[(h, "Related", t) for h, t in p["related"]], cta_headline=p["cta_h"], cta_body=p["cta_b"], howto=p["howto"])
    write_page(p["slug"], html)
print("Batch UI complete")
