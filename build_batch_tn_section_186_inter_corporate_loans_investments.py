# -*- coding: utf-8 -*-
"""Batch TN (1 Dec 2026): Inter-corporate loans, guarantees, security and investments under section 186 of the Companies Act, 2013.
Statute text plus 2+ sources (ClearTax, CAclubindia, iPleaders, ICSI guidance, taxguru): investments through not more than two layers of
investment companies (s.186(1)); loans, guarantees, security and acquisitions in aggregate up to the higher of 60% of paid-up share capital,
free reserves and securities premium, or 100% of free reserves and securities premium (s.186(2)); beyond that, prior special resolution
(s.186(3)), with the proviso that a special resolution is not needed for loans, guarantees or security to a wholly owned subsidiary or joint
venture, or acquisition of a wholly owned subsidiary's securities - sources summarise this; disclosure in financial statements (s.186(4));
unanimous board resolution at a meeting and prior approval of a public financial institution where a term loan subsists (s.186(5)); no loan
at an interest rate lower than the prevailing yield on government securities closest to the tenor (s.186(7)); register in Form MBP-2
(s.186(9)); specified financing / banking / insurance and other exemptions (s.186(11)). No amounts; no fees; no penalty amounts."""
import advisory_lib as A
from advisory_lib import ul, table, call_box, sources
from build_lib import page, write_page

A.UPDATED = "Last updated: 1 December 2026."
SLUG = "section-186-companies-act-inter-corporate-loans-guarantees-investments-60-percent-limit-special-resolution-interest-rate-mbp-2-2026"

P = {
    "185": "loan-to-director-from-company-section-185-private-company-exemption-director-loan-deemed-dividend-2-22-e-2026.html",
    "rpt": "related-party-transactions-section-188-companies-act-approval-arms-length-aoc-2-wholly-owned-subsidiary-2026.html",
    "reg": "statutory-registers-minutes-private-company-india-mgt-1-section-88-mbp-2-section-186-mbp-4-section-189-minutes-section-118-30-days-2026.html",
    "ds": "downstream-investment-india-foreign-owned-company-fema-form-di-funding-rules-2026.html",
    "dpt": "form-dpt-3-return-of-deposits-india-2026.html",
    "hub": "company-corporate-actions-hub-india-2026-share-capital-sh-7-allotment-pas-3-share-transfer-directors-name-change-registered-office-conversion.html",
}
def L(k, t):
    return f'<a href="{P[k]}">{t}</a>'

C = ("WhatsApp +91 78018 87130 or email info@bharatquantumprospera.com with the latest balance sheet, the planned loan, guarantee or "
     "investment, the recipient company, and existing inter-corporate exposures. Or book a call directly.")
