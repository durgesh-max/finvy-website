# -*- coding: utf-8 -*-
"""Batch ZZZZA (8 Dec 2026): W-8 vs W-9 - which form an Indian freelancer, NRI, Indian company or Indian-owned US LLC gives a US client.
Priority sweep ac404 (8 Dec) found 'what is a w8 vs w9' in all 7 markets with coverage 0.00; no site page mentions Form W-9 in a W-8 comparison
(user priority: US taxation).
Verified / sourced: IRS Instructions for the Requester of Form W-9 - W-9 is for US persons (US citizens, resident aliens, domestic
partnerships, corporations, LLCs, estates and trusts) to give a correct TIN; backup withholding at 24% applies to reportable payments when no
TIN or an incorrect TIN is given (IRS Topic 307; IRS backup withholding page). Foreign persons give the appropriate Form W-8 instead (W-8BEN for
individuals, W-8BEN-E for entities); undocumented foreign payees face 30% withholding on withholdable / FDAP payments (IRS W-9 requester
instructions; Thomson Reuters). IRS Instructions for Form W-8BEN - the owner of a disregarded entity, not the entity, submits the W-8; a W-8BEN
generally stays in effect until the last day of the third succeeding calendar year unless circumstances change (IRS; SmartAsset, Nasdaq).
Practitioner conflict on foreign-owned SMLLC giving W-9 noted but not adopted. No fees or amounts other than statutory withholding rates."""
import advisory_lib as A
from advisory_lib import ul, table, call_box, sources
from build_lib import page, write_page

A.UPDATED = "Last updated: 8 December 2026."
SLUG = "w8-vs-w9-difference-which-form-indian-freelancer-nri-indian-company-us-llc-gives-us-client-2026-w-8ben-w-8ben-e-24-percent-backup-withholding"

P = {
    "w8ben": "what-is-form-w-8ben.html",
    "w8bene": "how-to-fill-form-w-8ben-e-for-indian-company-or-llp-2026-chapter-3-status-chapter-4-fatca-active-nffe-50-percent-test-india-us-treaty-claim-us-clients.html",
    "contractor": "us-company-paying-indian-contractor-w-8ben-no-1099-gst-lut-pe-risk-2026.html",
    "1042": "form-1042-vs-1042-s-difference-for-us-companies-paying-indian-shareholders-parents-licensors-2026-due-march-15-extensions-e-filing-w-8ben-treaty.html",
    "gc": "us-green-card-holder-india-tax-complete-2026.html",
}
def L(k, t):
    return f'<a href="{P[k]}">{t}</a>'

C = ("WhatsApp +91 78018 87130 or email info@bharatquantumprospera.com with who is being paid (person, Indian company or US LLC), citizenship or "
     "green card status, the US payer and the type of income. Or book a call directly.")
