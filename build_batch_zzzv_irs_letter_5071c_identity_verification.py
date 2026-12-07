# -*- coding: utf-8 -*-
"""Batch ZZZV (8 Dec 2026): IRS Letter 5071C and other identity verification letters (CP5071, CP5071F, 4883C, 5747C, 5447C) for NRIs, H-1B
returnees and Indians with US tax filings - what they mean, how to verify from India, what to keep ready, and what to do if you did not file -
priority sweep ac400 (7 Dec) found 'irs letter 5071c', 'irs identity verification letter', 'verify identity irs from outside us', 'irs 5071c scam'
across markets; site has no identity-verification page (user priority: US taxation, NRI taxation).
Verified / sourced: IRS 'Understanding your 5071C notice' and 'Understanding your CP5071 series notice' - the IRS received a return in your name and
needs identity verification before processing; the CP5071 series includes 5071C, CP5071 and CP5071F; the online Identity and Tax Return Verification
Service may be used for CP5071-series notices and Letter 5447C only; phone numbers on these letters are for verification only, not refund status; if
you cannot verify online or by phone, the IRS may ask for an in-person appointment. IRS 'Understanding your letter 4883C / 5747C' - do not file Form
14039 for these letters; follow the letter (4883C by phone; 5747C in-person, with an online option per IRS procedural update). Have ready: the letter,
the return for the year shown, a prior-year return if available, and supporting documents such as W-2 / 1099 / schedules (IRS; Taxpayer Advocate;
CPA Practice Advisor). Letters arrive by US mail only (secondary). Processing time after verification stated as 'several weeks' only."""
import advisory_lib as A
from advisory_lib import ul, table, call_box, sources
from build_lib import page, write_page

A.UPDATED = "Last updated: 8 December 2026."
SLUG = "irs-letter-5071c-identity-verification-for-nris-and-h1b-returnees-2026-cp5071-4883c-5747c-5447c-verify-from-india-what-to-keep-ready-did-not-file"

P = {
    "notices": "irs-notices-for-indian-owned-us-companies-and-nris-2026-cp14-cp504-cp161-cp2100-cp2100a-b-notice-cp575-what-they-mean-how-to-respond-from-india.html",
    "h1b": "h1b-holders-returning-to-india-tax-rnor-401k-2026.html",
    "itin": "itin-for-non-residents-indian-founders-2026-form-w-7-who-needs-it-1040-nr-treaty-claims-spouse-certifying-acceptance-agent-ein-without-itin.html",
    "pay": "how-to-pay-us-taxes-from-india.html",
    "abate": "irs-penalty-abatement-for-indian-owned-us-companies-and-nris-2026-first-time-abate-automatic-exemption-from-penalty-aep-2027-reasonable-cause-form-843-letter.html",
}
def L(k, t):
    return f'<a href="{P[k]}">{t}</a>'

C = ("WhatsApp +91 78018 87130 or email info@bharatquantumprospera.com with the letter number shown on the notice, the tax year, whether you or "
     "a preparer filed that return, and a copy of the return if you have it. Or book a call directly.")
