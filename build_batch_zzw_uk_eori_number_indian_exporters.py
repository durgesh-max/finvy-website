# -*- coding: utf-8 -*-
"""Batch ZZW (7 Dec 2026): UK EORI number for Indian exporters and Indian-owned UK companies - what it is, GB vs XI, format, getting one as a UK
company or a non-UK business, and checking an EORI - priority sweep ac391 (7 Dec) found 'eori number uk example / what is an eori number uk / eori
number for non uk company / find / check company eori number uk / eori number uk company / meaning' in all 7 markets (coverage 0.25-0.50); site has no
EORI mention (user priority: UK incorporation; India-UK CETA trade).
Verified / sourced: a business moving goods to or from Great Britain needs an EORI starting GB to make customs declarations; register before starting
import or export activity; GB EORI usually issued immediately, or within up to 5 working days if HMRC checks the application; VAT registration not
required; for UK VAT-registered businesses the first 9 digits match the VAT number; GB / XI numbers are 14 characters (e.g. GB123456123456); an XI EORI
for Northern Ireland movements requires a GB EORI first; HMRC keeps a database of GB and XI numbers checkable on GOV.UK 'Check an EORI number';
overseas businesses register for a GB EORI with HMRC when they need one for allowed customs activities in GB or to use HMRC customs systems such as CDS;
non-UK operators using Temporary Admission relief do not need one (GOV.UK 'Get an EORI number'; HMRC EORI guidance - registration process, place of
registration, finding and checking; HMRC design system; IMPS03060; nibusinessinfo). EU EORI is separate for EU customs - stated generally. No fees."""
import advisory_lib as A
from advisory_lib import ul, table, call_box, sources
from build_lib import page, write_page

A.UPDATED = "Last updated: 7 December 2026."
SLUG = "uk-eori-number-for-indian-exporters-and-indian-owned-uk-companies-2026-what-it-is-gb-vs-xi-format-non-uk-business-how-to-get-check-eori"

P = {
    "form": "uk-incorporation-indian-founder.html",
    "ceta": "india-uk-ceta-implementation-operational-2026.html",
    "fta": "india-uk-fta-tax-implications-startups.html",
    "vatr": "uk-vat-returns-for-indian-owned-uk-companies-2026-deadline-1-month-7-days-making-tax-digital-late-submission-points-200-penalty.html",
    "vatd": "uk-vat-for-indian-companies-selling-digital-services-saas-to-uk-customers-2026-no-threshold-for-non-established-sellers-20-percent-b2b-reverse-charge.html",
    "comp": "uk-ltd-annual-accounts-corporation-tax-companies-house-compliance-for-indian-founders-2026-ct600-deadlines-19-25-percent-late-filing-penalties.html",
}
def L(k, t):
    return f'<a href="{P[k]}">{t}</a>'

C = ("WhatsApp +91 78018 87130 or email info@bharatquantumprospera.com with whether you ship from India or hold stock in the UK, the importer of "
     "record, your UK company and VAT details (if any), and the goods and routes involved. Or book a call directly.")
