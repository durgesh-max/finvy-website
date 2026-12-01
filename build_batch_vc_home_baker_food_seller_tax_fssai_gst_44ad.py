# -*- coding: utf-8 -*-
"""Batch VC (1 Dec 2026): Home bakers and home-based food sellers - FSSAI, GST and income tax. Verified from 2+ sources: home bakers selling
food need FSSAI registration and can use the home address (Cleartax; IndiaFilings; Velco Legal); FSSAI registration covers turnover up to
INR 1.5 crore from 1 April 2026 (FSSAI order 13 March 2026 per site FSSAI page; themunim; velcolegalindia); GST on cakes, pastries,
biscuits and other bakers' wares cut from 18% to 5% from 22 September 2025 (Cleartax; Business Today; Tally Solutions); GST registration
threshold for suppliers of goods INR 40 lakh in most states, lower in some special category states (site GST hub); inter-state supply of
goods generally needs registration (CGST Act section 24); food delivery apps pay GST on restaurant services under section 9(5) (site
restaurant page); section 44AD presumptive 8% / 6% digital, limit INR 2 crore or INR 3 crore where cash receipts are within 5%, continues
under new section numbers of the Income-tax Act, 2025 (site shop owner page); cash receipt bar of INR 2 lakh (site shop page).
No fees, no FSSAI penalty amounts (single vendor source)."""
import advisory_lib as A
from advisory_lib import ul, table, call_box, sources
from build_lib import page, write_page

A.UPDATED = "Last updated: 1 December 2026."
SLUG = "home-baker-tax-india-2026-fssai-registration-gst-5-percent-cakes-40-lakh-threshold-44ad-presumptive-income-tax-instagram-swiggy-zomato-home-food-business"

P = {
    "fssai": "fssai-registration-vs-state-licence-vs-central-licence-2026-new-turnover-limits-1-5-crore-50-crore-perpetual-validity-home-cloud-kitchen-zomato.html",
    "rest": "income-tax-for-restaurant-cafe-cloud-kitchen-owners-india-44ad-swiggy-zomato-194-o-tds-0-1-percent-gross-order-value-gst-9-5-2026.html",
    "shop": "income-tax-for-shop-owners-small-traders-india-section-44ad-8-percent-6-percent-digital-3-crore-limit-itr-4-upi-notice-gst-2026.html",
    "gsthub": "gst-hub-small-business-india-2026-registration-composition-1-5-crore-rates-returns-gstr-1-3b-itc-17-5-e-invoice-cancellation-notices.html",
    "comp": "gst-composition-scheme-turnover-limit-1-5-crore-rates-service-providers-6-percent-rules-2026.html",
    "upi": "gst-notice-for-upi-transactions-small-traders-bank-receipts-registration-threshold-exempt-goods-how-to-reply-2026.html",
    "prop": "sole-proprietorship-registration-india-documents-gst-udyam-shop-licence-online-2026.html",
    "udyam": "udyam-msme-registration-benefits-india-2026.html",
    "biz": "business-owner-professional-tax-hub-india-2026-presumptive-44ad-44ada-44ae-books-44aa-tax-audit-form-26-doctors-lawyers-shop-owners.html",
}
def L(k, t):
    return f'<a href="{P[k]}">{t}</a>'

C = ("WhatsApp +91 78018 87130 or email info@bharatquantumprospera.com with your yearly sales estimate, how you sell (Instagram, WhatsApp, "
     "delivery apps, stalls), bank or UPI statements and any notice received. Or book a call directly.")
