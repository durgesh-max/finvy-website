# -*- coding: utf-8 -*-
"""Batch WX (2 Dec 2026): GST on scrap and waste from 1 November 2026 - reverse charge on used cooking oil, plastic waste, tyre waste and
e-waste, GST TDS by buyers, and scrap suppliers losing the registration exemption. Verified from 2+ sources: Notification 04/2026-Central
Tax (Rate) dated 27 October 2026 amends the reverse charge notification 4/2017 to cover used cooking oil, plastic waste, tyre waste and
e-waste supplied by unregistered persons to registered buyers, from 1 November 2026 (CorpLawUpdates; StudyCafe; taxo.online; CalcGuru;
Corpseed); metal scrap from unregistered persons already under reverse charge since 10 October 2024 (site scrap page; CorpLawUpdates) -
one source reads the 2026 notification as not adding metal scrap - attributed; Notification 07/2026-Central Tax dated 27 October 2026 under
section 51(1)(d) notifies registered buyers of these scrap / waste categories for GST TDS on purchases from registered sellers, reported at
2% (CalcGuru; StudyCafe; Corpseed) - rate stated as reported; scrap / waste suppliers lose the registration exemption that applied where all
supplies were under reverse charge, as reported (CorpLawUpdates; Jurishour; CalcGuru) - attributed. Effective 1 November 2026. No fees."""
import advisory_lib as A
from advisory_lib import ul, table, call_box, sources
from build_lib import page, write_page

A.UPDATED = "Last updated: 2 December 2026."
SLUG = "gst-on-scrap-and-e-waste-from-1-november-2026-reverse-charge-plastic-waste-tyre-waste-used-cooking-oil-gst-tds-buyers-scrap-dealer-registration"

P = {
    "scrap": "gst-on-scrap-sale-india-metal-scrap-18-percent-rcm-unregistered-10-october-2024-2-percent-tds-fixed-assets-section-18-6-tcs-2026.html",
    "nov": "gst-changes-from-1-november-2026-57th-gst-council-cbic-circulars.html",
    "steel": "gst-on-steel-india-18-percent-tmt-bars-pipes-sheets-structural-steel-itc-construction-section-17-5-scrap-rcm-traders-2026.html",
    "reg01": "revised-gst-reg-01-2026-gstn-advisory-681-new-registration-one-person-company-category-bank-account-details-composition-10-2a-what-applicants-need.html",
}
def L(k, t):
    return f'<a href="{P[k]}">{t}</a>'

C = ("WhatsApp +91 78018 87130 or email info@bharatquantumprospera.com with your GSTIN (or registration status), the kinds of scrap or waste you "
     "buy or sell, and whether your suppliers are registered. Or book a call directly.")
