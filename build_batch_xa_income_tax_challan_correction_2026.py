# -*- coding: utf-8 -*-
"""Batch XA (2 Dec 2026): income-tax challan paid with the wrong year or head - online challan correction on the e-filing portal, and
choosing between the Income-tax Act 1961 and the Income-tax Act 2025 in e-Pay Tax. Verified from 2+ sources: the e-filing portal Challan
Correction Request service lets PAN holders correct the assessment year / tax year, major head and minor head of eligible challans
(incometax.gov.in help page; CAclubindia; AngelOne; Business Today); only unconsumed challans (not yet used in processing) qualify
(incometax.gov.in; Business Today); online correction for minor heads 100, 300 and 400 - others go to the jurisdictional Assessing Officer
(incometax.gov.in; AngelOne); year correction within 7 days and head correction within 30 days of deposit per the portal table (incometax.gov.in;
CAclubindia; AngelOne) - an older article gives 3 months for major head - attributed; after the window, request the jurisdictional AO
(CAclubindia; Business Today); e-Pay Tax - select Income-tax Act 2025 for payments for tax year 2026-27 onwards and the 1961 Act for earlier
years (incometax.gov.in e-Pay Tax FAQ; TaxGuru); new integrated payment module covering both Acts announced on the portal (incometax.gov.in;
TaxGuru); Pay at Bank mode not available to companies and persons covered by section 63 of the 2025 Act (incometax.gov.in) - stated with
source; refund of an erroneously paid challan cannot be processed through the e-filing portal (incometax.gov.in). Whether the correction
facility covers a wrong-Act selection NOT confirmed - stated as unconfirmed. No fees."""
import advisory_lib as A
from advisory_lib import ul, table, call_box, sources
from build_lib import page, write_page

A.UPDATED = "Last updated: 2 December 2026."
SLUG = "income-tax-challan-correction-online-2026-wrong-assessment-year-tax-year-minor-head-100-300-400-7-days-30-days-income-tax-act-2025-vs-1961-e-pay-tax"

P = {
    "ty": "tax-year-vs-assessment-year-vs-previous-year-income-tax-act-2025-meaning-tax-year-2026-27-vs-ay-2026-27-which-act-applies-itr.html",
    "adv": "advance-tax-q3-december-15-2026-india.html",
    "calc": "advance-tax-calculator-fy-2026-27-15-december-instalment.html",
    "tds": "tds-return-correction-statement-online-traces-conso-file-rpu-fvu-two-year-time-limit-common-errors-2026.html",
}
def L(k, t):
    return f'<a href="{P[k]}">{t}</a>'

C = ("WhatsApp +91 78018 87130 or email info@bharatquantumprospera.com with your PAN, the challan (CIN / BSR code, date, amount), "
     "what was selected and what it should have been, and whether a return has been filed. Or book a call directly.")