PAGES = [dict(
    slug=SLUG,
    title="Home Baker and Home Food Business Tax in India 2026: FSSAI Registration, GST on Cakes at 5%, When GST Registration Is Needed and Presumptive Income Tax under 44AD",
    em="register with FSSAI first - GST and income tax follow your turnover.",
    kicker="/ Home bakers, tiffin services, home chefs and Instagram food sellers &middot; FSSAI, GST, income tax &middot; Updated 2026-12-01",
    lead=("<strong>A home baker or home food seller in India needs FSSAI registration before selling; from 1 April 2026 basic registration covers turnover up to INR 1.5 crore, and the home address can be used. "
          "GST registration is needed once sales of goods cross INR 40 lakh in a year in most states (lower in some states) or when selling to buyers in another state; cakes, pastries and biscuits attract 5% GST from 22 September 2025. "
          "For income tax, small food businesses can use presumptive taxation (section 44AD, now under new section numbers in the Income-tax Act, 2025): 6% of digital receipts and 8% of cash receipts treated as profit.</strong>"),
    sections=[
        ("/ The rules at a glance", "Three registrations, one turnover.",
         table(["Topic", "Rule for a home food business"], [
             ["FSSAI", "Registration needed before selling; covers turnover up to INR 1.5 crore from 1 April 2026"],
             ["Premises", "Home address can be used as the business address"],
             ["GST rate", "Cakes, pastries, biscuits and bakers' wares 5% from 22 September 2025 (earlier 18%)"],
             ["GST registration", "Sales of goods above INR 40 lakh a year in most states (lower in some states)"],
             ["Other state buyers", "Inter-state supply of goods generally needs registration regardless of turnover"],
             ["Delivery apps", "Apps pay GST on restaurant service orders under section 9(5)"],
             ["Income tax", "Presumptive 6% digital / 8% cash receipts; limit INR 2 crore or INR 3 crore if cash is within 5%"],
             ["Cash", "Receiving INR 2 lakh or more in cash from one person in a day is barred"]])
         + ul("<strong>FSSAI details:</strong> see " + L("fssai", "FSSAI registration vs licence 2026") + ".",
              "<strong>Selling through Swiggy or Zomato:</strong> see " + L("rest", "tax for cloud kitchens and cafes") + ".",
              "<strong>Small seller GST:</strong> see the " + L("gsthub", "GST hub for small businesses") + " and the " + L("comp", "composition scheme") + ".")),
        ("/ What home bakers should do", "Practical points.",
         ul("<strong>Get FSSAI registration first:</strong> keep the number on labels, menus and your Instagram or WhatsApp catalogue.",
            "<strong>Track monthly sales:</strong> add UPI, cash, app payouts and bank credits so you know when you near the GST threshold.",
            "<strong>Keep GST in mind for out-of-state orders:</strong> couriering to other states can trigger registration early.",
            "<strong>Use presumptive income tax if it suits:</strong> it avoids full books; declaring a higher profit is allowed - see " + L("shop", "presumptive tax for small sellers") + ".",
            "<strong>UPI or bank notices:</strong> reply with a reconciliation - see " + L("upi", "GST notices on UPI receipts") + ".",
            "<strong>Formalise when growing:</strong> consider " + L("prop", "proprietorship registration") + " and " + L("udyam", "Udyam registration") + ".")
         + call_box("home food business tax", ["FSSAI registration guidance",
                                               "GST registration and returns",
                                               "Composition scheme check",
                                               "Presumptive income tax return",
                                               "UPI and GST notice replies"],
                    "Sales estimate, how you sell, bank or UPI statements, notices.")
         + sources("FSSAI order dated 13 March 2026 (turnover limits); CGST Act 2017 (sections 9(5), 22, 24); GST rate changes effective 22 September 2025; Income-tax Act, 1961 and Income-tax Act, 2025 (presumptive taxation); Cleartax, IndiaFilings, Velco Legal, Business Today, Tally Solutions.")),
    ],
    faqs=[("Do home bakers need FSSAI registration?", "Yes. Anyone selling food, including from home, needs FSSAI registration; basic registration covers turnover up to INR 1.5 crore from 1 April 2026."),
          ("Can I register FSSAI with my home address?", "Yes, the home address can be used as the business address for a home bakery."),
          ("What is the GST rate on cakes in 2026?", "Cakes, pastries, biscuits and other bakers' wares attract 5% GST from 22 September 2025, down from 18%."),
          ("When does a home baker need GST registration?", "Once sales of goods cross INR 40 lakh a year in most states (lower in some states), or when supplying goods to buyers in another state."),
          ("How is a home baker's income taxed?", "Under presumptive taxation, 6% of digital receipts and 8% of cash receipts are treated as profit, within the turnover limit; higher profit can be declared."),
          ("What should I send to start?", "WhatsApp +91 78018 87130 or email info@bharatquantumprospera.com with your sales estimate and bank or UPI statements. Or book a call directly.")],
    related=[(P["fssai"], "FSSAI registration vs licence 2026"),
             (P["rest"], "Tax for cloud kitchens and cafes"),
             (P["shop"], "Presumptive tax for small sellers"),
             (P["gsthub"], "GST hub for small businesses")],
    cta_h="Running a home bakery or food business?", cta_b=C,
    keywords="home baker tax india, home bakery fssai registration, fssai for home bakers 2026, gst on cakes 5 percent, home food business gst registration, home baker income tax 44ad, tiffin service tax india, instagram home baker gst, home chef fssai, cloud kitchen from home tax",
    desc="Home bakers and home food sellers in India 2026: FSSAI registration before selling (covers up to INR 1.5 crore from 1 April 2026, home address allowed); GST on cakes 5% from 22 September 2025; GST registration above INR 40 lakh goods sales or for inter-state orders; presumptive income tax 6% / 8% under 44AD.",
    howto={"name": "How a home baker can stay compliant", "description": "Register, track, file, grow.", "steps": [
        {"name": "Register", "text": "Get FSSAI registration before selling."},
        {"name": "Track", "text": "Add up UPI, cash and app sales every month."},
        {"name": "File", "text": "File the income tax return, using presumptive tax if it suits."},
        {"name": "Grow", "text": "Register for GST when the threshold or inter-state orders require it."}]})]

for p in PAGES:
    html = page(slug=p["slug"], title=p["title"], description=p["desc"], keywords=p["keywords"], hero_kicker=p["kicker"],
                hero_title_html=f'{p["title"]}, <em>{p["em"]}</em>', hero_lead=p["lead"], sections=p["sections"], faqs=p["faqs"],
                related=[(h, "Related", t) for h, t in p["related"]], cta_headline=p["cta_h"], cta_body=p["cta_b"], howto=p["howto"])
    write_page(p["slug"], html)
print("Batch VC complete")
