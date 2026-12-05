# -*- coding: utf-8 -*-
"""Batch XZ (6 Dec 2026): how to send money to an NRE account from India - demand sweep ac344 (6 Dec) found 'how to send money to nre account
from india' and 'how to send money to nre account' in all 7 markets; site had NRO-to-NRE transfer and NRI-gifts-to-relatives pages but no page
for the resident-family direction. Verified from 2+ sources: RBI A.P. (DIR Series) circular on rupee gifts to NRI / PIO close relatives and RBI
LRS FAQs - a resident individual may gift rupees to an NRI / PIO close relative by cheque or electronic transfer, credited to the NRO account as an
eligible credit, within the donor's LRS limit (USD 2,50,000 per financial year per RBI FAQ); NRE credits must be of foreign origin (inward
remittances, transfers from other NRE / FCNR accounts, interest) - ICICI Bank NRE guide; TaxGuru; bank and remittance guides. Some sources say
banks may treat the NRO gift as an LRS remittance and collect TCS above the threshold - attributed, not stated as rule; site TCS page linked.
NRO-to-NRE transfer within USD 1 million per financial year after tax with Forms 145 / 146 (site page). Gifts from relatives generally not taxed
in India for the recipient. No fees."""
import advisory_lib as A
from advisory_lib import ul, table, call_box, sources
from build_lib import page, write_page

A.UPDATED = "Last updated: 6 December 2026."
SLUG = "how-to-send-money-to-nre-account-from-india-parents-gift-to-nri-nro-route-lrs-nro-to-nre-transfer-form-145-146-2026"

P = {
    "nro2nre": "nro-to-nre-transfer-limit-tax-form-145-146-15ca-15cb-documents-usd-1-million-2026.html",
    "accounts": "nre-nro-fcnr-account-tax-rules.html",
    "tcs": "tcs-20-foreign-remittance-lrs-india-2026.html",
    "reverse": "nri-gift-indian-relatives-section-56-fema-2026.html",
}
def L(k, t):
    return f'<a href="{P[k]}">{t}</a>'

C = ("WhatsApp +91 78018 87130 or email info@bharatquantumprospera.com with who is sending, who receives, the relationship, the amount band "
     "and whether the money must end up abroad. Or book a call directly.")
