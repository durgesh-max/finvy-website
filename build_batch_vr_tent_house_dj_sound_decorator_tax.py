# -*- coding: utf-8 -*-
"""Batch VR (1 Dec 2026): Tent house, shamiana, decorators, DJ and sound hire businesses - GST and income tax. Verified: tent house job with
erection, staff and decoration generally 18% (busy.in tent house page; Tax Garden AY 2026-27 tent house guide); bare hire of goods without
operator takes the rate of the goods (heading 9973 of Notification 11/2017-Central Tax (Rate) - transfer of right to use goods at the
rate of like goods - statute; busy.in; Tax Garden); DJ with sound system as a composite supply 18% (disytax; legaldev; taxclue event
page); SAC codes differ between sources - not stated; florist rate conflicting - not stated. Cash: INR 2 lakh bar includes receipts for
one event (site cash limits page; TaxGuru) - relevant for weddings. Income tax 44AD per site shop page; equipment depreciation if books.
TDS section on payments to DJs / tent houses conflicting (194C vs 194J) - not stated. GST services threshold INR 20 lakh (site). No fees."""
import advisory_lib as A
from advisory_lib import ul, table, call_box, sources
from build_lib import page, write_page

A.UPDATED = "Last updated: 1 December 2026."
SLUG = "tent-house-decorator-dj-sound-hire-tax-india-2026-gst-18-percent-with-erection-bare-hire-goods-rate-wedding-cash-2-lakh-per-event-44ad"

P = {
    "event": "gst-on-event-management-services-india-18-percent-sac-998596-itc-catering-5-percent-place-of-supply-section-12-7-2026.html",
    "photo": "income-tax-for-photographers-videographers-event-managers-india-44ad-not-44ada-wedding-photography-tds-194c-194j-gst-18-percent-2026.html",
    "cash": "cash-transaction-limit-income-tax-india-2026-2-lakh-receipt-section-269st-now-186-loan-20000-269ss-269t-now-185-188-cash-expense-10000-40a-3-penalty.html",
    "shop": "income-tax-for-shop-owners-small-traders-india-section-44ad-8-percent-6-percent-digital-3-crore-limit-itr-4-upi-notice-gst-2026.html",
    "upi": "gst-notice-for-upi-transactions-small-traders-bank-receipts-registration-threshold-exempt-goods-how-to-reply-2026.html",
    "gsthub": "gst-hub-small-business-india-2026-registration-composition-1-5-crore-rates-returns-gstr-1-3b-itc-17-5-e-invoice-cancellation-notices.html",
    "biz": "business-owner-professional-tax-hub-india-2026-presumptive-44ad-44ada-44ae-books-44aa-tax-audit-form-26-doctors-lawyers-shop-owners.html",
}
def L(k, t):
    return f'<a href="{P[k]}">{t}</a>'

C = ("WhatsApp +91 78018 87130 or email info@bharatquantumprospera.com with your main services (tent, decoration, lights, DJ, sound), how "
     "you bill (package or item hire), yearly receipts, bank or UPI statements and any notice received. Or book a call directly.")
