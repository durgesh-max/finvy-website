# -*- coding: utf-8 -*-
"""Batch US (1 Dec 2026): Selling an under-construction flat before possession - capital gains and holding period. Verified from 2+ sources:
holding period is commonly counted from the date of the allotment letter, not possession or registration - Punjab and Haryana HC in Vinod
Kumar Jain (344 ITR 501), Bombay HC in PCIT v Vembu Vaidyanathan (allottee gets title on allotment; instalments are follow-up), ITAT ruling,
CBDT Circular 471 (1986, DDA self-financing scheme treated as construction) extended by Circular 672 (1993) to similar schemes (Income Tax
Department circular page; itatonline; housing.com; Business Standard; ClearTax; taxguru); conflicting view - Bombay HC in CIT v Dr D A Irani
(flat in lieu of tenancy rights; holding from possession) - attributed, different facts; applying DDA-type circulars to private builder
allotments should be confirmed. Long-term for immovable property after 24 months; 12.5% or 20% with indexation for property bought before
23 July 2024 (residents) per site property sale page. Section 54 / 194-IA / GST per site pages. No fees."""
import advisory_lib as A
from advisory_lib import ul, table, call_box, sources
from build_lib import page, write_page

A.UPDATED = "Last updated: 1 December 2026."
SLUG = "sale-of-under-construction-flat-capital-gains-india-2026-holding-period-from-allotment-letter-24-months-ltcg-section-54-before-possession"

P = {
    "prop": "tax-on-property-sale-india-2026-residents-ltcg-12-5-or-20-indexation-calculation-tds-save-tax.html",
    "s54": "section-54-exemption-house-property-capital-gains-conditions-10-crore-limit-cgas-section-82-2026.html",
    "tds": "tds-on-rent-limit-fy-2026-27-section-393-194ib-194i-194ia-property-purchase-1-percent-nri-landlord.html",
    "gst": "gst-on-real-estate-india-under-construction-flat-1-percent-5-percent-affordable-housing-land-deduction-completion-certificate-brokerage-2026.html",
    "dec": "which-section-54-vs-54f-vs-54ec-decision-tree-india.html",
    "cg": "capital-gains-tax-hub-india-2026-ltcg-12-5-percent-stcg-property-section-54-now-82-54ec-now-85-mutual-funds-losses-nri.html",
}
def L(k, t):
    return f'<a href="{P[k]}">{t}</a>'

C = ("WhatsApp +91 78018 87130 or email info@bharatquantumprospera.com with the allotment letter, builder-buyer agreement, payment schedule "
     "and the sale or assignment agreement. Or book a call directly.")
