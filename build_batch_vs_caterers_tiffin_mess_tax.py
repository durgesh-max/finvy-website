# -*- coding: utf-8 -*-
"""Batch VS (1 Dec 2026): Caterers, tiffin services and mess / canteen operators - GST and income tax. Verified: outdoor catering by a caterer
not operating from specified premises taxed at 5% without input tax credit, with no option of 18% with credit - Tamil Nadu AAR
TN/27/ARA/2026 dated 26 March 2026 (Patron Accounting; StudyCafe; Taxscan), citing Notification 11/2017-Central Tax (Rate) as amended;
Motilal Oswal says outdoor event catering is 18% with credit - attributed as conflicting; catering at specified premises (hotels with
room tariff above INR 7,500) 18% with credit (ClearTax; TaxGuru); canteen / mess contracts 5% without credit (Razorpay; site event
management page catering 5%); food through delivery apps - app pays under section 9(5) (site restaurant page); FSSAI (site page); INR 2
lakh cash bar per event (site cash page); services threshold INR 20 lakh (site); 44AD per site shop page. No fees, no prices."""
import advisory_lib as A
from advisory_lib import ul, table, call_box, sources
from build_lib import page, write_page

A.UPDATED = "Last updated: 1 December 2026."
SLUG = "caterers-tiffin-service-mess-canteen-tax-india-2026-gst-outdoor-catering-5-percent-without-itc-tn-aar-2026-specified-premises-18-fssai-44ad"

P = {
    "event": "gst-on-event-management-services-india-18-percent-sac-998596-itc-catering-5-percent-place-of-supply-section-12-7-2026.html",
    "rest": "income-tax-for-restaurant-cafe-cloud-kitchen-owners-india-44ad-swiggy-zomato-194-o-tds-0-1-percent-gross-order-value-gst-9-5-2026.html",
    "baker": "home-baker-tax-india-2026-fssai-registration-gst-5-percent-cakes-40-lakh-threshold-44ad-presumptive-income-tax-instagram-swiggy-zomato-home-food-business.html",
    "fssai": "fssai-registration-vs-state-licence-vs-central-licence-2026-new-turnover-limits-1-5-crore-50-crore-perpetual-validity-home-cloud-kitchen-zomato.html",
    "cash": "cash-transaction-limit-income-tax-india-2026-2-lakh-receipt-section-269st-now-186-loan-20000-269ss-269t-now-185-188-cash-expense-10000-40a-3-penalty.html",
    "tent": "tent-house-decorator-dj-sound-hire-tax-india-2026-gst-18-percent-with-erection-bare-hire-goods-rate-wedding-cash-2-lakh-per-event-44ad.html",
    "biz": "business-owner-professional-tax-hub-india-2026-presumptive-44ad-44ada-44ae-books-44aa-tax-audit-form-26-doctors-lawyers-shop-owners.html",
}
def L(k, t):
    return f'<a href="{P[k]}">{t}</a>'

C = ("WhatsApp +91 78018 87130 or email info@bharatquantumprospera.com with your type of work (weddings, corporate, canteen contracts, "
     "tiffin), yearly receipts, FSSAI status, bank or UPI statements and any notice received. Or book a call directly.")
