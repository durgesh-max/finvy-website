# -*- coding: utf-8 -*-
"""Batch ZB (6 Dec 2026): is crowdfunding legal in India - demand sweep ac362 (6 Dec) found 'is crowdfunding illegal in india' in all 7 markets;
site had private placement, 80G, FCRA and gift-tax pages but nothing on crowdfunding.
Verified (2+ sources): donation and reward crowdfunding operate legally without sector-specific regulation, subject to the Income-tax Act, FCRA and
FEMA (iPleaders; Investindia; Razorpay; Impact Guru); equity crowdfunding has no SEBI framework and is treated as not permitted - Investindia calls
it unauthorised and unregulated, TaxGuru says prohibited; one bank blog says regulated - attributed (Investindia; TaxGuru; Mondaq on the 2014 SEBI
consultation paper; Oxford business law blog); peer-to-peer lending is regulated - platforms register with the RBI as NBFC-P2P under the 2017
directions (iPleaders; Razorpay; Investindia) - exposure caps NOT stated; private companies offering shares to many people run into the private
placement limits (site private placement page - 200 persons); 80G deduction not available for cash donations above INR 2,000 (TaxGuru; site 80G
page); gifts to individuals from non-relatives taxable above INR 50,000 in a year (site gift page) - applied as commonly described; foreign
contributions to NGOs need FCRA registration (site FCRA page). No fees."""
import advisory_lib as A
from advisory_lib import ul, table, call_box, sources
from build_lib import page, write_page

A.UPDATED = "Last updated: 6 December 2026."
SLUG = "is-crowdfunding-legal-in-india-2026-donation-reward-equity-crowdfunding-sebi-p2p-lending-rbi-tax-on-crowdfunded-money-80g-fcra"

P = {
    "pp": "private-placement-shares-section-42-pas-4-pas-3-60-days-allotment-200-persons-startup-fundraise-2026.html",
    "gift": "are-gifts-taxable-in-india-2026-50000-rule-gift-from-relatives-exempt-marriage-will-inheritance-section-56-2-x-section-92-2-m.html",
    "g80": "section-80g-donation-deduction-now-section-133-income-tax-act-2025-new-regime-not-allowed-cash-2000-limit-50-100-percent-form-10be-2026.html",
    "fcra": "fcra-registration-ngo-fc-4-annual-return-31-december-sbi-new-delhi-account-20-percent-admin-renewal-2026.html",
    "trust": "trust-registration-12ab-section-332-80g-ngo-provisional-regular-renewal-form-104-105-2026.html",
}
def L(k, t):
    return f'<a href="{P[k]}">{t}</a>'

C = ("WhatsApp +91 78018 87130 or email info@bharatquantumprospera.com with what you want to raise money for (a cause, a product, a business), "
     "whether you are an individual, NGO or company, and whether backers are in India or abroad. Or book a call directly.")
