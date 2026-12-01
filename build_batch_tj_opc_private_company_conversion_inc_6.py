# -*- coding: utf-8 -*-
"""Batch TJ (1 Dec 2026): Converting an OPC into a private company and a private company into an OPC. Verified from 2+ sources: Companies
(Incorporation) Second Amendment Rules, 2021, effective 1 April 2021 (PIB release; SCC Online; Mondaq / AMS Shardul; taxguru; IndiaFilings),
omitted the two-year wait before an OPC can convert voluntarily and the paid-up capital / turnover limits for OPC conversion, and omitted the
paid-up capital and turnover limits in rule 7 for converting a private company into an OPC; same amendment let NRIs form OPCs. Conversion is
filed in e-form INC-6 under sections 18, 4 and 5 and rules 6 and 7 (MCA INC-6 instruction kit; ClearTax). Private company to OPC by special
resolution (taxguru / ICAI branch rule text). Rule 7 substituted again in January 2023 - attributed. Statute: a private company needs at least
two members (section 3) and two directors (section 149). No fees; no timelines claimed."""
import advisory_lib as A
from advisory_lib import ul, table, call_box, sources
from build_lib import page, write_page

A.UPDATED = "Last updated: 1 December 2026."
SLUG = "opc-to-private-limited-company-conversion-india-inc-6-rule-6-private-company-to-opc-rule-7-2021-amendment-no-two-year-wait-2026"

P = {
    "opc": "opc-registration-india-2026-one-person-company-process-documents-nri-nominee-compliance.html",
    "cap": "increase-authorised-share-capital-sh-7-section-61-64-ordinary-resolution-30-days-before-fundraise-2026.html",
    "pp": "private-placement-shares-section-42-pas-4-pas-3-60-days-allotment-200-persons-startup-fundraise-2026.html",
    "nri": "can-nri-start-business-in-india-sole-proprietorship-partnership-opc-llp-company-2026.html",
    "llp": "convert-private-limited-company-to-llp-india-rules-form-18-section-47-xiiib-tax-free-conditions-60-lakh-5-crore-2026.html",
}
def L(k, t):
    return f'<a href="{P[k]}">{t}</a>'

C = ("WhatsApp +91 78018 87130 or email info@bharatquantumprospera.com with the company name or CIN, current members and directors, "
     "who will join or exit, and the reason for converting. Or book a call directly.")
