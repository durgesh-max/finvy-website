# -*- coding: utf-8 -*-
"""Batch QY (30 Nov 2026): Income tax for shop owners and small traders in India - resident individuals, HUFs and partnership firms (not
LLPs) running a shop can use the presumptive scheme under old section 44AD: income deemed at 8% of turnover received in cash and 6% of
turnover received through banking channels / prescribed digital modes (digital receipts by the return due date count), with option to
declare higher; turnover limit 2 crore, raised to 3 crore where cash receipts are within 5% of total receipts; no detailed books needed
when presumptive income is declared; declaring lower than the presumptive rate with income above the basic exemption brings books and tax
audit; lock-in - if a person opts out within the following five years after using the scheme, the scheme is unavailable for the next five
years (old section 44AD(4)); advance tax for 44AD filers in a single instalment by 15 March; ITR-4 (Sugam) for presumptive filers where
eligible, otherwise ITR-3; cash receipt of 2 lakh or more from a person in a day / transaction / event is barred (old section 269ST);
UPI / bank credit data in AIS and GST department analytics drive notices - keep turnover consistent across ITR and GST; GST: registration
above the threshold and composition scheme option - see GST pages; from Tax Year 2026-27 these provisions continue under new section numbers
of the Income-tax Act, 2025.
Demand: sweep ac332 (30 Nov 2026), all 7 markets: 'income tax for shop owners' (0.50); site has a general 44AD / 44ADA page and GST
composition / UPI notice pages, but no shopkeeper-focused income tax page. Kirana, retail and small traders need a CA. User steer 26 Nov
2026.
Facts (verified by web search 30 Nov 2026 - ClearTax, Angel One, Tally, IndiaFilings, Bajaj Finserv, Motilal Oswal, Policybazaar, 5paisa
and Vyapar notes on section 44AD limits, rates, eligibility and opt-out; Income Tax Department presumptive taxation guidance). 269ST and
44AD(4) stated from the statute as widely published. No prices or fees; no portal menu paths. advisory_lib.contact() is not used."""
import advisory_lib as A
from advisory_lib import ul, table, call_box, sources
from build_lib import page, write_page

A.UPDATED = "Last updated: 30 November 2026."
SLUG = "income-tax-for-shop-owners-small-traders-india-section-44ad-8-percent-6-percent-digital-3-crore-limit-itr-4-upi-notice-gst-2026"

C = ("WhatsApp +91 78018 87130 or email info@bharatquantumprospera.com with your yearly sales split between cash and UPI / bank, "
     "bank statements, GST returns if registered, purchase and stock details, last year's ITR and any notice received. "
     "Or book a call directly.")
