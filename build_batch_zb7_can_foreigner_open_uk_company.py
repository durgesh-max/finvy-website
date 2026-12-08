# -*- coding: utf-8 -*-
"""Batch ZB7 (8 Dec 2026): can a foreigner open a business / company in the UK - yes: no nationality or UK-residency requirement for
directors or shareholders of a private limited company (Companies Act 2006 focuses on age and capacity; weight of formation-agent and
legal sources; one guide claims a UK-resident director is required - attribute the conflict); directors at least 16; UK registered office
address required; Companies House identity verification mandatory since 18 November 2025 - new companies cannot incorporate until
directors verify, new directors cannot be appointed without verification, existing directors had a 12-month transition; Corporation Tax
registration within 3 months of starting to do business (HMRC); VAT GBP 90,000 (NETPs no threshold); owning or directing a UK company does
not by itself give a right to work in the UK - visa conditions apply; bank accounts are the practical hurdle (many high-street banks want
a UK connection; e-money accounts are not FSCS-protected). No Companies House or agent fees quoted.
Priority sweep ac422 (8 Dec) found 'can a foreigner open a business in uk' (0.50) in all 7 markets; site UK pages are written for Indian
founders - no generic foreigner answer page. User priority: UK incorporation.
Sourced: GOV.UK press release 'Companies House confirms identity verification rollout from 18 November 2025' and 'Verifying your identity
for Companies House'; CMS and Pinsent Masons (mandatory from 18 November 2025, 12-month transition for existing directors); HMRC 'Register
for Corporation Tax' (within 3 months of starting to do business); Rapid Formations, 1st Formations, Osome, Your Company Formations, Rocket
Lawyer, LegalVision (no residency requirement, age 16, UK registered office, bank account hurdle, visa conditions)."""
import advisory_lib as A
from advisory_lib import ul, table, call_box, sources
from build_lib import page, write_page

A.UPDATED = "Last updated: 8 December 2026."
SLUG = "can-a-foreigner-open-a-company-in-the-uk-2026-non-resident-director-shareholder-identity-verification-registered-office-corporation-tax-3-months-visa-bank-account"

P = {
    "ukinc": "uk-incorporation-indian-founder.html",
    "bank": "uk-business-bank-account-for-non-residents-2026-indian-director-of-uk-ltd-high-street-bank-vs-e-money-account-documents-fscs-120000-vs-safeguarding-odi.html",
    "idv": "companies-house-identity-verification-director-living-in-india-18-november-2026.html",
    "dirtax": "uk-limited-company-non-resident-director-tax-2026-director-living-in-india-fees-salary-paye-section-690-direction-india-uk-dtaa-article-17-dividends.html",
    "annual": "uk-ltd-annual-accounts-corporation-tax-companies-house-compliance-for-indian-founders-2026-ct600-deadlines-19-25-percent-late-filing-penalties.html",
    "vat": "who-has-to-register-for-vat-in-uk-2026-90000-threshold-rolling-12-months-30-day-rule-non-established-taxable-person-no-threshold-indian-owned-uk-ltd-voluntary-registration.html",
    "arts": "uk-company-model-articles-of-association-and-share-capital-2026-what-model-articles-are-bespoke-articles-for-indian-founders-minimum-share-capital.html",
}
def L(k, t):
    return f'<a href="{P[k]}">{t}</a>'

C = ("WhatsApp +91 78018 87130 or email info@bharatquantumprospera.com with the country you live in, who the directors and shareholders "
     "will be, what the UK company will do and where its customers are, and whether anyone plans to work in the UK. Or book a call directly.")
