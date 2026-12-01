# -*- coding: utf-8 -*-
"""Batch WC (1 Dec 2026): Two-factor authentication (2FA) on the NIC e-way bill and e-invoice portals. Verified from 2+ sources: GSTN /
NIC advisory of 17 December 2024 phased mandatory 2FA - AATO above Rs 20 crore from 1 January 2025, Rs 5-20 crore from 1 February 2025,
all remaining taxpayers and users from 1 April 2025 regardless of turnover (Maharashtra GST copy of GSTN advisory; ClearTax; Tally;
Taxmann; GKToday); applies to taxpayers and transporters (taxo.online; Taxmann); OTP via registered mobile, or the NIC-GST-Shield app as
reported (ClearTax; IndiaFilings) - attributed. The 2026 CBIC ACES-GST 2FA notice (dates 19 / 21 June 2026 conflict) relates to the CBIC
application - NOT stated. GST common portal MFA status NOT stated (sources differ). No fees."""
import advisory_lib as A
from advisory_lib import ul, table, call_box, sources
from build_lib import page, write_page

A.UPDATED = "Last updated: 1 December 2026."
SLUG = "e-way-bill-and-e-invoice-portal-two-factor-authentication-2fa-mandatory-april-2025-otp-nic-gst-shield-sub-users-transporters-2026"

P = {
    "einv": "gst-e-invoicing-applicability-5-crore-30-day-reporting-limit-irn-exemptions-cancellation-2026.html",
    "ewb": "e-way-bill-expired-extension-goods-detained-section-129-mov-07-penalty-release-2026.html",
    "hub": "gst-hub-small-business-india-2026-registration-composition-1-5-crore-rates-returns-gstr-1-3b-itc-17-5-e-invoice-cancellation-notices.html",
    "consult": "gst-consultant-online-india-registration-returns-lut-refund-notice-reply-gstr-9-near-me-2026.html",
}
def L(k, t):
    return f'<a href="{P[k]}">{t}</a>'

C = ("WhatsApp +91 78018 87130 or email info@bharatquantumprospera.com with your GSTIN, whether the problem is on the e-way bill or "
     "e-invoice portal, and what the login screen shows. Or book a call directly.")
