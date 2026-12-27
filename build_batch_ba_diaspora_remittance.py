# -*- coding: utf-8 -*-
"""Batch BA: Indians in the UK, US, Canada, Australia and Europe moving money to and from India, plus FAST-DS for foreign
pensions. Checker logic: tools/nri-money-transfer-logic.js (tests: node tools/nri-money-transfer-logic.test.js).
Facts as at 6 November 2026: LRS USD 250,000 and TCS from 1 April 2026 (Finance Act 2026: 2% education/medical above
INR 10 lakh, flat 2% tour packages, 20% other above INR 10 lakh); NRO repatriation USD 1 million per financial year;
Form 15CA/15CB = Form 145/146 under the Income-tax Act, 2025; UK FIG regime from 6 April 2025 and TRF 12% (2025-26,
2026-27) / 15% (2027-28); US 1% remittance excise tax from 1 January 2026, Form 3520 USD 100,000, FBAR USD 10,000,
Form 8938 USD 50,000/75,000, 2026 gift exclusion USD 19,000; Canada T1135 CAD 100,000; Australia TA 2021/2."""
import json
import sys
from build_nro_guides import GENERAL, LINKS, RBI, TAX, write_general
from build_batch_fc_nro_to_nre_transfer import CHECKER, DEPOSITS

TRANSFERS_ONLY = __name__ == "__main__" and "--transfers-only" in sys.argv
CHECKER_ONLY = __name__ == "__main__" and "--checker-only" in sys.argv
import re
from urllib.parse import quote
from build_lib import page, write_page

DOMAIN = "https://bharatquantumprospera.com"
UPDATED = "Last updated: 6 November 2026."


def wa(topic):
    return "https://wa.me/917801887130?text=" + quote(f"Hi Durgesh, I live in {topic} and need help moving money to/from India. My situation: ")


def contact(where):
    return (f"WhatsApp +91 78018 87130 or email info@bharatquantumprospera.com: tell us where you live ({where}), how much you want to move and from which "
            "account. We reply the same working day with what is needed and a fixed-scope quote. Form 15CB can usually be issued within 24 hours once documents are complete.")


def ul(*items):
    return "<ul>" + "".join(f"<li>{i}</li>" for i in items) + "</ul>"


def cta_box(where, text="Moving money and not sure what applies?"):
    return (f'<div style="border:1px solid var(--line);border-radius:10px;padding:16px 18px;margin:18px 0;background:var(--bg-soft)">'
            f'<p style="margin:0 0 8px;font-weight:600">{text}</p>'
            f'<p style="margin:0">Use the free <a href="nri-send-money-to-from-india-checker.html">send-money checker</a> or message CA Durgesh Chavda on '
            f'<a href="{wa(where)}" target="_blank" rel="noopener"><strong>WhatsApp</strong></a> with your country, amount and account.</p></div>')


COUNTRIES = {
    "UK": ("the UK", "send-money-uk-to-india-india-to-uk-nri-tax-fema-2026",
           "Send Money From the UK to India (and India to the UK) in 2026: Tax, FEMA and HMRC Rules for Indians in Britain", [
               ("returning-to-india-from-uk-isa-uk-pension-property-split-year-india-tax-2026.html", "Returning to India from the UK"),
               ("how-to-invest-in-indian-stock-market-from-usa-uk-uae-nri-oci-foreigner-demat-pis-tax-2026.html", "Investing in Indian shares"),
           ]),
    "US": ("the US", "send-money-usa-to-india-india-to-usa-nri-tax-fema-2026",
           "Send Money From the USA to India (and India to the USA) in 2026: 1% Remittance Tax, Form 3520, FBAR and FEMA", [
               ("us-citizen-buy-own-property-india-oci-fema-tax-fbar-2026.html", "US citizens and Indian property"),
               ("how-to-invest-in-indian-stock-market-from-usa-uk-uae-nri-oci-foreigner-demat-pis-tax-2026.html", "Investing in Indian shares"),
           ]),
    "CA": ("Canada", "send-money-canada-to-india-india-to-canada-nri-tax-2026",
           "Send Money From Canada to India (and India to Canada) in 2026: T1135, CRA and FEMA Rules for Indians in Canada", [
               ("india-canada-dtaa-tax-treaty-nri-rates-capital-gains-foreign-tax-credit-2026.html", "India–Canada tax treaty"),
               ("india-australia-dtaa-tax-treaty-nri-rates-capital-gains-fito-2026.html", "India–Australia tax treaty"),
           ]),
    "AU": ("Australia", "send-money-australia-to-india-india-to-australia-nri-tax-2026",
           "Send Money From Australia to India (and India to Australia) in 2026: ATO, Gift and FEMA Rules for Indians in Australia", [
               ("india-canada-dtaa-tax-treaty-nri-rates-capital-gains-foreign-tax-credit-2026.html", "India–Canada tax treaty"),
               ("india-australia-dtaa-tax-treaty-nri-rates-capital-gains-fito-2026.html", "India–Australia tax treaty"),
           ]),
    "EU": ("Europe", "send-money-europe-to-india-germany-netherlands-ireland-nri-2026",
           "Send Money From Germany, the Netherlands, Ireland or France to India (and Back) in 2026: FEMA, Tax and CRS for Indians in Europe", [
               ("india-germany-dtaa-tax-treaty-nri-company-rates-10-percent-2026.html", "India–Germany tax treaty"),
               ("india-netherlands-dtaa-tax-treaty-nri-company-rates-mfn-nestle-2026.html", "India–Netherlands tax treaty"),
           ]),
}