PAGES = [dict(
    slug=SLUG,
    title="W-8 vs W-9 (2026): Which Form an Indian Freelancer, NRI, Indian Company or Indian-Owned US LLC Gives a US Client",
    em="W-9 is for US persons; W-8 is for foreign persons - the payee's US tax status decides, not where the money goes.",
    kicker="/ Indian freelancers, NRIs, Indian companies and US LLC owners &middot; US taxation &middot; Updated 2026-12-08",
    lead=("<strong>Form W-9 is given by a US person - a US citizen (even one living in India), a green card holder or other resident alien, or a US partnership, corporation, LLC, estate or trust - to give the payer a correct taxpayer identification number. If a US payee does not give a TIN, or the IRS says the TIN is wrong, the payer applies backup withholding at 24% on reportable payments. "
          "A foreign person gives a Form W-8 instead: W-8BEN for a foreign individual such as an Indian freelancer or NRI who is not a US person, and W-8BEN-E for a foreign entity such as an Indian private limited company or LLP. A foreign payee that gives no valid W-8 can face 30% withholding on withholdable US-source payments. "
          "For a single-member US LLC that is disregarded for tax, the IRS W-8BEN instructions say the owner - not the LLC - gives the form, so an Indian owner gives a W-8, not a W-9. A W-8BEN generally stays valid until the end of the third calendar year after signing unless circumstances change. "
          "CA Durgesh Chavda's team checks US tax status and prepares the correct W-8 or W-9 for Indian freelancers, NRIs, Indian companies and Indian-owned US LLCs.</strong>"),
    sections=[
        ("/ W-8 vs W-9 at a glance", "Per IRS instructions for Forms W-9 and W-8BEN.",
         table(["Point", "Form W-9", "Form W-8BEN / W-8BEN-E"], [
             ["Who gives it", "US persons", "Foreign individuals / foreign entities"],
             ["Purpose", "Certify a correct US TIN", "Certify foreign status, and treaty claim if any"],
             ["If not given", "24% backup withholding on reportable payments", "Up to 30% withholding on withholdable US-source payments"],
             ["Year-end reporting", "Often a Form 1099", "Form 1042-S where withholding rules apply"],
             ["Validity", "No set expiry; update if details change", "Generally to end of third calendar year after signing"],
             ["Filed with IRS?", "No - kept by the payer", "No - kept by the payer"]])
         + ul("<strong>Indian freelancer or NRI (not a US person):</strong> W-8BEN - see " + L("w8ben", "what Form W-8BEN is") + ".",
              "<strong>Indian company or LLP:</strong> W-8BEN-E - see " + L("w8bene", "filling W-8BEN-E for an Indian company") + ".",
              "<strong>US citizen or green card holder living in India:</strong> W-9 - see " + L("gc", "green card holders and India tax") + ".")),
        ("/ Common situations and mistakes", "Status, LLCs and the Indian side.",
         ul("<strong>Indian owner of a disregarded US LLC:</strong> the owner gives a W-8BEN (individual) or W-8BEN-E (company), per the IRS W-8BEN instructions. Some platforms still ask the LLC for a W-9; check the payer's instructions before signing anything.",
            "<strong>H-1B or student returning to India:</strong> once no longer a US resident alien, a W-8BEN usually replaces the W-9; give the payer a new form when status changes.",
            "<strong>Giving a W-9 by mistake:</strong> it certifies US person status and can lead to Form 1099 reporting and US tax questions - correct it with the right W-8.",
            "<strong>Services performed in India:</strong> generally not US-source income, so no treaty claim is usually needed - see " + L("contractor", "US companies paying Indian contractors") + ".",
            "<strong>Dividends, royalties and interest:</strong> US-source; treaty rates need a valid W-8 - see " + L("1042", "Forms 1042 and 1042-S") + ".",
            "<strong>Indian side:</strong> export of services needs GST treatment (LUT where applicable), bank inward remittance records and correct income reporting in the Indian return.")
         + call_box("W-8 / W-9 help", ["US person or foreign person check",
                                        "W-8BEN for freelancers and NRIs",
                                        "W-8BEN-E for Indian companies and LLPs",
                                        "Disregarded US LLC owner forms",
                                        "Fixing a wrong W-9 or 1099"],
                    "Payee, status, payer, income.")
         + sources("IRS - Instructions for the Requester of Form W-9; IRS Topic 307 and backup withholding page (24%); IRS - Instructions for Form W-8BEN (disregarded entity owner; validity period); Thomson Reuters, Nasdaq and SmartAsset on W-8 vs W-9; site guides on W-8BEN, W-8BEN-E and Form 1042-S.")),
    ],
    faqs=[("What is the difference between a W-8 and a W-9?", "A W-9 is given by a US person to certify a US TIN; a W-8 (W-8BEN or W-8BEN-E) is given by a foreign person or entity to certify foreign status and any treaty claim."),
          ("Should an Indian freelancer give a W-9 or W-8BEN?", "An Indian freelancer who is not a US citizen, green card holder or other US resident alien gives a W-8BEN, not a W-9."),
          ("Does a US citizen living in India give a W-9?", "Yes. US citizens are US persons wherever they live, so they give a W-9."),
          ("Which form does an Indian-owned single-member US LLC give?", "If the LLC is disregarded for tax, the IRS W-8BEN instructions say the owner gives the form - W-8BEN for an individual owner or W-8BEN-E for a company owner."),
          ("What happens if a US payee does not give a W-9?", "The payer applies backup withholding at 24% on reportable payments until a correct TIN is provided."),
          ("What should I send to start?", "WhatsApp +91 78018 87130 or email info@bharatquantumprospera.com with who is being paid, citizenship or green card status and the US payer. Or book a call directly.")],
    related=[(P["w8ben"], "What is Form W-8BEN"),
             (P["w8bene"], "W-8BEN-E for an Indian company or LLP"),
             (P["contractor"], "US company paying an Indian contractor"),
             (P["1042"], "Form 1042 vs 1042-S")],
    cta_h="Not sure whether to sign a W-8 or a W-9?", cta_b=C,
    keywords="w8 vs w9, what is a w8 vs w9, w-8ben vs w-9, w9 or w8ben for indian freelancer, w-8ben-e vs w-9, foreign owned llc w9 or w8, us citizen living in india w9, backup withholding 24 percent, nri w8ben, indian company w-8ben-e us client",
    desc="W-8 vs W-9 (2026): W-9 for US persons (24% backup withholding without a TIN); W-8BEN for Indian freelancers and NRIs, W-8BEN-E for Indian companies; disregarded US LLC owner gives the W-8.",
    howto={"name": "How to choose between a W-8 and a W-9", "description": "Status, entity, form, update.", "steps": [
        {"name": "Status", "text": "Check whether the payee is a US citizen, green card holder or other US resident alien."},
        {"name": "Entity", "text": "Identify whether the payee is an individual, an Indian company or LLP, or a disregarded US LLC."},
        {"name": "Form", "text": "Give a W-9 if a US person; otherwise W-8BEN for individuals or W-8BEN-E for entities."},
        {"name": "Update", "text": "Give the payer a new form when status changes or a W-8 nears the end of its validity."}]})]

for p in PAGES:
    html = page(slug=p["slug"], title=p["title"], description=p["desc"], keywords=p["keywords"], hero_kicker=p["kicker"],
                hero_title_html=f'{p["title"]}, <em>{p["em"]}</em>', hero_lead=p["lead"], sections=p["sections"], faqs=p["faqs"],
                related=[(h, "Related", t) for h, t in p["related"]], cta_headline=p["cta_h"], cta_body=p["cta_b"], howto=p["howto"])
    write_page(p["slug"], html)
print("Batch ZZZZA complete")
