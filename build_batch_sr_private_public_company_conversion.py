# -*- coding: utf-8 -*-
"""Batch SR (1 Dec 2026): Conversion of a private company into a public company, and a public company into a private company - Companies
Act, 2013 section 14 (alteration of articles); Companies (Incorporation) Rules, 2014 (rule 41 for public to private, as amended 2021 per
sources). Public to private: special resolution altering MoA / AoA; takes effect only on approval - Central Government power delegated to
Regional Directors by notification dated 18 December 2018 (ca2013.com, TaxGuru, ICAI branch pages); application in Form RD-1 within 60
days of the special resolution (TaxGuru, ca2013); after the order, Form INC-27 with altered MoA / AoA and the order filed with the ROC
within 15 days of receipt (TaxGuru, MCA INC-27 instruction kit; INC-28 also mentioned by one source - not asserted). Older sources refer
to Tribunal approval pre-2018 - noted. Special resolutions filed in Form MGT-14 within 30 days (section 117 - statute). Private to public:
special resolution altering articles to drop private-company restrictions; file INC-27 with altered articles; no Regional Director
approval needed; must meet public company minimums - three directors and seven members (sections 149 and 3 - statute). No fees;
penalties not asserted. Demand: startups preparing for IPO / wider fundraise; family companies; foreign-owned public companies wanting
private status. User steer 26 Nov 2026."""
import advisory_lib as A
from advisory_lib import ul, table, call_box, sources
from build_lib import page, write_page

A.UPDATED = "Last updated: 1 December 2026."
SLUG = "convert-private-company-to-public-and-public-to-private-india-2026-section-14-inc-27-regional-director-rd-1-60-days-special-resolution"

C = ("WhatsApp +91 78018 87130 or email info@bharatquantumprospera.com with your company's current status, shareholding and number of "
     "members and directors, reason for conversion, and current MoA / AoA. Or book a call directly.")