PAGES = [dict(
    slug=SLUG,
    title="UK EORI Number for Indian Exporters and Indian-Owned UK Companies (2026): What It Is, GB vs XI, the Format, Getting One as a UK or Non-UK Business, and How to Check an EORI",
    em="no EORI, no customs declaration - and goods can sit at the border while the importer sorts it out.",
    kicker="/ Indian exporters selling to the UK, Indian-owned UK companies importing goods, Amazon and D2C sellers &middot; UK incorporation and trade &middot; Updated 2026-12-07",
    lead=("<strong>An EORI (Economic Operators Registration and Identification) number identifies a business to customs. Any business moving goods into or out of Great Britain needs an EORI starting with GB to make customs declarations, and should register before it starts importing or exporting. "
          "A GB EORI is 14 characters (for example GB123456123456); for a UK VAT-registered business the first nine digits match the VAT number, but VAT registration is not required to get one. It is usually issued immediately, or within up to five working days if HMRC checks the application. Moving goods into or out of Northern Ireland needs an XI EORI, which requires a GB EORI first. "
          "An Indian company without a UK entity registers for a GB EORI with HMRC when it needs one for permitted customs activities in Great Britain or to use HMRC customs systems; otherwise the UK importer of record uses its own. Any EORI starting GB or XI can be checked on the GOV.UK 'Check an EORI number' service. "
          "CA Durgesh Chavda's team sets up the UK company, VAT and EORI for Indian exporters and keeps the import records aligned with the VAT returns.</strong>"),
    sections=[
        ("/ EORI essentials", "As stated by GOV.UK and HMRC guidance.",
         table(["Point", "Position"], [
             ["What it is", "A customs identification number for businesses"],
             ["Who needs a GB EORI", "Businesses moving goods into or out of Great Britain and making customs declarations"],
             ["Format", "14 characters, e.g. GB123456123456"],
             ["Link to VAT", "First 9 digits match the UK VAT number if VAT registered"],
             ["VAT registration needed?", "No"],
             ["Timing", "Usually immediate; up to 5 working days if checked"],
             ["Northern Ireland", "XI EORI, which needs a GB EORI first"],
             ["Non-UK business", "GB EORI from HMRC when needed for permitted customs activities or HMRC systems"],
             ["Checking a number", "GOV.UK Check an EORI number (GB and XI)"]])
         + ul("<strong>Setting up a UK company to import:</strong> see " + L("form", "UK company formation from India") + ".",
              "<strong>India-UK trade deal:</strong> see " + L("ceta", "India-UK CETA implementation") + " and " + L("fta", "India-UK FTA tax implications") + ".")),
        ("/ Practical points for Indian exporters", "Decide who is the importer of record first.",
         ul("<strong>Importer of record:</strong> under delivered-duty-paid terms the seller may need its own GB EORI; otherwise the UK buyer or your UK company imports with its EORI.",
            "<strong>UK company route:</strong> a UK Ltd importing stock gets a GB EORI and usually registers for VAT - see " + L("vatr", "UK VAT returns") + ".",
            "<strong>Import VAT:</strong> record import VAT and postponed accounting correctly in the VAT return.",
            "<strong>EU shipments:</strong> moving goods into the EU needs an EU EORI from an EU member state, which is separate from the GB number.",
            "<strong>Services and SaaS:</strong> EORI is for goods - for digital services see " + L("vatd", "UK VAT for Indian digital sellers") + ".",
            "<strong>Annual compliance:</strong> see " + L("comp", "UK Ltd accounts and corporation tax") + ".")
         + call_box("UK trade set-up", ["UK company and registered office",
                                         "GB (and XI) EORI registration",
                                         "VAT registration and returns",
                                         "Import VAT and postponed accounting records",
                                         "India-side export and FEMA realisation"],
                    "Shipping model, importer, UK details, goods.")
         + sources("GOV.UK - Get an EORI number; HMRC - EORI guidance (introduction, registration process, place of registration, finding and checking an EORI); GOV.UK - Check an EORI number; HMRC design system on EORI format; HMRC Imports manual IMPS03060; nibusinessinfo on XI EORI; site guides on UK company and VAT compliance.")),
    ],
    faqs=[("What is an EORI number in the UK?", "A customs identification number. Businesses moving goods into or out of Great Britain need one starting with GB to make customs declarations."),
          ("What does a UK EORI number look like?", "It is 14 characters, such as GB123456123456. For a UK VAT-registered business the first nine digits match the VAT number."),
          ("Can a non-UK company get a UK EORI?", "Yes, an overseas business registers for a GB EORI with HMRC when it needs one for permitted customs activities in Great Britain or to use HMRC customs systems."),
          ("Do I need to be VAT registered to get an EORI?", "No. VAT registration is not required for a GB EORI."),
          ("How do I check a company's EORI number?", "Use the GOV.UK Check an EORI number service, which covers numbers starting GB and XI."),
          ("What should I send to start?", "WhatsApp +91 78018 87130 or email info@bharatquantumprospera.com with your shipping model and UK details. Or book a call directly.")],
    related=[(P["form"], "UK company formation from India"),
             (P["vatr"], "UK VAT returns"),
             (P["ceta"], "India-UK CETA implementation"),
             (P["vatd"], "UK VAT for Indian digital sellers")],
    cta_h="Exporting to the UK?", cta_b=C,
    keywords="eori number uk, what is an eori number uk, eori number uk example, eori number for non uk company, eori number uk company, check company eori number uk, find eori number uk company, eu eori number for uk company, xi eori northern ireland, indian exporter uk eori",
    desc="UK EORI number (2026) for Indian exporters and Indian-owned UK companies: what it is, the 14-character GB format and VAT link, immediate issue or up to 5 working days, XI for Northern Ireland, when a non-UK business registers, and how to check an EORI on GOV.UK.",
    howto={"name": "How an Indian exporter sorts out a UK EORI", "description": "Decide, register, link, check.", "steps": [
        {"name": "Decide", "text": "Decide who is the importer of record - you, your UK company, or the buyer."},
        {"name": "Register", "text": "Apply for a GB EORI before the first shipment (and an XI EORI for Northern Ireland)."},
        {"name": "Link", "text": "Use the EORI on customs declarations and align import VAT with the VAT returns."},
        {"name": "Check", "text": "Verify partners' EORI numbers on the GOV.UK checker."}]})]

for p in PAGES:
    html = page(slug=p["slug"], title=p["title"], description=p["desc"], keywords=p["keywords"], hero_kicker=p["kicker"],
                hero_title_html=f'{p["title"]}, <em>{p["em"]}</em>', hero_lead=p["lead"], sections=p["sections"], faqs=p["faqs"],
                related=[(h, "Related", t) for h, t in p["related"]], cta_headline=p["cta_h"], cta_body=p["cta_b"], howto=p["howto"])
    write_page(p["slug"], html)
print("Batch ZZW complete")