PAGES = [dict(
    slug=SLUG,
    title="Selling an Under-Construction Flat Before Possession (2026): Capital Gains, Holding Period from the Allotment Letter, 24-Month Rule and Section 54",
    em="the clock usually starts on the allotment letter - not the day you get the keys.",
    kicker="/ Flat buyers selling or assigning a booking before possession &middot; Income tax &middot; Updated 2026-12-01",
    lead=("<strong>When you sell a flat - or assign your booking - before possession, you are transferring your rights in the property, and the gain is a capital gain. "
          "Courts have generally counted the holding period from the date of the allotment letter rather than possession or registration, so the property can be long-term after 24 months from allotment. "
          "Long-term gains on property are taxed at 12.5%, or 20% with indexation for property bought before 23 July 2024 by residents, and section 54 can exempt the gain if you reinvest in a house.</strong>"),
    sections=[
        ("/ The position at a glance", "Holding period and tax.",
         table(["Point", "Position (as reported)"], [
             ["What is sold", "Rights in the under-construction flat (a capital asset)"],
             ["Holding period starts", "Generally the allotment letter date (Vinod Kumar Jain, P&amp;H HC; Vembu Vaidyanathan, Bombay HC)"],
             ["CBDT circulars", "Circular 471 (1986) and 672 (1993) treat DDA-type allotments as construction"],
             ["Contrary view", "Holding from possession in a tenancy-rights case (Dr D A Irani, Bombay HC)"],
             ["Long-term after", "24 months"],
             ["Long-term rate", "12.5%, or 20% with indexation for property bought before 23 July 2024 (residents)"],
             ["Exemption", "Section 54 (now section 82) on reinvesting in a residential house"]])
         + ul("<strong>Private builders:</strong> the circulars dealt with DDA-type schemes - confirm how the allotment-date view applies to your agreement.",
              "<strong>Rates and indexation:</strong> see " + L("prop", "tax on property sale") + ".",
              "<strong>Reinvestment options:</strong> see " + L("dec", "section 54 vs 54F vs 54EC") + ".")),
        ("/ Before you sell", "Practical points.",
         ul("<strong>Find the allotment date:</strong> the allotment letter, not the agreement or possession, is usually the key document.",
            "<strong>Cost of acquisition:</strong> add all instalments paid to the builder; the timing of payments may matter for indexation.",
            "<strong>Buyer TDS:</strong> the buyer may need to deduct TDS on the transfer - see " + L("tds", "TDS on property purchase") + ".",
            "<strong>GST already paid:</strong> GST on instalments is part of your cost history - see " + L("gst", "GST on under-construction flats") + ".",
            "<strong>Save tax:</strong> reinvest under " + L("s54", "section 54") + " within the time limits.",
            "<strong>Bigger picture:</strong> see the " + L("cg", "capital gains hub") + ".")
         + call_box("selling an under-construction flat", ["Holding period analysis",
                                                           "Capital gains computation",
                                                           "Section 54 / 54EC planning",
                                                           "Assignment agreement tax review",
                                                           "Return filing"],
                    "Allotment letter, agreement, payment schedule, sale deed.")
         + sources("Income-tax Act, 1961 sections 2(42A), 45 and 54; CBDT Circulars 471 (1986) and 672 (1993); Vinod Kumar Jain (P&amp;H HC, 344 ITR 501); PCIT v Vembu Vaidyanathan (Bombay HC); CIT v Dr D A Irani (Bombay HC); itatonline, housing.com, Business Standard, ClearTax, taxguru.")),
    ],
    faqs=[("Is selling an under-construction flat a capital gain?", "Yes. You transfer your rights in the property, and the gain is a capital gain."),
          ("When does the holding period of an under-construction flat start?", "Courts have generally counted it from the date of the allotment letter, not possession."),
          ("When is an under-construction flat long-term?", "After 24 months from the start of the holding period."),
          ("Can I claim section 54 on selling an under-construction flat?", "Yes, where the conditions are met, by reinvesting in a residential house within the time limits."),
          ("Is there a contrary view on the holding period?", "Yes - in a tenancy-rights case, the Bombay High Court counted from possession; facts matter."),
          ("What should I send to start?", "WhatsApp +91 78018 87130 or email info@bharatquantumprospera.com with the allotment letter and agreements. Or book a call directly.")],
    related=[(P["prop"], "Tax on property sale"),
             (P["s54"], "Section 54 exemption"),
             (P["tds"], "TDS on property purchase"),
             (P["gst"], "GST on under-construction flats")],
    cta_h="Selling your flat before possession?", cta_b=C,
    keywords="sale of under construction flat capital gains, holding period under construction property, allotment letter holding period, selling flat before possession tax, assignment of flat booking tax, under construction property ltcg 24 months, vinod kumar jain allotment date, cbdt circular 471, section 54 under construction flat, capital gains flat booking transfer",
    desc="Selling an under-construction flat before possession: a capital gain on transfer of rights; holding period generally from the allotment letter (Vinod Kumar Jain, Vembu Vaidyanathan; CBDT Circulars 471 / 672); long-term after 24 months; 12.5% or 20% with indexation (pre-23 July 2024); section 54 reinvestment.",
    howto={"name": "How to compute gains on an under-construction flat", "description": "Date, cost, rate, exemption.", "steps": [
        {"name": "Date", "text": "Find the allotment letter date."},
        {"name": "Cost", "text": "Add all instalments paid to the builder."},
        {"name": "Rate", "text": "Long-term after 24 months; apply the right rate."},
        {"name": "Exemption", "text": "Plan section 54 reinvestment."}]})]

for p in PAGES:
    html = page(slug=p["slug"], title=p["title"], description=p["desc"], keywords=p["keywords"], hero_kicker=p["kicker"],
                hero_title_html=f'{p["title"]}, <em>{p["em"]}</em>', hero_lead=p["lead"], sections=p["sections"], faqs=p["faqs"],
                related=[(h, "Related", t) for h, t in p["related"]], cta_headline=p["cta_h"], cta_body=p["cta_b"], howto=p["howto"])
    write_page(p["slug"], html)
print("Batch US complete")
