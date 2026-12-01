# -*- coding: utf-8 -*-
"""Batch TR (1 Dec 2026): Are gifts taxable in India? The INR 50,000 rule, relatives exemption, marriage, will and inheritance. Verified
from 2+ sources (Income Tax Department pages on tax treatment of gifts and deemed income under section 56(2)(x); IndiaFilings; Motilal Oswal;
taxguru; Business Today): money received without consideration from non-relatives is taxable as income from other sources if the aggregate in
a year exceeds INR 50,000 - the whole amount, not just the excess; immovable property received without consideration taxed where stamp duty
value exceeds INR 50,000; specified movable property (shares, jewellery, art, bullion and similar) where fair market value exceeds INR 50,000;
exempt: gifts from relatives (spouse, brother or sister, brother or sister of spouse or parents, lineal ascendants or descendants and those of
the spouse, and spouses of these persons), on marriage, under a will or by inheritance, in contemplation of death. Under the Income-tax Act,
2025 the provision is reported as section 92(2)(m) (Taxscan section-wise guide; VisaVerge) with no change in principle - attributed. No fees."""
import advisory_lib as A
from advisory_lib import ul, table, call_box, sources
from build_lib import page, write_page

A.UPDATED = "Last updated: 1 December 2026."
SLUG = "are-gifts-taxable-in-india-2026-50000-rule-gift-from-relatives-exempt-marriage-will-inheritance-section-56-2-x-section-92-2-m"

P = {
    "club": "clubbing-of-income-india-spouse-minor-child-section-64-gift-to-wife-1500-exemption-huf-2026.html",
    "loan": "loan-from-family-relatives-taxable-india-section-68-69-69a-unexplained-cash-credit-269ss-gift-vs-loan-2026.html",
    "fsa": "family-settlement-agreement-india-income-tax-implications-not-transfer-section-56-2-x-relative-stamp-duty-registration-nri-2026.html",
    "deed": "gift-deed-to-nri-son-daughter-india-property-registration-fema-tax-stamp-duty-2026.html",
    "inh": "inherited-property-india-rules-rights-sale-tax-nri-resident-2026.html",
    "map": "income-tax-act-2025-section-mapping-old-vs-new-54-is-82-80c-is-123-nri.html",
}
def L(k, t):
    return f'<a href="{P[k]}">{t}</a>'

C = ("WhatsApp +91 78018 87130 or email info@bharatquantumprospera.com with who gave the gift, your relationship, what was gifted "
     "(money, property, shares or jewellery), the value and the date. Or book a call directly.")
