# -*- coding: utf-8 -*-
"""Batch NQ (29 Nov 2026): GST 2.0 - the new GST rate structure from 22 September 2025 (56th GST Council): mainly 5% and 18%,
40% for luxury and sin goods, with exemptions; what changed for commonly searched items (small and luxury cars, cement, medicines,
individual health and life insurance, gyms and salons) and for business services already covered on the site (hotels, works
contracts, rent-a-cab, event management); plus practical points for businesses - invoices around the change date, stock, credit
and inverted duty refunds.
Demand: sweep ac300 (29 Nov 2026), all 7 markets: 'gst on cars 2025' variants ('gst slab on cars 2025', 'gst on luxury cars 2025',
'gst limit on cars 2025', 'gst on new cars 2025' - coverage 0.50), 'gst on cement' variants (0.33-0.50), 'gst on medicines reduced',
'gst on medicines before and after', 'gst on medicines from today' (0.33-0.50), 'is there gst on gym memberships' (0.25), 'new gst
on gym services' (0.50). The site had only a one-line mention on the tax rates page. Businesses adjusting prices, invoices and
credit need a clear summary. User steer 26 Nov 2026.
Facts (verified by web search 29 Nov 2026 - PIB document on the 56th GST Council decisions, Business Standard, Business Today,
Tally, Moneylife, Onmanorama and Deccan Herald summaries): from 22 September 2025 small cars (petrol up to 1,200 cc / diesel up to
1,500 cc, within the length limit) moved from 28% to 18%, larger and luxury cars moved to the 40% rate; cement moved from 28% to
18%; most medicines moved from 12% to 5%, with some life-saving medicines at nil; individual health and life insurance moved from
18% to exempt in most sources (one source shows a different figure - flagged); wellness services such as gyms, salons, barbers,
yoga and spas moved from 18% to 5%. Hotel, works contract, rent-a-cab and event management positions come from this session's
verified pages. Car length condition and cess changes not detailed. No prices or fees, no portal menu paths.
advisory_lib.contact() is not used."""
import advisory_lib as A
from advisory_lib import ul, table, call_box, sources
from build_lib import page, write_page

A.UPDATED = "Last updated: 29 November 2026."
SLUG = "gst-2-0-new-gst-rates-22-september-2025-5-18-40-percent-cars-cement-medicines-insurance-gym-what-changed-for-businesses-2026"

C = ("WhatsApp +91 78018 87130 or email info@bharatquantumprospera.com with what you sell (goods or services and their HSN / SAC), "
     "the rates you charged before and after 22 September 2025, whether you have closing stock or contracts spanning the date, "
     "your input tax credit position and any refund claims. Or book a call directly.")