PAGES = [dict(
    slug=SLUG,
    title="E-Way Bill and E-Invoice Portal Two-Factor Authentication (2026): Mandatory 2FA for All Taxpayers Since April 2025, OTP Options, Sub-Users, Transporters and What to Do If You Are Locked Out",
    em="no OTP, no e-way bill - and goods cannot move without one.",
    kicker="/ Traders, manufacturers, transporters and accountants &middot; GST e-way bill and e-invoice &middot; Updated 2026-12-01",
    lead=("<strong>Logging in to the NIC e-way bill and e-invoice portals needs two-factor authentication: a username and password plus a one-time password. "
          "Under a GSTN advisory of 17 December 2024 it was phased in - businesses with aggregate annual turnover above Rs 20 crore from 1 January 2025, those between Rs 5 crore and Rs 20 crore from 1 February 2025, and all remaining taxpayers and users from 1 April 2025, regardless of turnover. "
          "It covers taxpayers, their sub-users and transporters, so the registered mobile number has to be current and reachable before a dispatch, not after.</strong>"),
    sections=[
        ("/ The rule at a glance", "Who, from when and how.",
         table(["Point", "Position"], [
             ["What", "Username and password plus an OTP to log in to the e-way bill and e-invoice portals"],
             ["Above Rs 20 crore AATO", "Mandatory from 1 January 2025"],
             ["Rs 5 crore to Rs 20 crore", "Mandatory from 1 February 2025"],
             ["Everyone else", "Mandatory from 1 April 2025, regardless of turnover"],
             ["Who is covered", "Taxpayers, sub-users and transporters"],
             ["OTP options", "SMS to the registered mobile, or the NIC-GST-Shield app, as reported"],
             ["Basis", "GSTN advisory of 17 December 2024 on e-way bill and e-invoice systems"]])
         + ul("<strong>E-invoice rules:</strong> see " + L("einv", "e-invoicing applicability and the 30-day limit") + ".",
              "<strong>If goods are stopped:</strong> see " + L("ewb", "expired e-way bills and detention") + ".",
              "<strong>GST basics:</strong> see the " + L("hub", "GST hub for small businesses") + ".")),
        ("/ How to stay ready", "Practical points.",
         ul("<strong>Update the mobile number:</strong> the OTP goes to the registered number - fix it before it is needed.",
            "<strong>Sub-users:</strong> give each person who generates e-way bills their own login rather than sharing one.",
            "<strong>Transporters:</strong> check that every transporter ID login has a working number.",
            "<strong>Staff changes:</strong> when an accountant or dispatch clerk leaves, change logins and numbers the same day.",
            "<strong>Locked out:</strong> keep a second authorised person able to log in so dispatches do not stop.",
            "<strong>Getting help:</strong> see " + L("consult", "GST consultant services") + ".")
         + call_box("e-way bill and e-invoice access", ["Login and user setup review",
                                                         "Sub-user and transporter access plan",
                                                         "E-invoice applicability check",
                                                         "E-way bill compliance review",
                                                         "Detention and notice support"],
                    "GSTIN, portal, login error, users.")
         + sources("GSTN advisory dated 17 December 2024 on updates to e-way bill and e-invoice systems (copy on Maharashtra GST site); NIC e-way bill and e-invoice portals; ClearTax, Tally Solutions, Taxmann, IndiaFilings, GKToday.")),
    ],
    faqs=[("Is two-factor authentication mandatory for the e-way bill portal?", "Yes. Since 1 April 2025 all taxpayers and users need 2FA to log in to the e-way bill and e-invoice portals, regardless of turnover."),
          ("When did 2FA start for larger businesses?", "From 1 January 2025 for turnover above Rs 20 crore and from 1 February 2025 for Rs 5 crore to Rs 20 crore, under the GSTN advisory of 17 December 2024."),
          ("Does 2FA apply to transporters?", "Yes. Transporters and sub-users log in with an OTP as well."),
          ("How do I get the OTP?", "By SMS to the registered mobile number, or through the NIC-GST-Shield app, as reported."),
          ("What if the registered mobile number is old?", "Update it before you need to generate an e-way bill; otherwise you may be unable to log in when goods are ready to move."),
          ("What should I send to start?", "WhatsApp +91 78018 87130 or email info@bharatquantumprospera.com with your GSTIN and the login issue. Or book a call directly.")],
    related=[(P["einv"], "E-invoicing applicability"),
             (P["ewb"], "Expired e-way bills and detention"),
             (P["hub"], "GST hub for small businesses"),
             (P["consult"], "GST consultant services")],
    cta_h="Locked out of the e-way bill portal?", cta_b=C,
    keywords="e-way bill two factor authentication, e-way bill 2fa mandatory, e-invoice 2fa, ewaybill otp login, nic gst shield app, 2fa mandatory april 2025, e-way bill login otp not received, e-invoice portal mfa, transporter e-way bill 2fa, e-way bill sub user login",
    desc="E-way bill and e-invoice portal 2FA 2026: under a GSTN advisory of 17 December 2024, 2FA became mandatory from 1 January 2025 (AATO above Rs 20 crore), 1 February 2025 (Rs 5-20 crore) and 1 April 2025 for all taxpayers and users; covers sub-users and transporters; OTP by SMS or NIC-GST-Shield app as reported.",
    howto={"name": "How to stay ready for e-way bill 2FA", "description": "Update, assign, test, back up.", "steps": [
        {"name": "Update", "text": "Check the registered mobile number on the portal."},
        {"name": "Assign", "text": "Create sub-user logins for each person."},
        {"name": "Test", "text": "Log in once with OTP before a dispatch."},
        {"name": "Back up", "text": "Keep a second authorised user able to log in."}]})]

for p in PAGES:
    html = page(slug=p["slug"], title=p["title"], description=p["desc"], keywords=p["keywords"], hero_kicker=p["kicker"],
                hero_title_html=f'{p["title"]}, <em>{p["em"]}</em>', hero_lead=p["lead"], sections=p["sections"], faqs=p["faqs"],
                related=[(h, "Related", t) for h, t in p["related"]], cta_headline=p["cta_h"], cta_body=p["cta_b"], howto=p["howto"])
    write_page(p["slug"], html)
print("Batch WC complete")
