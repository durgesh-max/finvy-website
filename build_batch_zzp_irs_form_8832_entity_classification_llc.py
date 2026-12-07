# -*- coding: utf-8 -*-
"""Batch ZZP (7 Dec 2026): IRS Form 8832 entity classification election for Indian-owned US LLCs - priority sweep ac388 (7 Dec) found 'file irs form
8832 entity classification election', 'what is form 8832', 's corp election requirements', 'irs s corp election form 2553 instructions' in all 7
markets (coverage 0.29-0.57); site mentions 8832 only in flip / conversion pages (user priority: US incorporation and US tax).
Verified / sourced: default classification of a domestic eligible entity - single owner disregarded, two or more members partnership, unless an
election is made (Treas. Reg. 301.7701-3(b)(1)); Form 8832 effective date cannot be more than 75 days before or 12 months after filing (IRS Form 8832
instructions; Rev. Proc. 2009-41 materials; practitioner guides); late election relief under Rev. Proc. 2009-41 requires reasonable cause and filing
within 3 years and 75 days of the requested effective date (IRS CP278 notice; Rev. Proc. 2009-41; Journal of Accountancy); generally no further
elective change for 60 months after a change by election (Treas. Reg. 301.7701-3(c)(1)(iv)) - stated generally; a corporation with a nonresident
alien shareholder cannot be an S corporation; 100-shareholder and one-class-of-stock limits (IRC 1361(b)(1); IRS letter rulings; Tax Adviser);
a 25% foreign-owned corporation files Form 5472 with Form 1120 - per site 5472 pages. No fees."""
import advisory_lib as A
from advisory_lib import ul, table, call_box, sources
from build_lib import page, write_page

A.UPDATED = "Last updated: 7 December 2026."
SLUG = "irs-form-8832-entity-classification-election-for-indian-owned-us-llc-2026-llc-taxed-as-c-corp-75-days-60-months-late-relief-why-no-s-corp-form-2553"

P = {
    "k1": "us-llc-indian-member-k1-pass-through-tax-ca.html",
    "convert": "how-to-convert-llc-to-c-corp.html",
    "cvs": "us-c-corp-vs-s-corp-indian-founder.html",
    "dvl": "delaware-c-corp-vs-llc.html",
    "f5472": "file-form-5472-foreign-owned-us-llc.html",
    "f1120": "what-is-form-1120.html",
    "f7004": "irs-form-7004-extension-for-indian-owned-us-llc-and-c-corporation-2026-6-months-form-1120-5472-foreign-owned-de-fax-mail-does-not-extend-payment.html",
    "flip": "how-to-structure-india-us-flip-f-reorganization-step-by-step.html",
}
def L(k, t):
    return f'<a href="{P[k]}">{t}</a>'

C = ("WhatsApp +91 78018 87130 or email info@bharatquantumprospera.com with the LLC state, number of members and where they live, the EIN, "
     "expected profits and distributions, fundraising plans, and the date you want the classification to start. Or book a call directly.")
