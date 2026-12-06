# -*- coding: utf-8 -*-
"""Batch ZL (6 Dec 2026): can an LLP give a loan to a company or a partner - demand sweep ac370 (6 Dec, 'entity can' seeds) found 'llp can give
loan to company', 'llp can give loan to partner' in all 7 markets; site had no page on LLP lending or borrowing.
Verified / attributed: the LLP Act 2008 has no lending restriction like sections 185 / 186 of the Companies Act, so the LLP agreement governs -
commonly stated (practitioner commentary: Kanakkupillai, TaxGuru, ICSI material) - stated as commonly understood; whether a private company
receiving a loan from an LLP is accepting a deposit is DISPUTED - many practitioners treat it as not covered by the company / body corporate
exclusion in Rule 2(1)(c) of the Companies (Acceptance of Deposits) Rules 2014, unless an exclusion such as the LLP being a member applies, while
others argue an LLP is a body corporate (TaxGuru Q&A; CAclubindia; CS forum) - attributed both ways; whether sections 185 / 186 cover loans by a
company to an LLP is also debated - attributed; interest paid by an LLP to a partner (on capital or loan) is deductible up to 12% simple if
authorised by the LLP agreement, excess disallowed, and taxable for the partner to the extent allowed (Kanakkupillai; ITAT orders; old section
40(b)) - new-Act number NOT stated; deemed dividend rules apply to loans by closely held companies, not LLPs, but a company lending to an LLP
in which a shareholder has substantial interest is a risk area (ITAT Windlass Steel Crafts LLP; caclubindia); cash loan threshold NOT stated
- banking channel advised. Site pages linked for section 185, 186, DPT-3, family loans. No fees."""
import advisory_lib as A
from advisory_lib import ul, table, call_box, sources
from build_lib import page, write_page

A.UPDATED = "Last updated: 6 December 2026."
SLUG = "can-llp-give-loan-to-company-or-partner-india-2026-llp-act-no-185-186-deposit-rules-debate-interest-12-percent-deemed-dividend-risk"

P = {
    "s185": "loan-to-director-from-company-section-185-private-company-exemption-director-loan-deemed-dividend-2-22-e-2026.html",
    "s186": "section-186-companies-act-inter-corporate-loans-guarantees-investments-60-percent-limit-special-resolution-interest-rate-mbp-2-2026.html",
    "dpt3": "form-dpt-3-return-of-deposits-india-2026.html",
    "family": "loan-from-family-relatives-taxable-india-section-68-69-69a-unexplained-cash-credit-269ss-gift-vs-loan-2026.html",
    "llpvs": "which-is-better-llp-vs-private-limited-india.html",
    "llpfile": "llp-annual-filing-form-11-form-8-due-date-fees-late-fee-first-year-status-2026.html",
}
def L(k, t):
    return f'<a href="{P[k]}">{t}</a>'

C = ("WhatsApp +91 78018 87130 or email info@bharatquantumprospera.com with who is lending to whom (LLP, company, partner, director), how "
     "the parties are related, the amount band, interest terms and what the LLP agreement says. Or book a call directly.")