PAGES = [dict(
    slug=SLUG,
    title="Tent House, Decorator, DJ and Sound Hire Tax in India 2026: GST at 18% With Erection and Staff, Bare Hire at the Goods Rate, the INR 2 Lakh Cash Limit Per Event, and Presumptive Income Tax",
    em="a wedding package is generally 18% GST - and cash per event must stay below INR 2 lakh.",
    kicker="/ Tent houses, shamiana and decoration businesses, DJs, light and sound hire &middot; GST and income tax &middot; Updated 2026-12-01",
    lead=("<strong>A tent house or decoration job that includes erection, staff and decoration is generally taxed at 18% GST, and a DJ supplying music with a sound system is generally treated as a composite supply at 18%. "
          "Bare hire of items without an operator takes the GST rate of the goods themselves. "
          "Wedding and event businesses must not receive INR 2 lakh or more in cash from one person in a day, in one transaction or for one event. "
          "Income can be taxed under presumptive section 44AD (6% of digital and 8% of cash receipts as profit), now under new section numbers in the Income-tax Act, 2025.</strong>"),
    sections=[
        ("/ The rules at a glance", "GST, cash and income tax.",
         table(["Topic", "Rule"], [
             ["Tent house job with erection, staff and decoration", "Generally 18% GST"],
             ["Bare hire of tents, chairs, lights without operator", "Rate of the goods themselves"],
             ["DJ with sound system", "Composite supply - generally 18%"],
             ["Service codes", "Sources differ on SAC - check classification for your billing"],
             ["GST registration", "Receipts above INR 20 lakh a year for services in most states"],
             ["Cash", "Below INR 2 lakh from one person per day, per transaction and per event"],
             ["Income tax", "44AD: 6% digital / 8% cash receipts; limit INR 2 crore, or INR 3 crore if cash is within 5%"]])
         + ul("<strong>Event packages:</strong> see " + L("event", "GST on event management") + ".",
              "<strong>Wedding photographers and event managers:</strong> see " + L("photo", "their income tax guide") + ".",
              "<strong>Cash rules:</strong> see " + L("cash", "cash transaction limits") + ".")),
        ("/ What tent and DJ businesses should do", "Practical points.",
         ul("<strong>Bill clearly:</strong> show whether you supply a full package with staff or only hire items.",
            "<strong>Collect advances digitally:</strong> wedding payments often exceed the cash limit for one event.",
            "<strong>Track receipts:</strong> UPI, cash and bank credits can trigger notices - see " + L("upi", "notices on bank receipts") + ".",
            "<strong>Check TDS:</strong> business clients may deduct TDS - match it in AIS and claim it.",
            "<strong>Presumptive or books:</strong> 44AD avoids full books; with books you can claim depreciation on equipment - see " + L("shop", "presumptive tax") + ".",
            "<strong>GST basics:</strong> see the " + L("gsthub", "GST hub for small businesses") + ".")
         + call_box("tent house and DJ tax", ["GST classification of packages",
                                              "GST registration and returns",
                                              "Cash and digital receipts review",
                                              "Income tax return",
                                              "Notice replies"],
                    "Services, billing method, receipts, statements, notices.")
         + sources("Notification 11/2017-Central Tax (Rate) heading 9973; CGST Act 2017 (composite supply); Income-tax Act, 1961 sections 269ST, 44AD and Income-tax Act, 2025; busy.in, Tax Garden, disytax, legaldev, taxclue, TaxGuru.")),
    ],
    faqs=[("What is the GST rate on tent house services?", "A tent house job with erection, staff and decoration is generally 18%; bare hire of items takes the rate of the goods."),
          ("What is the GST rate for a DJ with sound system?", "Generally 18%, treated as a composite supply."),
          ("Can a tent house accept INR 2 lakh in cash for a wedding?", "No. Cash of INR 2 lakh or more from one person for one event, in one day or in one transaction, is barred."),
          ("When does a tent house need GST registration?", "When service receipts cross INR 20 lakh a year in most states."),
          ("Can tent house and DJ businesses use presumptive income tax?", "Yes. Section 44AD can apply within its turnover limits."),
          ("What should I send to start?", "WhatsApp +91 78018 87130 or email info@bharatquantumprospera.com with your services and receipts. Or book a call directly.")],
    related=[(P["event"], "GST on event management"),
             (P["photo"], "Photographers and event managers tax"),
             (P["cash"], "Cash transaction limits"),
             (P["biz"], "Business owner tax hub")],
    cta_h="Running a tent house, decoration or DJ business?", cta_b=C,
    keywords="tent house gst rate, gst on tent house services 18 percent, shamiana gst, decorator gst rate, dj gst rate, sound system rental gst, wedding tent house tax, tent house income tax 44ad, dj income tax india, wedding cash limit 2 lakh per event",
    desc="Tent house, decorator, DJ and sound hire tax in India 2026: tent jobs with erection, staff and decoration generally 18% GST; bare hire at the goods rate; DJ with sound composite 18%; INR 2 lakh cash bar per event; INR 20 lakh registration; presumptive 44AD.",
    howto={"name": "How a tent house or DJ business can stay compliant", "description": "Bill, collect, record, file.", "steps": [
        {"name": "Bill", "text": "Show package or item hire clearly with the right GST rate."},
        {"name": "Collect", "text": "Take event payments digitally above the cash limit."},
        {"name": "Record", "text": "Keep event-wise receipts and expense records."},
        {"name": "File", "text": "File GST returns if registered and the income tax return."}]})]

for p in PAGES:
    html = page(slug=p["slug"], title=p["title"], description=p["desc"], keywords=p["keywords"], hero_kicker=p["kicker"],
                hero_title_html=f'{p["title"]}, <em>{p["em"]}</em>', hero_lead=p["lead"], sections=p["sections"], faqs=p["faqs"],
                related=[(h, "Related", t) for h, t in p["related"]], cta_headline=p["cta_h"], cta_body=p["cta_b"], howto=p["howto"])
    write_page(p["slug"], html)
print("Batch VR complete")
