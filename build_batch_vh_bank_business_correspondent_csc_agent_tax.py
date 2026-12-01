# -*- coding: utf-8 -*-
"""Batch VH (1 Dec 2026): Tax for bank business correspondent (BC) agents, CSP / mini-bank operators and CSC village-level entrepreneurs.
Verified: GST exemption - Entry 39 of Notification 12/2017-Central Tax (Rate): services by a business facilitator or business correspondent
to a banking company with respect to accounts in its rural area branch (and BF / BC services to insurance companies in rural areas, and
intermediary services to BF / BC) (GST Council consolidated notification; Taxmanagementindia; CBIC Circular 86/2019 and state trade
circulars; Business Standard 2015 press release on the original exemption). Circular 86/2019: bank is liable to GST on fees charged to
customers through BF / BC. Income tax: commission or brokerage income excluded from presumptive 44AD (statute text; site insurance /
real estate agent page); TDS on commission at 2% with INR 20,000 threshold from 1 April 2025 per site agent page. Other service receipts
of CSC operators - fact-dependent, stated as such. GST registration threshold for services INR 20 lakh (site UPI page). No fees, no
commission rates."""
import advisory_lib as A
from advisory_lib import ul, table, call_box, sources
from build_lib import page, write_page

A.UPDATED = "Last updated: 1 December 2026."
SLUG = "tax-for-bank-business-correspondent-bc-agents-csp-csc-operators-india-2026-commission-income-44ad-not-allowed-tds-2-percent-gst-exempt-rural-branch-entry-39"

P = {
    "agent": "income-tax-for-insurance-agents-and-real-estate-agents-india-commission-income-44ad-not-allowed-194d-2-percent-194h-tds-expenses-itr-3-2026.html",
    "books": "books-of-accounts-for-sole-proprietorship-india-section-44aa-limits-2-5-lakh-25-lakh-specified-profession-rule-6f-retention-penalty-271a-2026.html",
    "upi": "gst-notice-for-upi-transactions-small-traders-bank-receipts-registration-threshold-exempt-goods-how-to-reply-2026.html",
    "gsthub": "gst-hub-small-business-india-2026-registration-composition-1-5-crore-rates-returns-gstr-1-3b-itc-17-5-e-invoice-cancellation-notices.html",
    "shop": "income-tax-for-shop-owners-small-traders-india-section-44ad-8-percent-6-percent-digital-3-crore-limit-itr-4-upi-notice-gst-2026.html",
    "biz": "business-owner-professional-tax-hub-india-2026-presumptive-44ad-44ada-44ae-books-44aa-tax-audit-form-26-doctors-lawyers-shop-owners.html",
}
def L(k, t):
    return f'<a href="{P[k]}">{t}</a>'

C = ("WhatsApp +91 78018 87130 or email info@bharatquantumprospera.com with your bank or corporate BC commission statements, Form 26AS / "
     "AIS, CSC service receipts, bank statements and any notice received. Or book a call directly.")
