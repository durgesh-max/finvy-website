# -*- coding: utf-8 -*-
"""Batch VI (1 Dec 2026): Tax for priests, pujaris, purohits and astrologers. Verified: GST - services by a person by way of conduct of any
religious ceremony exempt under Entry 13(a) of Notification 12/2017-Central Tax (Rate) (GST Council consolidated notification;
Taxmanagementindia; state notifications - Maharashtra, Gujarat, J&K); astrology, horoscope and vastu advice are not ceremonies and are
taxable (Tax Garden AY 2026-27 guide; ICAI referencer e-flier on religious trusts) - rate not stated; online puja platforms - Maharashtra
AAR 2019 (Sadashiv Anajee Shete): ceremonies are by pundits, platform pays GST on its commission (busy.in case law; Swarajya). Section 23 -
no registration if only wholly exempt services (statute). Income tax: fees and dakshina are business or professional income (Tax Garden);
astrology and priestly services are not specified professions under section 44AA (statute list - site books page), so 44ADA does not
apply; 44AD presumptive generally available as it excludes only 44AA professions, commission and agency (statute) - stated with "generally".
GST services threshold INR 20 lakh (site UPI page). No fees."""
import advisory_lib as A
from advisory_lib import ul, table, call_box, sources
from build_lib import page, write_page

A.UPDATED = "Last updated: 1 December 2026."
SLUG = "tax-for-priests-pujari-purohit-astrologers-india-2026-dakshina-taxable-44ad-gst-exempt-religious-ceremony-entry-13-astrology-vastu-taxable-online-puja"

P = {
    "fit": "income-tax-for-yoga-instructors-personal-trainers-fitness-coaches-india-2026-44ad-not-44ada-online-classes-foreign-students-gst-5-percent-itr-4.html",
    "shop": "income-tax-for-shop-owners-small-traders-india-section-44ad-8-percent-6-percent-digital-3-crore-limit-itr-4-upi-notice-gst-2026.html",
    "books": "books-of-accounts-for-sole-proprietorship-india-section-44aa-limits-2-5-lakh-25-lakh-specified-profession-rule-6f-retention-penalty-271a-2026.html",
    "upi": "gst-notice-for-upi-transactions-small-traders-bank-receipts-registration-threshold-exempt-goods-how-to-reply-2026.html",
    "gsthub": "gst-hub-small-business-india-2026-registration-composition-1-5-crore-rates-returns-gstr-1-3b-itc-17-5-e-invoice-cancellation-notices.html",
    "exp": "gst-on-export-of-services-lut-without-lut-invoice-format-refund-freelancer-startup-2026.html",
    "biz": "business-owner-professional-tax-hub-india-2026-presumptive-44ad-44ada-44ae-books-44aa-tax-audit-form-26-doctors-lawyers-shop-owners.html",
}
def L(k, t):
    return f'<a href="{P[k]}">{t}</a>'

C = ("WhatsApp +91 78018 87130 or email info@bharatquantumprospera.com with your yearly receipts (ceremonies, consultations, online platforms, "
     "clients abroad), bank or UPI statements, Form 26AS / AIS and any notice received. Or book a call directly.")
