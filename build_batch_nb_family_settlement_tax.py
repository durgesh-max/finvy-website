# -*- coding: utf-8 -*-
"""Batch NB (29 Nov 2026): Family settlement (family arrangement) in India - income tax treatment (a bona fide family
arrangement is generally not a 'transfer' and the property received is generally not taxed as a gift under section 56(2)(x)),
the relative and HUF-member exemption, what makes a settlement defensible, registration and stamp duty points (no figures),
mutation, and later capital gains planning, for resident and NRI family members.
Demand: sweep ac293 (29 Nov 2026), all 7 markets: 'family settlement agreement tax implications' (coverage 0.40), 'family
settlement income tax', 'family settlement under income tax act', 'family settlement tax implications' (0.50). The site mentions
family arrangements only on the inherited property page. Families dividing property, businesses and HUF assets - including NRI
members - need tax and documentation advice. User steer 26 Nov 2026: more call bookings.
Facts (verified by web search 29 Nov 2026 - ITAT Ahmedabad and Delhi orders and TaxTMI / TaxGuru / ITATonline digests):
tribunals have held that property received under a genuine family arrangement is not taxable as income under section 56(2)(x),
that a family arrangement is not a 'transfer' under section 2(47), and that a gift deed executed only to carry out a family
arrangement does not change that; property received from a 'relative' is excluded from section 56(2)(x), and for an HUF any
member is a relative; family settlements can be valid without a written agreement, but evidence matters and the department may
argue that a settlement is an afterthought; these are tribunal rulings that turn on facts. The page names no cases. Registration
and stamp duty: a document that itself creates or transfers rights in immovable property generally needs registration and stamp
duty under state law, while a memorandum recording an arrangement already made is treated differently - stated generally, no
figures. No fees, no portal menu paths. advisory_lib.contact() is not used."""
import advisory_lib as A
from advisory_lib import ul, table, call_box, sources
from build_lib import page, write_page

A.UPDATED = "Last updated: 29 November 2026."
SLUG = "family-settlement-agreement-india-income-tax-implications-not-transfer-section-56-2-x-relative-stamp-duty-registration-nri-2026"

C = ("WhatsApp +91 78018 87130 or email info@bharatquantumprospera.com with the family members involved and their relationship, "
     "the properties, businesses or HUF assets being divided, whether any member is an NRI, what has been agreed (or disputed), "
     "existing documents (wills, gift deeds, partition records), and whether any property is to be sold soon. Or book a call "
     "directly.")
