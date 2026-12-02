# -*- coding: utf-8 -*-
"""Batch XC (2 Dec 2026): GST TDS registration (FORM GST REG-07) for buyers of scrap and notified waste from 1 November 2026. Verified from
2+ sources: GSTN advisory dated 1 November 2026 on TDS registration for dealers in scrap and other notified goods (taxguru; a2ztaxcorp;
taxo.online; corplawupdates; Jurishour) - advisory number reported as 684 by one source - not stated; categories - used cooking oil,
plastic scrap, tyre scrap and electrical and electronic waste, in addition to metal scrap of Chapters 72 to 81 (taxtmi; corplawupdates;
taxguru); legal basis Notification 07/2026-Central Tax dated 27 October 2026 under section 51(1)(d), effective 1 November 2026 (taxtmi;
corplawupdates; site scrap page sources); apply in FORM GST REG-07, select Others under constitution of business and type the dealer
category (taxguru; startup-movers; corplawupdates) - stated as the advisory's instruction; TDS registration is separate from the normal
GSTIN (startup-movers; corplawupdates); metal scrap precedent - October 2024 advisory (taxguru; MahaGST advisory 283 / 300). Deductors file
GSTR-7 (CGST Act section 39(3)) - due date not restated; rate reported at 2% (site scrap page sources) - stated as reported. No fees."""
import advisory_lib as A
from advisory_lib import ul, table, call_box, sources
from build_lib import page, write_page

A.UPDATED = "Last updated: 2 December 2026."
SLUG = "gst-tds-registration-for-scrap-buyers-reg-07-from-1-november-2026-used-cooking-oil-plastic-tyre-e-waste-metal-scrap-gstn-advisory-gstr-7-separate-registration"

P = {
    "nov": "gst-on-scrap-and-e-waste-from-1-november-2026-reverse-charge-plastic-waste-tyre-waste-used-cooking-oil-gst-tds-buyers-scrap-dealer-registration.html",
    "metal": "gst-on-scrap-sale-india-metal-scrap-18-percent-rcm-unregistered-10-october-2024-2-percent-tds-fixed-assets-section-18-6-tcs-2026.html",
    "steel": "gst-on-steel-india-18-percent-tmt-bars-pipes-sheets-structural-steel-itc-construction-section-17-5-scrap-rcm-traders-2026.html",
    "returns": "gst-return-filing-2026-due-dates-gstr-1-gstr-3b-qrmp-cmp-08-gstr-9-process-late-fee.html",
}
def L(k, t):
    return f'<a href="{P[k]}">{t}</a>'

C = ("WhatsApp +91 78018 87130 or email info@bharatquantumprospera.com with your GSTIN, the scrap or waste categories you buy, "
     "and whether you already hold a GST TDS registration. Or book a call directly.")
