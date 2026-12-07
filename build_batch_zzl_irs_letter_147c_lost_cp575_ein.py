# -*- coding: utf-8 -*-
"""Batch ZZL (7 Dec 2026): IRS Letter 147C and lost CP 575 - getting EIN proof for a US LLC or corporation from India - priority sweep ac386 (7 Dec)
found 'irs cp 575 lost', 'irs letter 147c request / example / pdf / how to get one / online', 'irs lost ein number', 'how do i get a copy of my ein
from irs' in all 7 markets (coverage 0.25-0.50); site mentions 147C only inside EIN set-up pages (user priority: US incorporation).
Verified / sourced: CP 575 is issued once when the EIN is assigned and is not reissued; Letter 147C (EIN previously assigned) is the replacement
proof (Stripe, RecordingLaw, Gusto, QuickBooks); 147C is requested by phone on the IRS Business and Specialty Tax Line 800-829-4933, Monday to
Friday 7 a.m. to 7 p.m. local time, and sent by fax or mail - fax is quicker, mail can take weeks (Gusto, Relay, TriNet, Tailor Brands); only the
responsible party, an officer, member or partner, or a representative with Form 2848 can request it (Relay, Mosey); the IRS describes a digital
CP575 available only through the Business Tax Account that can substitute for the original CP575 and Letter 147C (IRS 'Understanding your CP575
notice'); 147C cannot be requested online (Tailor Brands, Numeral). International number: site EIN page uses +1-267-941-1099; sources conflict,
so stated as 'the international line on IRS.gov'. Business Tax Account identity verification may not be possible for non-US founders - hedged."""
import advisory_lib as A
from advisory_lib import ul, table, call_box, sources
from build_lib import page, write_page

A.UPDATED = "Last updated: 7 December 2026."
SLUG = "irs-letter-147c-lost-cp-575-how-to-get-ein-verification-letter-from-india-2026-phone-fax-business-tax-account-us-llc-corporation"

P = {
    "einf": "how-to-get-ein-as-foreign-founder.html",
    "einssn": "how-to-get-ein-without-ssn.html",
    "what": "what-is-ein.html",
    "mercury": "how-to-open-mercury-bank-account.html",
    "itin": "itin-for-non-residents-indian-founders-2026-form-w-7-who-needs-it-1040-nr-treaty-claims-spouse-certifying-acceptance-agent-ein-without-itin.html",
    "books": "us-bookkeeping-accounting-tax-compliance-for-indian-founders-2026-us-llc-c-corp-form-1120-5472-delaware-franchise-tax-quickbooks-month-end.html",
    "annual": "us-state-annual-reports-and-franchise-tax-for-indian-owned-llcs-and-corporations-2026-delaware-wyoming-texas-2-65-million-california-deadlines.html",
    "usinc": "us-incorporation-for-indian-founders.html",
}
def L(k, t):
    return f'<a href="{P[k]}">{t}</a>'

C = ("WhatsApp +91 78018 87130 or email info@bharatquantumprospera.com with the company name, state, EIN (if known), the responsible party named on "
     "Form SS-4, and who needs the EIN proof (bank, payment processor, marketplace or client). Or book a call directly.")
