# -*- coding: utf-8 -*-
"""Batch ZZQ (7 Dec 2026): UK director service address - meaning, service vs residential address, using the registered office, directors living in
India, and removing a home address (SR01) - priority sweep ac388 (7 Dec) found 'uk director service address' and 'director service address meaning'
in all 7 markets (coverage 0.50); site mentions service address once (user priority: UK incorporation).
Verified / sourced: directors give Companies House two addresses - a service address (public, can be in the UK or abroad) and a usual residential
address kept on a private register available to certain public authorities (GOV.UK 'Your personal information on the Companies House register';
ANNA; InformDirect; 1st Formations); the registered office can be used as the service address (InformDirect; ANNA); using a home address as service
address puts it on the public record, and earlier filings stay visible after a change (GOV.UK; 1st Formations); SR01 lets individuals apply to
remove a home address from documents on Companies House's suppressible list, and from 21 July 2025 the day of birth, signatures and business
occupation; a live company's current registered office address cannot be removed (GOV.UK 'Removing your home address from the Companies House
register'; SR01 guidance; Sprintlaw). SR01 fee NOT stated (sources conflict and the no-fees rule applies). PSC and identity verification per site
pages. No fees."""
import advisory_lib as A
from advisory_lib import ul, table, call_box, sources
from build_lib import page, write_page

A.UPDATED = "Last updated: 7 December 2026."
SLUG = "uk-director-service-address-meaning-vs-residential-address-registered-office-director-living-in-india-remove-home-address-sr01-2026"

P = {
    "form": "uk-incorporation-indian-founder.html",
    "cs01": "uk-confirmation-statement-cs01-for-indian-owned-companies-2026-what-it-is-14-day-deadline-lawful-purpose-statement-registered-email-late-filing-risk.html",
    "idv": "companies-house-identity-verification-director-living-in-india-18-november-2026.html",
    "auth": "companies-house-authentication-code-where-to-find-lost-not-working-request-new-code-from-india-2026-webfiling-gov-uk-one-login-registered-office.html",
    "psc": "uk-ltd-indian-subsidiary-psc-filing-ca.html",
    "comp": "uk-ltd-annual-accounts-corporation-tax-companies-house-compliance-for-indian-founders-2026-ct600-deadlines-19-25-percent-late-filing-penalties.html",
}
def L(k, t):
    return f'<a href="{P[k]}">{t}</a>'

C = ("WhatsApp +91 78018 87130 or email info@bharatquantumprospera.com with the company number, each director's current service and residential "
     "address, the registered office arrangement, and any filings that show a home address. Or book a call directly.")