PAGES = [dict(
    slug=SLUG,
    title="OPC to Private Limited Company Conversion (and Back) in India: Form INC-6, Rules 6 and 7, and the 2021 Changes - No Two-Year Wait, No Capital or Turnover Limit",
    em="bring in a co-founder or investor without waiting two years - and go back to one person if you need to.",
    kicker="/ OPC owners, founders, NRIs and small private companies &middot; Company conversion &middot; Updated 2026-12-01",
    lead=("<strong>Since 1 April 2021, a One Person Company can convert into a private or public company at any time - the old two-year wait and the paid-up capital and turnover limits were removed by the Companies (Incorporation) Second Amendment Rules, 2021. "
          "A private company can also convert into an OPC without the old capital and turnover limits. Both conversions are filed in e-form INC-6 under section 18 and rules 6 and 7, and a private company must then meet the minimum of two members and two directors.</strong>"),
    sections=[
        ("/ Conversion at a glance", "Both directions.",
         table(["Point", "OPC to private company", "Private company to OPC"], [
             ["Rule", "Rule 6", "Rule 7"],
             ["Waiting period", "None since 1 April 2021", "Not applicable"],
             ["Capital / turnover limit", "Removed in 2021", "Removed in 2021"],
             ["Resolution", "Alter memorandum and articles under section 18", "Special resolution"],
             ["Form", "INC-6", "INC-6"],
             ["After conversion", "At least two members and two directors", "One member, with a nominee"]])
         + ul("<strong>Rule 7 wording:</strong> rule 7 was substituted again in January 2023 - check the current text before filing.",
              "<strong>NRIs:</strong> the same 2021 amendment allowed NRIs to form OPCs - see " + L("nri", "business options for NRIs") + ".",
              "<strong>Starting fresh?</strong> See " + L("opc", "OPC registration") + ".")),
        ("/ Doing it right", "Steps and side effects.",
         ul("<strong>New member and director:</strong> add the second shareholder and director for a private company.",
            "<strong>Share capital:</strong> raise authorised capital if new shares are issued - see " + L("cap", "SH-7") + ".",
            "<strong>Investors:</strong> fresh shares to outsiders follow the allotment rules - see " + L("pp", "private placement") + ".",
            "<strong>Name and documents:</strong> update the name suffix, memorandum, articles, letterheads and bank records.",
            "<strong>Registrations:</strong> update PAN, GST, bank and licence records after the new certificate issues.",
            "<strong>Other routes:</strong> converting into an LLP is a different process - see " + L("llp", "company to LLP") + ".")
         + call_box("an OPC or private company conversion", ["Eligibility and route review",
                                                              "Resolutions and MOA / AOA changes",
                                                              "INC-6 filing",
                                                              "Shareholding and director changes",
                                                              "Post-conversion updates"],
                    "CIN, members, directors, incoming partners, reason.")
         + sources("Companies Act, 2013 sections 3, 18 and 149; Companies (Incorporation) Rules, 2014 rules 6 and 7 as amended in 2021 and 2023; PIB release on the 2021 amendment; MCA INC-6 instruction kit; SCC Online, Mondaq, taxguru, IndiaFilings, ClearTax.")),
    ],
    faqs=[("Can an OPC convert into a private company before two years?", "Yes. The two-year wait was removed from 1 April 2021."),
          ("Is there a capital or turnover limit for OPC conversion?", "No. The paid-up capital and turnover limits were removed in 2021."),
          ("Which form is used for OPC conversion?", "E-form INC-6, under section 18 and rules 6 and 7."),
          ("Can a private company become an OPC?", "Yes, by special resolution and an INC-6 filing; the old capital and turnover limits no longer apply."),
          ("How many members and directors does a private company need?", "At least two members and two directors."),
          ("What should I send to start?", "WhatsApp +91 78018 87130 or email info@bharatquantumprospera.com with the CIN, members and directors. Or book a call directly.")],
    related=[(P["opc"], "OPC registration"),
             (P["cap"], "Increase authorised capital - SH-7"),
             (P["pp"], "Private placement of shares"),
             (P["llp"], "Convert a company to an LLP")],
    cta_h="Ready to convert your company?", cta_b=C,
    keywords="opc to private limited conversion, convert opc to pvt ltd, inc-6 form, rule 6 companies incorporation rules, private company to opc, rule 7 opc conversion, opc conversion two years removed, opc conversion 2026, one person company conversion, opc add second director",
    desc="OPC to private limited company conversion and back: since 1 April 2021 no two-year wait and no capital or turnover limit; e-form INC-6 under section 18 and rules 6 and 7; private company to OPC by special resolution; minimum two members and two directors.",
    howto={"name": "How to convert an OPC into a private limited company", "description": "Add, resolve, file, update.", "steps": [
        {"name": "Add people", "text": "Bring in a second member and director."},
        {"name": "Resolve", "text": "Alter the memorandum and articles under section 18."},
        {"name": "File INC-6", "text": "With the required attachments."},
        {"name": "Update records", "text": "Name, PAN, GST, bank and licences."}]})]

for p in PAGES:
    html = page(slug=p["slug"], title=p["title"], description=p["desc"], keywords=p["keywords"], hero_kicker=p["kicker"],
                hero_title_html=f'{p["title"]}, <em>{p["em"]}</em>', hero_lead=p["lead"], sections=p["sections"], faqs=p["faqs"],
                related=[(h, "Related", t) for h, t in p["related"]], cta_headline=p["cta_h"], cta_body=p["cta_b"], howto=p["howto"])
    write_page(p["slug"], html)
print("Batch TJ complete")
