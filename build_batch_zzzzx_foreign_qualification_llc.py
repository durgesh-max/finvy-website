# -*- coding: utf-8 -*-
"""Batch ZZZZX (8 Dec 2026): Foreign qualification of an LLC - what it is, when a Delaware or Wyoming LLC must register in another state
where it does business, what the filing involves (certificate / application for authority, registered agent, good standing from the home
state), consequences of not registering, and how it ties to state tax and sales tax for Indian-owned US LLCs.
Priority sweep ac414 (8 Dec) found 'foreign qualification llc' with state variants (Florida, New York, Texas, Illinois) in several markets;
site mentions foreign qualification on 11 pages but has no dedicated page (user priority: US incorporation).
Sourced: Wolters Kluwer (doing business in another state - foreign qualification, June 2026; certificate of authority) - a Delaware LLC is
domestic in Delaware and foreign elsewhere; few statutes define 'transacting business'; consequences include losing the right to bring or
maintain a lawsuit in that state's courts, fines, penalties and back taxes for the unregistered period. JD Supra (NY, FL, MA) - NY LLC Law
section 803 lists activities that do not constitute doing business; foreign LLCs file with the NY Department of State; NY sales-tax
Certificate of Authority from the Tax Department is a separate document. Florida Statutes section 605.0904 - a foreign LLC transacting
business without a certificate of authority may not maintain an action in Florida; application filed with the Department of State.
Texas and Illinois details not separately verified - kept general (every state has its own registration process). No state fees quoted."""
import advisory_lib as A
from advisory_lib import ul, table, call_box, sources
from build_lib import page, write_page

A.UPDATED = "Last updated: 8 December 2026."
SLUG = "foreign-qualification-llc-2026-when-delaware-or-wyoming-llc-must-register-in-another-state-certificate-of-authority-new-york-florida-texas-good-standing-registered-agent"

P = {
    "good": "delaware-certificate-of-good-standing-and-change-registered-agent-from-india-2026-short-long-form-order-online-processing-franchise-tax-llc-corporation.html",
    "state": "us-state-annual-reports-and-franchise-tax-for-indian-owned-llcs-and-corporations-2026-delaware-wyoming-texas-2-65-million-california-deadlines.html",
    "dvw": "delaware-c-corp-vs-wyoming-llc.html",
    "reg": "us-company-registration-from-india-2026.html",
    "llc": "how-to-register-llc-company-in-usa-from-india-odi-ein-form-5472-tax-2026.html",
    "oa": "single-member-llc-operating-agreement-2026-is-it-required-new-york-90-days-what-to-include-foreign-owner-indian-owned-us-llc-bank-account-form-5472.html",
    "nexus": "us-sales-tax-nexus-for-indian-saas-and-d2c-sellers-2026-wayfair-economic-nexus-100000-thresholds-saas-taxable-states-marketplace-registration.html",
    "stax": "do-nonresidents-pay-us-state-income-tax-2026-nri-h1b-leaving-mid-year-us-rental-property-llc-owner-nonresident-part-year-state-return-treaty-not-honored.html",
}
def L(k, t):
    return f'<a href="{P[k]}">{t}</a>'

C = ("WhatsApp +91 78018 87130 or email info@bharatquantumprospera.com with the LLC's formation state, the states where it has staff, an office, "
     "inventory, contractors or customers, and whether it is already registered anywhere else. Or book a call directly.")
