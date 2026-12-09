# -*- coding: utf-8 -*-
"""Batch ZC5 (10 Dec 2026): can I open an LLC without a social security number - yes: no state requires an SSN or ITIN to file articles
of organization (Delaware / Wyoming need a registered agent with an in-state address; no citizenship or residency condition for members);
the EIN comes from Form SS-4 by fax, mail or phone because the IRS online EIN application needs an SSN or ITIN; foreign responsible party
without an SSN / ITIN writes "Foreign" on line 7b and does not need an ITIN to get an EIN (IRS procedural update / IRM 21.7.13; SS-4
instructions); responsible party must be an individual; Fax-TIN generally within 4 business days (SS-4 instructions). After formation:
foreign-owned single-member LLC files pro forma Form 1120 + Form 5472 (USD 25,000 penalty, already on site); US-formed companies exempt from
FinCEN BOI reporting since the March 2025 interim final rule (already on site); Indian residents need ODI through the AD bank before
investing (already on site). Sweep ac425 (10 Dec): 'can i open an llc without a social security number' coverage 0.33 in all 7 markets -
US incorporation is a named priority service. No fees quoted; no third-party phone or fax numbers or processing times beyond the IRS text.
Sourced: IRS Instructions for Form SS-4 (12/2025); IRS IRM 21.7.13 / procedural update on foreign responsible parties; Rho Delaware LLC
for non-US residents (2026); Wise and ZenBusiness guides for non-US residents; LLC University EIN without SSN."""
import advisory_lib as A
from advisory_lib import ul, table, call_box, sources
from build_lib import page, write_page

A.UPDATED = "Last updated: 10 December 2026."
SLUG = "can-i-open-an-llc-without-a-social-security-number-2026-non-us-resident-indian-founder-ein-without-ssn-form-ss-4-foreign-line-7b-registered-agent-bank-form-5472"

P = {
    "reg": "how-to-register-llc-company-in-usa-from-india-odi-ein-form-5472-tax-2026.html",
    "ein": "how-to-get-ein-without-ssn.html",
    "smllc": "single-member-llc-tax-filing-requirements-2026-us-owner-schedule-c-vs-foreign-owner-form-5472-pro-forma-1120-due-dates-form-7004-1099-nec-2000-boi-exempt.html",
    "f5472": "file-form-5472-foreign-owned-us-llc.html",
    "odi": "fema-odi-us-entity-indian-founder.html",
    "acct": "do-i-need-an-accountant-for-my-us-llc-2026-indian-non-resident-owner-form-5472-pro-forma-1120-25000-penalty-form-1065-bookkeeping-when-diy-works.html",
}
def L(k, t):
    return f'<a href="{P[k]}">{t}</a>'

C = ("WhatsApp +91 78018 87130 or email info@bharatquantumprospera.com with the state you are considering, the number of owners and where they live, "
     "and what the LLC will sell. Or book a call directly.")