PAGES = [dict(
    slug=SLUG,
    title="How to Send Money to an NRE Account From India (2026): Why a Direct Transfer Fails, Gifts to an NRI Through the NRO Route, and NRO-to-NRE Transfers",
    em="parents and family in India cannot top up an NRE account directly - but there is a clean, legal route.",
    kicker="/ Resident parents and family, NRIs receiving money from India &middot; NRI banking &middot; Updated 2026-12-06",
    lead=("<strong>An NRE account can only receive money of foreign origin - inward remittances from abroad, transfers from another NRE or FCNR account, and its own interest. "
          "So a parent or relative in India cannot simply transfer rupees into an NRI's NRE account; the bank will reject or reverse it. "
          "The legal route under RBI rules is a rupee gift by a resident individual to an NRI or PIO close relative, credited to the relative's NRO account, within the donor's yearly Liberalised Remittance Scheme limit. "
          "If the money then needs to go abroad, the NRI can move it from NRO to NRE or overseas within USD 1 million per financial year after tax, with Form 145 and, where needed, a CA certificate in Form 146.</strong>"),
    sections=[
        ("/ What can and cannot go into an NRE account", "The rules at a glance.",
         table(["Source of money", "NRE account?"], [
             ["Salary or savings remitted from abroad", "Yes - foreign-origin money"],
             ["Transfer from another NRE or FCNR account", "Yes"],
             ["Interest on the NRE account", "Yes"],
             ["Rupee transfer from a parent or relative in India", "No - goes to the NRO account instead"],
             ["Rent, pension or sale proceeds earned in India", "No - NRO account; move later after tax"],
             ["NRO balance after tax", "Can be moved to NRE within USD 1 million a year, with Forms 145 / 146"]])
         + ul("<strong>How the two accounts differ:</strong> see " + L("accounts", "NRE, NRO and FCNR accounts and their tax rules") + ".",
              "<strong>Moving money from NRO to NRE:</strong> see " + L("nro2nre", "NRO to NRE transfer limit, tax and Forms 145 / 146") + ".",
              "<strong>The other direction:</strong> see " + L("reverse", "NRIs gifting money to relatives in India") + ".")),
        ("/ The legal route, step by step", "From a parent in India to the NRI.",
         ul("<strong>1. Check the relationship:</strong> the gift route is for close relatives as defined in company law - spouse, parents, children, siblings and certain in-laws.",
            "<strong>2. Transfer to the NRO account:</strong> by cheque or electronic transfer, with a clear narration such as gift to son or daughter.",
            "<strong>3. Stay within the LRS limit:</strong> the gift counts towards the donor's yearly LRS limit, which the RBI FAQ gives as USD 2,50,000 per financial year; the donor confirms this to the bank.",
            "<strong>4. Watch for TCS:</strong> some sources say banks may treat the gift as an LRS remittance and collect tax at source above the threshold - see " + L("tcs", "TCS on foreign remittances under LRS") + " and ask the bank first.",
            "<strong>5. Keep a gift deed or letter:</strong> it supports the bank file and any later tax question.",
            "<strong>6. Move it abroad if needed:</strong> NRO to NRE or overseas, within USD 1 million a year after tax, with Form 145 and a CA certificate in Form 146 where required.")
         + call_box("money from India to NRIs", ["Gift structuring and documentation",
                                                 "NRO-to-NRE transfer and Form 146 CA certificate",
                                                 "TCS and LRS checks with the bank",
                                                 "Tax position in India and abroad",
                                                 "Repatriating property sale or inheritance money"],
                    "Sender, receiver, relationship, amount band.")
         + sources("RBI A.P. (DIR Series) circular on rupee gifts to NRI / PIO close relatives; RBI Liberalised Remittance Scheme FAQs; FEMA and RBI rules on NRE / NRO accounts; Income-tax Rules 2026 Forms 145 / 146; ICICI Bank NRE guide; TaxGuru; bank and remittance guides.")),
    ],
    faqs=[("Can parents in India send money to their child's NRE account?", "Not directly - an NRE account only accepts foreign-origin money. A rupee gift goes to the child's NRO account instead."),
          ("What is the legal way for a resident to gift money to an NRI relative?", "A rupee gift by cheque or electronic transfer to the NRI or PIO close relative's NRO account, within the donor's yearly LRS limit."),
          ("How much can a resident gift to an NRI each year?", "The gift counts within the donor's Liberalised Remittance Scheme limit, which the RBI FAQ gives as USD 2,50,000 per financial year."),
          ("Can the NRI then move the money to an NRE account or abroad?", "Yes - from NRO to NRE or overseas within USD 1 million per financial year after tax, with Form 145 and a CA certificate in Form 146 where required."),
          ("Is a gift from parents taxable for the NRI in India?", "Gifts from relatives are generally not taxed in India for the person receiving them; the country where the NRI lives may have its own reporting rules."),
          ("What should I send to start?", "WhatsApp +91 78018 87130 or email info@bharatquantumprospera.com with the relationship and amount band. Or book a call directly.")],
    related=[(P["nro2nre"], "NRO to NRE transfer and Forms 145 / 146"),
             (P["accounts"], "NRE, NRO and FCNR account rules"),
             (P["tcs"], "TCS on foreign remittances"),
             (P["reverse"], "NRIs gifting money to relatives in India")],
    cta_h="Moving family money to an NRI in the right way?", cta_b=C,
    keywords="how to send money to nre account from india, send money to nre account, can parents transfer money to nri nre account, resident gift to nri nro account, lrs gift to nri relative, nre account eligible credits, nro to nre transfer, gift from parents to nri tax, transfer money from india to nri son, rupee gift nri close relative",
    desc="How to send money to an NRE account from India in 2026: NRE accepts only foreign-origin money, so parents and relatives gift rupees to the NRI's NRO account within the LRS limit (USD 2,50,000 a year per RBI FAQ); the NRI can then move it NRO to NRE within USD 1 million a year after tax with Forms 145 / 146.",
    howto={"name": "How to send money from family in India to an NRI", "description": "Relationship, NRO credit, LRS limit, documents, onward transfer.", "steps": [
        {"name": "Relationship", "text": "Confirm the receiver is a close relative under the RBI gift route."},
        {"name": "NRO credit", "text": "Transfer the rupee gift to the NRI's NRO account, not the NRE account."},
        {"name": "LRS limit", "text": "Confirm the gift stays within the donor's yearly LRS limit and check TCS with the bank."},
        {"name": "Documents", "text": "Keep a gift deed or letter with the transfer narration."},
        {"name": "Onward transfer", "text": "Move it NRO to NRE or abroad within USD 1 million a year with Forms 145 / 146."}]})]

for p in PAGES:
    html = page(slug=p["slug"], title=p["title"], description=p["desc"], keywords=p["keywords"], hero_kicker=p["kicker"],
                hero_title_html=f'{p["title"]}, <em>{p["em"]}</em>', hero_lead=p["lead"], sections=p["sections"], faqs=p["faqs"],
                related=[(h, "Related", t) for h, t in p["related"]], cta_headline=p["cta_h"], cta_body=p["cta_b"], howto=p["howto"])
    write_page(p["slug"], html)
print("Batch XZ complete")
