# -*- coding: utf-8 -*-
"""Batch OT (30 Nov 2026): GST on paper, notebooks and paper packaging in India after 22 September 2025 - exercise books, graph
books and laboratory notebooks moved from 12% to nil; paper used for exercise books to nil; uncoated writing and printing paper
moved up to 18%; most other papers aligned to 18% unless specifically moved; cartons, boxes and cases of paper or paperboard
(corrugated or not) 12% -> 5%; paper sacks and biodegradable bags 18% -> 5%; playing cards and paper board games 12% -> 5%;
credit reversal on stock used for nil-rated notebooks; inverted duty for packaging makers buying paper at 18%; printing services
classification; paper scrap.
Demand: sweep ac305 (29 Nov 2026), all 7 markets: 'gst on paper box', 'gst on paper bags', 'gst on paper printing', 'gst on paper
rim' (coverage 0.33). No paper or packaging GST page on the site. Paper traders, notebook makers, packaging and carton makers and
printers need advice. User steer 26 Nov 2026.
Facts (verified by web search 30 Nov 2026 - TaxGuru on GST 2.0 effects on paper, packaging and printing (citing Notifications
9/2025 and 10/2025-CT(R)), Free Press Journal and Greater Kashmir on stationery, PrintWeek, CAclubindia on offset printing and
packaging, Zoho rate table, West Bengal CT presentation on the 56th GST Council): exercise books nil (12% earlier); paper for
exercise books nil; writing / printing paper to 18%; cartons / boxes 12% -> 5%; paper sacks and biodegradable bags 18% -> 5%;
playing cards / board games 12% -> 5%; credit reversal on opening stock for nil-rated use. A 5paisa table showing exercise books at
5% is treated as outdated. Paper cups / plates and plastic articles NOT covered (not verified). Printing services rate stated as
'check the entry'. No prices or fees, no portal menu paths. advisory_lib.contact() is not used."""
import advisory_lib as A
from advisory_lib import ul, table, call_box, sources
from build_lib import page, write_page

A.UPDATED = "Last updated: 30 November 2026."
SLUG = "gst-on-paper-notebooks-paper-packaging-india-22-september-2025-exercise-books-nil-cartons-boxes-5-percent-writing-paper-18-percent-2026"

C = ("WhatsApp +91 78018 87130 or email info@bharatquantumprospera.com with whether you make or trade paper, notebooks, "
     "cartons, boxes or bags, or run a printing business, the products and HSN codes, your main inputs, stock and credit "
     "position around 22 September 2025, and your GST registration. Or book a call directly.")
