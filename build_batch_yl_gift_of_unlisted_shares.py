# -*- coding: utf-8 -*-
"""Batch YL (6 Dec 2026): gift of unlisted shares to a relative or non-relative - demand sweep ac350 (6 Dec) found 'gift of unlisted shares to
relative', 'gift of shares to non relative', 'can you gift company shares to a family member' in all 7 markets; site had general gift-tax and
SH-4 pages but no gift-of-shares page.
Verified (2+ sources): shares received without consideration are taxed in the recipient's hands if aggregate FMV exceeds INR 50,000 (whole FMV
taxable), gifts from relatives (and on marriage, by will or inheritance) exempt (Income Tax Department gift FAQs; Treelife; BCAS referencer;
site gift pages) - new Act section numbers NOT stated; FMV of unlisted shares under the valuation rule (old Rule 11UA) (ITD FMV page; Treelife);
gift by the donor is not treated as a transfer for capital gains, and the recipient takes the previous owner's cost and holding period (site
bonus / gifted shares page; Treelife); FEMA NDI Rules - resident can gift shares of an Indian company to a non-resident relative only with prior
RBI approval, recipient eligible to hold, up to 5% of paid-up capital, within sectoral caps, gifts abroad within USD 50,000 per financial year;
FC-TRS reporting (TaxGuru; Mondaq; RBI Master Direction reference) - stated as commonly summarised. Private company articles restrict transfers;
SH-4 transfer deed and stamp duty (site SH-4 page) - stamp duty rate NOT stated. No fees."""
import advisory_lib as A
from advisory_lib import ul, table, call_box, sources
from build_lib import page, write_page

A.UPDATED = "Last updated: 6 December 2026."
SLUG = "gift-of-unlisted-shares-to-relative-or-non-relative-india-2026-income-tax-50000-fmv-valuation-sh-4-gift-to-nri-rbi-approval-fema"

P = {
    "gifttax": "are-gifts-taxable-in-india-2026-50000-rule-gift-from-relatives-exempt-marriage-will-inheritance-section-56-2-x-section-92-2-m.html",
    "sh4": "form-sh-4-share-transfer-form-india-2026.html",
    "cost": "capital-gains-on-bonus-shares-stock-split-gifted-inherited-shares-india-2026-cost-nil-holding-period-from-allotment-previous-owner-cost.html",
    "val": "best-ca-esop-valuation-409a-rule-11ua-india.html",
    "fctrs": "form-fc-trs-filing-checklist-india-2026.html",
}
def L(k, t):
    return f'<a href="{P[k]}">{t}</a>'

C = ("WhatsApp +91 78018 87130 or email info@bharatquantumprospera.com with the company, the number of shares, who gives and who receives, the "
     "relationship and whether either person lives outside India. Or book a call directly.")