LOCAL_CHECKS = {
    "UK": (
        "Which year did the income arise?",
        "Keep a breakdown of the original savings, rent, interest and gains. From 6 April 2025 the UK replaced the remittance basis. A UK resident generally needs to consider foreign income even if it stays in India. Check eligibility for the four-year foreign income and gains regime after ten consecutive tax years of non-UK residence.",
        "For former remittance-basis users, trace pre-6 April 2025 income before mixing accounts. The Temporary Repatriation Facility covers qualifying designated amounts at 12% in 2025–26 and 2026–27 and 15% in 2027–28. A transfer alone does not make a designation.",
        "Does sending savings to India settle UK gift questions?",
        "Separate a move between accounts owned by the same person from a gift. For a gift, keep the date, recipient and source and check inheritance tax exemptions and the applicable time limits.",
        [('https://www.gov.uk/guidance/check-if-you-can-claim-the-4-year-foreign-income-and-gains-regime', 'HMRC eligibility'),
         ('https://www.gov.uk/hmrc-internal-manuals/residence-domicile-and-remittance-basis/rdrm73400', 'Temporary Repatriation Facility'),
         ('https://www.gov.uk/inheritance-tax/gifts', 'UK gifts')]),
    "US": (
        "How was the transfer funded?",
        "For covered US remittances from 1 January 2026, the 1% federal tax applies to cash, money orders, cashier’s cheques and similar physical funding. Qualifying account withdrawals and US-issued debit or credit cards are generally excluded. Keep the funding receipt. For gifts to someone in India, check Form 709 separately.",
        "In the other direction, a US person receiving more than USD 100,000 in aggregate gifts or bequests from a nonresident alien or foreign estate during the year generally checks Form 3520. Combine related donors where required. Transfers of the recipient’s own savings are different.",
        "Can an Indian account count for FBAR without a transfer?",
        "Yes. Check whether the combined value of reportable foreign accounts exceeded USD 10,000 at any time in the calendar year. A Form 8938 assessment is separate.",
        [('https://www.irs.gov/newsroom/treasury-irs-issue-proposed-regulations-on-the-new-remittance-transfer-tax-established-under-the-one-big-beautiful-bill', 'IRS remittance guidance'),
         ('https://www.irs.gov/businesses/gifts-from-foreign-person', 'Foreign gifts'),
         ('https://www.irs.gov/instructions/i709', 'Form 709'),
         ('https://www.irs.gov/businesses/small-businesses-self-employed/report-of-foreign-bank-and-financial-accounts-fbar', 'FBAR')]),
    "CA": (
        "Which amount matters for Form T1135?",
        "For Canadian residents, the usual T1135 test uses the total cost amount of specified foreign property held at any point during the year. Review Indian bank deposits and other reportable holdings together. A single wire amount or a 31 December balance can miss the test.",
        "For example, assume two qualifying holdings cost CAD 65,000 and CAD 40,000 and are held at the same time. Together they exceed CAD 100,000. Confirm any exclusion, including the individual’s first year of Canadian residence, before drawing a filing conclusion.",
        "Does being below CAD 100,000 exempt Indian interest?",
        "No. Foreign income reporting is a separate question from T1135. Retain interest statements, tax withheld and currency records even where the form is unnecessary.",
        [('https://www.canada.ca/en/revenue-agency/services/tax/international-non-residents/information-been-moved/foreign-reporting/questions-answers-about-form-t1135.html', 'CRA Form T1135 questions')]),
    "AU": (
        "Can the records distinguish a gift from a loan?",
        "For a family transfer, keep the sender’s bank trail and contemporaneous evidence of why the money was sent. A genuine personal gift is generally different from payment for work or a distribution from a foreign trust. For a loan, retain agreed terms and actual repayments.",
        "Australian residents generally consider foreign income, including Indian interest, even when the funds stay offshore. Check temporary resident rules separately. Retain income dates, currency conversions and evidence of Indian tax for any foreign income tax offset review.",
        "Is the bank narration enough to establish a gift?",
        "A reference saying gift alone cannot establish the source. Reconcile the sender, relationship, ability to fund the payment and any obligation to repay.",
        [('https://www.ato.gov.au/law/view/document?DocID=TPA%2FTA20212%2FNAT%2FATO%2F00001', 'ATO Taxpayer Alert 2021/2'),
         ('https://www.ato.gov.au/convertforeignincome', 'ATO foreign income')]),
    "EU": (
        "Which country’s rules apply?",
        "Germany, the Netherlands, Ireland and France have different domestic rules. Start with residence for each relevant year and any tax treaty. Split the amount into savings, interest, rent, gains and gifts. Check local reporting of each component and foreign accounts separately.",
        "Keep the Indian tax statement and currency conversion details. If two countries claim residence or tax the same income, check the applicable treaty and local relief procedure. Common Reporting Standard information exchange is separate from a person’s filing obligations.",
        "Does an Indian exemption settle the European tax treatment?",
        "No. Check how the country of tax residence treats the account and its income. Gift and inheritance rules can also differ by country.",
        [('https://europa.eu/youreurope/citizens/work/taxes/income-taxes-abroad/index_en.htm', 'EU guidance on residence and tax'),
         ('https://taxation-customs.ec.europa.eu/taxation/tax-transparency-cooperation/administrative-co-operation-and-mutual-assistance/directive-administrative-cooperation-dac/dac2_en', 'Financial account information exchange')]),
}

