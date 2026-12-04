# -*- coding: utf-8 -*-
"""Batch XR (4 Dec 2026): Rule 14A simplified GST registration and GSTN Advisory 694 (1 December 2026) on amending the principal place of
business for Rule 14A taxpayers. Verified from 2+ sources: Rule 14A is an optional route with registration within three working days after
Aadhaar authentication for applicants whose monthly output tax on supplies to registered persons stays within INR 2.5 lakh (TaxGuru;
CAclubindia; incorpx; gstconsultancy); in force from 1 November 2025 (CAclubindia; gstconsultancy) - attributed; exit by FORM GST REG-32,
mandatory once the limit is exceeded, approval REG-33 or rejection REG-05 (CAclubindia; taxpowergst); REG-32 preconditions per commentary -
returns filed, no pending amendment, no section 29 proceedings, Aadhaar authentication (taxpowergst; gstconsultancy) - attributed; online
REG-32 facility enabled by a GSTN advisory dated 21 February 2026 (taxpowergst; CAclubindia) - number NOT stated; Advisory 694 dated
1 December 2026: PPoB amendment through Amendment of Registration Core Fields with EVC/DSC, OTP verification by the selected promoter /
partner and primary authorised signatory within 3 days, then deemed approval (gst.gov.in listing; TaxGuru; A2Z Taxcorp; SAG Infotech;
CAclubindia; TaxO). Commencement date of the rule 19 provision differs across sources - attributed as reported. No fees."""
import advisory_lib as A
from advisory_lib import ul, table, call_box, sources
from build_lib import page, write_page

A.UPDATED = "Last updated: 4 December 2026."
SLUG = "rule-14a-simplified-gst-registration-3-working-days-2-5-lakh-limit-reg-32-opt-out-advisory-694-principal-place-of-business-otp-december-2026"

P = {
    "start": "is-gst-registration-mandatory-for-startup-new-small-business-threshold-2026.html",
    "rule19": "gst-registration-amendment-new-rule-19-from-1-november-2026-notification-05-2026-reg-14-15-days-deemed-rejection-reg-05a-principal-place-of-business.html",
    "bio": "gst-registration-biometric-aadhaar-authentication-gst-suvidha-kendra-rule-8-4a-appointment-documents-arn-home-state-directors-2026.html",
    "amend": "gst-registration-amendment-core-non-core-fields-reg-14-15-days-change-address-add-place-of-business-2026.html",
}
def L(k, t):
    return f'<a href="{P[k]}">{t}</a>'

C = ("WhatsApp +91 78018 87130 or email info@bharatquantumprospera.com with your business type, expected B2B sales, state and whether you "
     "already hold a GSTIN under Rule 14A. Or book a call directly.")
