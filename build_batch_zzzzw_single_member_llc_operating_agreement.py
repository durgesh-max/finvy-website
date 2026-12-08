# -*- coding: utf-8 -*-
"""Batch ZZZZW (8 Dec 2026): Single-member LLC operating agreement - what it is, whether a state requires one, what it should cover, and why
Indian and other foreign owners of US LLCs should have one (banks, liability, Form 5472 records, tax classification, ODI documents).
Priority sweep ac414 (8 Dec) found 'limited liability company operating agreement single member' (coverage 0.29) and a dozen state variants
(Texas, NJ, Illinois, California, Georgia, Virginia) in all 7 markets; site mentions operating agreements on 13 pages but has no dedicated
page (user priority: US incorporation).
Sourced: N.Y. LLC Law section 417 - written operating agreement within 90 days after filing the articles of organization (Wikipedia,
FindLaw); lists of requiring states differ - LegalZoom and others name California, Delaware, Maine, Missouri and New York; NerdWallet omits
Delaware; one source notes Delaware, Maine and Missouri accept oral or implied agreements - attributed, not stated as settled. Agreement
is internal (generally not filed with the state). Form 5472 USD 25,000 penalty and Form 8832 already verified on site. No template given,
no legal drafting claimed - CA team covers tax and finance clauses alongside the owner's US attorney. No fees."""
import advisory_lib as A
from advisory_lib import ul, table, call_box, sources
from build_lib import page, write_page

A.UPDATED = "Last updated: 8 December 2026."
SLUG = "single-member-llc-operating-agreement-2026-is-it-required-new-york-90-days-what-to-include-foreign-owner-indian-owned-us-llc-bank-account-form-5472"

P = {
    "smllc": "single-member-llc-tax-filing-requirements-2026-us-owner-schedule-c-vs-foreign-owner-form-5472-pro-forma-1120-due-dates-form-7004-1099-nec-2000-boi-exempt.html",
    "llc": "how-to-register-llc-company-in-usa-from-india-odi-ein-form-5472-tax-2026.html",
    "8832": "irs-form-8832-entity-classification-election-for-indian-owned-us-llc-2026-llc-taxed-as-c-corp-75-days-60-months-late-relief-why-no-s-corp-form-2553.html",
    "5472": "file-form-5472-foreign-owned-us-llc.html",
    "dvw": "delaware-c-corp-vs-wyoming-llc.html",
    "reg": "us-company-registration-from-india-2026.html",
    "state": "us-state-annual-reports-and-franchise-tax-for-indian-owned-llcs-and-corporations-2026-delaware-wyoming-texas-2-65-million-california-deadlines.html",
    "multi": "us-llc-indian-member-k1-pass-through-tax-ca.html",
}
def L(k, t):
    return f'<a href="{P[k]}">{t}</a>'

C = ("WhatsApp +91 78018 87130 or email info@bharatquantumprospera.com with the LLC's state, formation date, owner (individual or Indian company), "
     "whether an operating agreement exists, any Form 8832 election and the bank you use or plan to use. Or book a call directly.")