# Local detail checked against the linked official pages on 27 December 2026.
LOCAL_MORE = {
    "UK": ("Dates, credit and gifts",
           "<ul><li><strong>Two tax years.</strong> India uses 1 April to 31 March and the UK uses 6 April to 5 April. Date each receipt before placing it in a UK return.</li>"
           "<li><strong>New to UK returns.</strong> Tell HMRC by 5 October after the tax year in which you had the income.</li>"
           "<li><strong>Tax already paid in India.</strong> You can usually claim Foreign Tax Credit Relief, within the treaty and UK limits.</li>"
           "<li><strong>Gifts to family.</strong> The yearly inheritance tax exemption is £3,000 for all gifts together. Larger gifts can matter if the giver dies within seven years.</li></ul>",
           [("https://www.gov.uk/tax-foreign-income/paying-tax", "Reporting foreign income"), ("https://www.gov.uk/tax-foreign-income/taxed-twice", "Foreign Tax Credit Relief")],
           [("Do I report Indian interest if I never bring it to the UK?", "Generally yes, if you are UK resident and no relief applies. The remittance basis ended on 6 April 2025.")]),
    "US": ("Three separate reports",
           "<table><thead><tr><th>Report</th><th>When to check it</th></tr></thead><tbody>"
           "<tr><td>FBAR</td><td>Foreign accounts together exceed USD 10,000 at any time in the calendar year. Due 15 April, with an automatic extension to 15 October</td></tr>"
           "<tr><td>Form 8938</td><td>For an unmarried person living in the US, foreign financial assets exceed USD 50,000 on the last day of the year or USD 75,000 at any time. Other thresholds apply to joint filers and people living abroad</td></tr>"
           "<tr><td>Form 709</td><td>Gifts to one person exceed USD 19,000 in 2026 or USD 20,000 in 2027</td></tr></tbody></table>"
           "<p>The same Indian account can appear in more than one report. Filing one does not replace another.</p>",
           [("https://www.irs.gov/businesses/corporations/summary-of-fatca-reporting-for-us-taxpayers", "Form 8938 thresholds"), ("https://www.irs.gov/businesses/small-businesses-self-employed/frequently-asked-questions-on-gift-taxes", "Gift tax exclusion by year")],
           [("Do I file Form 3520 for my own savings?", "That form covers certain gifts, bequests and foreign trusts. Moving your own savings is different. Keep proof that both accounts are yours.")]),
    "CA": ("Dates, penalty and records",
           "<ul><li><strong>Due date.</strong> Form T1135 is due on the same date as your income tax return.</li>"
           "<li><strong>Late filing.</strong> The basic penalty is CAD 25 a day for up to 100 days. Higher penalties apply in serious cases.</li>"
           "<li><strong>Two calendars.</strong> Canada uses the calendar year and India uses April to March. An Indian certificate for 2026–27 covers part of two Canadian years.</li>"
           "<li><strong>Cost records.</strong> Keep the purchase cost in rupees and the Canadian dollar rate for that date.</li></ul>",
           [("https://www.canada.ca/en/revenue-agency/services/tax/international-non-residents/information-been-moved/foreign-reporting/questions-answers-about-penalties.html", "CRA penalties")],
           [("Does moving money to Canada remove it from T1135?", "Only from the date you no longer hold it in India. The test looks at any point in the year, so earlier holdings can still count.")]),
    "AU": ("Tax year and credit for Indian tax",
           "<ul><li><strong>Two calendars.</strong> Australia’s income year runs from 1 July to 30 June. Split an Indian April to March certificate using the dated entries.</li>"
           "<li><strong>Small credits.</strong> If you claim a foreign income tax offset of AUD 1,000 or less, you record the foreign tax actually paid. You do not need to work out the offset limit.</li>"
           "<li><strong>Larger credits.</strong> Work out the limit first. Unused offset is not refunded or carried forward.</li>"
           "<li><strong>Proof.</strong> The Indian tax must have been paid. A deduction shown on a certificate should match the Indian tax records.</li></ul>",
           [("https://www.ato.gov.au/individuals-and-families/your-tax-return/instructions-to-complete-your-tax-return/mytax-instructions/2026/tax-offsets/foreign-income-tax-offset", "ATO foreign income tax offset 2026")],
           [("Can I claim Indian tax that was refunded?", "The offset is for foreign tax actually paid. If India refunds part of it, the Australian claim may need correcting.")]),
    "EU": ("Four countries, four different checks",
           "<table><thead><tr><th>Where you live</th><th>One rule to check</th></tr></thead><tbody>"
           "<tr><td>Germany</td><td>Gift tax allowances depend on the relationship: EUR 400,000 from a parent to a child, and EUR 20,000 for many others. A taxable gift must be reported to the tax office within three months</td></tr>"
           "<tr><td>Netherlands</td><td>Savings and investments fall in box 3. The tax-free amount for 2026 is EUR 59,357 a person. Check how your Indian accounts are treated</td></tr>"
           "<tr><td>Ireland</td><td>The lifetime threshold for gifts and inheritances from a parent to a child is EUR 420,000 from 7 October 2026. It was EUR 400,000 before that date</td></tr>"
           "<tr><td>France</td><td>Declare each foreign account with your yearly return on form 3916. The usual fine is EUR 1,500 for each account left out</td></tr></tbody></table>",
           [("https://www.gesetze-im-internet.de/erbstg_1974/__16.html", "German gift tax allowances"), ("https://www.gesetze-im-internet.de/erbstg_1974/__30.html", "German reporting deadline"),
            ("https://www.belastingdienst.nl/wps/wcm/connect/nl/box-3/content/heffingsvrij-vermogen", "Dutch box 3 allowance"),
            ("https://www.revenue.ie/en/gains-gifts-and-inheritance/cat-thresholds-rates-and-aggregation-rules/cat-thresholds.aspx", "Irish thresholds"),
            ("https://www.service-public.gouv.fr/particuliers/vosdroits/F34342?lang=en", "French account declaration")],
           [("I moved between two European countries. Which one do I use?", "Check residence for each year separately. Two countries can both treat you as resident for part of a year, and the treaty then helps decide.")]),
}
PAGES = []
for code, (where, slug, title, more) in COUNTRIES.items():
    question, first, second, local_q, local_a, refs = LOCAL_CHECKS[code]
    more_h, more_b, more_refs, more_faqs = LOCAL_MORE[code]
    source_links = "".join(f'<li><a href="{url}">{name}</a></li>' for url, name in refs + more_refs)
    PAGES.append(dict(
        slug=slug, title=title, heading=f"Moving money between India and <em>{where}</em>",
        educational=True, modified="2026-12-27", kicker="/ NRI banking &middot; Updated 27 December 2026",
        lead=f"The Indian rules are the same wherever you live. This page covers what changes in {where}: local reporting, gifts and credit for Indian tax.",
        sections=[
            ("/ Local rules", question, f"<p>{first}</p><p>{second}</p>"),
            ("/ In practice", more_h, more_b),
            ("/ The Indian side", "One guide for every country.",
             f'<p>Read <a href="{GENERAL}.html">sending money from an NRO account</a> for the USD 1 million limit, current income, documents and Forms 145 and 146. Moving money into NRE has its own <a href="{LINKS["nre"][0]}">document checklist</a>.</p>'
             '<p>For money coming to India, match the overseas debit to the Indian credit, and record whether it is your own savings, a gift or a loan.</p>'),
            ("/ Official sources", "Rules and evidence",
             f'<ul>{source_links}</ul><p>Checked on 27 December 2026. The Indian sources are listed in the shared guide.</p>'),
        ],
        faqs=[(local_q, local_a), *more_faqs],
        related=[(CHECKER + ".html", "Transfer checker"), (GENERAL + ".html", "Repatriation from India"),
                 ("form-15ca-15cb-foreign-remittance-india.html", "Remittance forms"), ("nre-nro-fcnr-account-tax-rules.html", "NRE, NRO and FCNR accounts"), *more],
        cta_h="", cta_b="", keywords=f"transfer money India {where}, NRO remittance, Form 145, Form 146",
        desc=f"Moving money between India and {where}: local reporting, gifts and credit for Indian tax, with links to official rules. {question}",
        howto=None))