PAGES = [dict(
    slug=SLUG,
    title="Convert a Private Company to Public, or Public to Private, in India (2026): Section 14, Special Resolution, Regional Director (RD-1) and Form INC-27",
    em="one direction needs only your shareholders - the other needs the Regional Director.",
    kicker="/ Startups preparing to scale or list, family companies and foreign-owned companies in India &middot; Company law &middot; Updated 2026-12-01",
    lead=("<strong>Under section 14 of the Companies Act, 2013, a private company becomes public by passing a special resolution to alter its articles and filing Form INC-27 - no outside approval is needed, but it must have at least three directors and seven members. "
          "Going the other way, from public to private, also needs a special resolution, plus approval from the Regional Director: the application goes in Form RD-1 within 60 days of the resolution, and Form INC-27 follows within 15 days of the order. "
          "Special resolutions are filed in Form MGT-14 within 30 days.</strong>"),
    sections=[
        ("/ Two routes", "Conversion at a glance.",
         table(["Step", "Private to public", "Public to private"], [
             ["Resolution", "Special resolution altering the articles", "Special resolution altering MoA and AoA"],
             ["Outside approval", "None", "Regional Director (delegated since December 2018)"],
             ["Application", "-", "Form RD-1 within 60 days of the resolution"],
             ["ROC filing", "Form INC-27 with altered articles", "Form INC-27 within 15 days of the order"],
             ["Resolution filing", "Form MGT-14 within 30 days", "Form MGT-14 within 30 days"],
             ["Minimums", "At least 3 directors and 7 members", "Private company limits apply after conversion"]])
         + ul("<strong>Before 2018:</strong> older guides mention Tribunal approval for public-to-private conversion - the power now sits with Regional Directors.",
              "<strong>Rule changes:</strong> the procedure is in rule 41 of the incorporation rules, amended in 2021 per sources - use the current text.",
              "<strong>Not covered here:</strong> penalty amounts were not stated consistently in the sources reviewed.")),
        ("/ Planning points", "Before you convert.",
         ul("<strong>Why convert to public:</strong> wider fundraising and preparation for a listing - but more governance duties follow.",
            "<strong>Why go private:</strong> fewer compliance burdens once a company no longer needs public status.",
            "<strong>Objections:</strong> for public to private, creditors and members may be heard - plan time for the Regional Director's process.",
            "<strong>Board and members:</strong> line up directors and members to meet the minimums before the filing.",
            "<strong>Downstream effects:</strong> update the name ending, letterheads, bank and tax records after the new certificate.",
            "<strong>Foreign shareholders:</strong> check FEMA reporting if shareholding changes as part of the conversion.")
         + call_box("company conversion", ["Route and eligibility review",
                                           "Resolutions and altered MoA / AoA",
                                           "RD-1 application and hearing support",
                                           "INC-27 and MGT-14 filings",
                                           "Post-conversion updates"],
                    "Current status, members and directors, reason, MoA / AoA.")
         + sources("Companies Act, 2013 sections 3, 14, 117 and 149; Companies (Incorporation) Rules, 2014 rule 41 (as amended); MCA notification delegating powers to Regional Directors (18 December 2018); MCA instruction kits for INC-27 and RD-1; ca2013.com, TaxGuru, CAclubindia, ICAI branch law pages; site company name change and authorised capital pages.")),
    ],
    faqs=[("How does a private company become a public company?", "By a special resolution altering its articles and filing Form INC-27; it must have at least three directors and seven members."),
          ("Does converting public to private need approval?", "Yes. Approval of the Regional Director, applied for in Form RD-1 within 60 days of the special resolution."),
          ("When is Form INC-27 filed for public to private conversion?", "Within 15 days of receiving the Regional Director's order, with the altered MoA and AoA."),
          ("Is MGT-14 needed for conversion?", "Yes. Special resolutions are filed in Form MGT-14 within 30 days."),
          ("Does the Tribunal still approve public to private conversion?", "No. Since December 2018 the power is delegated to Regional Directors."),
          ("What should I send to start?", "WhatsApp +91 78018 87130 or email info@bharatquantumprospera.com with current status, members, directors and MoA / AoA. Or book a call directly.")],
    related=[("change-company-name-india-inc-24-special-resolution-mgt-14-name-reservation-fresh-certificate-2026.html", "Change of company name"),
             ("increase-authorised-share-capital-sh-7-section-61-64-ordinary-resolution-30-days-before-fundraise-2026.html", "Increase authorised share capital"),
             ("small-company-definition-india-2026-paid-up-capital-10-crore-turnover-100-crore-gsr-880e-benefits-cash-flow-board-meetings-mgt-7a-caro.html", "Small company definition 2026"),
             ("company-secretarial-services-india-remote.html", "Company secretarial services")],
    cta_h="Converting your company?", cta_b=C,
    keywords="convert private company to public company, convert public company to private company, section 14 companies act conversion, form inc-27, rd-1 regional director conversion, public to private 60 days, private to public 7 members 3 directors, rule 41 incorporation rules, mgt-14 special resolution conversion, company conversion india 2026",
    desc="Convert a private company to public, or public to private, in India (2026): section 14; special resolution; private to public - INC-27, 3 directors and 7 members; public to private - Regional Director approval via RD-1 within 60 days, INC-27 within 15 days of the order; MGT-14 within 30 days.",
    howto={"name": "How to convert a public company into a private company", "description": "Resolve, apply, receive, file.", "steps": [
        {"name": "Pass special resolution", "text": "Alter MoA and AoA; file MGT-14 within 30 days."},
        {"name": "Apply to the Regional Director", "text": "Form RD-1 within 60 days of the resolution."},
        {"name": "Receive the order", "text": "Respond to any objections or hearing."},
        {"name": "File INC-27", "text": "Within 15 days of the order, with altered MoA and AoA."}]})]

for p in PAGES:
    html = page(slug=p["slug"], title=p["title"], description=p["desc"], keywords=p["keywords"], hero_kicker=p["kicker"],
                hero_title_html=f'{p["title"]}, <em>{p["em"]}</em>', hero_lead=p["lead"], sections=p["sections"], faqs=p["faqs"],
                related=[(h, "Related", t) for h, t in p["related"]], cta_headline=p["cta_h"], cta_body=p["cta_b"], howto=p["howto"])
    write_page(p["slug"], html)
print("Batch SR complete")
