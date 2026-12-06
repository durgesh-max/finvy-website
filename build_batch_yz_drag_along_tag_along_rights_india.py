# -*- coding: utf-8 -*-
"""Batch YZ (6 Dec 2026): drag-along and tag-along rights in India - demand sweep ac362 (6 Dec, startup-funding seeds) found 'drag along tag along
rights / meaning / clause / clause sample / provisions / difference' in all 7 markets; site's VC term sheet page mentions them only in passing.
Verified (2+ sources): drag-along lets a majority (or specified investors) force minority holders to sell on the same terms in an exit; tag-along
lets minority holders join a sale by the majority on the same terms (iPleaders; Lawsikho; Mondaq; Nishith Desai); they are contractual and not
named in the Companies Act 2013, but section 58(2) treats contracts or arrangements between two or more persons in respect of transfer of
securities as enforceable as a contract (iPleaders; TaxGuru; Vinod Kothari paper); the Supreme Court in V.B. Rangaraj (1992) held that
restrictions not in the articles are not binding on the company, and practitioners still advise mirroring SHA terms in the articles; Vodafone (2012)
treated such rights as contractual - commentators differ on how far that goes - attributed (iPleaders; Global Law Experts; Mondaq; JGU paper);
SEBI rules for listed companies differ (TaxGuru SEBI article) - not detailed. Cross-border: transfers between residents and non-residents follow
FEMA pricing guidelines and FC-TRS reporting (site pages); capital gains on exit per site pages. No fees."""
import advisory_lib as A
from advisory_lib import ul, table, call_box, sources
from build_lib import page, write_page

A.UPDATED = "Last updated: 6 December 2026."
SLUG = "drag-along-tag-along-rights-india-2026-meaning-difference-clause-enforceability-shareholders-agreement-articles-section-58-fema-pricing"

P = {
    "ts": "vc-term-sheet-india-key-terms.html",
    "conv": "convertible-instruments-india-ccd-ccps.html",
    "fctrs": "form-fc-trs-filing-checklist-india-2026.html",
    "val": "fema-valuation-report-india-foreign-investment-fair-value-validity-90-days-2026.html",
    "buyback": "buyback-of-shares-by-private-company-india-2026-section-68-process-board-special-resolution-10-25-percent-sh-8-sh-9-sh-11-tax-capital-gains.html",
}
def L(k, t):
    return f'<a href="{P[k]}">{t}</a>'

C = ("WhatsApp +91 78018 87130 or email info@bharatquantumprospera.com with the stage of the deal, who holds what, whether any investor is "
     "outside India and the draft clauses you are negotiating. Or book a call directly.")
