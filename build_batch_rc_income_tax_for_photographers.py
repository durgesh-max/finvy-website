# -*- coding: utf-8 -*-
"""Batch RC (30 Nov 2026): Income tax for photographers, videographers and event managers in India - photography and event management are
not specified professions under old section 44AA(1), so most wedding, event and commercial photographers and event managers cannot use the
50% route under 44ADA (forum and guide consensus); photography related to film production may fall within the notified 'film artist'
category (forum view - confirm); wedding / event photography and event management run as a business is commonly reported under 44AD
(8% / 6% of turnover within limits) or under regular books; caution - the department has scrutinised creators, advertising professionals
and consultants filing under 44AD, so classification should follow the actual nature of work (Business Standard / Business Today 2025);
regular method lets you claim equipment depreciation, travel, assistants, editing software, studio rent; TDS by clients - 194C (work
contract) or 194J (professional / creative services) depending on engagement - nature decides, not the payer's section; match AIS / 26AS;
GST on photography and event services at 18% (site page) with registration above threshold; ITR-4 for presumptive, else ITR-3; advance tax;
from Tax Year 2026-27 these provisions continue under new section numbers of the Income-tax Act, 2025.
Demand: sweep ac332 (30 Nov 2026): 'tax for photographers' (0.50), 'tax for event managers' seeds; site has GST on advertising and
photography but no income tax page for photographers / event managers. Wedding and event businesses need a CA. User steer 26 Nov 2026.
Facts (verified by web search 30 Nov 2026 - CAclubindia forum threads on photographer income and 44ADA, Taxclue guide for photographers,
Taxgarden on income tax for photographers and videographers AY 2026-27, Freefincal and ClearTax on 44ADA eligibility, Income Tax Department
44ADA pages, Business Standard on TDS section not deciding regime, OkCredit on presumptive tax for creative professionals). No prices or
fees; no portal menu paths. advisory_lib.contact() is not used."""
import advisory_lib as A
from advisory_lib import ul, table, call_box, sources
from build_lib import page, write_page

A.UPDATED = "Last updated: 30 November 2026."
SLUG = "income-tax-for-photographers-videographers-event-managers-india-44ad-not-44ada-wedding-photography-tds-194c-194j-gst-18-percent-2026"

C = ("WhatsApp +91 78018 87130 or email info@bharatquantumprospera.com with your yearly bookings and receipts (cash and bank / UPI), "
     "equipment purchases, assistant and travel costs, client TDS in AIS / 26AS, GST returns if registered and last year's ITR. "
     "Or book a call directly.")
