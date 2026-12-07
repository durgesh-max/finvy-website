# -*- coding: utf-8 -*-
"""Batch ZZZC (7 Dec 2026): IRS Form 15620 - the section 83(b) election form - for Indian founders of US startups: 30 days, paper vs online, mailing,
taxpayer numbers - priority sweep ac393 (7 Dec) found '83b election form online / instructions / form 15620 / mailing address / pdf' in all 7 markets
(coverage 0.50-0.57); site 83(b) page predates Form 15620 and online filing (user priority: US incorporation / startup advisory).
Verified / sourced: Form 15620, Section 83(b) Election, was posted by the IRS on 7 November 2024, optional to use (a compliant written statement
still works); at launch it could be filed only by mail to the IRS office where the taxpayer files their return; from July 2025 the IRS permits
electronic filing of Form 15620 through its website; elections are irrevocable and must be filed within 30 days of the transfer - no late election
(PwC; EY 11 November 2024; Crowell; BDO; Grant Thornton; Goodwin; Morrison Foerster July 2025; Mintz 29 July 2025). Online route sign-in requirements
and position of founders without SSN / ITIN NOT verified - hedged; mailing address not restated (depends on filing location). Copy to the company -
stated as common practice. Indian tax side: vested shares / ESOP rules per site pages - not restated. No fees."""
import advisory_lib as A
from advisory_lib import ul, table, call_box, sources
from build_lib import page, write_page

A.UPDATED = "Last updated: 7 December 2026."
SLUG = "irs-form-15620-83b-election-form-for-indian-founders-2026-30-day-deadline-file-online-or-by-mail-instructions-delaware-c-corp-founder-shares"

P = {
    "what83b": "what-is-83b-election.html",
    "vesting": "founder-vesting-india-us-startup.html",
    "itin": "itin-for-non-residents-indian-founders-2026-form-w-7-who-needs-it-1040-nr-treaty-claims-spouse-certifying-acceptance-agent-ein-without-itin.html",
    "de": "us-incorporation-in-delaware.html",
    "dvl": "delaware-c-corp-vs-llc.html",
    "books": "us-bookkeeping-accounting-tax-compliance-for-indian-founders-2026-us-llc-c-corp-form-1120-5472-delaware-franchise-tax-quickbooks-month-end.html",
    "flip": "how-to-structure-india-us-flip-f-reorganization-step-by-step.html",
}
def L(k, t):
    return f'<a href="{P[k]}">{t}</a>'

C = ("WhatsApp +91 78018 87130 or email info@bharatquantumprospera.com with the stock purchase or grant date, the vesting schedule, the price paid "
     "and fair market value, and whether you have an SSN or ITIN. Message us the day the shares are issued - the 30-day clock is strict. Or book a call directly.")