PAGES = [dict(
    slug=SLUG,
    title="Rule 14A Simplified GST Registration (2026): 3 Working Days, INR 2.5 Lakh Limit, REG-32 Exit and Advisory 694 on Changing Your Principal Place of Business",
    em="fast GST registration for small B2B suppliers - but plan the exit before you opt in.",
    kicker="/ New businesses, small suppliers, startups, proprietors &middot; GST registration &middot; Updated 2026-12-04",
    lead=("<strong>Rule 14A of the CGST Rules offers an optional simplified GST registration: commentary reports registration within three working days after Aadhaar authentication for applicants whose monthly output tax on supplies to registered persons stays within INR 2.5 lakh, in force since 1 November 2025. "
          "Once that limit is crossed, the taxpayer must leave the scheme by filing FORM GST REG-32, approved in REG-33 or rejected in REG-05. "
          "From 1 December 2026, GSTN Advisory 694 sets a new process for Rule 14A taxpayers who want to change their principal place of business: the core-field amendment is followed by OTP verification by the selected promoter or partner and the primary authorised signatory within 3 days, after which the amendment is reported to be deemed approved.</strong>"),
    sections=[
        ("/ Rule 14A at a glance", "What the scheme offers.",
         table(["Point", "Position"], [
             ["Nature", "Optional simplified registration under rule 14A, CGST Rules"],
             ["Speed", "Registration within three working days after Aadhaar authentication, as reported"],
             ["Limit", "Monthly output tax on supplies to registered persons within INR 2.5 lakh"],
             ["In force", "From 1 November 2025, as reported"],
             ["Exit", "FORM GST REG-32; mandatory once the limit is exceeded; REG-33 approval or REG-05 rejection"],
             ["Exit conditions (commentary)", "Returns filed, no pending amendment, no section 29 proceedings, Aadhaar authentication"],
             ["PPoB change", "Advisory 694 (1 December 2026): core-field amendment plus OTP within 3 days, then deemed approval"]])
         + ul("<strong>Do you need GST at all?</strong> see " + L("start", "is GST registration mandatory for a startup") + ".",
              "<strong>Biometric step:</strong> see " + L("bio", "Aadhaar and biometric authentication") + ".",
              "<strong>Amendments for everyone else:</strong> see " + L("rule19", "the new rule 19 from 1 November 2026") + ".")),
        ("/ Should you opt in?", "Practical points.",
         ul("<strong>Estimate B2B tax:</strong> if monthly output tax on sales to registered buyers may cross INR 2.5 lakh soon, the standard route may suit better.",
            "<strong>Plan the exit:</strong> REG-32 needs returns filed and no pending amendment - keep compliance clean.",
            "<strong>Changing premises:</strong> follow the Advisory 694 OTP step within 3 days or the application will not complete.",
            "<strong>Choose signatories carefully:</strong> the promoter or partner and primary authorised signatory must be reachable for OTP.",
            "<strong>Keep records:</strong> save the ARN and amendment order for bank and buyer KYC.",
            "<strong>Other amendments:</strong> see " + L("amend", "core vs non-core GST amendments") + ".")
         + call_box("GST registration", ["Rule 14A vs standard route advice",
                                         "Registration application and Aadhaar authentication",
                                         "REG-32 exit when the limit is crossed",
                                         "Principal place of business amendment",
                                         "First-year return compliance"],
                    "Business type, B2B sales, state.")
         + sources("CGST Rules 2017 rules 14A and 19; FORMS GST REG-32, REG-33, REG-05; GSTN Advisory 694 (1 December 2026); GSTN advisory of 21 February 2026 on REG-32; TaxGuru, CAclubindia, A2Z Taxcorp, SAG Infotech, TaxO, taxpowergst, gstconsultancy.")),
    ],
    faqs=[("What is Rule 14A GST registration?", "An optional simplified route - registration within three working days after Aadhaar authentication for applicants whose monthly output tax on supplies to registered persons stays within INR 2.5 lakh, as reported."),
          ("What happens if I cross the INR 2.5 lakh limit?", "You must leave the scheme by filing FORM GST REG-32; it is approved in REG-33 or rejected in REG-05."),
          ("Can I withdraw from Rule 14A online?", "Yes - commentary reports GSTN enabled online REG-32 filing through an advisory dated 21 February 2026."),
          ("How do Rule 14A taxpayers change their principal place of business?", "Under Advisory 694 (1 December 2026): file the core-field amendment with EVC/DSC, then the selected promoter or partner and the primary authorised signatory complete OTP verification within 3 days; the amendment is then reported to be deemed approved."),
          ("Is Rule 14A compulsory?", "No - it is optional; businesses can use the standard registration route."),
          ("What should I send to start?", "WhatsApp +91 78018 87130 or email info@bharatquantumprospera.com with your business type and expected B2B sales. Or book a call directly.")],
    related=[(P["start"], "Is GST registration mandatory for a startup"),
             (P["rule19"], "New rule 19 for amendments"),
             (P["bio"], "GST biometric authentication"),
             (P["amend"], "Core vs non-core GST amendments")],
    cta_h="Registering for GST or changing your premises?", cta_b=C,
    keywords="rule 14a gst registration, simplified gst registration 3 days, rule 14a 2.5 lakh limit, reg-32 opt out rule 14a, gstn advisory 694, rule 14a principal place of business amendment, gst amendment otp verification 3 days, gst registration small business 2026, reg-33 reg-05 rule 14a, rule 14a withdrawal",
    desc="Rule 14A simplified GST registration: within three working days after Aadhaar authentication if monthly output tax on B2B supplies stays within INR 2.5 lakh; exit by REG-32 once crossed; GSTN Advisory 694 (1 December 2026) adds OTP verification within 3 days for principal place of business changes.",
    howto={"name": "How to use Rule 14A registration safely", "description": "Assess, register, monitor, amend.", "steps": [
        {"name": "Assess", "text": "Estimate monthly output tax on supplies to registered buyers."},
        {"name": "Register", "text": "Opt for Rule 14A and complete Aadhaar authentication."},
        {"name": "Monitor", "text": "File REG-32 once the INR 2.5 lakh limit is crossed."},
        {"name": "Amend", "text": "For a new principal place of business, complete the OTP step within 3 days."}]})]

for p in PAGES:
    html = page(slug=p["slug"], title=p["title"], description=p["desc"], keywords=p["keywords"], hero_kicker=p["kicker"],
                hero_title_html=f'{p["title"]}, <em>{p["em"]}</em>', hero_lead=p["lead"], sections=p["sections"], faqs=p["faqs"],
                related=[(h, "Related", t) for h, t in p["related"]], cta_headline=p["cta_h"], cta_body=p["cta_b"], howto=p["howto"])
    write_page(p["slug"], html)
print("Batch XR complete")