PAGES = [dict(
    slug=SLUG,
    title="Income Tax for Photographers, Videographers and Event Managers in India (2026): 44AD vs 44ADA, Wedding Photography, TDS Under 194C / 194J and GST",
    em="creative work, but usually not a 'specified profession'.",
    kicker="/ Wedding and event photographers, videographers, event managers, studios &middot; Income tax &middot; Updated 2026-11-30",
    lead=("<strong>Photography and event management are not specified professions, so most photographers and event managers cannot use the 50% route under section 44ADA. "
          "Wedding and event businesses usually report under 44AD - 8% of cash and 6% of digital turnover within the limits - or keep books to claim equipment and travel costs. "
          "The department has questioned creative professionals' classification, so choose the section by the real nature of your work.</strong>"),
    sections=[
        ("/ How creative businesses are taxed", "Key points.",
         table(["Situation", "Usual treatment"], [
             ["Wedding / event photography business", "Business income - 44AD within limits, or regular books"],
             ["Event management", "Business income - 44AD or regular books"],
             ["44ADA (50%)", "Generally not available - photography is not a specified profession"],
             ["Film-production camera work", "May fall within notified 'film artist' category - confirm"],
             ["TDS by clients", "194C or 194J depending on the engagement"],
             ["GST", "18% on photography and event services once registration is required"],
             ["From Tax Year 2026-27", "Continues under new section numbers of the Income-tax Act, 2025"]])
         + ul("<strong>TDS section is not the answer:</strong> a client deducting under 194J does not make you a professional for 44ADA - the nature of your work decides.",
              "<strong>Regular books can win:</strong> heavy equipment, editing software and assistant costs often make actual profit lower than 8% of turnover rules suggest.")),
        ("/ Practical points", "Bookings to filing.",
         ul("<strong>Record every booking:</strong> advances and balances, cash and UPI - AIS and GST data capture digital receipts.",
            "<strong>Equipment:</strong> cameras, lenses, drones and lighting are depreciated under the regular method.",
            "<strong>Assistants and vendors:</strong> keep payment proof; deduct TDS if you are liable as a payer.",
            "<strong>GST:</strong> register above the threshold; event packages bundling venue, decor and photography need careful invoicing.",
            "<strong>Advance tax:</strong> wedding seasons bunch income - plan instalments; presumptive filers pay by 15 March.",
            "<strong>ITR:</strong> ITR-4 for presumptive income where eligible, otherwise ITR-3.")
         + call_box("Creative business tax help", ["44AD vs regular books decision",
                                                   "ITR-4 / ITR-3 filing",
                                                   "AIS, TDS and GST reconciliation",
                                                   "Equipment depreciation schedules",
                                                   "Event package invoicing and GST"],
                    "Bookings, receipts, equipment, costs, AIS, GST returns, last ITR.")
         + sources("Income-tax Act, 1961 and Income-tax Act, 2025 (specified professions, presumptive taxation); Income Tax Department section 44ADA pages; CAclubindia forum threads on photographers and 44ADA; Taxclue, Taxgarden, Freefincal, ClearTax and OkCredit guides; Business Standard on TDS and tax regime; site GST on advertising and photography, content creator tax and shop owner 44AD pages.")),
    ],
    faqs=[("Can photographers use section 44ADA?", "Generally no. Photography is not a specified profession, so most photographers cannot use the 50% route. Film-production camera work may fall within the notified 'film artist' category - confirm your case."),
          ("How are wedding photographers taxed?", "As business income - under 44AD at 8% of cash and 6% of digital turnover within the limits, or under regular books with actual expenses."),
          ("How is event management income taxed?", "As business income - 44AD within limits or regular books. GST at 18% applies once registration is required."),
          ("Which TDS section applies to photographers?", "194C or 194J depending on the engagement. The section a client uses does not decide your tax method."),
          ("Can I claim camera equipment as an expense?", "Under the regular method, equipment is depreciated over its life. Under 44AD, expenses are deemed covered by the presumptive rate."),
          ("What should I send to start?", "WhatsApp +91 78018 87130 or email info@bharatquantumprospera.com with bookings, receipts, equipment, costs, AIS, GST returns and last ITR. Or book a call directly.")],
    related=[("gst-on-advertising-photography-services-india-18-percent-print-media-space-google-meta-ads-reverse-charge-equalisation-levy-abolished-2026.html", "GST on advertising and photography"),
             ("youtube-instagram-influencer-tax-india-2026.html", "YouTube and Instagram influencer tax"),
             ("income-tax-for-shop-owners-small-traders-india-section-44ad-8-percent-6-percent-digital-3-crore-limit-itr-4-upi-notice-gst-2026.html", "Section 44AD for small businesses"),
             ("income-tax-depreciation-rates-india-block-of-assets-wdv-building-5-10-furniture-10-plant-machinery-15-computer-40-intangible-25-2026.html", "Depreciation rates")],
    cta_h="Running a photography or events business?", cta_b=C,
    keywords="tax for photographers, income tax for photographers india, wedding photographer income tax, videographer tax india, event manager income tax, photography 44ada or 44ad, photographer tds 194c 194j, gst on photography 18 percent, event management gst, itr for photographers",
    desc="Income tax for photographers, videographers and event managers: not specified professions - 44ADA generally unavailable; business income under 44AD (8% / 6%) or regular books; film camera work may be 'film artist'; TDS 194C / 194J by engagement; GST 18%; equipment depreciation; ITR-4 / ITR-3.",
    howto={"name": "How photographers and event managers file income tax", "description": "Record, choose, reconcile, file.", "steps": [
        {"name": "Record bookings", "text": "All advances and balances, cash and digital."},
        {"name": "Choose the method", "text": "44AD within limits or regular books with equipment and costs."},
        {"name": "Reconcile", "text": "Match TDS and receipts in AIS / 26AS and GST returns."},
        {"name": "File and plan", "text": "ITR-4 or ITR-3; plan advance tax around wedding seasons."}]})]

for p in PAGES:
    html = page(slug=p["slug"], title=p["title"], description=p["desc"], keywords=p["keywords"], hero_kicker=p["kicker"],
                hero_title_html=f'{p["title"]}, <em>{p["em"]}</em>', hero_lead=p["lead"], sections=p["sections"], faqs=p["faqs"],
                related=[(h, "Related", t) for h, t in p["related"]], cta_headline=p["cta_h"], cta_body=p["cta_b"], howto=p["howto"])
    write_page(p["slug"], html)
print("Batch RC complete")