PAGES = [dict(
    slug=SLUG,
    title="Foreign Qualification of an LLC (2026): When a Delaware or Wyoming LLC Must Register in Another State",
    em="formed in one state, working in another - the second state usually wants a registration too.",
    kicker="/ Indian founders with US LLCs and corporations &middot; US incorporation &middot; Updated 2026-12-08",
    lead=("<strong>Foreign qualification means registering an LLC or corporation to do business in a US state other than the one where it was formed. A Delaware or Wyoming LLC is a domestic company in its home state and a foreign company everywhere else, so if it is transacting business in, say, New York, Florida or Texas, it generally has to obtain authority from that state, usually called a certificate of authority or registration. "
          "There is no single test for transacting business - few statutes define it, and states such as New York list activities that do not count. The filing usually names a registered agent in that state, and states commonly ask for a recent certificate of good standing from the home state. Skipping it can mean losing the right to sue in that state's courts, plus fines, penalties and back taxes for the unregistered period. "
          "Foreign qualification is separate from state income tax and sales tax registration, but they often travel together. CA Durgesh Chavda's team helps Indian-owned US LLCs and corporations work out where they are doing business, coordinates qualification with the registered agent, and handles the state tax and accounting side.</strong>"),
    sections=[
        ("/ What foreign qualification involves", "The pieces most states ask for.",
         table(["Item", "What it means", "Notes"], [
             ["Domestic vs foreign", "Home state = domestic; every other state = foreign", "A Delaware LLC is foreign in New York, Florida, Texas and elsewhere"],
             ["Authority to do business", "Certificate of authority or registration from the second state", "Filed with that state's Secretary of State or Department of State"],
             ["Registered agent", "A person or company in that state to receive legal papers", "Needed in each state where the LLC is registered"],
             ["Good standing", "Proof from the home state that the LLC exists and is current", "Commonly requested with the application - see " + L("good", "Delaware certificate of good standing")],
             ["Annual reports and taxes", "Each state of registration has its own ongoing filings", "See " + L("state", "state annual reports and franchise tax")],
             ["Sales tax registration", "A separate tax account, not the same as foreign qualification", "New York's sales-tax Certificate of Authority is a different document"]])
         + ul("<strong>New York:</strong> foreign LLCs apply for authority with the Department of State; section 803 of the LLC Law lists activities that are not doing business, and courts decide the rest case by case.",
              "<strong>Florida:</strong> under section 605.0904 of the Florida Statutes, a foreign LLC transacting business without a certificate of authority may not maintain a lawsuit in Florida until it registers.",
              "<strong>Texas, Illinois and other states:</strong> each has its own registration process and its own view of what counts as doing business - check the state's rules before you start operating there.")),
        ("/ When an Indian-owned US LLC should look at foreign qualification", "Common triggers and how to handle them.",
         ul("<strong>Office or staff:</strong> an office, warehouse or employees in a state other than the formation state is a common trigger.",
            "<strong>Regular local operations:</strong> repeated, ongoing business carried on inside the state, as opposed to an isolated deal, points toward registration.",
            "<strong>Bank, lease or licence requests:</strong> landlords, banks and licensing bodies in the second state often ask for proof of authority.",
            "<strong>Tax footprint:</strong> doing business in a state can also bring state income or franchise tax and sales tax - see " + L("nexus", "US sales tax nexus for Indian SaaS and D2C sellers") + " and " + L("stax", "state income tax for nonresidents") + ".",
            "<strong>Choosing the home state:</strong> if the business will mainly operate in one state, forming there can avoid a second registration - see " + L("dvw", "Delaware C-corp vs Wyoming LLC") + ", " + L("reg", "US company registration from India") + " and " + L("llc", "registering a US LLC from India") + ".",
            "<strong>Records:</strong> keep the operating agreement and formation documents current - see " + L("oa", "single-member LLC operating agreement") + ".")
         + call_box("Foreign qualification and multi-state compliance", ["Where is the LLC doing business?",
                                                                       "Good standing and registered agent coordination",
                                                                       "State annual report calendar",
                                                                       "State income and sales tax registration",
                                                                       "US bookkeeping across states"],
                    "Formation state, operating states, current registrations.")
         + sources("Wolters Kluwer, Doing business in another state - foreign qualification (June 2026) and What is a certificate of authority; JD Supra, Foreign entity qualification requirements: New York, Florida and Massachusetts; New York Limited Liability Company Law section 803; Florida Statutes section 605.0904; site guides on Delaware good standing, state annual reports and sales tax nexus.")),
    ],
    faqs=[("What is foreign qualification of an LLC?", "It is registering an LLC to do business in a state other than the one where it was formed. The LLC is domestic in its home state and foreign in every other state."),
          ("Does a Delaware LLC need to register in the state where it operates?", "Generally yes, if it is transacting business there - for example with an office, staff or ongoing local operations. The test varies by state, and some activities are listed as not doing business."),
          ("What do I need to foreign qualify an LLC?", "Usually an application for a certificate of authority or registration, a registered agent in that state and, commonly, a recent certificate of good standing from the home state."),
          ("What happens if an LLC does not foreign qualify?", "Sources point to losing the right to bring or maintain a lawsuit in that state's courts until it registers, plus possible fines, penalties and back taxes for the unregistered period."),
          ("Is foreign qualification the same as sales tax registration?", "No. Foreign qualification is a corporate registration with the Secretary of State; sales tax registration is a separate tax account. In New York, the sales-tax Certificate of Authority is a different document."),
          ("What should I send to start?", "WhatsApp +91 78018 87130 or email info@bharatquantumprospera.com with the formation state and the states where the LLC operates. Or book a call directly.")],
    related=[(P["good"], "Delaware certificate of good standing"),
             (P["state"], "State annual reports and franchise tax"),
             (P["nexus"], "US sales tax nexus"),
             (P["dvw"], "Delaware C-corp vs Wyoming LLC")],
    cta_h="Operating your US LLC in more than one state?", cta_b=C,
    keywords="foreign qualification llc, foreign qualify llc, register llc in another state, delaware llc doing business in another state, wyoming llc doing business in another state, certificate of authority foreign llc, new york foreign llc application for authority, florida foreign llc certificate of authority, texas foreign llc registration, what counts as doing business in a state, foreign qualification good standing registered agent, indian owned us llc multi state",
    desc="Foreign qualification of an LLC (2026): when a Delaware or Wyoming LLC must register in another state where it does business, certificate of authority, registered agent, good standing, New York and Florida rules, consequences of not registering, and the state tax link for Indian-owned US LLCs.",
    howto={"name": "How to foreign qualify a US LLC in another state", "description": "Assess, prepare, file, maintain.", "steps": [
        {"name": "Assess", "text": "List where the LLC has offices, staff, inventory and regular operations, and check each state's doing-business rules."},
        {"name": "Prepare", "text": "Get a recent certificate of good standing from the home state and appoint a registered agent in the new state."},
        {"name": "File", "text": "Apply for a certificate of authority or registration with that state's Secretary of State or Department of State."},
        {"name": "Maintain", "text": "Add the state's annual reports and any income, franchise or sales tax registrations to the compliance calendar."}]})]

for p in PAGES:
    html = page(slug=p["slug"], title=p["title"], description=p["desc"], keywords=p["keywords"], hero_kicker=p["kicker"],
                hero_title_html=f'{p["title"]}, <em>{p["em"]}</em>', hero_lead=p["lead"], sections=p["sections"], faqs=p["faqs"],
                related=[(h, "Related", t) for h, t in p["related"]], cta_headline=p["cta_h"], cta_body=p["cta_b"], howto=p["howto"])
    write_page(p["slug"], html)
print("Batch ZZZZX complete")