PAGES = [dict(
    slug=SLUG,
    title="GST on Paper, Notebooks and Paper Packaging in India (2026): Exercise Books at Nil, Cartons and Boxes at 5%, Writing Paper at 18%, Paper Bags and Credit Reversal",
    em="notebooks went to nil, boxes to 5% - but writing paper went up.",
    kicker="/ Paper traders, notebook makers, carton and packaging makers and printers &middot; GST on paper &middot; Updated 2026-11-30",
    lead=("<strong>From 22 September 2025, exercise books, graph books and laboratory notebooks moved from 12% to nil GST, and paper used for exercise books is also nil. "
          "Cartons, boxes and cases of paper or paperboard - corrugated or not - moved from 12% to 5%, and paper sacks and biodegradable bags from 18% to 5%. "
          "Uncoated writing and printing paper moved up to 18%, and most other papers are aligned to 18% unless specifically moved, so classification and credit reversal need care.</strong>"),
    sections=[
        ("/ Rates after 22 September 2025", "Paper and paper products.",
         table(["Product", "GST position"], [
             ["Exercise books, graph books, laboratory notebooks", "Nil (earlier 12%)"],
             ["Paper used for exercise books", "Nil"],
             ["Uncoated writing and printing paper (other uses)", "18%"],
             ["Other papers (coated, labels, envelopes and similar)", "Generally 18% unless specifically moved"],
             ["Cartons, boxes, cases of paper or paperboard (corrugated or not)", "5% (earlier 12%)"],
             ["Paper sacks and biodegradable bags", "5% (earlier 18%)"],
             ["Playing cards and paper board games", "5% (earlier 12%)"]])
         + ul("<strong>Use-based rate for paper:</strong> the nil rate for paper depends on it being used for exercise books, so suppliers need clear end-use documentation.",
              "<strong>Not covered here:</strong> paper cups and plates and plastic articles follow their own entries - check them separately.")),
        ("/ Credit, transition and practical points", "For makers, traders and printers.",
         ul("<strong>Credit reversal:</strong> manufacturers and traders of paper and notebooks moving to nil must reverse credit on inputs and stock attributable to nil-rated supplies, including stock held on 22 September 2025.",
            "<strong>Packaging makers:</strong> cartons and boxes now at 5% while paper inputs may be at 18% - credit can accumulate; refund under the inverted duty rules may be available for inputs, subject to conditions.",
            "<strong>Printers:</strong> printing services and printed products have their own entries, and job work printing on customer-supplied material is classified differently from supply of printed goods - check the entry before billing.",
            "<strong>Traders:</strong> update item-level rates, keep separate stock records for nil, 5% and 18% items, and reconcile with suppliers' invoices.",
            "<strong>Paper scrap:</strong> waste and scrap paper sales follow their own rate and reverse charge rules - see our scrap page.",
            "<strong>Exports:</strong> paper and packaging exports under LUT stay zero-rated, with refund of unutilised credit.")
         + call_box("GST for paper and packaging", ["Product-wise rate mapping",
                                                    "Credit reversal for nil-rated notebooks",
                                                    "Inverted duty refunds for packaging",
                                                    "Printing service classification",
                                                    "Stock transition records"],
                    "Role, products and HSN, inputs, stock and credit position, registration.")
         + sources("Notifications 9/2025 and 10/2025-Central Tax (Rate) effective 22 September 2025; outcome of the 56th GST Council meeting; TaxGuru, CAclubindia, PrintWeek, Free Press Journal and Zoho notes; site GST 2.0 rates, scrap GST and inverted duty refund pages.")),
    ],
    faqs=[("What is the GST on notebooks and exercise books?", "Exercise books, graph books and laboratory notebooks moved from 12% to nil GST from 22 September 2025."),
          ("What is the GST on paper boxes and cartons?", "Cartons, boxes and cases of paper or paperboard, corrugated or not, moved from 12% to 5% from 22 September 2025."),
          ("What is the GST on paper bags?", "Paper sacks and biodegradable bags moved from 18% to 5% from 22 September 2025."),
          ("What is the GST on writing and printing paper?", "Uncoated writing and printing paper used for purposes other than exercise books moved up to 18%. Paper used for exercise books is nil."),
          ("Do notebook makers need to reverse input tax credit?", "Yes. Credit on inputs and stock attributable to nil-rated supplies, including stock held on 22 September 2025, must be reversed."),
          ("What should I send to start?", "WhatsApp +91 78018 87130 or email info@bharatquantumprospera.com with your role, products and HSN codes, inputs, stock and credit position, and GST registration. Or book a call directly.")],
    related=[("gst-2-0-new-gst-rates-22-september-2025-5-18-40-percent-cars-cement-medicines-insurance-gym-what-changed-for-businesses-2026.html", "GST 2.0 new rates"),
             ("gst-on-scrap-sale-india-metal-scrap-18-percent-rcm-unregistered-10-october-2024-2-percent-tds-fixed-assets-section-18-6-tcs-2026.html", "GST on scrap sale"),
             ("gst-inverted-duty-structure-refund-rule-89-5-formula-inputs-only-2-years-rfd-01-90-percent-provisional-2026.html", "Inverted duty structure refund"),
             ("gst-on-textiles-garments-india-22-september-2025-mmf-fibre-yarn-5-percent-apparel-2500-per-piece-18-percent-inverted-duty-2026.html", "GST on textiles and garments")],
    cta_h="Making or selling paper, notebooks or packaging?", cta_b=C,
    keywords="gst on paper box, gst on paper bags, gst on paper printing, gst on paper, gst on notebooks nil, gst on exercise books, gst on corrugated boxes 5 percent, gst on cartons, gst on writing paper 18 percent, paper packaging gst 2.0",
    desc="GST on paper, notebooks and paper packaging from 22 September 2025: exercise books nil (earlier 12%); cartons and boxes 5% (earlier 12%); paper bags 5% (earlier 18%); writing and printing paper 18%; credit reversal for nil-rated notebooks; inverted duty refunds for packaging.",
    howto={"name": "How to apply GST on paper products", "description": "Classify, rate, reverse, refund.", "steps": [
        {"name": "Classify each product", "text": "Notebook, paper by end use, carton or box, bag, or other paper."},
        {"name": "Apply the new rate", "text": "Nil for exercise books, 5% for cartons and paper bags, 18% for most other paper."},
        {"name": "Reverse credit", "text": "Reverse credit attributable to nil-rated supplies, including opening stock."},
        {"name": "Review refunds", "text": "Packaging makers check inverted duty refunds on inputs."}]})]

for p in PAGES:
    html = page(slug=p["slug"], title=p["title"], description=p["desc"], keywords=p["keywords"], hero_kicker=p["kicker"],
                hero_title_html=f'{p["title"]}, <em>{p["em"]}</em>', hero_lead=p["lead"], sections=p["sections"], faqs=p["faqs"],
                related=[(h, "Related", t) for h, t in p["related"]], cta_headline=p["cta_h"], cta_body=p["cta_b"], howto=p["howto"])
    write_page(p["slug"], html)
print("Batch OT complete")
