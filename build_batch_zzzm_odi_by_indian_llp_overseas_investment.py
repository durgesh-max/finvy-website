# -*- coding: utf-8 -*-
"""Batch ZZZM (7 Dec 2026): ODI by an Indian LLP (and partnership firms) under the Overseas Investment Rules 2022 - who can invest, net worth for LLPs,
the 400% limit, eligible foreign entities, restricted sectors, filings - priority sweep ac396 (7 Dec) found 'odi llp' in all 7 markets (coverage 0.50);
site ODI pages mention LLPs only for Form FLA (user priority: FEMA consultant, startup advisory).
Verified / sourced: under the FEM (Overseas Investment) Rules, 2022, 'Indian entity' includes a company, body corporate, LLP and registered
partnership firm; net worth of an LLP or registered partnership firm is the partners' capital contribution plus undistributed profits, after
deductions; total financial commitment is limited to 400% of the Indian entity's net worth as per the last audited balance sheet (not older than 18
months), beyond which approval is needed; ODI in strategic sectors may be in unincorporated entities; Indian entities, including LLPs and firms,
cannot invest in a foreign entity engaged in real estate (trading of land) or gambling (RBI OI Rules text; Income Tax Department copy; EY; Nishith
Desai; ICSI; Taxmann; Razorpay). ODI otherwise generally into foreign entities with limited liability - stated generally. Form FC / APR / FLA per site
ODI pages. No fees."""
import advisory_lib as A
from advisory_lib import ul, table, call_box, sources
from build_lib import page, write_page

A.UPDATED = "Last updated: 7 December 2026."
SLUG = "odi-by-indian-llp-partnership-firm-overseas-investment-rules-2022-net-worth-400-percent-limit-foreign-subsidiary-restricted-sectors-filings"

P = {
    "odi": "ca-for-fema-odi-compliance.html",
    "comp": "fema-compounding-odi-rbi-regional-office-uin-circular-28-october-2026.html",
    "overseas": "overseas-incorporation-guide-indian-founder.html",
    "uae": "set-up-company-in-dubai-uae-from-india-odi-lrs-poem-corporate-tax-2026.html",
    "tri": "triangular-structure-indian-founders-us-parent-indian-subsidiary-odi-schedule-iii-2026.html",
    "consult": "fema-consultant-india-fdi-odi-nri-rbi-filings-compounding-mumbai-delhi-bangalore-pune-hyderabad-chennai-2026.html",
    "usinc": "us-incorporation-for-indian-founders.html",
}
def L(k, t):
    return f'<a href="{P[k]}">{t}</a>'

C = ("WhatsApp +91 78018 87130 or email info@bharatquantumprospera.com with the LLP's latest audited balance sheet, the country and business of the "
     "planned foreign entity, the amount and form of investment (equity, loan, guarantee), and your AD bank. Or book a call directly.")