PAGES = [dict(
    slug=SLUG,
    title="IRS Form 8832 Entity Classification Election for Indian-Owned US LLCs (2026): LLC Taxed as a C Corporation, the 75-Day and 12-Month Window, 60-Month Rule, Late Relief, and Why S Corp Is Not Open to Non-Resident Owners",
    em="a US LLC is taxed by default unless you check a box - and the box an Indian owner can usually check is C corporation, not S.",
    kicker="/ Indian founders and NRIs who own US LLCs, US founders with Indian co-owners &middot; US incorporation and tax &middot; Updated 2026-12-07",
    lead=("<strong>Form 8832 is the IRS entity classification election - the so-called check-the-box form. Without it, a US LLC with one owner is disregarded (for a foreign owner, that means a pro forma Form 1120 with Form 5472) and an LLC with two or more members is taxed as a partnership. Filing Form 8832 lets the LLC be taxed as a corporation instead. "
          "The chosen effective date can be no more than 75 days before, or 12 months after, the filing date; after a change made by election the entity generally cannot change again for 60 months; and a missed election can sometimes be fixed under Rev. Proc. 2009-41 with reasonable cause, within 3 years and 75 days of the intended date. "
          "S corporation status (Form 2553) is not available where any shareholder is a nonresident alien, so Indian-resident owners usually choose between the default treatment and C corporation taxation. "
          "CA Durgesh Chavda's team models both outcomes - US and Indian tax - before any election is filed.</strong>"),
    sections=[
        ("/ Form 8832 essentials", "As stated in the regulations, IRS instructions and common guides.",
         table(["Point", "Position"], [
             ["Default - one owner", "Disregarded entity (foreign owner: pro forma Form 1120 with Form 5472)"],
             ["Default - two or more members", "Partnership (Form 1065, K-1s)"],
             ["Election available", "Taxed as a corporation via Form 8832"],
             ["Effective date window", "Up to 75 days before or 12 months after filing"],
             ["Changing again", "Generally not for 60 months after a change by election"],
             ["Missed the date", "Late relief under Rev. Proc. 2009-41 - reasonable cause, within 3 years and 75 days"],
             ["S corporation (Form 2553)", "Not available if any shareholder is a nonresident alien"]])
         + ul("<strong>Multi-member LLCs with Indian members:</strong> see " + L("k1", "US LLC with Indian members - K-1 tax") + ".",
              "<strong>C corp vs S corp for Indian founders:</strong> see " + L("cvs", "C corp vs S corp") + ".",
              "<strong>LLC or Delaware C corp from day one:</strong> see " + L("dvl", "Delaware C corp vs LLC") + ".")),
        ("/ Deciding from India", "What changes when an LLC elects corporate tax.",
         ul("<strong>Corporate tax and dividends:</strong> the LLC pays US corporate tax on profits; distributions to Indian owners are then dividends with US withholding subject to the India-US treaty, and taxable in India with credit for US tax.",
            "<strong>Filings change:</strong> the LLC files Form 1120; if 25% or more foreign-owned it still attaches Form 5472 - see " + L("f1120", "Form 1120") + " and " + L("f5472", "Form 5472") + ".",
            "<strong>Deadlines:</strong> extensions use Form 7004 - see " + L("f7004", "Form 7004 extension") + ".",
            "<strong>Fundraising:</strong> investors often want a Delaware C corporation itself, not an LLC taxed as one - see " + L("convert", "converting an LLC to a C corp") + ".",
            "<strong>Indian holding structures:</strong> for India-US flips and reorganisations see " + L("flip", "India-US flip step by step") + ".")
         + call_box("US entity classification", ["Default vs corporate tax modelling, US and India",
                                                  "Form 8832 preparation and effective date planning",
                                                  "Late election relief requests",
                                                  "Form 1120, 5472 and 1065 filings",
                                                  "Conversion to a Delaware C corporation"],
                    "State, members, EIN, profits, plans.")
         + sources("Treas. Reg. 301.7701-3 (default classification and 60-month limitation); IRS - Instructions for Form 8832; Rev. Proc. 2009-41 and IRS notice CP278 on late classification elections; Journal of Accountancy and The Tax Adviser on late election relief; IRC 1361(b)(1) and IRS letter rulings on S corporation shareholders; site guides on Form 5472 and LLC taxation.")),
    ],
    faqs=[("What is IRS Form 8832?", "The entity classification election that lets an eligible entity such as a US LLC choose to be taxed as a corporation instead of its default treatment."),
          ("How is a US LLC taxed without Form 8832?", "A single-owner LLC is disregarded and a multi-member LLC is a partnership. A foreign-owned single-member LLC files a pro forma Form 1120 with Form 5472."),
          ("How far back can a Form 8832 election take effect?", "No more than 75 days before the filing date, and no more than 12 months after it."),
          ("Can I fix a missed Form 8832 election?", "Often, under Rev. Proc. 2009-41 - with reasonable cause and within 3 years and 75 days of the intended effective date."),
          ("Can an Indian resident owner elect S corporation status?", "No. A corporation with a nonresident alien shareholder cannot be an S corporation; the realistic options are default treatment or C corporation taxation."),
          ("What should I send to start?", "WhatsApp +91 78018 87130 or email info@bharatquantumprospera.com with the LLC details and your plans. Or book a call directly.")],
    related=[(P["k1"], "US LLC with Indian members - K-1 tax"),
             (P["cvs"], "C corp vs S corp for Indian founders"),
             (P["convert"], "Converting an LLC to a C corp"),
             (P["f5472"], "Filing Form 5472")],
    cta_h="Choosing how your US LLC is taxed?", cta_b=C,
    keywords="irs form 8832, form 8832 entity classification election, what is form 8832, file form 8832, llc taxed as c corp foreign owner, check the box election llc, form 8832 late election relief, rev proc 2009-41, s corp election requirements, can non resident own s corp",
    desc="IRS Form 8832 (2026) for Indian-owned US LLCs: default disregarded or partnership treatment, electing C corporation tax, effective date up to 75 days back or 12 months ahead, 60-month rule, Rev. Proc. 2009-41 late relief, and why S corporation (Form 2553) is closed to nonresident alien owners.",
    howto={"name": "How to decide on Form 8832 for a US LLC owned from India", "description": "Model, choose, file, follow through.", "steps": [
        {"name": "Model", "text": "Compare default and corporate taxation in the US and India, including dividends and treaty relief."},
        {"name": "Choose", "text": "Pick the classification and an effective date within 75 days back or 12 months ahead."},
        {"name": "File", "text": "File Form 8832 signed as required and keep the IRS acceptance letter."},
        {"name": "Follow through", "text": "Switch to Form 1120 (with Form 5472 if foreign-owned) and track the 60-month rule."}]})]

for p in PAGES:
    html = page(slug=p["slug"], title=p["title"], description=p["desc"], keywords=p["keywords"], hero_kicker=p["kicker"],
                hero_title_html=f'{p["title"]}, <em>{p["em"]}</em>', hero_lead=p["lead"], sections=p["sections"], faqs=p["faqs"],
                related=[(h, "Related", t) for h, t in p["related"]], cta_headline=p["cta_h"], cta_body=p["cta_b"], howto=p["howto"])
    write_page(p["slug"], html)
print("Batch ZZP complete")