PAGES = [dict(
    slug=SLUG,
    title="Single-Member LLC Operating Agreement (2026): Is It Required, What to Include, and Why Foreign Owners Need One",
    em="one owner still needs written rules - banks, the IRS and courts all look for them.",
    kicker="/ Single-member LLC owners, Indian founders with US LLCs &middot; US incorporation &middot; Updated 2026-12-08",
    lead=("<strong>A single-member LLC operating agreement is the LLC's internal rulebook: who owns it, how it is managed, how money goes in and out, what happens if the owner dies or sells, and how it is taxed. It is generally kept with the company's records rather than filed with the state. "
          "Whether it is legally required depends on the state - New York's LLC Law requires a written operating agreement within 90 days after the articles of organization are filed, and several sources add California, Delaware, Maine and Missouri, though they differ on whether an oral or implied agreement is enough. Even where it is optional, banks commonly ask for it when opening an account, and it helps show the LLC is separate from its owner if liability protection is ever tested. "
          "For an Indian or other foreign owner it does more work: it records capital contributions and distributions that feed the annual Form 5472, states the tax classification, and supports the overseas investment paperwork in India. CA Durgesh Chavda's team reviews the ownership, capital, tax and accounting clauses for Indian-owned US LLCs and works alongside the owner's US attorney.</strong>"),
    sections=[
        ("/ What a single-member operating agreement should cover", "The clauses that matter most for a foreign owner.",
         table(["Clause", "What it says", "Why it matters"], [
             ["Ownership", "The member (individual or company) and 100% interest", "Bank KYC and beneficial ownership checks"],
             ["Management", "Member-managed or manager-managed; who signs", "Who can open accounts and sign contracts"],
             ["Capital contributions", "What the owner put in, and how further funds are added", "Feeds Form 5472 related-party records"],
             ["Distributions", "When and how profits are paid to the owner", "Clean records of owner withdrawals"],
             ["Tax classification", "Disregarded entity by default, or a Form 8832 election", "Matches the IRS filings"],
             ["Succession and dissolution", "What happens on death, incapacity, sale or closure", "Avoids a frozen company and bank account"]])
         + ul("<strong>Not filed with the state</strong> in most cases - keep it signed and dated with the formation documents and EIN letter.",
              "<strong>Update it</strong> when the owner, management, address or tax classification changes.",
              "<strong>Two or more members?</strong> the agreement and tax filings change - see " + L("multi", "US LLC with Indian members (K-1)") + ".")),
        ("/ Why Indian-owned US LLCs should have one", "Banking, IRS, India and liability.",
         ul("<strong>Bank accounts:</strong> US banks and fintech accounts commonly ask for the operating agreement alongside the articles and EIN letter.",
            "<strong>Form 5472:</strong> contributions and distributions are reportable related-party transactions for a foreign-owned single-member LLC - see " + L("5472", "how to file Form 5472") + " and " + L("smllc", "single-member LLC tax filing requirements") + ".",
            "<strong>Tax classification:</strong> if the LLC elects corporate tax, the agreement should say so - see " + L("8832", "Form 8832 for an Indian-owned LLC") + ".",
            "<strong>India side:</strong> the investment in the LLC falls under the FEMA overseas investment rules, and constitutional documents support the filings - see " + L("llc", "registering a US LLC from India") + ".",
            "<strong>Choosing the entity and state:</strong> see " + L("dvw", "Delaware C-corp vs Wyoming LLC") + ", " + L("reg", "US company registration from India") + " and " + L("state", "state annual reports and franchise tax") + ".")
         + call_box("Operating agreement and LLC set-up help", ["Ownership and capital clause review",
                                                              "Tax classification and Form 8832",
                                                              "Form 5472 record-keeping",
                                                              "Bank account document pack",
                                                              "ODI filings in India"],
                    "State, owner, current documents.")
         + sources("New York Limited Liability Company Law section 417 (as summarised by FindLaw and Wikipedia); LegalZoom, NerdWallet and Wolters Kluwer on state operating agreement requirements (lists differ - attributed); IRS guidance on single-member LLCs; site guides on Form 5472, Form 8832 and US LLC registration from India.")),
    ],
    faqs=[("Does a single-member LLC need an operating agreement?", "It depends on the state. New York requires a written agreement within 90 days of filing the articles of organization; sources also name California, Delaware, Maine and Missouri, though they differ on details. Elsewhere it is optional but strongly advisable."),
          ("Is the operating agreement filed with the state?", "Generally no. It is an internal document kept with the company records, though banks and advisers will ask to see it."),
          ("What should a single-member LLC operating agreement include?", "Ownership, management and signing authority, capital contributions, distributions, tax classification, and what happens on death, sale or dissolution."),
          ("Why does a foreign owner need one?", "Banks ask for it, it supports liability protection, it records contributions and distributions reported on Form 5472, and it supports the overseas investment filings in India."),
          ("Can I write it myself from a template?", "Many owners start from a template, but the ownership, capital and tax clauses should match your actual set-up and IRS filings. Have a US attorney review the legal terms."),
          ("What should I send to start?", "WhatsApp +91 78018 87130 or email info@bharatquantumprospera.com with the LLC's state, owner and existing documents. Or book a call directly.")],
    related=[(P["smllc"], "Single-member LLC tax filing requirements"),
             (P["llc"], "Register a US LLC from India"),
             (P["5472"], "How to file Form 5472"),
             (P["8832"], "Form 8832 for an Indian-owned LLC")],
    cta_h="Setting up or tidying a US LLC?", cta_b=C,
    keywords="single member llc operating agreement, llc operating agreement single member, does a single member llc need an operating agreement, operating agreement required states, new york llc operating agreement 90 days, what to include in llc operating agreement, foreign owned llc operating agreement, operating agreement for bank account llc, indian owned us llc operating agreement, single member llc operating agreement form 5472",
    desc="Single-member LLC operating agreement (2026): is it required (New York within 90 days; other states differ), what to include - ownership, management, capital, distributions, tax classification, succession - and why Indian-owned US LLCs need one for banks, Form 5472 and ODI.",
    howto={"name": "How to put a single-member LLC operating agreement in place", "description": "Check, draft, align, keep.", "steps": [
        {"name": "Check", "text": "Confirm whether your formation state requires an operating agreement and by when."},
        {"name": "Draft", "text": "Cover ownership, management, capital, distributions, tax classification and succession, with a US attorney reviewing legal terms."},
        {"name": "Align", "text": "Make sure the tax classification and capital clauses match the IRS filings and Form 5472 records."},
        {"name": "Keep", "text": "Sign, date and store it with the articles and EIN letter, and update it when facts change."}]})]

for p in PAGES:
    html = page(slug=p["slug"], title=p["title"], description=p["desc"], keywords=p["keywords"], hero_kicker=p["kicker"],
                hero_title_html=f'{p["title"]}, <em>{p["em"]}</em>', hero_lead=p["lead"], sections=p["sections"], faqs=p["faqs"],
                related=[(h, "Related", t) for h, t in p["related"]], cta_headline=p["cta_h"], cta_body=p["cta_b"], howto=p["howto"])
    write_page(p["slug"], html)
print("Batch ZZZZW complete")