PAGES = [dict(
    slug=SLUG,
    title="Section 186 of the Companies Act: Inter-Corporate Loans, Guarantees and Investments (2026) - the 60% / 100% Limit, Special Resolution, Interest Rate Floor and MBP-2",
    em="group funding is routine - but above the limit it needs shareholders, and below the bond yield it is not allowed.",
    kicker="/ Private companies, group companies and foreign-owned subsidiaries &middot; Company law &middot; Updated 2026-12-01",
    lead=("<strong>Under section 186 of the Companies Act, 2013, a company can give loans, guarantees or security and make investments in other bodies corporate up to the higher of 60% of its paid-up share capital, free reserves and securities premium, or 100% of its free reserves and securities premium. "
          "Going above that needs a prior special resolution. Every such transaction needs a board resolution passed at a meeting, loans cannot carry interest below the prevailing government securities yield for a similar tenor, and details go in the MBP-2 register.</strong>"),
    sections=[
        ("/ Section 186 at a glance", "The rules.",
         table(["Rule", "Section", "What it means"], [
             ["Investment layers", "186(1)", "Not more than two layers of investment companies"],
             ["Overall limit", "186(2)", "Higher of 60% of paid-up capital + free reserves + securities premium, or 100% of free reserves + securities premium"],
             ["Above the limit", "186(3)", "Prior special resolution"],
             ["Wholly owned subsidiary / JV", "186(3) proviso", "Special resolution not needed (as summarised by sources)"],
             ["Board approval", "186(5)", "Resolution at a meeting with all directors present consenting; lender approval if a term loan subsists"],
             ["Interest rate", "186(7)", "Not lower than the prevailing yield on government securities closest to the tenor"],
             ["Register", "186(9)", "Form MBP-2 - see " + L("reg", "statutory registers")],
             ["Disclosure", "186(4)", "In the financial statements"]])
         + ul("<strong>Exemptions:</strong> section 186(11) carves out specified banking, insurance, financing and similar cases - check before relying on one.",
              "<strong>Loans to directors:</strong> covered by section 185 - see " + L("185", "loans to directors") + ".",
              "<strong>Related parties:</strong> section 188 may also apply - see " + L("rpt", "related party transactions") + ".")),
        ("/ Getting it right", "Practical checks.",
         ul("<strong>Compute headroom:</strong> from the latest audited balance sheet before each new exposure.",
            "<strong>Count everything:</strong> loans, guarantees, security and investments are aggregated.",
            "<strong>Board first:</strong> pass the resolution at a meeting, not by circulation.",
            "<strong>Set interest right:</strong> benchmark to the government securities yield for the tenor.",
            "<strong>Foreign-owned companies:</strong> investments may be downstream investment under FEMA - see " + L("ds", "downstream investment") + ".",
            "<strong>Money coming in:</strong> loans received may be deposits - see " + L("dpt", "DPT-3") + ".")
         + call_box("section 186 compliance", ["Limit and headroom computation",
                                               "Board and special resolutions",
                                               "Interest rate benchmarking",
                                               "MBP-2 register and disclosures",
                                               "FEMA review for foreign-owned groups"],
                    "Balance sheet, planned transaction, recipient, existing exposures.")
         + sources("Companies Act, 2013 section 186; Companies (Meetings of Board and its Powers) Rules, 2014; ICSI guidance; ClearTax, CAclubindia, iPleaders, taxguru, Nishith Desai Associates; site company law pages.")),
    ],
    faqs=[("What is the section 186 limit?", "The higher of 60% of paid-up share capital, free reserves and securities premium, or 100% of free reserves and securities premium."),
          ("What if the company needs to go above the limit?", "It needs a prior special resolution of shareholders under section 186(3)."),
          ("Is a special resolution needed for loans to a wholly owned subsidiary?", "Sources summarise the section 186(3) proviso as removing that need for loans, guarantees or security to a wholly owned subsidiary or joint venture."),
          ("Can a company give an interest-free inter-corporate loan?", "No. Section 186(7) bars loans at a rate below the prevailing government securities yield for a similar tenor."),
          ("Which register records section 186 transactions?", "Form MBP-2, under section 186(9)."),
          ("What should I send to start?", "WhatsApp +91 78018 87130 or email info@bharatquantumprospera.com with the balance sheet and planned transaction. Or book a call directly.")],
    related=[(P["185"], "Loans to directors - section 185"),
             (P["rpt"], "Related party transactions - section 188"),
             (P["reg"], "Statutory registers and minutes"),
             (P["hub"], "Company corporate actions hub")],
    cta_h="Planning a group loan or investment?", cta_b=C,
    keywords="section 186 companies act, inter corporate loan, inter corporate deposit limit, 60 percent paid up capital free reserves, section 186 special resolution, section 186 interest rate, mbp-2 register, loan to wholly owned subsidiary, corporate guarantee section 186, investment two layers",
    desc="Section 186 of the Companies Act: inter-corporate loans, guarantees, security and investments up to the higher of 60% of paid-up capital, free reserves and securities premium or 100% of free reserves and premium; special resolution above that; interest not below government securities yield; MBP-2.",
    howto={"name": "How to comply with section 186", "description": "Compute, approve, price, record.", "steps": [
        {"name": "Compute headroom", "text": "Apply the 60% / 100% limit to the latest accounts."},
        {"name": "Approve", "text": "Board resolution at a meeting; special resolution above the limit."},
        {"name": "Price the loan", "text": "Interest at least the government securities yield for the tenor."},
        {"name": "Record", "text": "Enter in MBP-2 and disclose in the financial statements."}]})]

for p in PAGES:
    html = page(slug=p["slug"], title=p["title"], description=p["desc"], keywords=p["keywords"], hero_kicker=p["kicker"],
                hero_title_html=f'{p["title"]}, <em>{p["em"]}</em>', hero_lead=p["lead"], sections=p["sections"], faqs=p["faqs"],
                related=[(h, "Related", t) for h, t in p["related"]], cta_headline=p["cta_h"], cta_body=p["cta_b"], howto=p["howto"])
    write_page(p["slug"], html)
print("Batch TN complete")
