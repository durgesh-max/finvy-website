# -*- coding: utf-8 -*-
"""Batch VO (1 Dec 2026): Travel agents and tour operators - income tax and TCS duties. Verified: seller of an overseas tour programme package
collects TCS at a flat 2% irrespective of amount from 1 April 2026 (earlier 5% up to INR 10 lakh, 20% above) (Business Today April 2026;
Goodreturns; ClearTax; Patron Accounting; site TCS page and 2026 hub, now section 394 of the Income-tax Act 2025); seller files quarterly
TCS returns and buyer claims credit in the return (ClearTax; BankBazaar). Return form number NOT stated (renumbered under the 2025 Act).
GST: tour packages 5% without credit or 18% with credit; air ticket and hotel booking commission 18% on the fee; rule 32(3) valuation (site
travel GST page). Income tax: 44AD excludes commission / brokerage and agency business (statute) - commission income from airlines and
hotels outside 44AD; package margin business income; TDS on commission 2% above INR 20,000 from 1 April 2025 (site agent page). No fees."""
import advisory_lib as A
from advisory_lib import ul, table, call_box, sources
from build_lib import page, write_page

A.UPDATED = "Last updated: 1 December 2026."
SLUG = "travel-agent-tour-operator-tax-india-2026-tcs-2-percent-overseas-tour-package-section-394-commission-income-44ad-not-allowed-gst-5-percent-package-18-percent-commission"

P = {
    "tgst": "gst-on-travel-agent-tour-operator-india-5-percent-without-itc-18-percent-air-ticket-rule-32-3-hotel-booking-commission-2026.html",
    "tcs": "tcs-20-foreign-remittance-lrs-india-2026.html",
    "agent": "income-tax-for-insurance-agents-and-real-estate-agents-india-commission-income-44ad-not-allowed-194d-2-percent-194h-tds-expenses-itr-3-2026.html",
    "hub26": "budget-2026-finance-act-2026-income-tax-rules-2026-what-changed-for-individuals-slabs-unchanged-new-act-buyback-dividend-perquisites-pan-hub.html",
    "refund": "tcs-refund-foreign-remittance-lrs-how-to-claim-itr-employer-2026.html",
    "books": "books-of-accounts-for-sole-proprietorship-india-section-44aa-limits-2-5-lakh-25-lakh-specified-profession-rule-6f-retention-penalty-271a-2026.html",
    "biz": "business-owner-professional-tax-hub-india-2026-presumptive-44ad-44ada-44ae-books-44aa-tax-audit-form-26-doctors-lawyers-shop-owners.html",
}
def L(k, t):
    return f'<a href="{P[k]}">{t}</a>'

C = ("WhatsApp +91 78018 87130 or email info@bharatquantumprospera.com with your income mix (packages, airline and hotel commission, visa "
     "services), TCS collected, Form 26AS / AIS, bank statements and any notice received. Or book a call directly.")