PAGES = [dict(
    slug=SLUG,
    title="GST on Scrap and E-Waste From 1 November 2026: Reverse Charge on Plastic Waste, Tyre Waste, Used Cooking Oil and E-Waste, GST TDS by Buyers and Registration for Scrap Dealers",
    em="recyclers buying from unregistered collectors now pay the GST themselves - and may have to deduct TDS too.",
    kicker="/ Scrap dealers, recyclers, kabadiwalas' buyers, e-waste processors &middot; GST on waste &middot; Updated 2026-12-02",
    lead=("<strong>From 1 November 2026, Notification 04/2026-Central Tax (Rate) puts used cooking oil, plastic waste, tyre waste and e-waste bought by registered persons from unregistered suppliers under reverse charge - the buyer pays the GST. "
          "Metal scrap from unregistered suppliers has been under reverse charge since 10 October 2024. "
          "Separately, Notification 07/2026-Central Tax notifies registered buyers of these scrap and waste categories to deduct GST TDS on purchases from registered sellers, reported at 2%. "
          "Reports also say scrap and waste suppliers lose the registration exemption that applied when all their supplies were under reverse charge.</strong>"),
    sections=[
        ("/ The changes at a glance", "What applies from 1 November 2026.",
         table(["Point", "Position"], [
             ["Reverse charge (new)", "Used cooking oil, plastic waste, tyre waste and e-waste from unregistered suppliers to registered buyers"],
             ["Legal basis", "Notification 04/2026-Central Tax (Rate), 27 October 2026"],
             ["Metal scrap", "Under reverse charge from unregistered suppliers since 10 October 2024"],
             ["GST TDS", "Registered buyers notified under section 51(1)(d) - Notification 07/2026-Central Tax; reported at 2%"],
             ["Supplier registration", "Scrap / waste suppliers reported to lose the reverse-charge registration exemption"],
             ["Effective", "1 November 2026"]])
         + ul("<strong>Metal scrap basics:</strong> see " + L("scrap", "GST on scrap sale") + ".",
              "<strong>Steel traders:</strong> see " + L("steel", "GST on steel and scrap") + ".",
              "<strong>Other November changes:</strong> see " + L("nov", "GST changes from 1 November 2026") + ".")),
        ("/ What buyers and suppliers should do", "Practical points.",
         ul("<strong>Buyers - classify purchases:</strong> tag each waste category and whether the supplier is registered.",
            "<strong>Buyers - reverse charge:</strong> pay GST in cash on unregistered purchases and issue self-invoices.",
            "<strong>Buyers - GST TDS:</strong> register as a deductor if required and deduct on registered purchases.",
            "<strong>Suppliers - registration:</strong> check whether you now need GST registration - see " + L("reg01", "the revised REG-01") + ".",
            "<strong>Credit:</strong> reverse-charge tax paid is usually available as input tax credit when used for business.",
            "<strong>Records:</strong> keep weighbridge slips, supplier KYC and payment trails for every lot.")
         + call_box("GST on scrap and waste", ["Purchase classification review",
                                              "Reverse charge and self-invoicing",
                                              "GST TDS registration and returns",
                                              "Supplier registration advice",
                                              "Notice replies"],
                    "GSTIN, waste categories, supplier status.")
         + sources("Notification 04/2026-Central Tax (Rate) and Notification 07/2026-Central Tax dated 27 October 2026; CGST Act sections 9(3) and 51; CorpLawUpdates, StudyCafe, taxo.online, CalcGuru, Corpseed, Jurishour, Taxscan.")),
    ],
    faqs=[("Is plastic waste and e-waste under reverse charge from 1 November 2026?", "Yes. Notification 04/2026-Central Tax (Rate) brings used cooking oil, plastic waste, tyre waste and e-waste from unregistered suppliers to registered buyers under reverse charge."),
          ("Is metal scrap under reverse charge?", "Metal scrap from unregistered suppliers has been under reverse charge since 10 October 2024."),
          ("Do scrap buyers have to deduct GST TDS?", "Notification 07/2026-Central Tax notifies registered buyers of these categories under section 51(1)(d); the rate is reported at 2%."),
          ("Do scrap dealers now need GST registration?", "Reports say scrap and waste suppliers lose the registration exemption that applied when all supplies were under reverse charge - check your case."),
          ("From when do these rules apply?", "From 1 November 2026."),
          ("What should I send to start?", "WhatsApp +91 78018 87130 or email info@bharatquantumprospera.com with your scrap categories and supplier status. Or book a call directly.")],
    related=[(P["scrap"], "GST on scrap sale"),
             (P["steel"], "GST on steel and scrap"),
             (P["nov"], "GST changes from 1 November 2026"),
             (P["reg01"], "Revised GST REG-01")],
    cta_h="Buying or selling scrap and waste?", cta_b=C,
    keywords="gst on scrap 1 november 2026, reverse charge plastic waste gst, e-waste reverse charge gst, tyre waste rcm gst, used cooking oil rcm, notification 04/2026 central tax rate, notification 07/2026 gst tds scrap, scrap dealer gst registration 2026, gst tds 2 percent scrap buyer, recycler gst rcm",
    desc="GST on scrap and e-waste from 1 November 2026: reverse charge on used cooking oil, plastic waste, tyre waste and e-waste from unregistered suppliers (Notification 04/2026-CT(R)); metal scrap RCM since October 2024; registered buyers notified for GST TDS (Notification 07/2026-CT, reported 2%); scrap suppliers lose the registration exemption as reported.",
    howto={"name": "How scrap buyers should comply from 1 November 2026", "description": "Classify, pay, deduct, record.", "steps": [
        {"name": "Classify", "text": "Tag each purchase by waste type and supplier status."},
        {"name": "Pay", "text": "Pay reverse-charge GST on unregistered purchases."},
        {"name": "Deduct", "text": "Deduct GST TDS on registered purchases where required."},
        {"name": "Record", "text": "Keep weighbridge, KYC and payment records."}]})]

for p in PAGES:
    html = page(slug=p["slug"], title=p["title"], description=p["desc"], keywords=p["keywords"], hero_kicker=p["kicker"],
                hero_title_html=f'{p["title"]}, <em>{p["em"]}</em>', hero_lead=p["lead"], sections=p["sections"], faqs=p["faqs"],
                related=[(h, "Related", t) for h, t in p["related"]], cta_headline=p["cta_h"], cta_body=p["cta_b"], howto=p["howto"])
    write_page(p["slug"], html)
print("Batch WX complete")