PAGES = [dict(
    slug=SLUG,
    title="Income Tax Challan Paid With the Wrong Year, Head or Act? Online Challan Correction in 2026 - 7 and 30 Day Windows, Minor Heads 100, 300 and 400",
    em="fix it quickly - the online window is short and a wrong challan can mean a demand.",
    kicker="/ Salaried, business owners, NRIs and companies &middot; Income-tax payments &middot; Updated 2026-12-02",
    lead=("<strong>With the Income-tax Act 2025 in force from 1 April 2026, e-Pay Tax now asks which Act a payment is under - the 2025 Act for tax year 2026-27 onwards and the 1961 Act for earlier years - on top of the year and the type of payment. A wrong choice can leave tax paid but not credited where you need it. "
          "The e-filing portal's Challan Correction Request service lets you correct the assessment or tax year, major head and minor head of an eligible, unused challan online - for minor heads 100 (advance tax), 300 (self-assessment tax) and 400 (regular assessment tax). "
          "The portal table allows 7 days from deposit to change the year and 30 days to change the head; after that, or for other heads, the request goes to your jurisdictional Assessing Officer.</strong>"),
    sections=[
        ("/ Challan correction at a glance", "What can be fixed online and when.",
         table(["Point", "Position"], [
             ["Service", "Challan Correction Request on the income-tax e-filing portal"],
             ["What can change", "Assessment year / tax year, major head, minor head"],
             ["Eligible challans", "Unconsumed challans - not already used in processing"],
             ["Online heads", "Minor heads 100 (advance tax), 300 (self-assessment tax), 400 (regular assessment tax)"],
             ["Year correction", "Within 7 days of deposit, per the portal table"],
             ["Head correction", "Within 30 days of deposit, per the portal table (an older article gives 3 months for major head)"],
             ["After the window / other heads", "Request your jurisdictional Assessing Officer"],
             ["Which Act", "2025 Act for tax year 2026-27 onwards; 1961 Act for earlier years"]])
         + ul("<strong>Tax year vs assessment year:</strong> see " + L("ty", "tax year, assessment year and which Act applies") + ".",
              "<strong>December instalment:</strong> see " + L("adv", "advance tax due 15 December") + ".",
              "<strong>TDS statements:</strong> see " + L("tds", "TDS return correction") + ".")),
        ("/ What to do if a challan went wrong", "Practical points.",
         ul("<strong>Act fast:</strong> check every challan the day you pay - the online year window is only 7 days.",
            "<strong>Check consumption:</strong> a challan already used in a processed return cannot be corrected online.",
            "<strong>Wrong Act:</strong> the guidance we have seen does not clearly say whether the online service fixes a wrong Act choice - take advice before paying again.",
            "<strong>Do not pay twice blindly:</strong> a refund of a wrongly paid challan cannot be processed through the e-filing portal.",
            "<strong>Pay at Bank:</strong> companies and persons covered by section 63 of the 2025 Act cannot use the Pay at Bank mode, as the portal states.",
            "<strong>Plan the next instalment:</strong> use the " + L("calc", "advance tax calculator") + ".")
         + call_box("income-tax payment errors", ["Challan correction requests",
                                                  "Letters to the Assessing Officer",
                                                  "Advance tax and self-assessment tax planning",
                                                  "Demand and interest review",
                                                  "Return filing with corrected credits"],
                    "PAN, challan details, what went wrong.")
         + sources("Income-tax e-filing portal help on Challan Correction Request and e-Pay Tax; Income-tax Act 2025; CAclubindia, AngelOne, Business Today, TaxGuru, ClearTax.")),
    ],
    faqs=[("Can I correct an income tax challan online?", "Yes. The e-filing portal's Challan Correction Request service corrects the year, major head and minor head of eligible unused challans."),
          ("What is the time limit for challan correction?", "The portal table allows 7 days from deposit to change the year and 30 days to change the head."),
          ("Which challans can be corrected online?", "Unconsumed challans under minor heads 100, 300 and 400; other cases go to the jurisdictional Assessing Officer."),
          ("Which Act should I choose in e-Pay Tax?", "The Income-tax Act 2025 for tax year 2026-27 onwards; the Income-tax Act 1961 for earlier years."),
          ("What if the correction window has passed?", "Request the correction from your jurisdictional Assessing Officer."),
          ("What should I send to start?", "WhatsApp +91 78018 87130 or email info@bharatquantumprospera.com with your PAN and challan details. Or book a call directly.")],
    related=[(P["ty"], "Tax year vs assessment year"),
             (P["adv"], "Advance tax due 15 December"),
             (P["calc"], "Advance tax calculator"),
             (P["tds"], "TDS return correction")],
    cta_h="Paid tax under the wrong year, head or Act?", cta_b=C,
    keywords="income tax challan correction online, challan correction request e-filing, wrong assessment year challan, wrong minor head challan, challan 280 correction 2026, e-pay tax which act 1961 or 2025, tax year 2026-27 challan, challan correction time limit 7 days 30 days, advance tax paid wrong year, self assessment tax wrong head",
    desc="Income tax challan paid with the wrong year, head or Act: the e-filing portal Challan Correction Request service corrects year, major head and minor head (100, 300, 400) of unused challans - 7 days for year, 30 days for head; otherwise the Assessing Officer; e-Pay Tax Act choice explained.",
    howto={"name": "How to fix a wrong income tax challan", "description": "Check, request, escalate, file.", "steps": [
        {"name": "Check", "text": "Verify year, Act and head on the challan the day you pay."},
        {"name": "Request", "text": "Use Challan Correction Request within the window."},
        {"name": "Escalate", "text": "Approach the jurisdictional Assessing Officer if outside the window."},
        {"name": "File", "text": "File the return with the corrected credit."}]})]

for p in PAGES:
    html = page(slug=p["slug"], title=p["title"], description=p["desc"], keywords=p["keywords"], hero_kicker=p["kicker"],
                hero_title_html=f'{p["title"]}, <em>{p["em"]}</em>', hero_lead=p["lead"], sections=p["sections"], faqs=p["faqs"],
                related=[(h, "Related", t) for h, t in p["related"]], cta_headline=p["cta_h"], cta_body=p["cta_b"], howto=p["howto"])
    write_page(p["slug"], html)
print("Batch XA complete")