# The NRO guides share the same RBI and rule 220 guidance.
if not TRANSFERS_ONLY and not CHECKER_ONLY:
    write_general()

# FAST-DS for foreign pensions and accounts
PAGES.append(dict(
    slug="fast-ds-uk-pension-isa-canada-rrsp-australia-super-schedule-fa",
    title="FAST-DS 2026 for UK Pensions and ISAs, Canadian RRSP/TFSA and Australian Super Not in Schedule FA",
    em="returning NRIs from the UK, Canada and Australia.",
    kicker="/ FAST-DS 2026 &middot; Returning NRIs &middot; Updated 2026-11-06",
    lead=("If you moved back to India from the UK, Canada or Australia and kept a pension, ISA, RRSP, TFSA, superannuation or bank account there, it had to be listed in the foreign-assets schedule (Schedule FA) of your Indian return from your first year as resident and ordinarily resident. "
          "Assets built from income earned while you were non-resident and not reported fall in Category 2 of FAST-DS 2026: a flat fee of INR 1 lakh if the value is INR 5 crore or less. Interest or dividends actually earned in resident years and not offered to tax are Category 1 (60%). Declarations close on 31 December 2026."),
    sections=[("/ Typical holdings", "How each is usually treated.",
               "<table><thead><tr><th>Holding</th><th>If built while non-resident and not in Schedule FA</th><th>Watch for</th></tr></thead><tbody>"
               "<tr><td>UK workplace pension or SIPP</td><td>Category 2 (INR 1 lakh, up to INR 5 crore)</td><td>India's relief for foreign retirement accounts (section 89A up to FY 2025-26; section 158 and <a href='form-40-foreign-retirement-account-401k-ira-uk-pension-rrsp-super-defer-tax-india.html'>Form 40</a> from 2026-27) lets accruals be taxed on withdrawal</td></tr>"
               "<tr><td>UK ISA (cash or stocks)</td><td>Category 2</td><td>ISA interest and dividends are tax-free in the UK but taxable in India in resident years: unreported amounts are Category 1</td></tr>"
               "<tr><td>Canadian RRSP</td><td>Category 2</td><td>Canada is a notified country for section 89A</td></tr>"
               "<tr><td>Canadian TFSA</td><td>Category 2</td><td>Income inside it is tax-free in Canada, not in India once you are resident and ordinarily resident</td></tr>"
               "<tr><td>Australian superannuation</td><td>Category 2</td><td>Australia was not notified under section 89A (up to FY 2025-26), but the official Form 40 FAQ lists it as notified under section 158 from 2026-27: see <a href='form-40-foreign-retirement-account-401k-ira-uk-pension-rrsp-super-defer-tax-india.html'>Form 40</a></td></tr>"
               "<tr><td>Foreign bank or brokerage account</td><td>Category 2</td><td>Unreported interest or dividends in resident years: Category 1</td></tr></tbody></table>"
               + cta_box("India (returned from abroad)", "Returned with a pension, ISA, RRSP or super?")),
              ("/ Before you file", "Check these first.",
               ul('Your residential status year by year since returning: RNOR years generally need no Schedule FA (<a href="residential-status-calculator-india-nri-rnor-section-6.html">residential status calculator</a>).',
                  "Whether any contributions were made from Indian income after you returned (Category 2 if that income was taxed in India).",
                  "Whether growth inside a foreign retirement account was taxable in India each year: a technical point that depends on the account and the treaty, so have it reviewed before choosing a category.",
                  "Total Category 2 value within INR 5 crore and Category 1 items within INR 1 crore.") +
               '<p>More: <a href="fast-ds-rsu-espp-us-shares-401k-which-category.html">FAST-DS for RSUs, ESPP and 401(k)</a>, <a href="fast-ds-returning-nri-foreign-accounts-not-reported.html">returning NRIs</a>, <a href="fast-ds-2026-eligibility-checker.html">eligibility checker</a>.</p>'
               f'<p><strong>Source:</strong> Finance Act, 2026, Chapter IV (sections 130 to 144), the Foreign Assets of Small Taxpayers Disclosure Scheme, 2026; section 89A of the Income-tax Act, 1961 and rule 21AAA; section 158 of the Income-tax Act, 2025, rule 74 and the Form 40 FAQs. <em>{UPDATED}</em></p>')],
    faqs=[("Do I need FAST-DS for my UK pension after returning to India?", "If you have been resident and ordinarily resident and did not list it in Schedule FA, usually yes, under Category 2 (INR 1 lakh fee, value up to INR 5 crore) for a pension built while non-resident."),
          ("Is ISA income taxable in India?", "Yes, in years you are resident and ordinarily resident, even though it is tax-free in the UK. Unreported ISA interest or dividends are undisclosed foreign income (Category 1, 60%)."),
          ("Is Australian super covered by FAST-DS?", "Yes. Super built while non-resident and not reported after becoming resident and ordinarily resident is usually Category 2. Australia was not notified under section 89A (up to FY 2025-26); the official Form 40 FAQ lists it as notified under section 158 from tax year 2026-27, so the deferral can now be considered."),
          ("What is the deadline?", "Declarations under FAST-DS 2026 close on 31 December 2026."),
          ("Can BQP file FAST-DS for my foreign pension?", "Yes. " + contact("India, returned from abroad"))],
    related=[("fast-ds-2026-eligibility-checker.html", "FAST-DS eligibility checker"), ("fast-ds-2026-filing-help-chartered-accountant.html", "FAST-DS filing help"),
             ("fast-ds-rsu-espp-us-shares-401k-which-category.html", "FAST-DS for RSUs and 401(k)")],
    cta_h="Declare your foreign pension before 31 December", cta_b=contact("India, returned from abroad"),
    keywords="FAST-DS UK pension, FAST-DS ISA, FAST-DS RRSP, FAST-DS TFSA, FAST-DS Australian super, UK pension Schedule FA returning NRI, ISA taxable in India, superannuation Schedule FA India, section 89A foreign retirement account",
    desc="FAST-DS 2026 for returning NRIs with a UK pension or ISA, Canadian RRSP/TFSA or Australian super missing from Schedule FA: usually Category 2 (INR 1 lakh, up to INR 5 crore); unreported income Category 1 (60%). Deadline 31 December 2026.",
    howto=None))