PAGES = [dict(
    slug=SLUG,
    title="ODI by an Indian LLP (2026): How LLPs and Partnership Firms Invest Abroad under the Overseas Investment Rules 2022 - Net Worth, the 400% Limit, Eligible Foreign Entities, Restricted Sectors and Filings",
    em="an LLP can set up or buy a foreign subsidiary - its limit is measured on partners' capital plus undistributed profits.",
    kicker="/ Indian LLPs and partnership firms expanding abroad, founders choosing an Indian investing vehicle &middot; FEMA &middot; Updated 2026-12-07",
    lead=("<strong>Under the Foreign Exchange Management (Overseas Investment) Rules, 2022, an 'Indian entity' that can make overseas direct investment (ODI) includes a company, a body corporate, a limited liability partnership and a registered partnership firm. "
          "For an LLP or firm, net worth is the partners' capital contribution plus undistributed profits, after deductions, as shown in the last audited balance sheet (not older than 18 months); total financial commitment abroad is limited to 400% of that net worth, beyond which approval is needed. "
          "ODI is generally made into foreign entities with limited liability, while strategic sectors also allow unincorporated entities; Indian entities, including LLPs and firms, cannot invest in a foreign entity engaged in real estate (trading of land) or gambling. "
          "The usual ODI reporting through the AD bank (Form FC), annual performance reports and the FLA return then apply. CA Durgesh Chavda's team structures LLP overseas investments and handles the FEMA filings.</strong>"),
    sections=[
        ("/ ODI by an LLP at a glance", "As set out in the OI Rules 2022 and practitioner guides.",
         table(["Point", "Position"], [
             ["Who can invest", "Indian companies, bodies corporate, LLPs and registered partnership firms"],
             ["LLP net worth", "Partners' capital contribution plus undistributed profits, after deductions"],
             ["Balance sheet", "Last audited, not older than 18 months"],
             ["Financial commitment limit", "400% of net worth; beyond needs approval"],
             ["Foreign entity", "Generally limited liability; unincorporated allowed in strategic sectors"],
             ["Not allowed", "Foreign entities in real estate (trading of land) or gambling"],
             ["Reporting", "Form FC via AD bank, annual performance report, FLA return"]])
         + ul("<strong>ODI compliance in detail:</strong> see " + L("odi", "FEMA ODI compliance") + ".",
              "<strong>Late filings:</strong> see " + L("comp", "ODI compounding") + ".")),
        ("/ Practical points for LLPs", "Plan the structure before remitting.",
         ul("<strong>Check net worth early:</strong> partners' capital and retained profits set the ceiling - losses reduce it.",
            "<strong>Choose the destination:</strong> see " + L("overseas", "overseas incorporation guide") + ", " + L("uae", "UAE company from India") + " and " + L("usinc", "US incorporation for Indian founders") + ".",
            "<strong>Round-tripping:</strong> structures where the foreign entity invests back into India need care - see " + L("tri", "triangular structures") + ".",
            "<strong>LLP agreement:</strong> confirm the LLP agreement and partners' approvals permit the investment.",
            "<strong>Tax:</strong> plan foreign tax, Indian tax on income received and transfer pricing on dealings with the foreign entity.",
            "<strong>Help:</strong> see " + L("consult", "FEMA consultant") + ".")
         + call_box("ODI for LLPs and firms", ["Net worth and limit calculation",
                                                "Structure and destination planning",
                                                "Form FC and AD bank documentation",
                                                "Annual performance report and FLA",
                                                "Compounding of past gaps"],
                    "Balance sheet, destination, amount, AD bank.")
         + sources("Foreign Exchange Management (Overseas Investment) Rules, 2022 (RBI text and Income Tax Department copy); RBI Master Direction - Overseas Investment; EY, Nishith Desai, ICSI, Taxmann and Razorpay guides to the 2022 framework; site guides on FEMA ODI compliance.")),
    ],
    faqs=[("Can an Indian LLP make overseas direct investment?", "Yes. The Overseas Investment Rules 2022 include LLPs and registered partnership firms in the definition of 'Indian entity' that can make ODI."),
          ("How is an LLP's net worth calculated for ODI?", "Partners' capital contribution plus undistributed profits, after deductions, as per the last audited balance sheet not older than 18 months."),
          ("How much can an LLP invest abroad?", "Total financial commitment up to 400% of net worth; beyond that, approval is needed."),
          ("Can an LLP invest in a foreign LLP or partnership?", "ODI is generally into foreign entities with limited liability; unincorporated entities are allowed in strategic sectors - check the specific structure."),
          ("Which sectors are not allowed?", "Indian entities cannot invest in foreign entities engaged in real estate (trading of land) or gambling."),
          ("What should I send to start?", "WhatsApp +91 78018 87130 or email info@bharatquantumprospera.com with the LLP balance sheet and investment plan. Or book a call directly.")],
    related=[(P["odi"], "FEMA ODI compliance"),
             (P["overseas"], "Overseas incorporation guide"),
             (P["comp"], "ODI compounding"),
             (P["consult"], "FEMA consultant")],
    cta_h="Investing abroad through an LLP?", cta_b=C,
    keywords="odi llp, odi by llp india, overseas investment by llp, llp foreign subsidiary india, overseas investment rules 2022 llp, llp net worth odi 400 percent, partnership firm odi, odi in foreign llp, fema odi llp form fc, indian llp invest abroad",
    desc="ODI by an Indian LLP (2026): LLPs and registered partnership firms are 'Indian entities' under the OI Rules 2022; net worth = partners' capital plus undistributed profits; financial commitment up to 400% of net worth; limited-liability foreign entities (unincorporated in strategic sectors); no real estate trading or gambling; Form FC, APR and FLA.",
    howto={"name": "How an Indian LLP makes overseas direct investment", "description": "Measure, structure, report, maintain.", "steps": [
        {"name": "Measure", "text": "Work out net worth from the last audited balance sheet and the 400% limit."},
        {"name": "Structure", "text": "Choose an eligible foreign entity and sector, and approve the investment under the LLP agreement."},
        {"name": "Report", "text": "Remit through the AD bank with Form FC and the required documents."},
        {"name": "Maintain", "text": "File annual performance reports and the FLA return, and track tax and transfer pricing."}]})]

for p in PAGES:
    html = page(slug=p["slug"], title=p["title"], description=p["desc"], keywords=p["keywords"], hero_kicker=p["kicker"],
                hero_title_html=f'{p["title"]}, <em>{p["em"]}</em>', hero_lead=p["lead"], sections=p["sections"], faqs=p["faqs"],
                related=[(h, "Related", t) for h, t in p["related"]], cta_headline=p["cta_h"], cta_body=p["cta_b"], howto=p["howto"])
    write_page(p["slug"], html)
print("Batch ZZZM complete")