PAGES = [dict(
    slug=SLUG,
    title="GST 2.0 New Rates From 22 September 2025: 5%, 18% and 40% Structure - What Changed for Cars, Cement, Medicines, Insurance, Gyms and Business Services",
    em="fewer slabs, new rates, and transition work for businesses.",
    kicker="/ Businesses repricing goods and services, and anyone checking a post-September 2025 bill &middot; GST rate changes &middot; Updated 2026-11-29",
    lead=("<strong>From 22 September 2025, GST moved to a simpler structure: most goods and services at 5% or 18%, a 40% rate for luxury and sin goods, and some items exempt. "
          "Small cars and cement moved from 28% to 18%, larger and luxury cars to 40%, most medicines from 12% to 5% (some life-saving medicines to nil), gyms and salons from 18% to 5%, and individual health and life insurance to exempt. "
          "For businesses the work is in the transition: invoices, contracts and stock around the change date, and changed input tax credit positions.</strong>"),
    sections=[
        ("/ What changed on 22 September 2025", "Commonly searched items and business services.",
         table(["Item or service", "Before", "From 22 September 2025"], [
             ["Small cars (petrol up to 1,200 cc / diesel up to 1,500 cc, within the size limit)", "28%", "18%"],
             ["Larger and luxury cars", "28% plus cess", "40%"],
             ["Cement", "28%", "18%"],
             ["Most medicines", "12%", "5% (some life-saving medicines nil)"],
             ["Individual health and life insurance", "18%", "Exempt (most sources)"],
             ["Gyms, salons, barbers, yoga, spas", "18%", "5%"],
             ["Hotel rooms up to INR 7,500 per day", "12% with credit", "5% without credit"],
             ["Specified government works contracts", "12%", "18% with credit"],
             ["Rent-a-cab, full-credit option", "12%", "18% (5% option continues)"],
             ["Event management", "18%", "18% (unchanged)"]])
         + ul("<strong>Check the exact entry:</strong> rates depend on the HSN / SAC entry and conditions (for cars, engine size and length); confirm your item against the notification before invoicing.",
              "<strong>Insurance:</strong> most summaries show individual health and life insurance as exempt from 22 September 2025; group and business policies are treated differently - check the specific policy.")),
        ("/ What businesses should do", "Transition, credit and refunds.",
         ul("<strong>Invoices around the date:</strong> the rate depends on the time of supply - when goods were supplied or services completed, the invoice date and the payment date - under the change-in-rate rules.",
            "<strong>Contracts spanning the date:</strong> review long-term contracts, advances and milestone billing; price clauses may need to pass on rate cuts or absorb increases.",
            "<strong>Credit changes:</strong> moving to a rate without credit (such as hotels at 5%) means reversing or not claiming credit for those supplies; moving to a full-credit rate opens credit going forward.",
            "<strong>Inverted duty structure:</strong> where output rates fell below input rates, accumulated credit may be refundable under the inverted duty refund rules for goods.",
            "<strong>Pricing and anti-profiteering:</strong> pass rate cuts through to prices and keep records of how prices were revised.",
            "<strong>Systems:</strong> update rate masters, e-invoicing and billing software, and train staff on the new codes and rates.")
         + call_box("GST 2.0 transition support", ["Rate mapping by HSN / SAC",
                                                    "Invoices and contracts across 22 September 2025",
                                                    "Credit reversals and new credit",
                                                    "Inverted duty refunds",
                                                    "Notices on rate disputes"],
                    "What you sell, rates before and after, stock and contracts, credit position, refunds.")
         + sources("56th GST Council recommendations and rate notifications effective 22 September 2025; PIB document on the GST Council decisions; Business Standard, Business Today, Tally and Moneylife summaries; site pages on GST for hotels and restaurants, works contracts, rent-a-cab, event management and inverted duty refunds.")),
    ],
    faqs=[("What are the new GST rates from 22 September 2025?", "Most goods and services are taxed at 5% or 18%, with a 40% rate for luxury and sin goods and some items exempt. The earlier 12% and 28% slabs were largely merged into these rates."),
          ("What is the GST on cars after 22 September 2025?", "Small cars - petrol up to 1,200 cc and diesel up to 1,500 cc within the size limit - moved from 28% to 18%. Larger and luxury cars moved to the 40% rate."),
          ("Has GST on cement been reduced?", "Yes. Cement moved from 28% to 18% from 22 September 2025."),
          ("Has GST on medicines been reduced?", "Yes. Most medicines moved from 12% to 5% from 22 September 2025, and some life-saving medicines are now at nil."),
          ("Is there GST on gym memberships now?", "Yes, but lower: wellness services such as gyms, salons, barbers, yoga and spas moved from 18% to 5% from 22 September 2025."),
          ("What should I send to start?", "WhatsApp +91 78018 87130 or email info@bharatquantumprospera.com with what you sell and its HSN / SAC, rates before and after the change, stock and contracts across the date, your credit position and any refunds. Or book a call directly.")],
    related=[("gst-on-hotel-rooms-and-restaurants-india-7500-tariff-5-percent-18-percent-specified-premises-itc-gst-2-0-22-september-2025.html", "GST on hotel rooms and restaurants"),
             ("gst-on-works-contract-services-india-18-percent-government-works-12-to-18-22-september-2025-itc-section-17-5-construction-2026.html", "GST on works contracts"),
             ("gst-on-rent-a-cab-renting-motor-vehicle-india-5-percent-18-percent-rcm-body-corporate-itc-section-17-5-22-september-2025.html", "GST on rent a cab"),
             ("gst-inverted-duty-structure-refund-rule-89-5-formula-inputs-only-2-years-rfd-01-90-percent-provisional-2026.html", "Inverted duty structure refund")],
    cta_h="Repricing or re-invoicing after the GST rate changes?", cta_b=C,
    keywords="gst 2.0, new gst rates 22 september 2025, gst on cars 2025, gst slab on cars 2025, gst on luxury cars 2025, gst on cement, gst on medicines reduced, gst on medicines before and after, gst on gym memberships, new gst on gym services, gst 5 18 40 percent, gst rate changes businesses",
    desc="GST 2.0 from 22 September 2025: 5% / 18% / 40% structure; small cars and cement 28% to 18%, luxury cars 40%, most medicines 12% to 5%, gyms and salons 18% to 5%, individual insurance exempt; hotels, works contracts and cabs; transition steps for invoices, credit and refunds.",
    howto={"name": "How a business should handle the GST 2.0 rate change", "description": "Map, transition, credit, systems.", "steps": [
        {"name": "Map rates", "text": "Match each HSN / SAC to its new rate and conditions."},
        {"name": "Handle the transition", "text": "Apply change-in-rate rules to supplies, invoices and payments around 22 September 2025."},
        {"name": "Fix credit", "text": "Reverse or newly claim credit where the rate structure changed; check inverted duty refunds."},
        {"name": "Update systems and prices", "text": "Billing software, e-invoicing masters and price lists, with records of price changes."}]})]

for p in PAGES:
    html = page(slug=p["slug"], title=p["title"], description=p["desc"], keywords=p["keywords"], hero_kicker=p["kicker"],
                hero_title_html=f'{p["title"]}, <em>{p["em"]}</em>', hero_lead=p["lead"], sections=p["sections"], faqs=p["faqs"],
                related=[(h, "Related", t) for h, t in p["related"]], cta_headline=p["cta_h"], cta_body=p["cta_b"], howto=p["howto"])
    write_page(p["slug"], html)
print("Batch NQ complete")