# Checker (tool)
LOGIC = open("tools/nri-money-transfer-logic.js", encoding="utf-8").read().replace(
    'if (typeof module !== "undefined") module.exports = { moneyTransfer: moneyTransfer, tcsOnLrs: tcsOnLrs };', "")
_lrs = open("lrs-tcs-calculator.html", encoding="utf-8").read()
CALC_CSS = re.sub(r"\.calc-hero[^\n]*\n", "", re.search(r"<style>(.*?)</style>", _lrs, re.S).group(1))
CALC_CSS += ("\n  .calc-embed .calc-main{padding:0;max-width:none}\n  .calc-embed .rtrace{margin:8px 0 0;padding-left:18px;font-size:13px;line-height:1.55}\n"
             "  .calc-embed .rtrace li{margin:0 0 6px}\n  .calc-embed .result-card .rtrace strong,.calc-embed .result-card .rtrace b{color:#fff}\n  .calc-embed .rsec{font-size:13px;margin:14px 0 0;font-weight:600}\n")


def fld(fid, label, hint, opts=None, num=None):
    if opts:
        ctrl = f'<select id="{fid}">' + "".join(f'<option value="{v}">{t}</option>' for v, t in opts) + "</select>"
    else:
        ctrl = f'<input id="{fid}" type="number" min="0" step="any" value="{num}" inputmode="decimal" />'
    return f'<div class="field" id="w_{fid}"><label for="{fid}">{label} <span class="hint">{hint}</span></label>{ctrl}</div>'


