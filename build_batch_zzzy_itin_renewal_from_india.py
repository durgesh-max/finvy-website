# -*- coding: utf-8 -*-
"""Batch ZZZY (8 Dec 2026): ITIN renewal from India - when an ITIN expires, who must renew, how to renew with Form W-7, documents, timing and
common mistakes - priority sweep ac402 (8 Dec) found 'itin renewal', 'itin renewal requirements', 'itin renewal irs', 'itin renewal letter', 'itin
renewal status', 'itin renewal address' in all 7 markets (coverage 0.33-0.50); site ITIN page mentions renewal only in passing (user priority: US
taxation, NRI taxation).
Verified / sourced: IRS 'Renew an ITIN' / 'How to renew an ITIN' and ITIN expiration FAQs - an ITIN not used on a US federal tax return for three
consecutive tax years expires on 31 December after the third year of non-use (worked example: TurboTax); renewal is needed only if the ITIN will be
used on a federal tax return - not if it only appears on information returns such as Form 1099; renew with Form W-7, choosing the renewal option
and still ticking the applicable reason box; a federal tax return generally does not need to be attached to a renewal (Taxpayer Advocate; some
older cases differ - stated generally). Processing time varies by source (about 7 weeks; up to 11 weeks in tax season; Taxpayer Advocate 60+ days)
- attributed as a range. No fees."""
import advisory_lib as A
from advisory_lib import ul, table, call_box, sources
from build_lib import page, write_page

A.UPDATED = "Last updated: 8 December 2026."
SLUG = "itin-renewal-from-india-2026-when-itin-expires-3-years-non-use-31-december-form-w-7-renewal-box-documents-processing-time-nri-spouse-dependents"

P = {
    "itin": "itin-for-non-residents-indian-founders-2026-form-w-7-who-needs-it-1040-nr-treaty-claims-spouse-certifying-acceptance-agent-ein-without-itin.html",
    "h1b": "h1b-holders-returning-to-india-tax-rnor-401k-2026.html",
    "5071c": "irs-letter-5071c-identity-verification-for-nris-and-h1b-returnees-2026-cp5071-4883c-5747c-5447c-verify-from-india-what-to-keep-ready-did-not-file.html",
    "notices": "irs-notices-for-indian-owned-us-companies-and-nris-2026-cp14-cp504-cp161-cp2100-cp2100a-b-notice-cp575-what-they-mean-how-to-respond-from-india.html",
    "pay": "how-to-pay-us-taxes-from-india.html",
    "w8ben": "what-is-form-w-8ben.html",
}
def L(k, t):
    return f'<a href="{P[k]}">{t}</a>'

C = ("WhatsApp +91 78018 87130 or email info@bharatquantumprospera.com with the ITIN holder's name, the last tax year the ITIN was used on a "
     "federal return, why it is needed now (return, treaty claim, spouse or dependant), and passport details. Or book a call directly.")
