# -*- coding: utf-8 -*-
"""Batch XY (6 Dec 2026): outward remittance purpose codes (RBI S-codes) - demand sweep ac342 (6 Dec) found 'outward remittance purpose code',
'... list', '... for family maintenance', '... s1099', '... hdfc / axis bank' in all 7 markets; site had only an inward purpose code page.
Verified from 2+ sources (BookMyForex; Xflowpay; Razorpay; Unimoni; CalcGuru; Wise): S1301 family maintenance and savings; S1302 personal
gifts and donations; S0305 travel for education (fees, hostel); S1099 other services not included elsewhere (catch-all). Sources conflict on
education alternatives (S1107 / S1307) and on S1304 - NOT stated. Code must match the documents; banks follow the RBI list; Form 145 / 146
for taxable remittances (site pages). No fees; TCS rates not restated here (site TCS pages linked)."""
import advisory_lib as A
from advisory_lib import ul, table, call_box, sources
from build_lib import page, write_page

A.UPDATED = "Last updated: 6 December 2026."
SLUG = "outward-remittance-purpose-code-list-india-2026-s1301-family-maintenance-s1302-gift-s0305-education-s1099-rbi-s-codes"

P = {
    "inward": "how-to-receive-payment-from-foreign-clients-in-india-purpose-code-fira-firc-gst-2026.html",
    "f15": "form-15ca-15cb-foreign-remittance-india.html",
    "tcs": "tcs-20-foreign-remittance-lrs-india-2026.html",
    "study": "parents-send-money-child-studying-abroad-uk-usa-canada-australia-lrs-tcs-2026.html",
}
def L(k, t):
    return f'<a href="{P[k]}">{t}</a>'

C = ("WhatsApp +91 78018 87130 or email info@bharatquantumprospera.com with who is sending, who receives, why, the amount band and "
     "whether it is personal or a business payment. Or book a call directly.")