PAGES = [dict(
    slug=SLUG,
    title="IRS Form 15620 - the 83(b) Election Form - for Indian Founders (2026): The 30-Day Deadline, Filing Online or by Mail, Instructions, and What It Means for Delaware C-Corp Founder Shares",
    em="the 83(b) election cannot be filed late - day 31 is too late, whatever the reason.",
    kicker="/ Indian founders of Delaware C corporations, NRIs receiving restricted stock, early employees with vesting shares &middot; US incorporation and startup advisory &middot; Updated 2026-12-07",
    lead=("<strong>A section 83(b) election lets a person who receives shares subject to vesting - typical founder stock in a Delaware C corporation - choose to be taxed on the shares' value when they are received rather than as they vest. It must be filed within 30 days of the transfer, is irrevocable, and cannot be made late. "
          "Since 7 November 2024 the IRS has offered Form 15620, Section 83(b) Election, as a standard form (a compliant written statement is still accepted). At first it could only be mailed, to the IRS office where the person files their return; since July 2025 the IRS also accepts Form 15620 electronically through its website. "
          "Indian founders should check early how they will sign in online or whether they need to mail it, keep proof of filing, and give a copy to the company. The election also affects the Indian tax position on those shares. "
          "CA Durgesh Chavda's team prepares and files 83(b) elections with founders on the day of issue and aligns the US and Indian treatment.</strong>"),
    sections=[
        ("/ Form 15620 essentials", "As reported by the IRS and law-firm alerts.",
         table(["Point", "Position"], [
             ["What it is", "IRS Form 15620, Section 83(b) Election"],
             ["Available since", "7 November 2024 (optional - a written statement also works)"],
             ["Deadline", "Within 30 days of the share transfer"],
             ["Late election", "Not allowed; election is irrevocable"],
             ["Paper filing", "Mail to the IRS office where you file your return"],
             ["Online filing", "Accepted through the IRS website since July 2025"],
             ["After filing", "Keep proof; give a copy to the company"]])
         + ul("<strong>What 83(b) does and when it helps:</strong> see " + L("what83b", "what is an 83(b) election") + ".",
              "<strong>Founder vesting terms:</strong> see " + L("vesting", "founder vesting India and US") + ".",
              "<strong>Taxpayer numbers:</strong> see " + L("itin", "ITIN for non-residents") + ".")),
        ("/ Practical points for Indian founders", "Plan the filing before the shares are issued.",
         ul("<strong>Day 0 is the issue date:</strong> count 30 days from the transfer, not from signing a term sheet.",
            "<strong>Online or paper:</strong> decide in advance - if online sign-in is not possible, send by tracked mail and keep the receipt.",
            "<strong>Value the shares:</strong> record the price paid and fair market value at issue; for newly formed companies these are often close.",
            "<strong>India side:</strong> the shares are an overseas investment for a resident founder, with Indian tax and FEMA reporting to plan.",
            "<strong>Structure first:</strong> see " + L("de", "US incorporation in Delaware") + ", " + L("dvl", "Delaware C corp vs LLC") + " and the " + L("flip", "India-US flip guide") + ".",
            "<strong>Company records:</strong> see " + L("books", "US bookkeeping and tax compliance") + ".")
         + call_box("83(b) and founder share set-up", ["Day-of-issue 83(b) preparation",
                                                        "Online or mailed filing with proof",
                                                        "Valuation and cap table records",
                                                        "ITIN or other taxpayer number support",
                                                        "Indian tax and FEMA treatment"],
                    "Grant date, vesting, price, FMV, tax ID.")
         + sources("IRS - Form 15620, Section 83(b) Election; PwC, EY (11 November 2024), Crowell, BDO, Grant Thornton and Goodwin alerts on the new form; Morrison Foerster and Mintz (July 2025) on electronic filing; site guides on 83(b) and founder vesting.")),
    ],
    faqs=[("What is IRS Form 15620?", "The IRS form for making a section 83(b) election, available since 7 November 2024; using it is optional, as a compliant written statement is also accepted."),
          ("What is the deadline for an 83(b) election?", "Within 30 days of the transfer of the shares. The election is irrevocable and cannot be filed late."),
          ("Can I file Form 15620 online?", "Yes - since July 2025 the IRS accepts Form 15620 electronically through its website; paper filing by mail is still available."),
          ("Where do I mail Form 15620?", "To the IRS office where you file your federal income tax return - check the current IRS instructions for the address."),
          ("Does an Indian founder without an SSN need to worry?", "Plan early: confirm whether you can use the online route or must mail the form, and whether you need an ITIN - see our ITIN guide."),
          ("What should I send to start?", "WhatsApp +91 78018 87130 or email info@bharatquantumprospera.com with the grant date and share details on the day of issue. Or book a call directly.")],
    related=[(P["what83b"], "What is an 83(b) election"),
             (P["vesting"], "Founder vesting India and US"),
             (P["itin"], "ITIN for non-residents"),
             (P["de"], "US incorporation in Delaware")],
    cta_h="Received founder shares with vesting?", cta_b=C,
    keywords="83b election form, irs form 15620, 83b election form online, 83b election form instructions, 83 b election form mailing address, 83b election form pdf, 83b election 30 days, 83b election indian founder, delaware c corp founder shares 83b, 83b election without ssn",
    desc="IRS Form 15620 (2026) for Indian founders: the section 83(b) election form available since 7 November 2024, the strict 30-day deadline, online filing since July 2025 or mail to your IRS office, proof and company copy, and Delaware C-corp founder shares.",
    howto={"name": "How an Indian founder files an 83(b) election", "description": "Prepare, file, prove, align.", "steps": [
        {"name": "Prepare", "text": "Complete Form 15620 with the transfer date, shares, price paid and fair market value."},
        {"name": "File", "text": "File online through the IRS website or mail it to your IRS office within 30 days."},
        {"name": "Prove", "text": "Keep the confirmation or tracked-mail receipt and give a copy to the company."},
        {"name": "Align", "text": "Record the shares for Indian tax and FEMA reporting."}]})]

for p in PAGES:
    html = page(slug=p["slug"], title=p["title"], description=p["desc"], keywords=p["keywords"], hero_kicker=p["kicker"],
                hero_title_html=f'{p["title"]}, <em>{p["em"]}</em>', hero_lead=p["lead"], sections=p["sections"], faqs=p["faqs"],
                related=[(h, "Related", t) for h, t in p["related"]], cta_headline=p["cta_h"], cta_body=p["cta_b"], howto=p["howto"])
    write_page(p["slug"], html)
print("Batch ZZZC complete")