PAGES = [dict(
    slug=SLUG,
    title="Can an LLP Give a Loan to a Company or a Partner in India (2026)? LLP Act Rules, the Deposit Rules Debate, Interest Up to 12%, and Deemed Dividend Risk",
    em="the LLP side is flexible - the risk usually sits with the company receiving or giving the money.",
    kicker="/ LLP partners, founders running an LLP and a company together, CFOs and family businesses &middot; LLP and company law &middot; Updated 2026-12-06",
    lead=("<strong>The LLP Act 2008 does not contain lending restrictions like sections 185 and 186 of the Companies Act, so an LLP can generally lend to a partner, a company or another business as its LLP agreement allows. "
          "The harder question is on the other side: whether a private company that borrows from an LLP is accepting a deposit. Practitioners differ - many treat a loan from an LLP as outside the company-to-company exemption in the deposit rules unless another exclusion applies, such as the LLP being a member, while others argue an LLP counts as a body corporate. "
          "On tax, interest an LLP pays a partner is deductible up to 12% simple interest if the LLP agreement authorises it, and deemed dividend rules apply to company loans rather than LLP loans - though a company lending to an LLP controlled by its shareholders is a known risk area. "
          "Document every loan and route it through the bank.</strong>"),
    sections=[
        ("/ Who can lend to whom", "As commonly understood.",
         table(["Transaction", "Main question", "Position"], [
             ["LLP lends to its partner", "Allowed by the LLP agreement?", "Generally permitted; no Companies Act style restriction"],
             ["Partner lends to the LLP", "Interest deduction", "Deductible up to 12% simple if authorised; excess disallowed"],
             ["LLP lends to a private company", "Is it a deposit for the company?", "Views differ - many treat it as a deposit unless an exclusion applies; get advice"],
             ["Company lends to an LLP", "Sections 185 / 186 and deemed dividend", "Debated coverage; deemed dividend risk if shareholders hold substantial interest in the LLP"],
             ["LLP lends to another LLP", "LLP agreements of both", "Generally permitted; document terms"],
             ["Any loan in cash", "Cash loan limits under income tax", "Avoid - use banking channels"]])
         + ul("<strong>Company loans to directors:</strong> see " + L("s185", "section 185 and director loans") + ".",
              "<strong>Inter-corporate loans:</strong> see " + L("s186", "section 186 limits") + ".",
              "<strong>Deposits reporting:</strong> see " + L("dpt3", "Form DPT-3") + ".")),
        ("/ Getting it right in practice", "Documents and tax.",
         ul("<strong>LLP agreement:</strong> check it allows lending and borrowing, and records interest on partner loans and capital.",
            "<strong>Loan agreement:</strong> amount, interest, repayment and security in writing, approved as the agreement requires.",
            "<strong>Company borrowing from an LLP:</strong> take a view on the deposit rules before receiving funds; making the LLP a member is one route sometimes used.",
            "<strong>Interest and TDS:</strong> interest paid may need TDS, and partner interest above the allowed rate is added back in the LLP.",
            "<strong>Genuineness:</strong> the lender's source and capacity should be clear - see " + L("family", "loan from family and unexplained credits") + ".",
            "<strong>Choosing a structure:</strong> see " + L("llpvs", "LLP vs private limited") + " and " + L("llpfile", "LLP annual filings") + ".")
         + call_box("LLP and company loans", ["Review of LLP agreement and loan terms",
                                              "Deposit rules view for the borrowing company",
                                              "Section 185 / 186 and deemed dividend check",
                                              "Interest, TDS and partner remuneration limits",
                                              "Board, partner approvals and filings"],
                    "Parties, relationship, amount band, terms.")
         + sources("Limited Liability Partnership Act 2008; Companies Act 2013 sections 185, 186 and 73 with the Companies (Acceptance of Deposits) Rules 2014; practitioner commentary (TaxGuru, CAclubindia, Kanakkupillai, Taxmann); ITAT orders on partner interest and on deemed dividend for LLP advances (including Windlass Steel Crafts LLP); site guides on section 185, section 186 and DPT-3.")),
    ],
    faqs=[("Can an LLP give a loan to a company?", "The LLP Act does not restrict it, but the company should check whether the loan is a deposit under the deposit rules - practitioners differ, and many treat it as a deposit unless an exclusion applies."),
          ("Can an LLP give a loan to its partner?", "Generally yes, if the LLP agreement allows it; deemed dividend rules apply to company loans, not LLP loans."),
          ("Is interest on a partner loan to an LLP deductible?", "Yes, up to 12% simple interest if authorised by the LLP agreement; any excess is disallowed for the LLP."),
          ("Can a company give a loan to an LLP?", "It may, subject to sections 185 and 186 where they apply; if shareholders hold substantial interest in the LLP, deemed dividend is a risk."),
          ("Can LLP loans be given in cash?", "Avoid cash; loans and repayments should go through banking channels to stay within income-tax cash limits."),
          ("What should I send to start?", "WhatsApp +91 78018 87130 or email info@bharatquantumprospera.com with the parties and terms. Or book a call directly.")],
    related=[(P["s185"], "Section 185 - loans to directors"),
             (P["s186"], "Section 186 - inter-corporate loans"),
             (P["dpt3"], "Form DPT-3 return of deposits"),
             (P["llpvs"], "LLP vs private limited")],
    cta_h="Moving money between an LLP and a company?", cta_b=C,
    keywords="can llp give loan to company, can llp give loan to partner, loan from llp to private company deposit, llp loan rules india, interest on partner loan llp 12 percent, deemed dividend llp, company loan to llp section 185, llp borrowing from partners, llp inter corporate loan, llp loan agreement india",
    desc="Can an LLP give a loan to a company or partner (2026)? The LLP Act has no section 185 / 186 style limits; whether a company borrowing from an LLP takes a deposit is disputed; partner interest deductible up to 12%; deemed dividend risk on company loans to LLPs.",
    howto={"name": "How to structure a loan between an LLP and a company or partner", "description": "Check, document, tax, route.", "steps": [
        {"name": "Check", "text": "Check the LLP agreement and, for companies, sections 185, 186 and the deposit rules."},
        {"name": "Document", "text": "Sign a loan agreement with amount, interest, repayment and approvals."},
        {"name": "Tax", "text": "Apply TDS on interest, the 12% partner interest limit and deemed dividend checks."},
        {"name": "Route", "text": "Pay and repay only through banking channels and record it in both sets of books."}]})]

for p in PAGES:
    html = page(slug=p["slug"], title=p["title"], description=p["desc"], keywords=p["keywords"], hero_kicker=p["kicker"],
                hero_title_html=f'{p["title"]}, <em>{p["em"]}</em>', hero_lead=p["lead"], sections=p["sections"], faqs=p["faqs"],
                related=[(h, "Related", t) for h, t in p["related"]], cta_headline=p["cta_h"], cta_body=p["cta_b"], howto=p["howto"])
    write_page(p["slug"], html)
print("Batch ZL complete")