PAGES = [dict(
    slug=SLUG,
    title="GST TDS Registration for Scrap Buyers (REG-07) From 1 November 2026: Used Cooking Oil, Plastic, Tyre, E-Waste and Metal Scrap - GSTN Advisory Explained",
    em="your normal GSTIN does not cover GST TDS - a separate registration is needed.",
    kicker="/ Recyclers, scrap processors, refiners, e-waste handlers &middot; GST TDS &middot; Updated 2026-12-02",
    lead=("<strong>Notification 07/2026-Central Tax, issued under section 51(1)(d), makes registered buyers of used cooking oil, plastic scrap, tyre scrap and electrical and electronic waste deduct GST TDS on purchases from registered sellers from 1 November 2026 - in addition to metal scrap of Chapters 72 to 81, which has been covered since October 2024. "
          "A GSTN advisory of 1 November 2026 explains how to register: a separate GST TDS registration in FORM GST REG-07, choosing Others as the constitution of business and typing the dealer category, such as used cooking oil dealer. "
          "Your normal GSTIN does not cover TDS, and deductors then file GSTR-7 for the tax deducted.</strong>"),
    sections=[
        ("/ The advisory at a glance", "Who registers and how.",
         table(["Point", "Position"], [
             ["Legal basis", "Notification 07/2026-Central Tax, 27 October 2026, under section 51(1)(d)"],
             ["Effective", "1 November 2026"],
             ["New categories", "Used cooking oil, plastic scrap, tyre scrap, electrical and electronic waste"],
             ["Already covered", "Metal scrap of Chapters 72 to 81 (since October 2024)"],
             ["Form", "FORM GST REG-07 - a separate GST TDS registration"],
             ["Constitution", "Select Others and type the dealer category, per the advisory"],
             ["Return", "GSTR-7 for tax deducted"],
             ["Rate", "Reported at 2%"]])
         + ul("<strong>Reverse charge and TDS together:</strong> see " + L("nov", "GST on scrap and e-waste from 1 November 2026") + ".",
              "<strong>Metal scrap rules:</strong> see " + L("metal", "GST on scrap sale") + ".",
              "<strong>Steel and scrap traders:</strong> see " + L("steel", "GST on steel and scrap") + ".")),
        ("/ What scrap buyers should do", "Practical points.",
         ul("<strong>Check your categories:</strong> list which purchases fall in the notified scrap and waste categories.",
            "<strong>Register promptly:</strong> apply for GST TDS registration in REG-07 if you do not already hold one.",
            "<strong>Existing metal scrap deductors:</strong> check whether your existing TDS registration and category description need updating.",
            "<strong>Deduct and deposit:</strong> deduct on payments to registered sellers in the notified categories and deposit it.",
            "<strong>File GSTR-7:</strong> file the TDS return so sellers can claim the credit - see " + L("returns", "GST return due dates") + ".",
            "<strong>Sellers:</strong> check the TDS credit flowing to your cash ledger and reconcile with buyers.")
         + call_box("GST TDS for scrap buyers", ["REG-07 registration",
                                                "Category and deduction review",
                                                "GSTR-7 filing",
                                                "Seller credit reconciliation",
                                                "Notice replies"],
                    "GSTIN, categories, current registrations.")
         + sources("Notification 07/2026-Central Tax dated 27 October 2026; CGST Act sections 39(3) and 51; GSTN advisory dated 1 November 2026 on TDS registration for dealers in scrap and other notified goods; TaxGuru, a2ztaxcorp, taxo.online, CorpLawUpdates, TaxTMI, Jurishour.")),
    ],
    faqs=[("Do scrap buyers need GST TDS registration from 1 November 2026?", "Registered buyers of used cooking oil, plastic scrap, tyre scrap and e-waste - in addition to metal scrap - are notified for GST TDS and need a TDS registration."),
          ("Which form is used for GST TDS registration?", "FORM GST REG-07."),
          ("What constitution of business should scrap dealers choose?", "The GSTN advisory asks applicants to select Others and type their dealer category."),
          ("Does my normal GSTIN cover GST TDS?", "No. GST TDS needs a separate registration."),
          ("Which return do deductors file?", "GSTR-7 for the tax deducted."),
          ("What should I send to start?", "WhatsApp +91 78018 87130 or email info@bharatquantumprospera.com with your GSTIN and scrap categories. Or book a call directly.")],
    related=[(P["nov"], "GST on scrap and e-waste from November 2026"),
             (P["metal"], "GST on scrap sale"),
             (P["steel"], "GST on steel and scrap"),
             (P["returns"], "GST return due dates")],
    cta_h="Buying scrap and need GST TDS registration?", cta_b=C,
    keywords="gst tds registration scrap dealers, reg-07 scrap buyer, gstn advisory tds scrap november 2026, used cooking oil gst tds, plastic scrap gst tds registration, e-waste gst tds, tyre scrap tds gst, notification 07/2026 central tax, gstr-7 scrap buyer, metal scrap tds registration",
    desc="GST TDS registration for scrap buyers from 1 November 2026: Notification 07/2026-Central Tax adds used cooking oil, plastic, tyre and e-waste to metal scrap; GSTN advisory of 1 November 2026 - separate REG-07 registration, constitution Others with dealer category, GSTR-7 return.",
    howto={"name": "How scrap buyers register for GST TDS", "description": "Check, apply, deduct, file.", "steps": [
        {"name": "Check", "text": "Confirm which purchases fall in notified categories."},
        {"name": "Apply", "text": "Apply for GST TDS registration in REG-07."},
        {"name": "Deduct", "text": "Deduct on payments to registered sellers."},
        {"name": "File", "text": "File GSTR-7 for the tax deducted."}]})]

for p in PAGES:
    html = page(slug=p["slug"], title=p["title"], description=p["desc"], keywords=p["keywords"], hero_kicker=p["kicker"],
                hero_title_html=f'{p["title"]}, <em>{p["em"]}</em>', hero_lead=p["lead"], sections=p["sections"], faqs=p["faqs"],
                related=[(h, "Related", t) for h, t in p["related"]], cta_headline=p["cta_h"], cta_body=p["cta_b"], howto=p["howto"])
    write_page(p["slug"], html)
print("Batch XC complete")