PAGES = [dict(
    slug=SLUG,
    title="Caterers, Tiffin Services and Mess Operators Tax in India 2026: GST on Outdoor Catering at 5% Without Credit (Tamil Nadu AAR 2026), Specified Premises at 18%, FSSAI, Cash Limits and Income Tax",
    em="outdoor catering is 5% without credit - a 2026 ruling says there is no 18% option.",
    kicker="/ Caterers, tiffin services, mess and canteen operators &middot; GST, FSSAI and income tax &middot; Updated 2026-12-01",
    lead=("<strong>Outdoor catering by a caterer who does not operate from specified premises is taxed at 5% GST without input tax credit, and a Tamil Nadu advance ruling of 26 March 2026 held that such a caterer cannot opt for 18% with credit; one personal-finance source still describes event catering at 18%, so check your case. "
          "Catering at specified premises - hotels with room tariffs above INR 7,500 - is 18% with credit, and canteen or mess contracts are generally 5% without credit. "
          "Caterers need FSSAI registration, must not receive INR 2 lakh or more in cash from one person for one event, and can use presumptive section 44AD for income tax.</strong>"),
    sections=[
        ("/ The rules at a glance", "GST, FSSAI and income tax.",
         table(["Topic", "Rule"], [
             ["Outdoor catering (not specified premises)", "5% without input tax credit - Tamil Nadu AAR TN/27/ARA/2026"],
             ["18% option for outdoor caterers", "Not available, per that ruling; one source differs"],
             ["Catering at specified premises", "18% with credit (hotels with room tariff above INR 7,500)"],
             ["Canteen and mess contracts", "Generally 5% without credit"],
             ["Food through delivery apps", "The app pays GST on restaurant services under section 9(5)"],
             ["FSSAI", "Registration or licence needed before supplying food"],
             ["GST registration", "Receipts above INR 20 lakh a year for services in most states"],
             ["Cash", "Below INR 2 lakh from one person per day, per transaction and per event"],
             ["Income tax", "44AD: 6% digital / 8% cash receipts; limit INR 2 crore, or INR 3 crore if cash is within 5%"]])
         + ul("<strong>Event packages:</strong> see " + L("event", "GST on event management") + ".",
              "<strong>Cloud kitchens and restaurants:</strong> see " + L("rest", "restaurant and cloud kitchen tax") + ".",
              "<strong>Home food businesses:</strong> see " + L("baker", "home baker tax") + ".")),
        ("/ What caterers should do", "Practical points.",
         ul("<strong>Get FSSAI first:</strong> see " + L("fssai", "FSSAI registration vs licence") + ".",
            "<strong>Price GST correctly:</strong> 5% without credit means GST paid on inputs becomes a cost.",
            "<strong>Collect wedding payments digitally:</strong> see " + L("cash", "cash limits") + ".",
            "<strong>Event partners:</strong> tent and decoration rules are in " + L("tent", "tent house and DJ tax") + ".",
            "<strong>Contracts:</strong> for canteen contracts, keep the agreement and monthly bills.",
            "<strong>Income tax:</strong> presumptive tax avoids full books for smaller caterers.")
         + call_box("catering tax", ["GST rate and registration review",
                                     "FSSAI guidance",
                                     "Event billing and cash receipts",
                                     "Income tax return",
                                     "Notice replies"],
                    "Type of work, receipts, FSSAI status, statements, notices.")
         + sources("Notification 11/2017-Central Tax (Rate) as amended; Tamil Nadu AAR TN/27/ARA/2026 dated 26 March 2026; CGST Act 2017 section 9(5); Income-tax Act, 1961 sections 269ST, 44AD and Income-tax Act, 2025; Patron Accounting, StudyCafe, Taxscan, ClearTax, TaxGuru, Razorpay, Motilal Oswal.")),
    ],
    faqs=[("What is the GST rate on outdoor catering in 2026?", "5% without input tax credit for caterers not operating from specified premises; a Tamil Nadu advance ruling in March 2026 confirmed this."),
          ("Can a caterer choose 18% GST with input tax credit?", "Not for outdoor catering outside specified premises, according to the 2026 Tamil Nadu ruling; one source states otherwise, so check your case."),
          ("What is the GST rate on tiffin and mess services?", "Canteen and mess contracts are generally 5% without credit."),
          ("Do caterers need FSSAI registration?", "Yes, before supplying food."),
          ("Can a caterer accept INR 2 lakh in cash for a wedding?", "No. Cash of INR 2 lakh or more from one person for one event is barred."),
          ("What should I send to start?", "WhatsApp +91 78018 87130 or email info@bharatquantumprospera.com with your type of work and receipts. Or book a call directly.")],
    related=[(P["event"], "GST on event management"),
             (P["rest"], "Restaurant and cloud kitchen tax"),
             (P["fssai"], "FSSAI registration vs licence"),
             (P["biz"], "Business owner tax hub")],
    cta_h="Running a catering, tiffin or mess business?", cta_b=C,
    keywords="gst on catering services 2026, outdoor catering gst 5 percent, caterer gst without itc, tn aar outdoor catering 2026, tiffin service gst, mess gst rate, canteen contract gst, caterer income tax 44ad, wedding catering gst, caterer fssai registration",
    desc="Caterers, tiffin and mess tax in India 2026: outdoor catering 5% GST without credit (Tamil Nadu AAR TN/27/ARA/2026 - no 18% option; one source differs); specified premises 18% with credit; canteen / mess 5%; FSSAI; INR 2 lakh cash per event; presumptive 44AD.",
    howto={"name": "How a caterer can stay compliant", "description": "Register, bill, collect, file.", "steps": [
        {"name": "Register", "text": "Get FSSAI registration and GST registration when needed."},
        {"name": "Bill", "text": "Charge 5% GST without credit for outdoor catering."},
        {"name": "Collect", "text": "Take event payments digitally above the cash limit."},
        {"name": "File", "text": "File GST returns and the income tax return."}]})]

for p in PAGES:
    html = page(slug=p["slug"], title=p["title"], description=p["desc"], keywords=p["keywords"], hero_kicker=p["kicker"],
                hero_title_html=f'{p["title"]}, <em>{p["em"]}</em>', hero_lead=p["lead"], sections=p["sections"], faqs=p["faqs"],
                related=[(h, "Related", t) for h, t in p["related"]], cta_headline=p["cta_h"], cta_body=p["cta_b"], howto=p["howto"])
    write_page(p["slug"], html)
print("Batch VS complete")