INPUTS = (fld("mCountry", "Where do you (or the person abroad) live?", "", [("UK", "United Kingdom"), ("US", "United States"), ("CA", "Canada"), ("AU", "Australia"), ("EU", "Europe (Germany, Netherlands, Ireland, France and others)")])
          + fld("mDir", "Which way is the money going?", "", [("toIndia", "From abroad to India"), ("fromIndia", "From India to abroad")])
          + fld("mFund", "How are you paying?", "Matters for the US 1% remittance tax.", [("bank", "Qualifying US bank account or US-issued card"), ("cash", "Cash, money order or cashier's cheque")])
          + fld("mCredit", "Where is it going in India?", "", [("relative", "Gift to a relative (parents, spouse, siblings, children)"), ("ownNRE", "My own NRE account"), ("ownNRO", "My own NRO account"), ("nonRelative", "Gift to a friend or another non-relative")])
          + fld("mWho", "Who is sending it from India?", "", [("nri", "Me, an NRI, from my own Indian money"), ("resident", "A resident in India (for example my parents)")])
          + fld("mSource", "Which money?", "", [("NRO", "NRO – mixed or unsure"), ("current", "Current income sent abroad"), ("asset", "Eligible balance under the asset facility"), ("property", "Sale of Indian property"), ("NRE", "NRE account"), ("FCNR", "FCNR deposit")])
          + fld("mPurpose", "Purpose", "Decides the TCS rate.", [("gift", "Gift or maintenance for family abroad"), ("eduSelf", "Education (self-funded)"), ("eduLoan", "Education funded by a loan"), ("medical", "Medical treatment"), ("tour", "Overseas tour package"), ("investment", "Investment abroad")])
          + fld("mAmtINR", "Amount (INR)", "", num=1500000)
          + fld("mAmtUSD", "Example amount (USD)", "Only the portion using the asset facility.", num=100000)
          + fld("mOtherGifts", "Other gifts from non-relatives this financial year (INR)", "For the INR 50,000 limit.", num=0)
          + fld("mNroSoFar", "Earlier use of the asset facility (USD)", "Since 1 April across banks, including transfers to NRE under this facility.", num=0)
          + fld("mLrsSoFar", "Already sent abroad under LRS this financial year (INR)", "For the INR 10 lakh TCS threshold.", num=0)
          + fld("mRate", "Exchange rate (INR per USD)", "For the USD 250,000 LRS limit.", num=95))