PAGES = [dict(
    slug=SLUG,
    title="Tax for Bank Business Correspondent (BC) Agents, CSP Mini-Bank and CSC Operators in India 2026: Commission Income, Why 44AD Does Not Apply, TDS and GST Exemption for Rural Branches",
    em="bank commission is outside 44AD - but GST on rural-branch BC services is exempt.",
    kicker="/ BC agents, customer service points, mini-bank and CSC village-level entrepreneurs &middot; Income tax and GST &middot; Updated 2026-12-01",
    lead=("<strong>Bank business correspondent (BC) agents and customer service point (CSP) operators earn commission from banks, which is taxable business income; presumptive taxation under section 44AD does not cover commission or brokerage, so actual income and expenses must be worked out, and banks or corporate BCs deduct TDS on commission. "
          "For GST, services by a business correspondent to a bank for accounts in its rural area branches are exempt under Entry 39 of Notification 12/2017-Central Tax (Rate). "
          "CSC operators who also earn service charges from customers should look at each income stream separately.</strong>"),
    sections=[
        ("/ The rules at a glance", "How BC and CSC income is taxed.",
         table(["Topic", "Position"], [
             ["Bank commission", "Business income of the BC agent"],
             ["44AD", "Not available for commission or brokerage income"],
             ["Expenses", "Actual expenses (staff, rent, internet, devices, travel) with records"],
             ["TDS", "Commission TDS at 2% above INR 20,000 a year from 1 April 2025 - claim it in the return"],
             ["GST - rural branch accounts", "Exempt: BC services to a bank for accounts in its rural area branch (Entry 39)"],
             ["GST - insurance in rural areas", "BC / facilitator services to insurers in rural areas also exempt"],
             ["Customer charges", "CBIC Circular 86/2019: the bank pays GST on fees charged to customers through the BC"],
             ["Other CSC services", "Service charges from customers are separate receipts - check GST registration at INR 20 lakh"]])
         + ul("<strong>Same 44AD rule as other agents:</strong> see " + L("agent", "tax for insurance and real estate agents") + ".",
              "<strong>Books of accounts:</strong> commission earners above the limits need books - see " + L("books", "books of accounts") + ".",
              "<strong>GST basics:</strong> see the " + L("gsthub", "GST hub for small businesses") + ".")),
        ("/ What BC agents should do", "Practical points.",
         ul("<strong>Collect commission statements:</strong> from the bank or corporate BC, and match them with Form 26AS / AIS.",
            "<strong>Track expenses:</strong> keep bills for staff, rent, internet, devices and travel.",
            "<strong>Separate receipts:</strong> keep commission, customer service charges and cash handled for the bank apart.",
            "<strong>Cash deposits for customers:</strong> bank cash is not your income, but large deposits can trigger questions - keep records; see " + L("upi", "notices on bank receipts") + ".",
            "<strong>Other business:</strong> a shop run alongside may use presumptive tax - see " + L("shop", "presumptive tax for shops") + ".",
            "<strong>File the right return:</strong> commission income without 44AD generally means ITR-3.")
         + call_box("BC agent and CSC tax", ["Commission income computation",
                                             "Expense and books setup",
                                             "TDS reconciliation and refunds",
                                             "GST exemption check",
                                             "Income tax return filing"],
                    "Commission statements, Form 26AS / AIS, expense bills, bank statements, notices.")
         + sources("Notification 12/2017-Central Tax (Rate) Entry 39; CBIC Circular 86/2019; Income-tax Act, 1961 section 44AD and Income-tax Act, 2025; GST Council, Taxmanagementindia, state trade circulars, Business Standard.")),
    ],
    faqs=[("Can a bank BC agent use section 44AD?", "No. Section 44AD does not cover income in the nature of commission or brokerage, so BC commission is taxed on actual income less expenses."),
          ("Is TDS deducted on BC agent commission?", "Yes. Commission TDS is 2% above INR 20,000 a year from 1 April 2025; it can be claimed in the return."),
          ("Is GST payable on business correspondent commission?", "Services by a BC to a bank for accounts in its rural area branch are exempt under Entry 39 of Notification 12/2017-Central Tax (Rate)."),
          ("Who pays GST on fees charged to customers at a CSP?", "CBIC Circular 86/2019 says the bank is liable to GST on fees charged to customers through the BC."),
          ("Which ITR should a BC agent file?", "Generally ITR-3, since commission income is not eligible for presumptive tax."),
          ("What should I send to start?", "WhatsApp +91 78018 87130 or email info@bharatquantumprospera.com with your commission statements and Form 26AS. Or book a call directly.")],
    related=[(P["agent"], "Tax for insurance and real estate agents"),
             (P["books"], "Books of accounts"),
             (P["upi"], "Notices on bank receipts"),
             (P["biz"], "Business owner tax hub")],
    cta_h="BC agent or CSC operator?", cta_b=C,
    keywords="bank bc agent income tax, business correspondent commission tax, csp income tax india, mini bank income tax, csc vle income tax, bc agent gst exemption, entry 39 gst business correspondent, circular 86/2019 business correspondent, bc agent 44ad, bc agent itr 3",
    desc="Tax for bank business correspondent (BC) agents, CSP and CSC operators in India 2026: commission is business income outside 44AD; TDS 2% above INR 20,000; GST exempt for BC services to banks for rural branch accounts (Entry 39, Notification 12/2017); bank pays GST on customer fees (Circular 86/2019).",
    howto={"name": "How a BC agent can file taxes", "description": "Collect, separate, compute, file.", "steps": [
        {"name": "Collect", "text": "Get commission statements and match with Form 26AS / AIS."},
        {"name": "Separate", "text": "Split commission, customer charges and bank cash."},
        {"name": "Compute", "text": "Work out income as commission less actual expenses."},
        {"name": "File", "text": "File ITR-3 and claim TDS."}]})]

for p in PAGES:
    html = page(slug=p["slug"], title=p["title"], description=p["desc"], keywords=p["keywords"], hero_kicker=p["kicker"],
                hero_title_html=f'{p["title"]}, <em>{p["em"]}</em>', hero_lead=p["lead"], sections=p["sections"], faqs=p["faqs"],
                related=[(h, "Related", t) for h, t in p["related"]], cta_headline=p["cta_h"], cta_body=p["cta_b"], howto=p["howto"])
    write_page(p["slug"], html)
print("Batch VH complete")