PAGES = [dict(
    slug=SLUG,
    title="IRS Letter 5071C and Other Identity Verification Letters for NRIs and H-1B Returnees (2026): CP5071, 4883C, 5747C, 5447C - What They Mean, How to Verify from India, What to Keep Ready, and What If You Did Not File",
    em="your refund is on hold until you verify - and the letter number decides how you verify.",
    kicker="/ NRIs, H-1B and L-1 returnees, and Indians with US tax filings &middot; US taxation &middot; Updated 2026-12-08",
    lead=("<strong>An IRS Letter 5071C means the IRS has received a tax return in your name and will not process it until you confirm your identity. It is part of the CP5071 series (5071C, CP5071 and CP5071F), which can be answered through the IRS online Identity and Tax Return Verification Service; the same online service also handles Letter 5447C. "
          "Letter 4883C asks you to call the number on the letter, and Letter 5747C asks you to verify in person (an online option is also referred to in IRS procedures). For 4883C and 5747C the IRS says not to file Form 14039 - follow the letter instead. "
          "Keep ready the letter, the return for the year shown, a prior-year return if you have one, and supporting documents such as W-2s and 1099s. If you did not file the return, say so during verification. "
          "For NRIs and returnees in India, the online route is usually the practical one, because the letters arrive by US mail and in-person visits need a US office. CA Durgesh Chavda's team helps NRIs and H-1B returnees read the letter, assemble the documents and complete or follow up the verification.</strong>"),
    sections=[
        ("/ Which letter, which route", "As described on IRS letter pages.",
         table(["Letter", "What it asks", "How to respond"], [
             ["5071C, CP5071, CP5071F", "Verify identity before the return is processed", "Online Identity and Tax Return Verification Service, or the phone number on the letter"],
             ["5447C", "Identity verification", "Online service or as the letter directs"],
             ["4883C", "Verify identity by phone", "Call the number on the letter; do not file Form 14039"],
             ["5747C", "Verify in person", "Appointment as the letter directs; do not file Form 14039"]])
         + ul("<strong>Phone lines on these letters</strong> are for verification only - they do not give refund status.",
              "<strong>Not sure the letter is genuine?</strong> Check the notice on IRS.gov or your IRS online account - see " + L("notices", "IRS notices explained") + ".")),
        ("/ Practical points for NRIs and returnees", "Mail, documents and timing.",
         ul("<strong>Keep a US mailing address:</strong> these letters come by US mail - a forwarding arrangement avoids months of delay.",
            "<strong>Have the return:</strong> the exact return for the year on the letter, plus the prior year if filed.",
            "<strong>Supporting documents:</strong> W-2, 1099s and schedules from that year.",
            "<strong>Did not file?</strong> Say so during verification; the return may be fraudulent and the IRS will guide next steps.",
            "<strong>Returnees:</strong> dual-status and final-year returns trigger more checks - see " + L("h1b", "H-1B holders returning to India") + "; ITIN filers see " + L("itin", "ITIN for non-residents") + ".",
            "<strong>Balance due or penalties later?</strong> See " + L("pay", "paying US taxes from India") + " and " + L("abate", "IRS penalty abatement") + ".")
         + call_box("IRS identity letter help", ["Letter type and route check",
                                                  "Return and document pack",
                                                  "Online verification guidance",
                                                  "Follow-up if the refund stalls",
                                                  "Fraudulent return next steps"],
                    "Letter number, tax year, return copy.")
         + sources("IRS - Understanding your 5071C notice; IRS - Understanding your CP5071 series notice; IRS - Understanding your letter 4883C and letter 5747C; Taxpayer Advocate Service - Letter 5071C and Letter 5747C pages; CPA Practice Advisor on IRS identity verification letters.")),
    ],
    faqs=[("What is IRS Letter 5071C?", "A letter saying the IRS received a tax return in your name and needs you to verify your identity before it processes the return."),
          ("How do I verify my identity for Letter 5071C from India?", "Use the IRS online Identity and Tax Return Verification Service, or call the number on the letter, with the letter and the return for that year ready."),
          ("What is the difference between 5071C, 4883C and 5747C?", "5071C-series letters can usually be answered online; 4883C asks you to verify by phone; 5747C asks you to verify in person. For 4883C and 5747C the IRS says not to file Form 14039."),
          ("What documents do I need?", "The letter, the tax return for the year shown, a prior-year return if available, and supporting documents such as W-2s, 1099s and schedules."),
          ("What if I did not file the return mentioned in the letter?", "Say so during verification; the return may have been filed fraudulently, and the IRS will explain the next steps."),
          ("What should I send to start?", "WhatsApp +91 78018 87130 or email info@bharatquantumprospera.com with the letter number and tax year. Or book a call directly.")],
    related=[(P["notices"], "IRS notices explained"),
             (P["h1b"], "H-1B holders returning to India"),
             (P["itin"], "ITIN for non-residents"),
             (P["abate"], "IRS penalty abatement")],
    cta_h="Received an IRS identity letter?", cta_b=C,
    keywords="irs letter 5071c, irs 5071c verify identity, irs identity verification letter, cp5071 notice, irs letter 4883c, irs letter 5747c, irs letter 5447c, verify identity irs from outside us, irs 5071c nri, irs identity verification h1b returnee india",
    desc="IRS Letter 5071C and other identity verification letters (CP5071, 4883C, 5747C, 5447C) for NRIs and H-1B returnees (2026): what they mean, which route to use (online, phone, in person), what to keep ready, and what to do if you did not file.",
    howto={"name": "How to respond to IRS Letter 5071C from India", "description": "Identify, gather, verify, follow up.", "steps": [
        {"name": "Identify", "text": "Check the letter number and tax year printed on the notice."},
        {"name": "Gather", "text": "Keep the letter, that year's return, the prior-year return and supporting documents ready."},
        {"name": "Verify", "text": "Use the IRS online verification service or the phone number on the letter, as the letter directs."},
        {"name": "Follow up", "text": "Allow several weeks for processing, then check refund status through IRS tools."}]})]

for p in PAGES:
    html = page(slug=p["slug"], title=p["title"], description=p["desc"], keywords=p["keywords"], hero_kicker=p["kicker"],
                hero_title_html=f'{p["title"]}, <em>{p["em"]}</em>', hero_lead=p["lead"], sections=p["sections"], faqs=p["faqs"],
                related=[(h, "Related", t) for h, t in p["related"]], cta_headline=p["cta_h"], cta_body=p["cta_b"], howto=p["howto"])
    write_page(p["slug"], html)
print("Batch ZZZV complete")