PAGES = [dict(
    slug=SLUG,
    title="ITIN Renewal from India (2026): When an ITIN Expires, Who Must Renew, How to Renew with Form W-7, Documents, Processing Time and Common Mistakes - for NRIs, Spouses and Dependants",
    em="an ITIN unused on a federal return for three straight years expires on 31 December - renew before you file, not after.",
    kicker="/ NRIs, H-1B returnees, spouses and dependants with ITINs, and Indian investors with US income &middot; US taxation &middot; Updated 2026-12-08",
    lead=("<strong>An ITIN that is not used on a US federal tax return for three consecutive tax years expires on 31 December after the third year of non-use. You need to renew it only if it will be used on a federal tax return - if the number appears only on information returns such as Form 1099, the IRS says renewal is not needed. "
          "Renewal uses Form W-7: choose the renewal option, tick the reason that applies, and send the same kind of identity and foreign-status documents as a new application - a passport alone usually covers both. A federal tax return generally does not need to be attached to a renewal. "
          "Processing time varies - IRS and Taxpayer Advocate sources range from about seven weeks to longer in tax season - so renew well before the return is due, because filing with an expired ITIN delays processing. "
          "CA Durgesh Chavda's team prepares ITIN renewals for NRIs, H-1B returnees, spouses and dependants, and files the related US return.</strong>"),
    sections=[
        ("/ Do you need to renew?", "Based on IRS ITIN renewal guidance.",
         table(["Situation", "Renew?", "Why"], [
             ["ITIN not used on a federal return for three straight tax years, and a return is due now", "Yes", "It expired on 31 December after the third year"],
             ["ITIN used on a federal return within the last three tax years", "Usually no", "Still active"],
             ["ITIN appears only on Form 1099 or other information returns", "No", "IRS says renewal is not needed for this"],
             ["Spouse or dependant on a return with an expired ITIN", "Yes, before filing", "Avoids processing delays"],
             ["Now eligible for an SSN", "No - get an SSN", "Then tell the IRS so records are combined"]])
         + ul("<strong>New applicants and Form W-7 basics:</strong> see " + L("itin", "ITIN for non-residents") + ".",
              "<strong>Returnees:</strong> final-year and dual-status returns often need family ITINs - see " + L("h1b", "H-1B holders returning to India") + ".")),
        ("/ How to renew from India and common mistakes", "Paper, documents and timing.",
         ul("<strong>Form W-7:</strong> choose the renewal option, enter the existing ITIN, and still tick the reason box that applies.",
            "<strong>Documents:</strong> original or certified copies from the issuing agency; a valid passport usually proves identity and foreign status.",
            "<strong>Submit:</strong> by mail to the IRS, through a Certifying Acceptance Agent, or as the IRS ITIN pages direct.",
            "<strong>Timing:</strong> renew before filing - an expired ITIN on a return slows processing.",
            "<strong>Family:</strong> renew spouse and dependant ITINs that will appear on the same return together.",
            "<strong>After filing:</strong> watch for IRS letters - see " + L("5071c", "IRS Letter 5071C") + ", " + L("notices", "IRS notices") + " and " + L("pay", "paying US tax from India") + ".")
         + call_box("ITIN renewal help", ["Expiry and need check",
                                           "Form W-7 renewal preparation",
                                           "Document and certified copy guidance",
                                           "Family renewals on one return",
                                           "US return filing and follow-up"],
                    "Holder, last year used, purpose.")
         + sources("IRS - Renew an ITIN; IRS - How to renew an ITIN; IRS - ITIN expiration FAQs; IRS Topic No. 857; Taxpayer Advocate Service - Renew ITINs before they expire; TurboTax explainer on ITIN expiry under the PATH Act; site guides on US tax for NRIs.")),
    ],
    faqs=[("When does an ITIN expire?", "When it has not been used on a US federal tax return for three consecutive tax years; it expires on 31 December after the third year of non-use."),
          ("Do I need to renew my ITIN if I only receive Form 1099 income?", "No. The IRS says renewal is not needed if the ITIN is only used on information returns such as Form 1099; renew when it will be used on a federal tax return."),
          ("How do I renew an ITIN from India?", "File Form W-7 with the renewal option selected, the reason box ticked, and original or certified identity and foreign-status documents - usually a passport - by mail or through a Certifying Acceptance Agent."),
          ("Do I have to attach a tax return to an ITIN renewal?", "Generally no - a federal tax return usually does not need to be attached to a renewal application, although some older cases have required one."),
          ("How long does ITIN renewal take?", "It varies - IRS and Taxpayer Advocate sources range from about seven weeks to longer during tax season - so apply well before filing."),
          ("What should I send to start?", "WhatsApp +91 78018 87130 or email info@bharatquantumprospera.com with the holder's name, the last year the ITIN was used and why it is needed. Or book a call directly.")],
    related=[(P["itin"], "ITIN for non-residents"),
             (P["h1b"], "H-1B holders returning to India"),
             (P["5071c"], "IRS Letter 5071C"),
             (P["w8ben"], "What is Form W-8BEN")],
    cta_h="ITIN expired or expiring?", cta_b=C,
    keywords="itin renewal, itin renewal requirements, itin renewal irs, how to renew itin from india, itin renewal form w-7, itin expiration 3 years, itin renewal status, itin renewal documents, itin renewal for spouse nri, expired itin tax return",
    desc="ITIN renewal from India (2026): ITINs unused on a federal return for three consecutive years expire on 31 December; renew only if needed for a federal return (not for Form 1099 only), using Form W-7 with the renewal option, documents, processing time and common mistakes.",
    howto={"name": "How to renew an ITIN from India", "description": "Check, prepare, submit, file.", "steps": [
        {"name": "Check", "text": "Confirm the ITIN expired and that it will be used on a federal tax return."},
        {"name": "Prepare", "text": "Complete Form W-7 with the renewal option and reason box, plus passport or certified documents."},
        {"name": "Submit", "text": "Send by mail or through a Certifying Acceptance Agent, renewing family ITINs together."},
        {"name": "File", "text": "File the US return once the renewal is processed and watch for IRS letters."}]})]

for p in PAGES:
    html = page(slug=p["slug"], title=p["title"], description=p["desc"], keywords=p["keywords"], hero_kicker=p["kicker"],
                hero_title_html=f'{p["title"]}, <em>{p["em"]}</em>', hero_lead=p["lead"], sections=p["sections"], faqs=p["faqs"],
                related=[(h, "Related", t) for h, t in p["related"]], cta_headline=p["cta_h"], cta_body=p["cta_b"], howto=p["howto"])
    write_page(p["slug"], html)
print("Batch ZZZY complete")
