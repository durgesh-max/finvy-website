# -*- coding: utf-8 -*-
"""Batch VQ (1 Dec 2026): Printing press and flex printing shop owners - GST and income tax. Verified: printing job work on goods of Chapters
48 / 49 at 5% only where the printed product itself is at 5% or nil (e.g. books), otherwise 18% (TaxGuru on Notification 11/2017;
CAclubindia on offset printing after 22 September 2025; PrintWeek); customer-supplied paper - job work, default 18% (PrintWeek; Gujarat AAR
GUJ/GAAR/R/2026/29 on kraft / duplex paper at 18% - Patron Accounting; StudyCafe); flex banners, posters, brochures, visiting and wedding
cards as goods 18% per most sources (taxclue; busy.in; Tally) - one source suggests 12% for some paper items - attributed; printed books
supplied as goods nil (taxclue; site notebooks GST page shows exercise books nil); book printing for a publisher with publisher content 5%
(Tax Garden). Composition and 44AD per site pages. No fees, no prices."""
import advisory_lib as A
from advisory_lib import ul, table, call_box, sources
from build_lib import page, write_page

A.UPDATED = "Last updated: 1 December 2026."
SLUG = "printing-press-and-flex-printing-shop-tax-india-2026-gst-on-printing-job-work-5-or-18-percent-flex-banners-visiting-cards-18-books-nil-44ad"

P = {
    "paper": "gst-on-paper-notebooks-paper-packaging-india-22-september-2025-exercise-books-nil-cartons-boxes-5-percent-writing-paper-18-percent-2026.html",
    "job": "gst-job-work-section-143-itc-04-due-date-1-year-3-year-return-deemed-supply-challan-2026.html",
    "gst20": "gst-2-0-new-gst-rates-22-september-2025-5-18-40-percent-cars-cement-medicines-insurance-gym-what-changed-for-businesses-2026.html",
    "comp": "gst-composition-scheme-turnover-limit-1-5-crore-rates-service-providers-6-percent-rules-2026.html",
    "shop": "income-tax-for-shop-owners-small-traders-india-section-44ad-8-percent-6-percent-digital-3-crore-limit-itr-4-upi-notice-gst-2026.html",
    "gsthub": "gst-hub-small-business-india-2026-registration-composition-1-5-crore-rates-returns-gstr-1-3b-itc-17-5-e-invoice-cancellation-notices.html",
    "biz": "business-owner-professional-tax-hub-india-2026-presumptive-44ad-44ada-44ae-books-44aa-tax-audit-form-26-doctors-lawyers-shop-owners.html",
}
def L(k, t):
    return f'<a href="{P[k]}">{t}</a>'

C = ("WhatsApp +91 78018 87130 or email info@bharatquantumprospera.com with your main jobs (books, packaging, flex, cards, brochures), "
     "who supplies the paper, yearly sales, purchase bills, bank statements and any notice received. Or book a call directly.")