PAGES = [dict(
    slug=SLUG,
    title="Is Crowdfunding Legal in India? (2026): Donation and Reward Crowdfunding, Why Equity Crowdfunding Is Not Allowed, P2P Lending, and Tax on Crowdfunded Money",
    em="raising money from the crowd is legal - selling shares to the crowd is where it stops.",
    kicker="/ Founders, creators, NGOs, families raising medical or cause funds &middot; Fundraising and tax &middot; Updated 2026-12-06",
    lead=("<strong>Crowdfunding is legal in India for donations and rewards: individuals and NGOs raise money for causes, medical needs or creative projects, and businesses pre-sell products, without a dedicated regulator - though income tax, FCRA and FEMA rules still apply. "
          "Equity crowdfunding - offering shares to the public through an online platform - has no SEBI framework and is treated as not permitted; a private company inviting many people to buy shares also breaks the private placement limits. "
          "Lending-based crowdfunding is allowed only through peer-to-peer platforms registered with the RBI as NBFC-P2P. "
          "And the money raised has tax consequences: gifts to individuals from non-relatives above INR 50,000 a year are taxable, 80G applies only to eligible charities, and foreign donations to NGOs need FCRA registration.</strong>"),
    sections=[
        ("/ Which kind of crowdfunding is allowed", "As commonly described.",
         table(["Type", "Status in India", "Key rules"], [
             ["Donation (causes, medical)", "Legal", "Income tax on receipts; FCRA for foreign donations to NGOs"],
             ["Reward / pre-sale", "Legal", "GST and income tax as business receipts"],
             ["Equity crowdfunding", "No SEBI framework - treated as not permitted", "Private placement limits for private companies"],
             ["Lending / P2P", "Allowed through RBI-registered NBFC-P2P platforms", "RBI P2P directions"],
             ["Foreign backers", "Depends on type", "FEMA for business money; FCRA for NGO donations"]])
         + ul("<strong>Raising from many investors:</strong> see " + L("pp", "private placement rules and the 200-person limit") + ".",
              "<strong>Donations to NGOs:</strong> see " + L("g80", "80G donation deduction") + " and " + L("trust", "trust registration and 12AB") + ".",
              "<strong>Foreign donations:</strong> see " + L("fcra", "FCRA registration") + ".")),
        ("/ Tax on crowdfunded money", "What recipients should plan for.",
         ul("<strong>Individuals receiving donations:</strong> money from non-relatives above INR 50,000 in a year is generally taxable as a gift - see " + L("gift", "are gifts taxable in India") + ".",
            "<strong>NGOs:</strong> registration and exemption conditions decide whether donations are tax-free; donors claim 80G only from eligible entities.",
            "<strong>Cash donations:</strong> 80G is not available for cash donations above INR 2,000.",
            "<strong>Businesses pre-selling products:</strong> receipts are business income, with GST where registered.",
            "<strong>Keep platform statements:</strong> payouts, fees deducted and donor lists support the tax treatment.",
            "<strong>Raising for a startup?</strong> use regulated routes - angels, funds, private placement - instead of public equity crowdfunding.")
         + call_box("crowdfunding and fundraising", ["Choosing a legal fundraising route",
                                                     "Tax on donations and pre-sales",
                                                     "NGO registration, 12AB, 80G and FCRA",
                                                     "Private placement for startups",
                                                     "Income tax returns for recipients"],
                    "Purpose, entity type, backers location.")
         + sources("iPleaders; Investindia; Razorpay; Impact Guru; TaxGuru; Mondaq on the SEBI crowdfunding consultation paper; University of Oxford business law blog; RBI Master Directions for NBFC-P2P (2017); Income-tax Act 2025 (gifts, 80G equivalent); FCRA 2010; site guides on private placement, 80G and FCRA.")),
    ],
    faqs=[("Is crowdfunding legal in India?", "Yes for donation and reward crowdfunding; equity crowdfunding has no SEBI framework and is treated as not permitted; lending only through RBI-registered P2P platforms."),
          ("Can a startup raise money by selling shares on a crowdfunding website?", "No - public equity crowdfunding is not permitted, and private companies must stay within the private placement limits."),
          ("Is money received through crowdfunding taxable?", "For individuals, donations from non-relatives above INR 50,000 a year are generally taxable as gifts; for businesses, pre-sale receipts are income."),
          ("Can donors claim 80G for crowdfunding donations?", "Only when the recipient is an eligible registered charity, and not for cash donations above INR 2,000."),
          ("Can an NGO accept crowdfunding from abroad?", "Foreign contributions to NGOs need FCRA registration or prior permission."),
          ("What should I send to start?", "WhatsApp +91 78018 87130 or email info@bharatquantumprospera.com with the purpose and entity type. Or book a call directly.")],
    related=[(P["pp"], "Private placement and the 200-person limit"),
             (P["gift"], "Are gifts taxable in India"),
             (P["g80"], "80G donation deduction"),
             (P["fcra"], "FCRA registration for NGOs")],
    cta_h="Planning to crowdfund?", cta_b=C,
    keywords="is crowdfunding legal in india, is crowdfunding illegal in india, equity crowdfunding india sebi, donation crowdfunding india tax, crowdfunding tax india, p2p lending rbi nbfc-p2p, crowdfunding for startup india, crowdfunding 80g, crowdfunding fcra, medical crowdfunding tax india",
    desc="Is crowdfunding legal in India (2026)? Donation and reward crowdfunding yes; equity crowdfunding has no SEBI framework and is treated as not permitted; P2P lending only via RBI NBFC-P2P platforms; donations from non-relatives above INR 50,000 taxable for individuals; 80G and FCRA rules apply.",
    howto={"name": "How to crowdfund legally in India", "description": "Choose, structure, comply, report.", "steps": [
        {"name": "Choose", "text": "Pick donation, reward or regulated lending - not public equity."},
        {"name": "Structure", "text": "Decide whether an individual, NGO or company receives the money."},
        {"name": "Comply", "text": "Check 80G, FCRA, GST and private placement rules for that structure."},
        {"name": "Report", "text": "Record receipts and report them correctly in tax returns."}]})]

for p in PAGES:
    html = page(slug=p["slug"], title=p["title"], description=p["desc"], keywords=p["keywords"], hero_kicker=p["kicker"],
                hero_title_html=f'{p["title"]}, <em>{p["em"]}</em>', hero_lead=p["lead"], sections=p["sections"], faqs=p["faqs"],
                related=[(h, "Related", t) for h, t in p["related"]], cta_headline=p["cta_h"], cta_body=p["cta_b"], howto=p["howto"])
    write_page(p["slug"], html)
print("Batch ZB complete")