PAGES = [dict(
    slug=SLUG,
    title="Gift of Unlisted Shares to a Relative or Non-Relative in India (2026): Income Tax and the INR 50,000 Rule, Valuation, SH-4, and Gifts to NRIs Under FEMA",
    em="gifting shares in the family is often tax-free - gifting to friends or relatives abroad is where the rules bite.",
    kicker="/ Founders, family-business owners, shareholders of private companies, NRIs &middot; Gift of shares &middot; Updated 2026-12-06",
    lead=("<strong>Gifting unlisted shares to a relative - spouse, parents, children, siblings and others in the defined list - is generally not taxed for the recipient, and the donor is not treated as selling. "
          "A gift to a non-relative is taxed in the recipient's hands if the fair market value of shares received in the year exceeds INR 50,000, and then the whole value is taxable; value for unlisted shares follows the income-tax valuation rule. "
          "The recipient later uses the donor's cost and holding period when selling. "
          "On the company side the articles may restrict transfers, and the gift is executed with a transfer deed (SH-4) and stamp duty. "
          "Gifting to a relative who lives abroad needs prior RBI approval under FEMA, within limits commonly summarised as 5% of paid-up capital and USD 50,000 a year, with FC-TRS reporting.</strong>"),
    sections=[
        ("/ Who pays tax, if anyone", "As commonly applied.",
         table(["Situation", "Tax position"], [
             ["Gift to a relative", "Not taxed for the recipient"],
             ["Gift on marriage, by will or inheritance", "Not taxed for the recipient"],
             ["Gift to a non-relative, value up to INR 50,000 in the year", "Not taxed"],
             ["Gift to a non-relative, value above INR 50,000", "Whole fair market value taxed in the recipient's hands"],
             ["Donor", "Gift not treated as a sale for capital gains"],
             ["Later sale by recipient", "Donor's cost and holding period carry over"],
             ["Valuation", "Fair market value of unlisted shares under the income-tax valuation rule"]])
         + ul("<strong>Gift tax rules in general:</strong> see " + L("gifttax", "are gifts taxable in India") + ".",
              "<strong>Cost and holding period on sale:</strong> see " + L("cost", "gifted and inherited shares") + ".",
              "<strong>Valuing the shares:</strong> see " + L("val", "share valuation under the income-tax rules") + ".")),
        ("/ Company law and FEMA steps", "Executing the gift properly.",
         ul("<strong>Check the articles:</strong> private companies usually restrict transfers and may need board approval.",
            "<strong>Gift deed and SH-4:</strong> the transfer deed is stamped and lodged with the company - see " + L("sh4", "Form SH-4") + ".",
            "<strong>Update records:</strong> register of members, share certificate or demat transfer.",
            "<strong>Gift to a relative abroad:</strong> prior RBI approval, recipient eligible to hold, within 5% of paid-up capital and sectoral caps, gifts abroad within USD 50,000 a year, as commonly summarised.",
            "<strong>Report the transfer:</strong> FC-TRS for transfers to non-residents - see " + L("fctrs", "Form FC-TRS checklist") + ".",
            "<strong>Gift from abroad to a resident:</strong> generally simpler under FEMA, but income-tax rules still apply.")
         + call_box("gifts of shares", ["Relative test and tax position",
                                        "Valuation of unlisted shares",
                                        "Gift deed, SH-4 and company records",
                                        "RBI approval and FC-TRS for gifts to NRIs",
                                        "Succession and family restructuring"],
                    "Company, shares, donor, recipient, residence.")
         + sources("Income Tax Department gift FAQs and fair market value guidance; Treelife; BCAS referencer; FEMA (Non-Debt Instruments) Rules 2019 and RBI Master Direction on Foreign Investment in India; TaxGuru; Mondaq; Companies Act 2013 and Form SH-4 (site guide).")),
    ],
    faqs=[("Is a gift of unlisted shares to a relative taxable?", "Generally not - gifts from relatives are exempt for the recipient, and the donor is not treated as selling."),
          ("What if I gift shares to a friend?", "If the fair market value of shares received in the year exceeds INR 50,000, the whole value is taxed in the friend's hands."),
          ("How are unlisted shares valued for a gift?", "Under the income-tax valuation rule for unlisted shares, using the company's financials."),
          ("Can I gift shares of an Indian company to my child living abroad?", "Yes, with prior RBI approval and within limits commonly summarised as 5% of paid-up capital and USD 50,000 a year, plus FC-TRS reporting."),
          ("What happens when the recipient sells the shares?", "The donor's cost and holding period are used to work out capital gains."),
          ("What should I send to start?", "WhatsApp +91 78018 87130 or email info@bharatquantumprospera.com with the shares, donor, recipient and residence. Or book a call directly.")],
    related=[(P["gifttax"], "Are gifts taxable in India"),
             (P["sh4"], "Form SH-4 share transfer"),
             (P["cost"], "Gifted and inherited shares - cost and holding"),
             (P["fctrs"], "Form FC-TRS checklist")],
    cta_h="Gifting shares in the family?", cta_b=C,
    keywords="gift of unlisted shares to relative, gift of shares to non relative, gift shares to family member india, gift of shares income tax, gift of shares 50000 rule, gift shares to nri rbi approval, gift of shares fema, sh-4 gift of shares, valuation unlisted shares gift, gift of shares capital gains cost",
    desc="Gift of unlisted shares in India (2026): gifts to relatives not taxed; gifts to non-relatives taxed on whole FMV above INR 50,000; recipient takes donor's cost; SH-4 and articles; gifts to NRI relatives need prior RBI approval (commonly within 5% of capital and USD 50,000 a year) and FC-TRS.",
    howto={"name": "How to gift unlisted shares", "description": "Relative test, value, documents, FEMA, records.", "steps": [
        {"name": "Relative test", "text": "Check whether the recipient is a relative under the income-tax definition."},
        {"name": "Value", "text": "Value the shares under the income-tax rule if a non-relative is involved."},
        {"name": "Documents", "text": "Sign a gift deed and stamped SH-4 and get board approval if the articles require it."},
        {"name": "FEMA", "text": "For a recipient abroad, get prior RBI approval and file FC-TRS."},
        {"name": "Records", "text": "Update the register of members and the share certificate or demat account."}]})]

for p in PAGES:
    html = page(slug=p["slug"], title=p["title"], description=p["desc"], keywords=p["keywords"], hero_kicker=p["kicker"],
                hero_title_html=f'{p["title"]}, <em>{p["em"]}</em>', hero_lead=p["lead"], sections=p["sections"], faqs=p["faqs"],
                related=[(h, "Related", t) for h, t in p["related"]], cta_headline=p["cta_h"], cta_body=p["cta_b"], howto=p["howto"])
    write_page(p["slug"], html)
print("Batch YL complete")