PAGES = [dict(
    slug=SLUG,
    title="Travel Agent and Tour Operator Tax in India 2026: TCS at a Flat 2% on Overseas Tour Packages, Commission Income and 44AD, and GST on Packages and Bookings",
    em="overseas package TCS is now a flat 2% - and commission income stays outside 44AD.",
    kicker="/ Travel agents, tour operators and holiday package sellers &middot; Income tax, TCS and GST &middot; Updated 2026-12-01",
    lead=("<strong>From 1 April 2026, a travel agent or tour operator selling an overseas tour programme package must collect TCS at a flat 2% of the amount, with no threshold (earlier 5% up to INR 10 lakh and 20% above), under section 394 of the Income-tax Act, 2025, file quarterly TCS returns, and the customer claims the credit in their return. "
          "Commission earned from airlines and hotels is outside presumptive section 44AD, which excludes commission and agency business, while package margins are business income. "
          "For GST, tour packages are 5% without input tax credit or 18% with credit, and booking commission is 18% on the fee.</strong>"),
    sections=[
        ("/ The rules at a glance", "TCS, income tax and GST.",
         table(["Topic", "Rule"], [
             ["TCS on overseas tour packages", "Flat 2% from 1 April 2026, no threshold (earlier 5% / 20%)"],
             ["Who collects", "The seller of the overseas tour programme package"],
             ["TCS returns", "Quarterly; customer claims credit in the return"],
             ["Commission income", "Business income - outside 44AD"],
             ["TDS on commission received", "2% above INR 20,000 a year from 1 April 2025"],
             ["Package margin", "Business income; books usually needed if commission income is significant"],
             ["GST on tour packages", "5% without input tax credit or 18% with credit"],
             ["GST on booking commission", "18% on the fee; special valuation for air tickets (rule 32(3))"]])
         + ul("<strong>GST details:</strong> see " + L("tgst", "GST on travel agents and tour operators") + ".",
              "<strong>TCS for customers:</strong> see " + L("tcs", "TCS on LRS and tour packages") + " and " + L("refund", "claiming TCS credit") + ".",
              "<strong>Other 2026 changes:</strong> see " + L("hub26", "what changed in 2026") + ".")),
        ("/ What travel businesses should do", "Practical points.",
         ul("<strong>Update invoicing:</strong> apply the flat 2% TCS on overseas packages billed from 1 April 2026.",
            "<strong>Deposit and report TCS:</strong> deposit on time and file quarterly returns so customers get credit.",
            "<strong>Split income streams:</strong> keep package sales, airline and hotel commission and visa service fees separate.",
            "<strong>Books of accounts:</strong> commission earners above the limits need books - see " + L("books", "books of accounts") + ".",
            "<strong>Reconcile TDS:</strong> match commission TDS with Form 26AS / AIS - see " + L("agent", "commission income tax") + ".",
            "<strong>Foreign suppliers:</strong> payments abroad for hotels and ground services may raise TDS and GST questions - take advice.")
         + call_box("travel agent tax", ["TCS collection and returns",
                                         "Commission vs package income review",
                                         "GST scheme choice for packages",
                                         "Books and income tax return",
                                         "Notice replies"],
                    "Income mix, TCS collected, Form 26AS / AIS, statements, notices.")
         + sources("Income-tax Act, 2025 section 394 (TCS) and Income-tax Act, 1961 sections 44AD, 206C(1G); Finance Act 2026 (TCS on overseas tour packages); CGST Rules rule 32(3); Business Today, Goodreturns, ClearTax, Patron Accounting, BankBazaar.")),
    ],
    faqs=[("What is the TCS rate on overseas tour packages from 1 April 2026?", "A flat 2% of the amount, with no threshold; earlier it was 5% up to INR 10 lakh and 20% above."),
          ("Who collects TCS on an overseas tour package?", "The seller of the package - the travel agent or tour operator - collects it and files quarterly TCS returns."),
          ("Can a travel agent use section 44AD?", "Not for commission income - 44AD excludes commission and agency business."),
          ("What is the GST rate on tour packages?", "5% without input tax credit or 18% with credit."),
          ("Is TDS deducted on airline or hotel commission?", "Yes, commission TDS is 2% above INR 20,000 a year from 1 April 2025."),
          ("What should I send to start?", "WhatsApp +91 78018 87130 or email info@bharatquantumprospera.com with your income mix and TCS records. Or book a call directly.")],
    related=[(P["tgst"], "GST on travel agents and tour operators"),
             (P["tcs"], "TCS on LRS and tour packages"),
             (P["agent"], "Commission income tax"),
             (P["biz"], "Business owner tax hub")],
    cta_h="Running a travel agency?", cta_b=C,
    keywords="travel agent income tax india, tour operator tax, tcs on overseas tour package 2 percent, tcs 2026 travel agent, section 394 tcs tour package, travel agent commission 44ad, gst on tour package 5 percent, air ticket commission gst, travel agency tcs return, overseas package tcs collection",
    desc="Travel agent and tour operator tax in India 2026: TCS on overseas tour packages a flat 2% from 1 April 2026 (section 394), collected by the seller with quarterly returns; commission income outside 44AD with 2% TDS; GST on packages 5% without credit or 18% with credit, booking commission 18%.",
    howto={"name": "How a travel agency can stay compliant", "description": "Collect, deposit, separate, file.", "steps": [
        {"name": "Collect", "text": "Charge 2% TCS on overseas packages from 1 April 2026."},
        {"name": "Deposit", "text": "Deposit TCS and file quarterly returns."},
        {"name": "Separate", "text": "Split package, commission and service income."},
        {"name": "File", "text": "File GST returns and the income tax return."}]})]

for p in PAGES:
    html = page(slug=p["slug"], title=p["title"], description=p["desc"], keywords=p["keywords"], hero_kicker=p["kicker"],
                hero_title_html=f'{p["title"]}, <em>{p["em"]}</em>', hero_lead=p["lead"], sections=p["sections"], faqs=p["faqs"],
                related=[(h, "Related", t) for h, t in p["related"]], cta_headline=p["cta_h"], cta_body=p["cta_b"], howto=p["howto"])
    write_page(p["slug"], html)
print("Batch VO complete")