PAGES = [dict(
    slug=SLUG,
    title="Printing Press and Flex Printing Shop Tax in India 2026: GST on Printing Job Work at 5% or 18%, Flex Banners and Visiting Cards at 18%, Books Nil, and Presumptive Income Tax",
    em="the GST rate follows what you print - and who supplies the paper.",
    kicker="/ Printing presses, offset printers, flex and digital printing shops &middot; GST and income tax &middot; Updated 2026-12-01",
    lead=("<strong>GST on printing in India depends on the product and on who supplies the paper. Printing job work on paper goods is taxed at 5% only where the printed product itself attracts 5% or nil, such as books; otherwise job work - including printing on paper supplied by the customer - is generally 18%, as a 2026 Gujarat advance ruling on kraft and duplex paper confirmed. "
          "Flex banners, posters, brochures, visiting cards and wedding cards supplied as goods are generally 18%, while printed books are nil. "
          "Income from a printing business can be taxed under presumptive section 44AD (6% of digital and 8% of cash receipts as profit), now under new section numbers in the Income-tax Act, 2025.</strong>"),
    sections=[
        ("/ The rules at a glance", "GST and income tax for printers.",
         table(["Job", "GST position"], [
             ["Book printing for a publisher (publisher content)", "5%"],
             ["Printing job work where the product is 5% or nil", "5%"],
             ["Other printing job work (customer paper)", "Generally 18% - Gujarat AAR 2026 on kraft / duplex paper"],
             ["Flex banners, vinyl, PVC banners", "18% per most sources"],
             ["Posters, brochures, visiting and wedding cards (as goods)", "18% per most sources; one source suggests a lower rate for some paper items"],
             ["Printed books (as goods)", "Nil"],
             ["Income tax", "44AD: 6% digital / 8% cash receipts; limit INR 2 crore, or INR 3 crore if cash is within 5%"]])
         + ul("<strong>Paper and packaging rates:</strong> see " + L("paper", "GST on paper and notebooks") + ".",
              "<strong>Job work rules:</strong> see " + L("job", "GST job work and ITC-04") + ".",
              "<strong>Rate changes:</strong> see " + L("gst20", "GST 2.0 changes") + ".")),
        ("/ What printers should do", "Practical points.",
         ul("<strong>Classify each job:</strong> is it a supply of printed goods or a printing service on someone else's paper?",
            "<strong>Check the product rate:</strong> the 5% job-work rate only applies where the printed product is at 5% or nil.",
            "<strong>Keep job cards:</strong> record who supplied paper and content for each order.",
            "<strong>Composition or regular:</strong> business customers want tax invoices - compare in " + L("comp", "the composition guide") + ".",
            "<strong>Income tax:</strong> presumptive tax avoids full books - see " + L("shop", "presumptive tax") + ".",
            "<strong>Seek a ruling if unsure:</strong> classification disputes are common in printing - take advice before quoting rates.")
         + call_box("printing business tax", ["Job classification and GST rate review",
                                              "GST registration and returns",
                                              "Job work documentation",
                                              "Presumptive income tax return",
                                              "Notice replies"],
                    "Job types, paper supply details, sales, purchase bills, notices.")
         + sources("Notification 11/2017-Central Tax (Rate) (printing job work); GST rate changes effective 22 September 2025; Gujarat AAR GUJ/GAAR/R/2026/29; Income-tax Act, 1961 and Income-tax Act, 2025 (presumptive taxation); TaxGuru, CAclubindia, PrintWeek, Patron Accounting, StudyCafe, taxclue, busy.in, Tally Solutions, Tax Garden.")),
    ],
    faqs=[("What is the GST rate on printing services in 2026?", "It depends: printing job work is 5% only where the printed product is at 5% or nil, otherwise generally 18%."),
          ("What is the GST rate on flex banner printing?", "Generally 18%, per most sources."),
          ("What GST applies when the customer supplies the paper?", "It is printing job work and generally taxed at 18%; a 2026 Gujarat advance ruling applied 18% to printing on kraft and duplex paper."),
          ("Is GST charged on printing books?", "Printed books supplied as goods are nil; book printing for a publisher using the publisher content is 5%."),
          ("Can a printing press use presumptive income tax?", "Yes. Section 44AD can apply within its turnover limits."),
          ("What should I send to start?", "WhatsApp +91 78018 87130 or email info@bharatquantumprospera.com with your job types and sales. Or book a call directly.")],
    related=[(P["paper"], "GST on paper and notebooks"),
             (P["job"], "GST job work"),
             (P["comp"], "GST composition scheme"),
             (P["biz"], "Business owner tax hub")],
    cta_h="Running a printing press or flex shop?", cta_b=C,
    keywords="gst on printing services 2026, printing press gst rate, flex printing gst 18 percent, visiting card printing gst, printing job work gst 5 percent, offset printing gst, book printing gst, printing press income tax, flex shop 44ad, gujarat aar printing kraft paper",
    desc="Printing press and flex shop tax in India 2026: printing job work 5% only where the printed product is 5% or nil, otherwise generally 18% (Gujarat AAR 2026 on kraft / duplex paper); flex banners, posters and visiting cards 18%; printed books nil; presumptive 44AD.",
    howto={"name": "How a printing business can get GST right", "description": "Classify, check, record, file.", "steps": [
        {"name": "Classify", "text": "Decide whether each job is printed goods or printing service."},
        {"name": "Check", "text": "Apply 5% only where the printed product is 5% or nil."},
        {"name": "Record", "text": "Keep job cards showing who supplied paper and content."},
        {"name": "File", "text": "File GST returns and the income tax return."}]})]

for p in PAGES:
    html = page(slug=p["slug"], title=p["title"], description=p["desc"], keywords=p["keywords"], hero_kicker=p["kicker"],
                hero_title_html=f'{p["title"]}, <em>{p["em"]}</em>', hero_lead=p["lead"], sections=p["sections"], faqs=p["faqs"],
                related=[(h, "Related", t) for h, t in p["related"]], cta_headline=p["cta_h"], cta_body=p["cta_b"], howto=p["howto"])
    write_page(p["slug"], html)
print("Batch VQ complete")