PAGES = [dict(
    slug=SLUG,
    title="Tax for Priests, Pujaris, Purohits and Astrologers in India 2026: Is Dakshina Taxable, Presumptive 44AD, GST Exemption for Religious Ceremonies and GST on Astrology and Vastu",
    em="ceremonies are GST-exempt, consultations are not - and dakshina is taxable income.",
    kicker="/ Priests, pujaris, purohits, pandits, astrologers and vastu consultants &middot; Income tax and GST &middot; Updated 2026-12-01",
    lead=("<strong>Fees and dakshina received by priests and pujaris for conducting ceremonies, and fees earned by astrologers and vastu consultants, are taxable as business or professional income in India. "
          "These are not specified professions, so the 44ADA scheme does not apply, but presumptive taxation under section 44AD is generally available (6% of digital and 8% of cash receipts as profit), now under new section numbers in the Income-tax Act, 2025. "
          "For GST, conducting any religious ceremony is exempt under Entry 13 of Notification 12/2017-Central Tax (Rate), while astrology, horoscope and vastu consultations are not ceremonies and are taxable once registration is required.</strong>"),
    sections=[
        ("/ The rules at a glance", "Income tax and GST.",
         table(["Topic", "Position"], [
             ["Dakshina and ceremony fees", "Taxable business or professional income"],
             ["Astrology and vastu fees", "Taxable business or professional income"],
             ["44ADA", "Not available - not specified professions"],
             ["44AD", "Generally available: 6% digital / 8% cash receipts; limit INR 2 crore, or INR 3 crore if cash is within 5%"],
             ["GST - religious ceremonies", "Exempt (Entry 13, Notification 12/2017-Central Tax (Rate))"],
             ["GST - astrology, horoscope, vastu", "Not ceremonies - taxable"],
             ["GST registration", "Not needed if only exempt ceremonies; consultations above INR 20 lakh a year in most states"],
             ["Online puja platforms", "Maharashtra AAR (2019): ceremonies are by pandits; platform pays GST on its commission"]])
         + ul("<strong>Same 44AD vs 44ADA question:</strong> see " + L("fit", "tax for yoga and fitness trainers") + ".",
              "<strong>Clients abroad:</strong> online consultations for foreign clients can be exports - see " + L("exp", "export of services and LUT") + ".",
              "<strong>GST basics:</strong> see the " + L("gsthub", "GST hub for small businesses") + ".")),
        ("/ What priests and astrologers should do", "Practical points.",
         ul("<strong>Total every receipt:</strong> ceremonies, temple payments, consultations, online platform payouts and UPI.",
            "<strong>Separate exempt and taxable work:</strong> keep ceremony income apart from astrology or vastu fees for GST.",
            "<strong>Use presumptive tax if it suits:</strong> see " + L("shop", "presumptive tax under 44AD") + "; if profit is lower, " + L("books", "maintain books") + ".",
            "<strong>UPI and bank credits:</strong> reconcile them with your return - see " + L("upi", "notices on bank receipts") + ".",
            "<strong>Salaried temple priests:</strong> salary from a temple trust is taxed as salary, not business income.",
            "<strong>File on time:</strong> pay advance tax by 15 March under presumptive tax.")
         + call_box("priest and astrologer tax", ["Income computation and 44AD",
                                                  "GST exemption review",
                                                  "GST registration for consultations",
                                                  "Return filing",
                                                  "Notice replies"],
                    "Receipts summary, bank or UPI statements, AIS, notices.")
         + sources("Notification 12/2017-Central Tax (Rate) Entry 13; CGST Act 2017 section 23; Maharashtra AAR ruling (2019) on online puja booking; Income-tax Act, 1961 sections 44AA, 44AD, 44ADA and Income-tax Act, 2025; GST Council, Taxmanagementindia, Tax Garden, ICAI referencer, busy.in, Swarajya.")),
    ],
    faqs=[("Is dakshina received by a priest taxable?", "Yes. Dakshina and fees for conducting ceremonies are taxable business or professional income."),
          ("Can astrologers use section 44ADA?", "No. Astrology is not a specified profession, so 44ADA does not apply; presumptive 44AD is generally available."),
          ("Is GST charged on puja and religious ceremonies?", "No. Conducting any religious ceremony is exempt under Entry 13 of Notification 12/2017-Central Tax (Rate)."),
          ("Is GST payable on astrology and vastu consultations?", "Yes. They are not religious ceremonies, so they are taxable once your receipts require GST registration."),
          ("Do online puja booking platforms pay GST?", "A 2019 Maharashtra advance ruling held the platform pays GST on its commission, while the ceremony itself is by the pandit."),
          ("What should I send to start?", "WhatsApp +91 78018 87130 or email info@bharatquantumprospera.com with your receipts summary and bank statements. Or book a call directly.")],
    related=[(P["shop"], "Presumptive tax under 44AD"),
             (P["fit"], "Tax for yoga and fitness trainers"),
             (P["gsthub"], "GST hub for small businesses"),
             (P["biz"], "Business owner tax hub")],
    cta_h="Priest, pujari or astrologer?", cta_b=C,
    keywords="is dakshina taxable, priest income tax india, pujari income tax, purohit tax, astrologer income tax india, astrologer 44ad or 44ada, gst on puja services, gst exemption religious ceremony, gst on astrology services, vastu consultant gst",
    desc="Tax for priests, pujaris and astrologers in India 2026: dakshina and fees are taxable business income; not specified professions so no 44ADA, 44AD generally available; religious ceremonies GST exempt under Entry 13 of Notification 12/2017; astrology and vastu consultations taxable; online puja platforms pay GST on commission (AAR 2019).",
    howto={"name": "How priests and astrologers can file taxes", "description": "Total, separate, choose, file.", "steps": [
        {"name": "Total", "text": "Add up ceremony, consultation and platform receipts."},
        {"name": "Separate", "text": "Split GST-exempt ceremonies from taxable consultations."},
        {"name": "Choose", "text": "Use 44AD presumptive tax or regular books."},
        {"name": "File", "text": "File the return and handle GST if registered."}]})]

for p in PAGES:
    html = page(slug=p["slug"], title=p["title"], description=p["desc"], keywords=p["keywords"], hero_kicker=p["kicker"],
                hero_title_html=f'{p["title"]}, <em>{p["em"]}</em>', hero_lead=p["lead"], sections=p["sections"], faqs=p["faqs"],
                related=[(h, "Related", t) for h, t in p["related"]], cta_headline=p["cta_h"], cta_body=p["cta_b"], howto=p["howto"])
    write_page(p["slug"], html)
print("Batch VI complete")