PAGES = [dict(
    slug=SLUG,
    title="Income Tax for Shop Owners and Small Traders in India (2026): Section 44AD at 8% / 6%, the 3 Crore Limit, ITR-4, UPI Notices and GST",
    em="simple presumptive tax - as long as your sales add up everywhere.",
    kicker="/ Shop owners, kirana and retail traders, small businesses &middot; Income tax &middot; Updated 2026-11-30",
    lead=("<strong>Most shop owners can pay tax on a presumed profit under section 44AD: 8% of cash sales and 6% of sales received by UPI, card or bank, without keeping detailed books. "
          "The turnover limit is 2 crore, or 3 crore where cash receipts are within 5% of the total. "
          "Your UPI and bank credits show up in AIS and GST data, so the turnover in your ITR must match - mismatches are a leading cause of notices to small traders.</strong>"),
    sections=[
        ("/ How shop income is taxed", "Section 44AD at a glance.",
         table(["Point", "Position"], [
             ["Who can use it", "Resident individuals, HUFs and partnership firms (not LLPs)"],
             ["Presumed profit", "8% of cash turnover; 6% of turnover via banking / digital modes"],
             ["Turnover limit", "2 crore; 3 crore where cash receipts are within 5%"],
             ["Books and audit", "Not needed at presumptive rates; lower declared income above exemption brings books and audit"],
             ["Lock-in", "Opting out within five years blocks the scheme for the next five years"],
             ["Return and advance tax", "ITR-4 where eligible (else ITR-3); advance tax in one instalment by 15 March"],
             ["From Tax Year 2026-27", "Continues under new section numbers of the Income-tax Act, 2025"]])
         + ul("<strong>Cash limit:</strong> receiving 2 lakh or more in cash from one person in a day, for one transaction or one event is barred.",
              "<strong>Declaring more is fine:</strong> you can show profit above 8% / 6% - many shops do to match actual margins and loan needs.")),
        ("/ Practical points", "Stay clear of notices.",
         ul("<strong>Match turnover:</strong> ITR turnover should reconcile with GST returns, UPI receipts and bank credits in AIS.",
            "<strong>Encourage digital receipts:</strong> they lower the presumed rate to 6% and can lift the limit to 3 crore.",
            "<strong>Keep basic records:</strong> even without books, keep sales summaries, bank statements and purchase bills.",
            "<strong>GST:</strong> register once turnover crosses the threshold; small traders can consider the composition scheme - see the GST pages.",
            "<strong>Loans:</strong> banks look at ITR income - declaring very low profit can hurt loan eligibility.",
            "<strong>Notices on UPI credits:</strong> reply with reconciliations rather than ignoring them - see the UPI notice page.")
         + call_box("Shop owner tax help", ["44AD income and ITR-4 filing",
                                            "Turnover reconciliation with GST and AIS",
                                            "Advance tax by 15 March",
                                            "GST registration or composition",
                                            "Replies to UPI / bank credit notices"],
                    "Cash / UPI sales, bank statements, GST returns, last ITR, notices.")
         + sources("Income-tax Act, 1961 and Income-tax Act, 2025 (presumptive taxation, cash receipt limit); Income Tax Department guidance on presumptive taxation; ClearTax, Angel One, Tally, IndiaFilings, Bajaj Finserv, Motilal Oswal and Vyapar notes on section 44AD; site 44AD / 44ADA, GST composition, UPI notice and books of accounts pages.")),
    ],
    faqs=[("How is income tax calculated for a shop owner?", "Under section 44AD, profit is presumed at 8% of cash sales and 6% of sales received by bank, UPI or card, and tax is charged on that at slab rates. You can declare a higher profit."),
          ("What is the turnover limit for section 44AD?", "2 crore, increased to 3 crore where cash receipts are within 5% of total receipts."),
          ("Does a shopkeeper need to maintain books?", "Not detailed books if income is declared at the presumptive rates. Declaring lower income above the exemption limit requires books and a tax audit."),
          ("Which ITR should a shop owner file?", "ITR-4 for presumptive income where eligible; otherwise ITR-3."),
          ("Can I get a notice for UPI receipts?", "Yes, if UPI and bank credits in AIS or GST data do not match the turnover in your return. Reconcile and reply with records."),
          ("What should I send to start?", "WhatsApp +91 78018 87130 or email info@bharatquantumprospera.com with cash / UPI sales, bank statements, GST returns, last ITR and any notice. Or book a call directly.")],
    related=[("best-ca-section-44ad-44ada-presumptive-scheme-india.html", "Presumptive scheme 44AD / 44ADA"),
             ("gst-notice-for-upi-transactions-small-traders-bank-receipts-registration-threshold-exempt-goods-how-to-reply-2026.html", "GST notice for UPI transactions"),
             ("gst-composition-scheme-turnover-limit-1-5-crore-rates-service-providers-6-percent-rules-2026.html", "GST composition scheme"),
             ("books-of-accounts-for-sole-proprietorship-india-section-44aa-limits-2-5-lakh-25-lakh-specified-profession-rule-6f-retention-penalty-271a-2026.html", "Books of accounts for proprietors")],
    cta_h="Running a shop and filing taxes?", cta_b=C,
    keywords="income tax for shop owners, income tax for small traders, kirana shop income tax, section 44ad shop, 44ad 8 percent 6 percent, 44ad 3 crore limit, itr 4 for shopkeeper, upi income tax notice shopkeeper, shop owner advance tax, presumptive tax for retailers",
    desc="Income tax for shop owners: section 44AD presumptive profit 8% of cash and 6% of digital turnover; limit 2 crore or 3 crore with cash within 5%; no books at presumptive rates; five-year lock-in; ITR-4; advance tax by 15 March; 2 lakh cash receipt bar; match UPI / GST turnover.",
    howto={"name": "How a shop owner files income tax", "description": "Total, split, compute, file.", "steps": [
        {"name": "Total sales", "text": "Add yearly sales; split cash and UPI / bank receipts."},
        {"name": "Reconcile", "text": "Match with bank credits, AIS and GST returns."},
        {"name": "Compute income", "text": "8% of cash and 6% of digital turnover, or higher actual profit."},
        {"name": "File and pay", "text": "File ITR-4; pay advance tax by 15 March next year."}]})]

for p in PAGES:
    html = page(slug=p["slug"], title=p["title"], description=p["desc"], keywords=p["keywords"], hero_kicker=p["kicker"],
                hero_title_html=f'{p["title"]}, <em>{p["em"]}</em>', hero_lead=p["lead"], sections=p["sections"], faqs=p["faqs"],
                related=[(h, "Related", t) for h, t in p["related"]], cta_headline=p["cta_h"], cta_body=p["cta_b"], howto=p["howto"])
    write_page(p["slug"], html)
print("Batch QY complete")