PAGES = [dict(
    slug=SLUG,
    title="Drag-Along and Tag-Along Rights in India (2026): Meaning, Difference, Sample Clause Points, Enforceability Under the Shareholders Agreement and Articles, and FEMA Pricing",
    em="exit clauses decide who can force a sale and who can join one - put them where they will be enforced.",
    kicker="/ Founders, angel and VC investors, family companies, Indian subsidiaries &middot; Shareholder agreements &middot; Updated 2026-12-06",
    lead=("<strong>A drag-along right lets the majority - or specified investors - require the other shareholders to sell on the same terms when a buyer wants the whole company; a tag-along right lets minority shareholders join a sale by the majority on the same terms, so they are not left behind. "
          "Neither is named in the Companies Act 2013, but section 58(2) makes agreements between shareholders on transferring securities enforceable as contracts. "
          "The Supreme Court's V.B. Rangaraj decision held that transfer restrictions not in the articles do not bind the company, so practitioners mirror these clauses in the articles of association; how far later rulings soften that is debated. "
          "Where a foreign investor buys or sells, FEMA pricing rules and FC-TRS reporting apply, and every exit has a tax computation behind it.</strong>"),
    sections=[
        ("/ Drag-along vs tag-along", "Side by side.",
         table(["Point", "Drag-along", "Tag-along"], [
             ["Who benefits", "Majority / lead investors wanting a clean exit", "Minority holders wanting the same deal"],
             ["What it does", "Forces others to sell on the same terms", "Lets others join the sale on the same terms"],
             ["Typical trigger", "Offer for 100% or a set threshold", "Majority selling control or a set stake"],
             ["Key negotiation points", "Threshold, minimum price, time window, liabilities", "Pro-rata share, same price and terms, notice period"],
             ["Legal basis", "Contract - section 58(2); mirror in articles", "Contract - section 58(2); mirror in articles"]])
         + ul("<strong>Other term sheet clauses:</strong> see " + L("ts", "VC term sheet key terms in India") + ".",
              "<strong>Instruments investors hold:</strong> see " + L("conv", "CCDs and CCPS") + ".",
              "<strong>Other exit routes:</strong> see " + L("buyback", "buyback of shares by a private company") + ".")),
        ("/ Making the clauses work", "Practical points.",
         ul("<strong>Mirror in the articles:</strong> amend the articles by special resolution so the company is bound, not just the signatories.",
            "<strong>Define the price and terms:</strong> same consideration per share, treatment of different share classes, liability caps.",
            "<strong>Set thresholds and timelines:</strong> notice periods, acceptance windows and what happens on default.",
            "<strong>Foreign investors:</strong> transfers between residents and non-residents follow FEMA pricing - see " + L("val", "FEMA valuation report") + " and " + L("fctrs", "Form FC-TRS") + ".",
            "<strong>Tax on exit:</strong> capital gains for each seller; withholding where a non-resident sells.",
            "<strong>Listed companies:</strong> SEBI takeover rules change the picture - get specific advice.")
         + call_box("exits and shareholder agreements", ["Exit clause review with your lawyer",
                                                         "Valuation and FEMA pricing",
                                                         "FC-TRS and transfer filings",
                                                         "Capital gains and withholding computation",
                                                         "Due diligence for buyers and sellers"],
                    "Deal stage, cap table, foreign holders.")
         + sources("Companies Act 2013 section 58(2); Supreme Court in V.B. Rangaraj v. V.B. Gopalakrishnan (1992) and later rulings as summarised by iPleaders, Mondaq, Global Law Experts and a JGU paper; Lawsikho; Nishith Desai; TaxGuru; Vinod Kothari &amp; Co; FEMA (Non-Debt Instruments) Rules 2019 pricing guidelines (site guides).")),
    ],
    faqs=[("What is a drag-along right?", "A clause that lets the majority or specified investors require other shareholders to sell their shares on the same terms when a buyer wants the whole company."),
          ("What is a tag-along right?", "A clause that lets minority shareholders join a sale by the majority on the same price and terms."),
          ("Are drag-along and tag-along rights enforceable in India?", "They are contractual rights enforceable between the parties under section 58(2) of the Companies Act; to bind the company, they are usually mirrored in the articles of association."),
          ("Do the clauses need to be in the articles of association?", "The V.B. Rangaraj ruling held that transfer restrictions outside the articles do not bind the company, so practitioners put them in the articles; later rulings are read differently."),
          ("What changes if a foreign investor is involved?", "Transfers between residents and non-residents must follow FEMA pricing guidelines and be reported in Form FC-TRS."),
          ("What should I send to start?", "WhatsApp +91 78018 87130 or email info@bharatquantumprospera.com with the deal stage and cap table. Or book a call directly.")],
    related=[(P["ts"], "VC term sheet key terms"),
             (P["conv"], "CCDs and CCPS"),
             (P["fctrs"], "Form FC-TRS checklist"),
             (P["buyback"], "Buyback of shares by a private company")],
    cta_h="Negotiating exit clauses?", cta_b=C,
    keywords="drag along tag along rights, drag along tag along meaning, drag along tag along clause, difference between drag along and tag along, tag along rights india, drag along rights india enforceability, shareholders agreement articles of association section 58(2), vb rangaraj case, fema pricing share transfer exit, drag along clause sample",
    desc="Drag-along and tag-along rights in India (2026): drag-along forces minority holders to sell on the same terms, tag-along lets them join a majority sale; contractual under section 58(2) of the Companies Act; mirror in the articles after V.B. Rangaraj; FEMA pricing and FC-TRS for foreign investors.",
    howto={"name": "How to set up enforceable drag-along and tag-along rights", "description": "Draft, mirror, price, report.", "steps": [
        {"name": "Draft", "text": "Set thresholds, price terms, timelines and liabilities in the shareholders agreement."},
        {"name": "Mirror", "text": "Amend the articles of association by special resolution to include the clauses."},
        {"name": "Price", "text": "For foreign holders, check the FEMA pricing guidelines on any transfer."},
        {"name": "Report", "text": "File FC-TRS and work out capital gains when the right is exercised."}]})]

for p in PAGES:
    html = page(slug=p["slug"], title=p["title"], description=p["desc"], keywords=p["keywords"], hero_kicker=p["kicker"],
                hero_title_html=f'{p["title"]}, <em>{p["em"]}</em>', hero_lead=p["lead"], sections=p["sections"], faqs=p["faqs"],
                related=[(h, "Related", t) for h, t in p["related"]], cta_headline=p["cta_h"], cta_body=p["cta_b"], howto=p["howto"])
    write_page(p["slug"], html)
print("Batch YZ complete")