PAGES = [dict(
    slug=SLUG,
    title="IRS Letter 147C and a Lost CP 575 (2026): How to Get EIN Verification for a US LLC or Corporation from India - Phone, Fax, the Business Tax Account, and Who Can Ask",
    em="the CP 575 is issued only once - when it is lost, Letter 147C is the proof banks accept.",
    kicker="/ Indian founders of US LLCs and C corporations, NRIs with US entities, finance teams &middot; US incorporation &middot; Updated 2026-12-07",
    lead=("<strong>When the IRS assigns an EIN it issues a CP 575 confirmation notice once; it is not reissued. If it is lost, the standard replacement is Letter 147C (EIN previously assigned), which banks, payment processors and marketplaces accept as EIN proof. "
          "Letter 147C cannot be requested online: the responsible party, an officer, member or partner, or a representative holding Form 2848 calls the IRS Business and Specialty Tax Line on 800-829-4933 (Monday to Friday, 7 a.m. to 7 p.m. local time), answers identity questions, and asks for the letter by fax or by mail - fax usually arrives the same day, mail can take weeks. "
          "Callers outside the US use the international business line listed on IRS.gov. The IRS also offers a digital CP575 inside the Business Tax Account that can substitute for both, but that account needs identity verification that founders without a US taxpayer number may not be able to complete. "
          "CA Durgesh Chavda's team obtains EIN proof as an authorised representative and keeps it on file with the company records.</strong>"),
    sections=[
        ("/ CP 575 vs Letter 147C vs digital CP575", "As described by the IRS and common guides.",
         table(["Document", "When issued", "How to get it"], [
             ["CP 575", "Once, when the EIN is assigned", "Not reissued"],
             ["Letter 147C", "On request, any time later", "Phone 800-829-4933; sent by fax or mail"],
             ["Digital CP575", "Available after the EIN is assigned", "IRS Business Tax Account only"]])
         + table(["Point", "Position"], [
             ["Who can request 147C", "Responsible party, officer, member or partner, or a Form 2848 representative"],
             ["Hours (US line)", "Monday to Friday, 7 a.m. to 7 p.m. local time"],
             ["Fastest delivery", "Fax (an online fax number works)"],
             ["Online request", "Not available for 147C"]])
         + ul("<strong>Getting an EIN in the first place:</strong> see " + L("einf", "EIN for foreign founders") + " and " + L("einssn", "EIN without an SSN") + ".",
              "<strong>What an EIN is used for:</strong> see " + L("what", "what is an EIN") + ".")),
        ("/ Practical points from India", "Avoid the usual delays.",
         ul("<strong>Call with the facts ready:</strong> exact legal name, EIN, business address on IRS records, the responsible party name, and the form type filed.",
            "<strong>Time zones:</strong> 7 a.m. to 7 p.m. US local time falls in the Indian evening and night - plan the call accordingly.",
            "<strong>Use a fax number:</strong> ask for the letter by fax to avoid waiting weeks for international post.",
            "<strong>Address changes:</strong> if the IRS has an old address, update it (Form 8822-B) before relying on mailed letters.",
            "<strong>Banking:</strong> EIN proof is commonly asked for when opening accounts - see " + L("mercury", "opening a Mercury account") + ".",
            "<strong>Annual filings:</strong> keep EIN proof with the company records for " + L("books", "US tax returns") + " and " + L("annual", "state annual reports") + ".")
         + call_box("EIN proof and US company records", ["Letter 147C request as authorised representative",
                                                          "Form 2848 and 8822-B where needed",
                                                          "EIN and company record clean-up",
                                                          "Bank and payment processor documents",
                                                          "US tax and state filings"],
                    "Company, state, EIN, responsible party, who needs it.")
         + sources("IRS - Understanding your CP575 notice (digital CP575 in Business Tax Account); IRS business telephone assistance; Stripe and RecordingLaw on CP 575 replacement; Gusto, QuickBooks, Relay, TriNet, Mosey and Tailor Brands guides on Letter 147C; site guides on EIN for foreign founders.")),
    ],
    faqs=[("I lost my CP 575 - can the IRS send it again?", "No. The CP 575 is issued once. Ask for Letter 147C instead, or download a digital CP575 from the IRS Business Tax Account if you can access it."),
          ("How do I get a 147C letter from the IRS?", "Call the Business and Specialty Tax Line on 800-829-4933 (Monday to Friday, 7 a.m. to 7 p.m. local time), verify identity, and ask for the EIN verification letter by fax or mail."),
          ("Can I get a 147C letter online?", "No. Letter 147C is requested by phone; the online option is the digital CP575 in the Business Tax Account."),
          ("Who can request Letter 147C?", "The responsible party, an officer, member or partner, or a representative authorised on Form 2848."),
          ("How long does a 147C take?", "A faxed letter usually arrives the same day; a mailed letter can take several weeks, longer for addresses outside the US."),
          ("What should I send to start?", "WhatsApp +91 78018 87130 or email info@bharatquantumprospera.com with the company name, state and EIN. Or book a call directly.")],
    related=[(P["einf"], "EIN for foreign founders"),
             (P["einssn"], "EIN without an SSN"),
             (P["itin"], "ITIN for non-residents"),
             (P["books"], "US bookkeeping and tax compliance")],
    cta_h="Need EIN proof for your US company?", cta_b=C,
    keywords="irs letter 147c, irs cp 575 lost, how to get 147c letter from irs, irs letter 147c request, 147c letter online, irs lost ein number, copy of ein letter, ein verification letter, 147c letter from india, cp575 digital business tax account",
    desc="IRS Letter 147C and a lost CP 575 (2026): CP 575 is issued once; request Letter 147C by phone on 800-829-4933 (7 a.m.-7 p.m. local, weekdays) by fax or mail; who can ask; the digital CP575 in the Business Tax Account; practical steps for Indian founders of US companies.",
    howto={"name": "How to get a Letter 147C from India", "description": "Prepare, call, verify, receive.", "steps": [
        {"name": "Prepare", "text": "Gather the legal name, EIN, IRS address on record and responsible party details."},
        {"name": "Call", "text": "Call the Business and Specialty Tax Line (or the international line) during US hours."},
        {"name": "Verify", "text": "Answer the identity questions as the responsible party, officer or Form 2848 representative."},
        {"name": "Receive", "text": "Ask for the letter by fax for speed, then file it with the company records."}]})]

for p in PAGES:
    html = page(slug=p["slug"], title=p["title"], description=p["desc"], keywords=p["keywords"], hero_kicker=p["kicker"],
                hero_title_html=f'{p["title"]}, <em>{p["em"]}</em>', hero_lead=p["lead"], sections=p["sections"], faqs=p["faqs"],
                related=[(h, "Related", t) for h, t in p["related"]], cta_headline=p["cta_h"], cta_body=p["cta_b"], howto=p["howto"])
    write_page(p["slug"], html)
print("Batch ZZL complete")