CHECK_JS = LOGIC + r'''
(function(){
  function $(id){return document.getElementById(id);}
  function list(id, arr){$(id).innerHTML=arr.map(function(t){return "<li>"+t+"</li>";}).join(""); $(id+"H").style.display=arr.length?"":"none";}
  function vis(id, on){$("w_"+id).style.display=on?"":"none";}
  function show(){
    var dir=$("mDir").value, who=$("mWho").value, src=$("mSource").value, credit=$("mCredit").value;
    var into=dir==="toIndia", nri=!into&&who==="nri", res=!into&&who==="resident";
    vis("mFund",into&&$("mCountry").value==="US"); vis("mCredit",into); vis("mOtherGifts",into&&credit==="nonRelative");
    vis("mWho",!into); vis("mSource",nri); vis("mNroSoFar",nri&&src==="asset");
    vis("mPurpose",res); vis("mLrsSoFar",res); vis("mRate",res&&$("mPurpose").value!=="eduLoan");
    vis("mAmtINR",!nri); vis("mAmtUSD",nri&&src==="asset");
    var r=moneyTransfer({dir:dir,country:$("mCountry").value,fund:$("mFund").value,credit:credit,amountINR:Number($("mAmtINR").value),
      otherGiftsINR:Number($("mOtherGifts").value||0),who:who,source:src,amountUSD:Number($("mAmtUSD").value),nroSoFarUSD:Number($("mNroSoFar").value||0),
      purpose:$("mPurpose").value,lrsSoFarINR:Number($("mLrsSoFar").value||0),rate:Number($("mRate").value)});
    if(!r.ok){$("mOut").textContent="Check inputs";["mIndia","mForms","mLimits","mTax","mCountryOut"].forEach(function(id){list(id,[]);});list("mIndia",r.errors);return;}
    $("mOut").textContent=r.verdict;
    list("mIndia",r.india); list("mForms",r.forms); list("mLimits",r.limits); list("mTax",r.tax); list("mCountryOut",r.country);
  }
  ["mCountry","mDir","mFund","mCredit","mWho","mSource","mPurpose","mAmtINR","mAmtUSD","mOtherGifts","mNroSoFar","mLrsSoFar","mRate"].forEach(function(id){$(id).addEventListener("input",show);$(id).addEventListener("change",show);});
  show();
})();'''
app = {"@context": "https://schema.org", "@type": "WebApplication", "name": "Send Money To or From India Checker (UK, US, Canada, Australia, Europe)",
       "url": f"{DOMAIN}/nri-send-money-to-from-india-checker.html", "applicationCategory": "FinanceApplication", "operatingSystem": "Any",
       "description": "Shows the forms, limits, TCS and country-side reporting for sending money between India and the UK, US, Canada, Australia or Europe.",
       "author": {"@type": "Organization", "name": "Bharat Quantum Prospera", "url": DOMAIN},
       "publisher": {"@type": "AccountingService", "name": "Bharat Quantum Prospera", "url": DOMAIN}}
BLOCK = (f"<style>{CALC_CSS}</style>"
         f'<script type="application/ld+json">{json.dumps(app, separators=(",", ":"), ensure_ascii=False)}</script>'
         f'<div class="calc-embed" data-clarity-mask="true"><div class="calc-main"><div class="calc-card"><h2>Transfer example</h2><p class="sub">Use illustrative amounts only.</p>{INPUTS}</div>'
         '<div class="result-card"><div class="rlabel">Illustration</div><div class="rvalue red" id="mOut" aria-live="polite" style="font-size:22px;line-height:1.3">-</div>'
         '<p class="rsec" id="mIndiaH">In India</p><ul class="rtrace" id="mIndia"></ul>'
         '<p class="rsec" id="mFormsH">Forms</p><ul class="rtrace" id="mForms"></ul>'
         '<p class="rsec" id="mLimitsH">Limits</p><ul class="rtrace" id="mLimits"></ul>'
         '<p class="rsec" id="mTaxH">Tax</p><ul class="rtrace" id="mTax"></ul>'
         '<p class="rsec" id="mCountryOutH">Where you live</p><ul class="rtrace" id="mCountryOut"></ul>'
         '</div></div></div>'
         f"<script>{CHECK_JS}\n</script>")