PAGES = [dict(
    slug=SLUG,
    title="Are Gifts Taxable in India? (2026) The INR 50,000 Rule, Gifts From Relatives, Marriage, Will and Inheritance - Section 56(2)(x), Now Section 92(2)(m)",
    em="from family it is usually tax-free - from anyone else, cross INR 50,000 and the whole amount is taxed.",
    kicker="/ Individuals, families, NRIs and HUFs receiving gifts &middot; Income tax &middot; Updated 2026-12-01",
    lead=("<strong>India has no separate gift tax, but gifts can be taxed as the receiver's income. Money received from people who are not relatives is taxable if the total in a year exceeds INR 50,000 - and then the whole amount is taxed, not just the excess. "
          "Property, shares, jewellery and similar assets are taxed on the same INR 50,000 test using stamp duty value or fair market value. "
          "Gifts from relatives, on marriage, or under a will or inheritance are exempt. The rule was section 56(2)(x) of the 1961 Act and is reported as section 92(2)(m) of the 2025 Act.</strong>"),
    sections=[
        ("/ The rule at a glance", "Taxable or not.",
         table(["Gift", "Taxable when (non-relative)", "Value used"], [
             ["Money", "Aggregate in the year exceeds INR 50,000 - whole amount taxed", "Amount received"],
             ["Land or building, no consideration", "Value exceeds INR 50,000", "Stamp duty value"],
             ["Shares, jewellery, art, bullion and similar", "Value exceeds INR 50,000", "Fair market value"],
             ["From a relative", "Exempt", "-"],
             ["On marriage", "Exempt", "-"],
             ["Under a will or by inheritance", "Exempt - see " + L("inh", "inherited property"), "-"]])
         + ul("<strong>Who is a relative:</strong> spouse; brother or sister; brother or sister of the spouse or of a parent; lineal ascendants and descendants of you or your spouse; and the spouses of these persons.",
              "<strong>Friends and cousins:</strong> not relatives under this definition - their gifts count towards the INR 50,000 limit.",
              "<strong>New Act:</strong> the provision is reported as section 92(2)(m) of the Income-tax Act, 2025 with the same principle - see " + L("map", "section mapping") + ".")),
        ("/ Traps to avoid", "Where tax still bites.",
         ul("<strong>Clubbing:</strong> income from assets gifted to a spouse or minor child can be taxed in the giver's hands - see " + L("club", "clubbing of income") + ".",
            "<strong>Gift or loan?</strong> Large transfers need documentation - see " + L("loan", "loans from family") + ".",
            "<strong>Property gifts:</strong> register a gift deed and pay stamp duty - see " + L("deed", "gift deed to NRI children") + ".",
            "<strong>Family arrangements:</strong> a genuine family settlement may not be a transfer - see " + L("fsa", "family settlement") + ".",
            "<strong>Reporting:</strong> keep a gift deed or letter and bank trail; show exempt gifts in the return where required.",
            "<strong>Cash gifts:</strong> large cash receipts can attract other restrictions - prefer banking channels.")
         + call_box("gifts and family transfers", ["Taxability check",
                                                   "Gift deed and documentation",
                                                   "Clubbing and income planning",
                                                   "Property gift and stamp duty",
                                                   "NRI and FEMA aspects"],
                    "Giver, relationship, asset, value, date.")
         + sources("Income-tax Act, 1961 section 56(2)(x); Income-tax Act, 2025 (section 92(2)(m) as reported); Income Tax Department pages on tax treatment of gifts and deemed income; IndiaFilings, Motilal Oswal, taxguru, Taxscan, Business Today.")),
    ],
    faqs=[("Is there a gift tax in India?", "There is no separate gift tax, but gifts from non-relatives above INR 50,000 in a year are taxed as the receiver's income."),
          ("Is the INR 50,000 limit per gift or per year?", "It is the aggregate of money received from non-relatives in a year; once it is crossed, the whole amount is taxable."),
          ("Are gifts from relatives taxable?", "No. Gifts from relatives as defined in the law are exempt."),
          ("Are wedding gifts taxable?", "No. Gifts received on the occasion of marriage are exempt."),
          ("Which section covers gifts under the Income-tax Act 2025?", "It is reported as section 92(2)(m), replacing section 56(2)(x) of the 1961 Act."),
          ("What should I send to start?", "WhatsApp +91 78018 87130 or email info@bharatquantumprospera.com with the giver, relationship, asset and value. Or book a call directly.")],
    related=[(P["club"], "Clubbing of income"),
             (P["loan"], "Is a loan from family taxable?"),
             (P["deed"], "Gift deed to NRI son or daughter"),
             (P["fsa"], "Family settlement agreement")],
    cta_h="Received or planning a large gift?", cta_b=C,
    keywords="are gifts taxable in india, gift tax india 2026, gift above 50000 taxable, gift from relatives exempt, section 56(2)(x), section 92(2)(m) income tax act 2025, wedding gift tax, gift of property tax india, gift from friend taxable, relative definition income tax",
    desc="Are gifts taxable in India? Gifts from non-relatives above INR 50,000 in a year are taxed in full as income; property and assets on the same test; gifts from relatives, on marriage, by will or inheritance are exempt; section 56(2)(x), reported as section 92(2)(m) of the 2025 Act.",
    howto={"name": "How to check if a gift is taxable", "description": "Who, what, how much, document.", "steps": [
        {"name": "Who gave it", "text": "Check whether the giver is a relative."},
        {"name": "What was given", "text": "Money, property or specified movable property."},
        {"name": "Add up the year", "text": "Compare the aggregate with INR 50,000."},
        {"name": "Document", "text": "Gift deed or letter, bank trail, return disclosure."}]})]

for p in PAGES:
    html = page(slug=p["slug"], title=p["title"], description=p["desc"], keywords=p["keywords"], hero_kicker=p["kicker"],
                hero_title_html=f'{p["title"]}, <em>{p["em"]}</em>', hero_lead=p["lead"], sections=p["sections"], faqs=p["faqs"],
                related=[(h, "Related", t) for h, t in p["related"]], cta_headline=p["cta_h"], cta_body=p["cta_b"], howto=p["howto"])
    write_page(p["slug"], html)
print("Batch TR complete")