PAGES = [dict(
    slug=SLUG,
    title="Can I Open an LLC Without a Social Security Number? (2026) Yes - Here Is How Non-US Founders Do It",
    em="yes - no state asks for an SSN, and the EIN comes by Form SS-4 instead.",
    kicker="/ US incorporation &middot; Indian and foreign founders &middot; Updated 2026-12-10",
    lead=("<strong>Yes. No US state requires a Social Security number or ITIN to form an LLC - you need a registered agent with an address in the state, and states such as Delaware and Wyoming set no citizenship or residency condition for members. "
          "The SSN question only comes up for the EIN: the IRS online EIN application needs an SSN or ITIN, so a founder without one files Form SS-4 by fax, mail or phone, writing \"Foreign\" for the responsible party's number - no ITIN is needed to get an EIN. "
          "After that come the filings people miss: a foreign-owned single-member LLC files a pro forma Form 1120 with Form 5472 every year, and Indian residents need ODI through their bank before sending money. "
          "CA Durgesh Chavda's team sets up US LLCs for Indian and foreign founders end to end - formation, EIN, ODI and the first-year US filings.</strong>"),
    sections=[
        ("/ What you need, and what you do not", "Forming a US LLC from outside the US.",
         table(["Step", "SSN or ITIN needed?", "What to know"], [
             ["File articles of organization with the state", "No", "Needs a registered agent with an in-state address; no US residency or citizenship rule for members in Delaware or Wyoming"],
             ["Get an EIN from the IRS", "No - but not online", "Form SS-4 by fax, mail or phone; write \"Foreign\" for the responsible party's SSN / ITIN; responsible party must be an individual - see " + L("ein", "how to get an EIN without an SSN")],
             ["Open a US bank account", "Usually no", "Banks and fintechs set their own rules - most ask for the EIN letter, formation documents and passport"],
             ["Yearly US filing", "No", "Foreign-owned single-member LLC: pro forma Form 1120 with Form 5472 - see " + L("f5472", "Form 5472 for foreign-owned LLCs")],
             ["India side (Indian residents)", "-", "ODI through the AD bank before investing - see " + L("odi", "ODI for a US entity")]])
         + ul("<strong>Fax timing:</strong> the IRS says Fax-TIN applicants generally receive the EIN within 4 business days.",
              "<strong>ITIN is separate:</strong> an ITIN is for individual US tax returns; you do not need one to form the LLC or get its EIN.",
              "<strong>Full walk-through:</strong> " + L("reg", "how to register an LLC in the USA from India") + ".")),
        ("/ The mistakes that cost money later", "What to set up in the first year.",
         ul("<strong>Missing Form 5472:</strong> the penalty for a foreign-owned single-member LLC that fails to file is USD 25,000 per form - see " + L("smllc", "single-member LLC filing requirements") + ".",
            "<strong>Mixing money:</strong> keep a separate LLC bank account and books from day one; owner contributions and draws are reportable transactions on Form 5472.",
            "<strong>Skipping ODI:</strong> an Indian resident who funds a US LLC without ODI reporting risks FEMA penalties; the Annual Performance Report follows each year.",
            "<strong>State upkeep:</strong> annual reports or franchise tax and the registered agent must be kept current to stay in good standing.",
            "<strong>Help or DIY?</strong> See " + L("acct", "do I need an accountant for my US LLC") + ".")
         + call_box("US LLC without an SSN", ["Choosing the state", "EIN by Form SS-4 without SSN or ITIN", "Bank account documents", "Form 5472 and pro forma 1120 every year", "ODI and APR for Indian residents"],
                    "Passport, proposed LLC name and state, owners and their countries, business description, Indian PAN if resident in India.")
         + sources("IRS - Instructions for Form SS-4 (12/2025): responsible party must be an individual; Fax-TIN generally within 4 business days; IRS IRM 21.7.13 and procedural update - foreign responsible party without SSN or ITIN writes Foreign or N/A, no ITIN required for an EIN; Rho - Delaware LLC for non-US residents (2026): registered agent needed, no SSN, ITIN or US address, no residency condition; Wise and ZenBusiness guides on LLCs for non-US residents (online EIN tool unavailable without SSN or ITIN; SS-4 by fax, mail or phone); IRS - Form 5472 instructions (USD 25,000 penalty); FinCEN interim final rule (March 2025) - US-formed companies exempt from BOI reporting.")),
    ],
    faqs=[
        ("Can I open an LLC without a Social Security number?", "Yes. No state requires an SSN or ITIN to form an LLC; you need a registered agent with an in-state address."),
        ("How do I get an EIN for my LLC without an SSN?", "File Form SS-4 by fax, mail or phone and write Foreign for the responsible party's SSN or ITIN; the online application needs an SSN or ITIN."),
        ("Do I need an ITIN to get an EIN?", "No. The IRS does not require a foreign responsible party to have an ITIN to receive an EIN."),
        ("What does a foreign-owned single-member LLC file every year?", "A pro forma Form 1120 with Form 5472; the penalty for not filing Form 5472 is USD 25,000."),
        ("Can an Indian resident own a US LLC?", "Yes, through the ODI route under FEMA - the investment is reported through the AD bank, followed by an Annual Performance Report each year."),
        ("How do I start?", C),
    ],
    related=[(P["reg"], "Register an LLC in the USA from India"), (P["ein"], "Get an EIN without an SSN"), (P["smllc"], "Single-member LLC filing requirements"), (P["odi"], "ODI for a US entity")],
    cta_h="Form your US LLC without an SSN",
    cta_b="CA Durgesh Chavda's team handles formation, EIN by Form SS-4, ODI and the first-year US filings for non-US founders.",
    keywords="can i open an llc without a social security number, llc without ssn, form llc without ssn non resident, ein without ssn llc, form ss-4 foreign line 7b, us llc for indian founders, non us resident llc, ca durgesh chavda",
    desc="Can you open an LLC without a Social Security number? Yes - no state requires an SSN or ITIN. Get the EIN by Form SS-4 (write Foreign on line 7b), then file Form 5472 yearly. Guide for Indian and foreign founders (2026).",
    howto={"name": "How to open a US LLC without an SSN", "description": "State, agent, EIN, bank, filings.", "steps": [
        {"name": "Pick a state and registered agent", "text": "Choose the state and appoint a registered agent with an in-state address."},
        {"name": "File articles of organization", "text": "File with the state; no SSN or ITIN is asked for."},
        {"name": "Get the EIN by Form SS-4", "text": "Fax, mail or phone the SS-4, writing Foreign for the responsible party's SSN or ITIN."},
        {"name": "Open the bank account and plan filings", "text": "Open a business account and diarise pro forma Form 1120 with Form 5472, state reports and ODI reporting."}]},
)]

for p in PAGES:
    html = page(slug=p["slug"], title=p["title"], description=p["desc"], keywords=p["keywords"], hero_kicker=p["kicker"],
                hero_title_html=f'{p["title"]}, <em>{p["em"]}</em>', hero_lead=p["lead"], sections=p["sections"], faqs=p["faqs"],
                related=[(h, "Related", t) for h, t in p["related"]], cta_headline=p["cta_h"], cta_body=p["cta_b"], howto=p["howto"])
    write_page(p["slug"], html)
print("Batch ZC5 complete")