PAGES = [dict(
    slug=SLUG,
    title="Family Settlement Agreement in India (2026): Income Tax Implications, Why a Genuine Family Arrangement Is Not a Transfer or Taxable Gift, Section 56(2)(x), Stamp Duty, Registration and NRI Members",
    em="divide family assets without a tax surprise.",
    kicker="/ Families dividing property, businesses and HUF assets, including NRI members &middot; Family arrangements and tax &middot; Updated 2026-11-29",
    lead=("<strong>A family settlement (family arrangement) divides property or business interests among family members to settle or avoid disputes. "
          "Tribunals have held that a genuine family arrangement is not a 'transfer' for capital gains and that property received under it is not taxable as a gift under section 56(2)(x) - and receipts from relatives, including members of an HUF, are excluded from gift tax in any case. "
          "The tax position depends on the arrangement being bona fide and well evidenced, and the document may need registration and stamp duty under state law where it creates rights in immovable property.</strong>"),
    sections=[
        ("/ How a family settlement is treated for income tax", "Sections 2(47), 45 and 56(2)(x) of the Income-tax Act.",
         table(["Question", "General position"], [
             ["Is it a 'transfer' for capital gains?", "Tribunals have held that a genuine family arrangement is not a transfer"],
             ["Is the property received a taxable gift?", "Tribunals have held it is not taxable under section 56(2)(x)"],
             ["Receipts from relatives", "Excluded from section 56(2)(x); for an HUF, any member is a relative"],
             ["Gift deed used to carry it out", "Tribunals have held that a deed executed only to implement the arrangement does not change the position"],
             ["Written agreement needed?", "Not always for validity, but evidence of the dispute or claims and of the arrangement is essential"],
             ["Later sale of the property", "Cost and holding period depend on how the receipt is characterised - plan the documents with the eventual sale in mind"]])
         + ul("<strong>Facts decide:</strong> these positions come from tribunal rulings that turn on facts; the department may argue that a settlement is an afterthought to justify a gift or sale.",
              "<strong>New Act:</strong> the same concepts continue in the Income-tax Act, 2025 under new section numbers.")),
        ("/ Making a settlement defensible", "Documents, registration, NRIs and next steps.",
         ul("<strong>Show a genuine arrangement:</strong> record the existing or potential dispute or competing claims, the family relationship, and that each member receives a share in recognition of their claims.",
            "<strong>Registration and stamp duty:</strong> a document that itself creates or transfers rights in immovable property generally needs registration and stamp duty under state law; a memorandum recording an arrangement already made is treated differently. Drafting decides which applies.",
            "<strong>Mutation and records:</strong> update land and municipal records, share certificates, bank accounts and partnership or LLP documents to match the settlement.",
            "<strong>NRI members:</strong> receiving Indian property from a relative is permitted under FEMA, but later sale proceeds and repatriation follow NRI rules, with TDS on the buyer's payment.",
            "<strong>HUF assets:</strong> where HUF property is being divided, consider whether a partition is the right route and how it is recorded for tax.",
            "<strong>Reporting:</strong> keep the settlement and evidence with your tax records; reply promptly to any notice with the full documentation.")
         + call_box("family settlements and family property tax", ["Tax review of a proposed settlement",
                                                                   "Drafting support and evidence file",
                                                                   "HUF partition vs family arrangement",
                                                                   "NRI members: FEMA, sale and repatriation",
                                                                   "Replies to notices on property receipts"],
                    "Members and relationships, assets, NRI status, agreement or dispute, existing documents, sale plans.")
         + sources("Income-tax Act, 1961 (sections 2(47), 45 and 56(2)(x)) and the corresponding provisions of the Income-tax Act, 2025; ITAT Ahmedabad and Delhi orders on family arrangements as summarised by TaxTMI, TaxGuru and ITATonline; Registration Act, 1908 and state stamp laws (general principles); site inherited property, HUF, gift tax and NRI property pages.")),
    ],
    faqs=[("Is a family settlement taxable under income tax?", "Generally not, if it is a genuine family arrangement. Tribunals have held that it is not a 'transfer' for capital gains and that property received under it is not taxable as a gift under section 56(2)(x). Receipts from relatives are excluded from gift tax in any case."),
          ("Is property received under a family settlement treated as a gift?", "Tribunals have held that property received under a bona fide family arrangement is not taxable under section 56(2)(x), even where a gift deed was used only to carry out the arrangement. The arrangement must be genuine and evidenced."),
          ("Does a family settlement need to be registered?", "If the document itself creates or transfers rights in immovable property, registration and stamp duty under state law generally apply. A memorandum that only records an arrangement already made is treated differently, so the drafting matters."),
          ("Can an NRI receive property under a family settlement?", "Yes. An NRI can receive Indian property from a relative under FEMA. The tax position is the same as for residents, and a later sale follows NRI rules on TDS and repatriation."),
          ("What makes a family settlement valid for tax?", "A genuine arrangement among family members to settle existing or possible disputes or claims, each member receiving a share in recognition of those claims, with evidence of the relationship, the claims and the arrangement, and records updated to match."),
          ("What should I send to start?", "WhatsApp +91 78018 87130 or email info@bharatquantumprospera.com with the members and relationships, the assets, NRI status, what is agreed or disputed, existing documents and any sale plans. Or book a call directly.")],
    related=[("inherited-property-india-rules-rights-sale-tax-nri-resident-2026.html", "Inherited property: rights, sale and tax"),
             ("section-56-2-x-gift-tax-india-2026.html", "Gift tax under section 56(2)(x)"),
             ("benami-property-india-what-is-benami-transaction-act-1988-2016-amendment-spouse-child-known-sources-exceptions-2026.html", "What is benami property?"),
             ("loan-from-family-relatives-taxable-india-section-68-69-69a-unexplained-cash-credit-269ss-gift-vs-loan-2026.html", "Is a loan from family taxable?")],
    cta_h="Dividing family property or a family business?", cta_b=C,
    keywords="family settlement agreement tax implications, family settlement income tax, family settlement under income tax act, family arrangement not transfer, family settlement section 56(2)(x), family settlement stamp duty registration, memorandum of family settlement, family settlement nri, huf partition vs family settlement",
    desc="Family settlement in India: tribunals hold a genuine family arrangement is not a transfer and the property received is not taxable under section 56(2)(x); relatives and HUF members excluded; evidence, registration and stamp duty points, mutation, NRI members and later sale planning.",
    howto={"name": "How to put a family settlement on record", "description": "Evidence, draft, register, update.", "steps": [
        {"name": "Record the claims", "text": "Document the relationships and the existing or possible disputes or claims."},
        {"name": "Draft carefully", "text": "Decide whether the document creates rights or records a past arrangement."},
        {"name": "Register where needed", "text": "Registration and stamp duty under state law for documents creating rights in immovable property."},
        {"name": "Update records", "text": "Mutation, share and bank records, and keep the file for tax purposes."}]})]

for p in PAGES:
    html = page(slug=p["slug"], title=p["title"], description=p["desc"], keywords=p["keywords"], hero_kicker=p["kicker"],
                hero_title_html=f'{p["title"]}, <em>{p["em"]}</em>', hero_lead=p["lead"], sections=p["sections"], faqs=p["faqs"],
                related=[(h, "Related", t) for h, t in p["related"]], cta_headline=p["cta_h"], cta_body=p["cta_b"], howto=p["howto"])
    write_page(p["slug"], html)
print("Batch NB complete")
