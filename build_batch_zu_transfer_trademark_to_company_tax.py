# -*- coding: utf-8 -*-
"""Batch ZU (6 Dec 2026): transfer of trademark to a company - tax and GST - demand sweep ac376 (6 Dec, IP and intercompany seeds) found 'transfer
trademark to new company', 'transfer trademark to another company', 'how to transfer a trademark', 'can trademark be transferred' in all 7
markets; no site page on trademark assignment.
Verified (2+ sources): self-generated trade mark or brand name associated with a business has a nil cost for capital gains from 1 April 2002
(Finance Act 2001 amendment to old section 55(2)(a)); courts held the rule prospective, so earlier transfers were not taxable for want of cost
(Bombay High Court reports; Gujarat High Court Nirma / Nima trademarks; BCAJ; StudyCafe; Taxscan) - old section as old reference only; GST:
Notification 13/2021-Central Tax (Rate) raised permanent transfer of IPR in respect of goods to 18% (StudyCafe; Mondaq; IndiaFilings) - whether a
trademark assignment is goods or services is debated (TaxTMI forum views) - attributed, 'check current schedule' advised. Registry recordal
described generally, form number NOT stated. Licensing / royalty covered on site technology licensing page. No fees."""
import advisory_lib as A
from advisory_lib import ul, table, call_box, sources
from build_lib import page, write_page

A.UPDATED = "Last updated: 6 December 2026."
SLUG = "transfer-trademark-to-company-india-2026-assignment-capital-gains-nil-cost-self-generated-brand-gst-18-percent-founder-to-company-foreign"

P = {
    "royalty": "technology-licensing-royalty-payment-indian-company-to-foreign-company-fema-tds-gst-2026.html",
    "goodwill": "is-goodwill-taxable-in-india-2026-sale-of-goodwill-capital-gains-self-generated-nil-cost-no-depreciation-from-2021-gst-going-concern.html",
    "prop": "convert-proprietorship-to-private-limited-company-india-business-transfer-section-47-xiv-gst-itc-02-2026.html",
    "tp": "transfer-pricing.html",
    "dep": "income-tax-depreciation-rates-india-block-of-assets-wdv-building-5-10-furniture-10-plant-machinery-15-computer-40-intangible-25-2026.html",
}
def L(k, t):
    return f'<a href="{P[k]}">{t}</a>'

C = ("WhatsApp +91 78018 87130 or email info@bharatquantumprospera.com with who owns the trademark now (founder, firm, company, foreign entity), who "
     "will own it, whether it was self-created or bought, the proposed price or licence, and the registration details. Or book a call directly.")