PAGES = [dict(
    slug=SLUG,
    title="Outward Remittance Purpose Code List (2026): S1301 Family Maintenance, S1302 Gift, S0305 Education, S1099 and How to Pick the Right RBI S-Code",
    em="the code on your transfer form has to match the reason and the documents.",
    kicker="/ Residents sending money abroad, NRIs, businesses paying foreign vendors &middot; Foreign remittance &middot; Updated 2026-12-06",
    lead=("<strong>Every outward remittance from India carries an RBI purpose code - an S-code - that tells the bank and the RBI why the money is going. "
          "The ones people search for most: S1301 for family maintenance and savings, S1302 for personal gifts and donations, S0305 for travel for education such as fees and hostel costs, and S1099 as the catch-all for other services not included elsewhere. "
          "The code must match the reason and the supporting documents; a wrong code can hold up the transfer or create a mismatch with tax forms. "
          "Some codes are described differently across sources, so the bank's current RBI list is the final word - and business or taxable remittances usually also need Form 145 and a CA certificate in Form 146.</strong>"),
    sections=[
        ("/ The most-used S-codes", "What each one covers, as commonly described.",
         table(["Code", "Commonly used for"], [
             ["S1301", "Family maintenance and savings - support to dependants abroad"],
             ["S1302", "Personal gifts and donations"],
             ["S0305", "Travel for education - fees, hostel and related costs"],
             ["S1099", "Other services not included elsewhere - catch-all when nothing specific fits"],
             ["Business payments", "Pick the code for the actual service or goods; check the bank's RBI list"],
             ["Where codes differ", "Sources describe some education and grant codes differently - follow the bank's current list"]])
         + ul("<strong>Receiving money instead?</strong> see " + L("inward", "inward purpose codes and FIRA") + ".",
              "<strong>Tax collected at source:</strong> see " + L("tcs", "TCS on foreign remittances under LRS") + ".",
              "<strong>Paying a child's fees abroad:</strong> see " + L("study", "sending money to a child studying abroad") + ".")),
        ("/ How to pick the right code", "Practical points.",
         ul("<strong>Start from the reason:</strong> support, gift, education, investment or a business payment each have their own codes.",
            "<strong>Match the documents:</strong> invoices, admission letters or gift declarations should support the code.",
            "<strong>Use S1099 sparingly:</strong> only where no specific code fits - and keep a clear description.",
            "<strong>Business and taxable payments:</strong> expect Form 145 and a CA certificate in Form 146 - see " + L("f15", "Form 15CA / 15CB, now 145 / 146") + ".",
            "<strong>Same code each time:</strong> keep repeat transfers for the same purpose consistent.",
            "<strong>When unsure:</strong> ask the bank or a CA before sending, not after.")
         + call_box("outward remittances", ["Purpose code and document review",
                                            "Form 146 CA certificate and Form 145",
                                            "TCS and LRS planning",
                                            "Vendor and royalty payments abroad",
                                            "Fixing a wrongly coded remittance"],
                    "Sender, receiver, reason, amount band.")
         + sources("RBI purpose codes for reporting of foreign exchange transactions (S-codes); FEMA and the Liberalised Remittance Scheme; Income-tax Rules 2026 Forms 145 / 146; BookMyForex, Razorpay, Xflowpay, Unimoni, CalcGuru, Wise.")),
    ],
    faqs=[("What is the purpose code for family maintenance?", "S1301 - family maintenance and savings, as commonly described in RBI-based lists."),
          ("What is the purpose code for sending a gift abroad?", "S1302 - personal gifts and donations."),
          ("Which code is used for paying education fees abroad?", "S0305 - travel for education, including fees and hostel costs; check the bank's list, as sources describe some education codes differently."),
          ("What does S1099 mean?", "Other services not included elsewhere - a catch-all used only when no specific code fits."),
          ("Do I need Form 145 or 146 for an outward remittance?", "Business and taxable remittances usually need Form 145, and a CA certificate in Form 146 above the threshold; many personal LRS transfers follow the bank's own process."),
          ("What should I send to start?", "WhatsApp +91 78018 87130 or email info@bharatquantumprospera.com with the reason and amount band. Or book a call directly.")],
    related=[(P["inward"], "Inward purpose codes and FIRA"),
             (P["f15"], "Form 15CA / 15CB (now 145 / 146)"),
             (P["tcs"], "TCS on foreign remittances"),
             (P["study"], "Sending money to a child studying abroad")],
    cta_h="Sending money abroad and unsure of the code or forms?", cta_b=C,
    keywords="outward remittance purpose code, outward remittance purpose code list, purpose code for family maintenance s1301, s1302 purpose code gift, s0305 education purpose code, s1099 purpose code, rbi purpose code list 2026, purpose code hdfc bank outward remittance, lrs purpose code, foreign remittance purpose code india",
    desc="Outward remittance purpose code list (2026): S1301 family maintenance and savings, S1302 personal gifts and donations, S0305 travel for education (fees, hostel), S1099 other services not included elsewhere; match the code to documents; business remittances need Forms 145 / 146.",
    howto={"name": "How to choose an outward remittance purpose code", "description": "Reason, code, documents, forms.", "steps": [
        {"name": "Reason", "text": "Decide the real purpose of the transfer."},
        {"name": "Code", "text": "Pick the matching S-code from the bank's RBI list."},
        {"name": "Documents", "text": "Keep invoices, letters or declarations that support it."},
        {"name": "Forms", "text": "For business or taxable payments, complete Form 145 and get Form 146 where needed."}]})]

for p in PAGES:
    html = page(slug=p["slug"], title=p["title"], description=p["desc"], keywords=p["keywords"], hero_kicker=p["kicker"],
                hero_title_html=f'{p["title"]}, <em>{p["em"]}</em>', hero_lead=p["lead"], sections=p["sections"], faqs=p["faqs"],
                related=[(h, "Related", t) for h, t in p["related"]], cta_headline=p["cta_h"], cta_body=p["cta_b"], howto=p["howto"])
    write_page(p["slug"], html)
print("Batch XY complete")