PAGES = [dict(
    slug=SLUG,
    title="UK Director Service Address (2026): What It Means, Service vs Residential Address, Using the Registered Office, Directors Living in India, and Removing a Home Address (SR01)",
    em="the service address is public and permanent on the record - choose it before the first filing, not after.",
    kicker="/ Indian founders and directors of UK limited companies, UK subsidiaries of Indian groups &middot; UK incorporation &middot; Updated 2026-12-07",
    lead=("<strong>Every UK company director gives Companies House two addresses: a service address, which appears on the public register and is where official letters can be sent, and a usual residential address, which is kept on a private register available only to certain public authorities. "
          "The service address can be in the UK or abroad, and many directors simply use the company's registered office. A director who lives in India can therefore give an Indian or UK service address - but whatever is given is public, and older filings stay visible even after a change. "
          "If a home address was used, form SR01 lets an individual apply to remove it from documents on Companies House's list of suppressible filings, and since 21 July 2025 the day of birth, signatures and business occupation too; a live company's current registered office address cannot be removed this way. "
          "CA Durgesh Chavda's team sets up director addresses correctly at incorporation and handles changes and removals for Indian-based directors.</strong>"),
    sections=[
        ("/ Service address essentials", "As stated by Companies House and common guides.",
         table(["Point", "Position"], [
             ["Service address", "Public; correspondence address for the director"],
             ["Where it can be", "In the UK or abroad"],
             ["Residential address", "Private register; shared only with certain public authorities"],
             ["Use the registered office?", "Yes - commonly used as the service address"],
             ["Home address used", "Becomes public; earlier filings stay visible after a change"],
             ["Removing a home address", "Apply on SR01 for documents on the suppressible list"],
             ["Also removable (from 21 July 2025)", "Day of birth, signatures and business occupation"]])
         + ul("<strong>Forming the company:</strong> see " + L("form", "UK company formation from India") + ".",
              "<strong>Identity verification for directors:</strong> see " + L("idv", "Companies House identity verification") + ".",
              "<strong>People with significant control:</strong> see " + L("psc", "PSC filing") + ".")),
        ("/ Practical points for directors in India", "Choose once, keep it current.",
         ul("<strong>Pick a reliable address:</strong> official letters - including authentication codes and reminders - must reach someone who acts on them.",
            "<strong>Indian address or UK address:</strong> both are allowed for the service address; a UK address often speeds up post from Companies House and HMRC.",
            "<strong>Keep the residential address current:</strong> it is private but must be updated when you move.",
            "<strong>Confirmation statement:</strong> check director details every year - see " + L("cs01", "UK confirmation statement") + ".",
            "<strong>Authentication code post:</strong> see " + L("auth", "Companies House authentication code") + ".",
            "<strong>Annual compliance:</strong> see " + L("comp", "UK Ltd accounts and corporation tax") + ".")
         + call_box("UK director records", ["Service and residential address set-up",
                                             "Director change and address change filings",
                                             "SR01 removal applications",
                                             "Registered office and post handling",
                                             "Identity verification support"],
                    "Company number, addresses, registered office.")
         + sources("GOV.UK - Your personal information on the Companies House register; GOV.UK - Removing your home address from the Companies House register and SR01 guidance (including the 21 July 2025 changes); ANNA, InformDirect and 1st Formations guides on director addresses; Sprintlaw on current record versus old filings; site guides on UK company compliance.")),
    ],
    faqs=[("What is a director service address?", "The correspondence address for a director that appears on the public Companies House register; official letters can be sent there."),
          ("Can a director's service address be outside the UK?", "Yes. The service address can be in the UK or abroad, so a director living in India can give an Indian address."),
          ("Can I use the registered office as my service address?", "Yes - many directors use the company's registered office as their service address."),
          ("Is my residential address public?", "No. The usual residential address goes on a private register available only to certain public authorities, unless you used it as your service address or registered office."),
          ("How do I remove my home address from Companies House?", "Apply on form SR01 for each document on the suppressible list that shows it; a live company's current registered office address cannot be removed this way."),
          ("What should I send to start?", "WhatsApp +91 78018 87130 or email info@bharatquantumprospera.com with the company number and the addresses on record. Or book a call directly.")],
    related=[(P["form"], "UK company formation from India"),
             (P["idv"], "Companies House identity verification"),
             (P["cs01"], "UK confirmation statement"),
             (P["psc"], "PSC filing")],
    cta_h="Setting up or changing director details?", cta_b=C,
    keywords="uk director service address, director service address meaning, service address vs residential address, companies house service address, director service address abroad, use registered office as service address, remove home address companies house, sr01 companies house, director living in india uk company, companies house director address",
    desc="UK director service address (2026): public correspondence address that can be in the UK or abroad; residential address kept private; using the registered office; directors living in India; removing a home address with SR01 (and day of birth, signatures, occupation from 21 July 2025).",
    howto={"name": "How to set and protect a UK director service address", "description": "Choose, file, maintain, remove.", "steps": [
        {"name": "Choose", "text": "Choose a service address that is not your home - often the registered office."},
        {"name": "File", "text": "Give both service and residential addresses on appointment."},
        {"name": "Maintain", "text": "Update either address when it changes and check details at each confirmation statement."},
        {"name": "Remove", "text": "Apply on SR01 to suppress a home address shown on earlier filings."}]})]

for p in PAGES:
    html = page(slug=p["slug"], title=p["title"], description=p["desc"], keywords=p["keywords"], hero_kicker=p["kicker"],
                hero_title_html=f'{p["title"]}, <em>{p["em"]}</em>', hero_lead=p["lead"], sections=p["sections"], faqs=p["faqs"],
                related=[(h, "Related", t) for h, t in p["related"]], cta_headline=p["cta_h"], cta_body=p["cta_b"], howto=p["howto"])
    write_page(p["slug"], html)
print("Batch ZZQ complete")