PAGES.append(dict(
    slug=CHECKER,
    title="India Money Transfer Checker | NRO Income and Asset Limits",
    em="",
    kicker="/ Money transfers &middot; NRO guidance updated 17 December 2026",
    lead=("For an NRO transfer abroad, separate current income from balances using the USD 1 million asset facility. Choose mixed funds if the source is unclear. Only the asset option adds amounts against that facility."),
    sections=[("/ Checker", "Compare transfer routes", BLOCK + '<p>Illustrations only. Eligibility, tax and reporting depend on the underlying facts. Confirm the route with the authorised dealer. Country examples reflect 6 November 2026 and need separate review.</p>'),
              ("/ NRO records", "What should the bank be able to trace?",
               '<p>For rent or interest, match each receipt to the agreement or statement and applicable tax record. For a sale or inheritance, retain title, payment and acquisition records. List earlier use of the asset facility separately.</p>'
               f'<p>See the <a href="{LINKS["nre"][0]}">NRO to NRE transfer checklist</a> and <a href="{GENERAL}.html">current income and asset examples</a>.</p>'
               f'<ul><li><a href="{DEPOSITS}">RBI deposit rules, paragraphs 4.7 and 6.8</a>.</li>{RBI}{TAX}</ul>'),
              ("/ Country guides", "Read more for where you live.",
               ul('<a href="send-money-uk-to-india-india-to-uk-nri-tax-fema-2026.html">United Kingdom</a> and the foreign income and gains regime.',
                  '<a href="send-money-usa-to-india-india-to-usa-nri-tax-fema-2026.html">United States</a>: 1% remittance tax, Form 3520, FBAR, PFICs.',
                  '<a href="send-money-canada-to-india-india-to-canada-nri-tax-2026.html">Canada</a> and the T1135 cost test.',
                  '<a href="send-money-australia-to-india-india-to-australia-nri-tax-2026.html">Australia</a> and evidence of family gifts.',
                  '<a href="send-money-europe-to-india-germany-netherlands-ireland-nri-2026.html">Europe</a> and residence checks.',
                  '<a href="repatriate-money-from-india-to-abroad-nro-usd-1-million-15ca-15cb-2026.html">How to repatriate money from India</a>, step by step.')),
              ("/ Limits", "Which financial year applies?",
               '<p>The USD 1 million asset facility uses the April–March financial year. The <a href="https://www.rbi.org.in/Scripts/BS_ViewMasDirections.aspx?id=10192">Liberalised Remittance Scheme</a> for resident individuals has separate rules. Its usual USD 250,000 annual limit is a different test.</p>')],
    faqs=[("How much money can an NRI send abroad from NRO?", "Documented current income may be remitted separately. Eligible asset transfers share a USD 1 million facility each April to March. Confirm which credits qualify with the authorised dealer."),
          ("Why is there no total for mixed funds?", "The balance alone cannot identify current income, savings or eligible sale proceeds. Separate the credits and establish which amounts use the asset facility before adding them."),
          ("Is Form 146 compulsory for every NRO payment?", "No. Form 146 supports Part C of Form 145. The tax treatment, rule 220 and bank documentation need separate checks."),
          ("Is a transfer from my own foreign account income in India?", "Moving existing funds between your own accounts does not itself create income. Review the source and when and where the income was first received.")],
    related=[("repatriate-money-from-india-to-abroad-nro-usd-1-million-15ca-15cb-2026.html", "Repatriate money from India"), ("lrs-tcs-calculator.html", "LRS TCS calculator"),
             ("nri-gift-indian-relatives-section-56-fema-2026.html", "Gifts to NRI relatives")],
    cta_h="", cta_b="",
    keywords="send money to India checker, transfer money from India to UK USA Canada Australia, NRI money transfer rules 2026, how much money can NRI send from India, parents send money abroad LRS TCS 2026, NRO repatriation calculator, US remittance tax India, Form 3520 gift from parents India",
    desc="Compare current income, mixed NRO funds and transfers under the USD 1 million asset facility. Check bank records, Form 145 and Form 146.",
    howto=None))

ALSO_READ = ("/ Also read", "Property, inheritance and study abroad.", ul(
    '<a href="sell-property-in-india-living-in-uk-usa-canada-australia-tax-both-countries-2026.html">Selling Indian property while living abroad</a>: tax in both countries and moving the money.',
    '<a href="inherit-money-property-from-india-living-in-uk-usa-canada-australia-2026.html">Inheriting money or property from India</a>: no Indian inheritance tax, Form 3520, repatriation.',
    '<a href="parents-send-money-child-studying-abroad-uk-usa-canada-australia-lrs-tcs-2026.html">Parents paying for study abroad</a>: LRS and TCS of nil, 2% or 20%.',
    '<a href="nri-money-transfer-questions-answered-uk-usa-canada-australia-2026.html">28 questions answered</a> about moving money to and from India.',
    '<a href="tcs-refund-foreign-remittance-lrs-how-to-claim-itr-employer-2026.html">TCS refund on foreign remittance</a>: through your return or your employer.',
    '<a href="form-40-foreign-retirement-account-401k-ira-uk-pension-rrsp-super-defer-tax-india.html">Form 40</a>: defer Indian tax on a 401(k), UK pension, RRSP or super.',
    '<a href="foreign-life-insurance-policy-returning-nri-schedule-fa-fast-ds-tax-on-maturity.html">Foreign life insurance policies</a> after moving back.'))
for p in PAGES:
    checker = p["slug"] == CHECKER
    educational = checker or p.get("educational", False)
    if (CHECKER_ONLY and not checker) or (TRANSFERS_ONLY and not educational):
        continue
    p["sections"] = p["sections"] + [ALSO_READ]
    html = page(slug=p["slug"], title=p["title"], description=p["desc"], keywords=p["keywords"],
                hero_kicker=p["kicker"], hero_title_html="Sending money <em>to or from India</em>" if checker else p.get("heading") or f'{p["title"]}, <em>{p["em"]}</em>',
                hero_lead=p["lead"], sections=p["sections"], faqs=p["faqs"],
                related=[(h, "Related", t) for h, t in p["related"]],
                cta_headline=p["cta_h"], cta_body=p["cta_b"], howto=p["howto"], educational=educational)
    if educational:
        html = html.replace("Prepared with AI assistance for general information.", "Prepared with AI assistance in research and drafting. General information only.")
    write_page(p["slug"], html, newline="\n" if educational else "\r\n", modified=p.get("modified"))
print("Checker complete" if CHECKER_ONLY else "Transfer guides complete" if TRANSFERS_ONLY else f"Batch BA complete: {len(PAGES) + 1} pages")