PAGES = [dict(
    slug=SLUG,
    title="Transfer of Trademark to a Company in India (2026): Assignment by a Founder or Firm, Capital Gains with Nil Cost for Self-Created Brands, GST on Assignment, and Cross-Border Transfers",
    em="moving the brand into the company is a sale - it has a tax cost on day one.",
    kicker="/ Founders, proprietors, family businesses and groups restructuring brands &middot; Tax and GST &middot; Updated 2026-12-06",
    lead=("<strong>A trademark can be transferred (assigned) to a new or existing company, with or without the goodwill of the business, and the assignment is then recorded with the Trade Marks Registry. "
          "For the person or firm giving up the mark, an assignment for a price is a transfer of a capital asset: a self-created trade mark or brand name has a cost of nil for capital gains since 1 April 2002, so practically the whole price is gain, while a purchased mark uses its cost. "
          "On GST, permanent transfer of intellectual property rights has generally been taxed at 18% since Notification 13/2021, although practitioners debate whether a trademark assignment is a supply of goods or services - check the current schedule before invoicing. "
          "Licensing the mark instead of assigning it, or moving it across borders, brings royalty, TDS, transfer pricing and FEMA questions.</strong>"),
    sections=[
        ("/ Ways to move a brand into a company", "As commonly applied.",
         table(["Route", "Main tax points"], [
             ["Founder assigns the mark to the company for a price", "Capital gains for the founder - nil cost if self-created; company may claim depreciation on the mark as an intangible"],
             ["Founder assigns for no price", "Gift and valuation questions for both sides - take advice before doing it"],
             ["Mark moves with the whole business (slump sale or proprietorship conversion)", "Follows the business transfer rules - see conversion and slump sale guides"],
             ["Founder licenses the mark to the company", "Royalty income for the founder, TDS for the company, GST on the licence"],
             ["Indian company assigns to a foreign group company", "Transfer pricing, FEMA and valuation - see royalty and transfer pricing guides"],
             ["Mark created before 1 April 2002 and transferred later", "Nil-cost rule applies from that date; earlier transfers were held not taxable"]])
         + ul("<strong>Licensing and royalties:</strong> see " + L("royalty", "technology licensing and royalty payments") + ".",
              "<strong>Goodwill in the same deal:</strong> see " + L("goodwill", "is goodwill taxable") + ".",
              "<strong>Moving the whole proprietorship:</strong> see " + L("prop", "proprietorship to company") + ".")),
        ("/ Practical steps", "Before signing the assignment.",
         ul("<strong>Decide assign or license:</strong> assignment shifts ownership and tax now; licensing keeps ownership and creates ongoing royalty income.",
            "<strong>Value the mark:</strong> a valuation supports the price for capital gains, the company books and any related-party scrutiny.",
            "<strong>Write the deed:</strong> cover the mark, classes, goodwill (if any), consideration and effective date.",
            "<strong>GST invoice:</strong> where GST applies, invoice the assignment and check the rate and classification current on the date.",
            "<strong>Record with the Registry:</strong> file the request to record the new owner so the company can enforce the mark.",
            "<strong>Depreciation:</strong> trademarks are depreciable intangibles, unlike goodwill - see " + L("dep", "depreciation rates") + ".")
         + call_box("trademark transfers", ["Assign vs license decision",
                                           "Capital gains and valuation",
                                           "GST on assignment or licence",
                                           "Cross-border transfers and transfer pricing",
                                           "Deed and recordal coordination"],
                    "Current owner, new owner, origin, price or licence.")
         + sources("Income-tax Act 1961 section 55(2)(a) as amended by the Finance Act 2001 (nil cost of self-generated trade mark or brand name from 1 April 2002); Bombay and Gujarat High Court rulings on pre-2002 transfers (BCAJ, StudyCafe, Taxscan); CBIC Notification 13/2021-Central Tax (Rate) on permanent transfer of IPR (StudyCafe, Mondaq, IndiaFilings); TaxTMI practitioner discussions on classification; site guides on royalties, goodwill and depreciation.")),
    ],
    faqs=[("Can a trademark be transferred to a company?", "Yes. It can be assigned to a company with or without goodwill, by a written deed, and the assignment is then recorded with the Trade Marks Registry."),
          ("Is capital gains tax payable when a founder transfers a trademark to a company?", "Yes, if transferred for a price. A self-created trade mark or brand has a nil cost since 1 April 2002, so practically the whole price is gain."),
          ("Is GST payable on assignment of a trademark?", "Permanent transfer of IP rights has generally been taxed at 18% since Notification 13/2021, but classification as goods or services is debated - check the current schedule."),
          ("Should I assign or license my brand to my company?", "Assignment moves ownership and creates capital gains now; licensing keeps ownership and creates royalty income with TDS and GST. The right choice depends on your plans."),
          ("Can the company claim depreciation on a purchased trademark?", "Trademarks are depreciable intangible assets, unlike goodwill, subject to the usual conditions."),
          ("What should I send to start?", "WhatsApp +91 78018 87130 or email info@bharatquantumprospera.com with the current and new owner and the proposed terms. Or book a call directly.")],
    related=[(P["royalty"], "Technology licensing and royalties"),
             (P["goodwill"], "Is goodwill taxable"),
             (P["tp"], "Transfer pricing"),
             (P["prop"], "Proprietorship to private limited")],
    cta_h="Moving a brand into a company?", cta_b=C,
    keywords="transfer trademark to company, transfer trademark to new company india, how to transfer a trademark, can trademark be transferred, assignment of trademark tax india, capital gains on trademark assignment, self generated trademark cost nil, gst on assignment of trademark, founder transfer brand to company, license vs assign trademark",
    desc="Transfer of trademark to a company (2026): assignment by deed recorded with the Registry; capital gains for the transferor with nil cost for self-created marks since 1 April 2002; GST generally 18% on permanent IP transfer (classification debated); license vs assign and cross-border points.",
    howto={"name": "How to transfer a trademark to a company", "description": "Decide, value, document, record.", "steps": [
        {"name": "Decide", "text": "Choose between assignment and licence, and whether goodwill moves too."},
        {"name": "Value", "text": "Get the mark valued to support the price and tax position."},
        {"name": "Document", "text": "Sign the assignment deed and issue the GST invoice where applicable."},
        {"name": "Record", "text": "Record the company as the new owner with the Trade Marks Registry."}]})]

for p in PAGES:
    html = page(slug=p["slug"], title=p["title"], description=p["desc"], keywords=p["keywords"], hero_kicker=p["kicker"],
                hero_title_html=f'{p["title"]}, <em>{p["em"]}</em>', hero_lead=p["lead"], sections=p["sections"], faqs=p["faqs"],
                related=[(h, "Related", t) for h, t in p["related"]], cta_headline=p["cta_h"], cta_body=p["cta_b"], howto=p["howto"])
    write_page(p["slug"], html)
print("Batch ZU complete")