PAGES = [dict(
    slug=SLUG,
    title="Can a Foreigner Open a Company in the UK? (2026) Non-Resident Directors, ID Verification, Tax and Bank Accounts",
    em="yes - from anywhere, but identity verification, a UK address and the tax registrations come first.",
    kicker="/ Founders outside the UK, including India, the US, UAE and Europe &middot; UK incorporation &middot; Updated 2026-12-08",
    lead=("<strong>Yes. A foreign national living outside the UK can form and own a UK private limited company and be its director: the Companies Act 2006 sets age and capacity rules for directors, not nationality or UK residence, and directors must be at least 16. "
          "What the company does need is a UK registered office address, at least one director who is a real person, and - since 18 November 2025 - Companies House identity verification for every director and person with significant control before incorporation or appointment. "
          "After incorporation, register for Corporation Tax within three months of starting to do business (HMRC), consider VAT registration (GBP 90,000 threshold, with no threshold for non-established businesses), and plan the bank account, which is usually the hardest step for non-residents. "
          "Owning or directing a UK company does not by itself give anyone the right to live or work in the UK - visa rules apply separately. "
          "CA Durgesh Chavda's team forms and maintains UK limited companies for founders outside the UK and handles the UK filings alongside the home-country tax and exchange-control side.</strong>"),
    sections=[
        ("/ What a foreign founder needs", "Requirements and what each involves.",
         table(["Requirement", "Rule", "Notes for non-residents"], [
             ["Director", "At least one natural person, aged 16 or over", "No UK residency or nationality rule under the Companies Act 2006 (one formation guide states otherwise - most sources and the Act do not)"],
             ["Shareholder(s)", "At least one; individuals or companies, any nationality", "A foreign parent company can own 100% - see " + L("arts", "articles and share capital")],
             ["Identity verification", "Mandatory since 18 November 2025 for directors and PSCs", "Verify online or through an authorised agent before incorporation - see " + L("idv", "identity verification from abroad")],
             ["Registered office", "A UK address in the company's jurisdiction", "Often a service address; it is on the public register"],
             ["Corporation Tax", "Register within 3 months of starting to do business", "Annual CT600 and accounts follow - see " + L("annual", "UK Ltd annual compliance")],
             ["VAT", "GBP 90,000 taxable turnover; non-established businesses have no threshold", "See " + L("vat", "who must register for UK VAT")]])
         + ul("<strong>Conflict to note:</strong> one formation guide says a UK-resident director is required; the Companies Act 2006 and most formation and legal sources say there is no such requirement. Banks and some service providers may still ask for a UK connection.",
              "<strong>Indian founders:</strong> Indian residents also need to follow India's overseas direct investment rules - see " + L("ukinc", "UK incorporation for Indian founders") + ".")),
        ("/ After incorporation", "Bank, tax and visa points.",
         ul("<strong>Bank account:</strong> many high-street banks want a UK-resident director or UK address; e-money accounts open more easily but are not FSCS-protected - see " + L("bank", "UK business bank account for non-residents") + ".",
            "<strong>Director pay and tax:</strong> fees or salary for UK duties, PAYE and treaty rules for directors living abroad - see " + L("dirtax", "non-resident director tax") + ".",
            "<strong>Right to work:</strong> a company does not sponsor its own owner automatically; anyone moving to the UK to run the business needs a suitable visa, and existing visa holders should check their conditions before taking a directorship.",
            "<strong>Home-country tax:</strong> profits, dividends and director fees may also be taxable where the founder lives; plan both sides before trading.")
         + call_box("Opening a UK company from abroad", ["Who should be director, shareholder and PSC", "Identity verification and registered office", "Corporation Tax and VAT registrations", "Bank account options for non-residents", "Home-country tax and investment rules"],
                    "Passport, proof of address, planned business activity, shareholder structure, any existing UK links.")
         + sources("GOV.UK - Companies House confirms identity verification rollout from 18 November 2025 and Verifying your identity for Companies House; CMS and Pinsent Masons on mandatory identity verification and the 12-month transition; HMRC - Register for Corporation Tax (within 3 months of starting to do business); Rapid Formations, 1st Formations, Osome, Your Company Formations, Rocket Lawyer and LegalVision on non-resident directors (no residency requirement, minimum age 16, UK registered office, bank account and visa points); Companies Act 2006.")),
    ],
    faqs=[
        ("Can a foreigner open a company in the UK?", "Yes. A non-UK national living abroad can form, own and direct a UK private limited company, provided directors are at least 16, complete Companies House identity verification and the company has a UK registered office."),
        ("Does a UK company need a UK-resident director?", "No, under the Companies Act 2006 and most sources - though one formation guide says otherwise, and banks may ask for a UK connection."),
        ("Do foreign directors need identity verification?", "Yes. Since 18 November 2025 directors and people with significant control must verify their identity with Companies House before incorporation or appointment."),
        ("Does owning a UK company let me work in the UK?", "No. Company ownership or a directorship does not give a right to live or work in the UK; a suitable visa is needed."),
        ("When must a new UK company register for Corporation Tax?", "Within three months of starting to do business, such as selling, advertising or employing someone."),
        ("How do I start?", C),
    ],
    related=[(P["ukinc"], "UK incorporation for Indian founders"), (P["idv"], "Companies House identity verification from abroad"), (P["bank"], "UK bank account for non-residents"), (P["annual"], "UK Ltd annual compliance")],
    cta_h="Open your UK company from abroad",
    cta_b="CA Durgesh Chavda's team handles formation, identity verification steps, UK tax registrations and ongoing filings.",
    keywords="can a foreigner open a business in uk, can a foreigner open a company in uk, uk company formation for non residents, non resident director uk company, uk limited company registration for foreigners, companies house identity verification non resident, register corporation tax 3 months, ca durgesh chavda",
    desc="Can a foreigner open a company in the UK? 2026 answer: yes - no residency rule for directors, age 16, identity verification since 18 November 2025, UK registered office, Corporation Tax within 3 months, VAT, bank account and visa points.",
    howto={"name": "How a foreigner opens a UK limited company", "description": "Verify, incorporate, register, bank.", "steps": [
        {"name": "Plan the structure", "text": "Choose directors (16 or over), shareholders and PSCs, and arrange a UK registered office address."},
        {"name": "Verify identity", "text": "Complete Companies House identity verification for directors and PSCs, directly or through an authorised agent."},
        {"name": "Incorporate", "text": "File the incorporation with articles and share details; receive the certificate of incorporation."},
        {"name": "Register and bank", "text": "Register for Corporation Tax within 3 months of starting business, consider VAT, and open a business account."}]},
)]

for p in PAGES:
    html = page(slug=p["slug"], title=p["title"], description=p["desc"], keywords=p["keywords"], hero_kicker=p["kicker"],
                hero_title_html=f'{p["title"]}, <em>{p["em"]}</em>', hero_lead=p["lead"], sections=p["sections"], faqs=p["faqs"],
                related=[(h, "Related", t) for h, t in p["related"]], cta_headline=p["cta_h"], cta_body=p["cta_b"], howto=p["howto"])
    write_page(p["slug"], html)
print("Batch ZB7 complete")
