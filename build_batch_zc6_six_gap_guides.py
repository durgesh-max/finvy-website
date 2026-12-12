# -*- coding: utf-8 -*-
"""Batch ZC6 (12 Dec 2026): six guides for questions people search that no page on the site answered (web research, Dec 2026):
1. RNOR: foreign income credited directly to an Indian bank account (received in India -> taxable; Keshav Mills SC 1953).
2. TDS payment codes under the Income-tax Act, 2025.
3. Contracts that still cite Income-tax Act, 1961 sections.
4. Is the Delaware flip tax-free? The myth and the residency trap.
5. iSAFE notes and the Delaware flip.
6. Reverse flip to India (2026): costs, the Tiger Global TRC ruling, GIFT City.
No fees or prices quoted (owner's choice). Each page: answer first, sources, FAQ, call box. Sources listed per page."""
import advisory_lib as A
from advisory_lib import ul, table, call_box, sources
from build_lib import page, write_page

A.UPDATED = "Last updated: 12 December 2026."

P = {
    # existing pages linked from the new guides
    "rnor": "rnor-status-india-how-many-years-conditions-729-days-9-of-10-years-returning-nri-tax-2026.html",
    "return": "nri-returning-india-tax-rnor-transition.html",
    "foreign": "foreign-income-tax-india-2026-taxable-for-residents-rnor-nri-schedule-fsi-fa-foreign-tax-credit.html",
    "roth": "roth-ira-taxability-in-india-returning-nri-resident-rnor-form-40-10ee-section-158-89a-accrual-vs-withdrawal-schedule-fa-2026.html",
    "h1b": "h1b-holders-returning-to-india-tax-rnor-401k-2026.html",
    "schfa": "do-i-need-to-report-foreign-assets-itr-schedule-fa-who-must-file-penalty-2026.html",
    "rescalc": "residential-status-calculator-india-nri-rnor-section-6.html",
    "map": "income-tax-act-2025-section-mapping-old-vs-new-54-is-82-80c-is-123-nri.html",
    "challan": "income-tax-challan-correction-online-2026-wrong-assessment-year-tax-year-minor-head-100-300-400-7-days-30-days-income-tax-act-2025-vs-1961-e-pay-tax.html",
    "flip": "india-to-delaware-flip-structure.html",
    "flipcalc": "flip-tax-impact-calculator.html",
    "fliphow": "how-to-structure-india-us-flip-f-reorganization-step-by-step.html",
    "rflip": "reverse-flip-india-fast-track-inbound-merger-section-233-rbi-tax-2026.html",
    "rflipus": "us-india-reverse-flip-structure.html",
    "odi": "fema-odi-us-entity-indian-founder.html",
}
SLUGS = {
    "rnor_bank": "rnor-foreign-income-credited-to-indian-bank-account-taxable-received-in-india-returning-nri-2026",
    "tds_codes": "tds-payment-codes-income-tax-act-2025-section-393-old-section-194c-194j-mapping-challan-2026",
    "contracts": "contracts-citing-income-tax-act-1961-sections-update-for-income-tax-act-2025-gross-up-withholding-clauses",
    "flip_myth": "is-delaware-flip-tax-free-indian-founders-capital-gains-share-swap-residency-trap-2026",
    "isafe_flip": "isafe-delaware-flip-what-happens-to-isafe-ccps-us-investors-safe-indian-startup-2026",
    "rflip_2026": "reverse-flip-to-india-2026-cost-tiger-global-trc-not-conclusive-gift-city-reality",
}
P.update({k: v + ".html" for k, v in SLUGS.items()})


def L(k, t):
    return f'<a href="{P[k]}">{t}</a>'


PAGES = []

# ---------------------------------------------------------------- 1. RNOR: foreign income into an Indian bank account
C1 = ("WhatsApp +91 78018 87130 or email info@bharatquantumprospera.com with your return date, the years you lived abroad, "
      "and the foreign income you expect (salary, rent, retirement withdrawals, shares). Or book a call directly.")
PAGES.append(dict(
    slug=SLUGS["rnor_bank"],
    title="RNOR: Is Foreign Income Credited to an Indian Bank Account Taxable? (2026)",
    em="yes - foreign income that lands first in an Indian account is received in India.",
    kicker="/ Returning NRIs &middot; RNOR &middot; Updated 2026-12-12",
    lead=("<strong>Yes. As an RNOR (resident but not ordinarily resident), your foreign income is outside Indian tax only if it is first received outside India. "
          "If foreign salary, rent, interest, dividends or retirement withdrawals are paid straight into an Indian bank account, they are &ldquo;received in India&rdquo; and taxable, even in your RNOR years. "
          "If the same money is first credited to your foreign account and you move it to India later, the later transfer is not a new receipt and is not taxed again (Supreme Court, Keshav Mills, 1953). "
          "So the simplest rule for returning NRIs: keep foreign income landing in a foreign account during the RNOR window. "
          "CA Durgesh Chavda plans RNOR years for returning NRIs from the US, UK, UAE, Canada and Singapore.</strong>"),
    sections=[
        ("/ The rule", "What an RNOR is taxed on.",
         ul("<strong>Taxed:</strong> income received or deemed received in India; income that accrues or arises in India (salary for work done in India, rent from Indian property, Indian interest and capital gains).",
            "<strong>Foreign income taxed only if:</strong> it is received in India, or it comes from a business controlled in India or a profession set up in India.",
            "<strong>Not taxed:</strong> other foreign income first received outside India.",
            "<strong>Law:</strong> section 5(1) with section 6(6) of the Income-tax Act, 1961 for income up to 31 March 2026; section 5(1) with section 6(13) of the Income-tax Act, 2025 from tax year 2026-27. The rule is the same in both. See the " + L("map", "old-to-new section mapping") + ".")
         + "<p>Who is an RNOR and for how long: " + L("rnor", "RNOR conditions and how many years it lasts") + ". Check your own years with the " + L("rescalc", "residential status calculator") + ".</p>"),
        ("/ Where the money lands", "Foreign account first, or Indian account first?",
         table(["Foreign income", "Paid first into a foreign account", "Paid directly into an Indian account"], [
             ["Salary for work done abroad (for example, notice period)", "Not taxable for an RNOR", "Taxable: received in India"],
             ["Rent from a foreign property", "Not taxable", "Taxable"],
             ["US 401(k) / IRA withdrawal", "Not taxable", "Taxable - see " + L("h1b", "401(k) for returning H-1B holders")],
             ["Foreign bank interest, dividends, share sale proceeds", "Not taxable", "Taxable"],
             ["Salary for work done in India", "Taxable wherever it is paid", "Taxable"]])
         + "<p><strong>Why the first credit matters:</strong> in <em>Keshav Mills Ltd v. CIT</em> (1953), the Supreme Court held that income is received when the person first gets the money under their control, and that remitting an amount already received to another place is not a fresh receipt. "
           "So money that first reached your US, UK or UAE account can be moved to India later without making it taxable as received in India.</p>"
         + ul("<strong>NRE accounts:</strong> a 2017 CBDT circular says a non-resident seafarer's salary is not taxable merely because it is credited to an NRE account, but a tribunal has taken the opposite view in another case, and the circular does not cover RNORs. Once you are resident you must redesignate NRE accounts anyway, so do not rely on them.",
              "<strong>Tell payers early:</strong> update the bank details on your foreign payroll, tenant, broker and retirement plan before you move, so payments keep landing abroad during your RNOR years.",
              "<strong>Keep proof:</strong> foreign bank statements showing the first credit, then the transfer to India.")),
        ("/ After the RNOR years", "What changes when you become ROR.",
         ul("<strong>Worldwide income:</strong> once you are resident and ordinarily resident (ROR), all foreign income is taxable in India wherever it is received; claim foreign tax credit with Form 67. See " + L("foreign", "foreign income tax for residents") + ".",
            "<strong>Schedule FA:</strong> the ITR instructions exempt non-residents and RNORs from Schedule FA; it starts once you are ROR. See " + L("schfa", "who must file Schedule FA") + ".",
            "<strong>Return form:</strong> an RNOR cannot use ITR-1; file ITR-2, or ITR-3 if you have business or professional income.",
            "<strong>Retirement accounts:</strong> US, UK and Canadian retirement accounts can be taxed on withdrawal rather than yearly, by election - see " + L("roth", "Roth IRA and 401(k) taxability") + ".",
            "<strong>Plan the whole move:</strong> " + L("return", "returning to India: the RNOR transition") + ".")
         + call_box("RNOR planning for my return to India", ["Your RNOR years from your travel history", "Which foreign income to keep landing abroad", "Timing salary, bonus, RSU and retirement withdrawals", "Bank accounts: NRE, NRO, resident and RFC", "Your first Indian return as RNOR"],
                    "Passport travel dates for the last 10 years, return date, list of foreign income and accounts.")
         + sources("Income-tax Act, 1961 sections 5 and 6(6); Income-tax Act, 2025 sections 5 and 6(13) (Taxmann, Upstox and TaxGuru summaries of the 2025 Act); Supreme Court, Keshav Mills Ltd v. CIT (1953 AIR 187, 30 January 1953, Indian Kanoon); CBDT Circular 13/2017 on seafarers' salary credited to NRE accounts and ITAT Kolkata, Aswini Kr Singh (ITA 595/Kol/2017); ITR instructions on Schedule FA for not ordinarily residents; CBDT Notification 25/2022 and Rule 21AAA on foreign retirement accounts.")),
    ],
    faqs=[
        ("Is foreign income credited to an Indian bank account taxable for an RNOR?", "Yes. Foreign income paid directly into an Indian account is received in India and taxable, even for an RNOR."),
        ("Is foreign income taxable if I transfer it to India later as an RNOR?", "No, if it was first credited to your foreign account. Moving money you already received abroad is not a fresh receipt in India."),
        ("Is my US 401(k) withdrawal taxable in India as an RNOR?", "Not if it is paid into your US account first. If it is paid straight into an Indian account, it is taxable as received in India."),
        ("Is salary for my notice period abroad taxable after I return?", "Salary for work done abroad is not taxable for an RNOR if paid into a foreign account; if paid directly into an Indian account it is taxable."),
        ("Do I need to fill Schedule FA as an RNOR?", "No. The ITR instructions exempt non-residents and not ordinarily residents; Schedule FA starts once you are resident and ordinarily resident."),
        ("How do I start?", C1),
    ],
    related=[(P["rnor"], "RNOR status: conditions and years"), (P["return"], "Returning to India: RNOR transition"), (P["foreign"], "Foreign income tax for residents"), (P["h1b"], "Returning H-1B holders and 401(k)")],
    cta_h="Plan your RNOR years before you move",
    cta_b="CA Durgesh Chavda maps your RNOR window, keeps foreign income outside Indian tax where the law allows, and files your first Indian return.",
    keywords="rnor foreign income credited to indian bank account, rnor foreign income taxable, received in india rnor, rnor 401k withdrawal india tax, rnor salary notice period tax, returning nri tax foreign income, keshav mills receipt, ca durgesh chavda",
    desc="RNOR and foreign income: paid into an Indian bank account it is taxable; first received abroad and moved later, it is not. Rules, examples, Schedule FA.",
    howto={"name": "How to keep foreign income outside Indian tax as an RNOR", "description": "Check status, route payments abroad, keep proof.", "steps": [
        {"name": "Confirm your RNOR years", "text": "Test the 9-of-10-years and 729-days-in-7-years conditions for each year after your return."},
        {"name": "Keep payments landing abroad", "text": "Leave foreign salary, rent, interest and retirement withdrawals paid into a foreign account."},
        {"name": "Move money to India later", "text": "Transfer from the foreign account to India; the transfer is not a new receipt."},
        {"name": "Keep proof and file", "text": "Keep foreign statements showing the first credit and file ITR-2 or ITR-3 as an RNOR."}]},
))

# ---------------------------------------------------------------- 5. iSAFE and the Delaware flip
P.update({"ccps": "convertible-instruments-india-ccd-ccps.html",
          "captable": "cap-table-management-for-startups-2026-what-it-holds-esop-pool-safe-ccd-ccps-fully-diluted-india-pas-3-fc-gpr-demat-delaware-stock-ledger-spreadsheet-vs-software.html",
          "gift": "best-ca-gift-city-ifsc-aif-setup-india.html"})
C5 = ("WhatsApp +91 78018 87130 or email info@bharatquantumprospera.com with your cap table, the iSAFE terms, where each holder lives, "
      "and what the US investor is asking for. Or book a call directly.")
PAGES.append(dict(
    slug=SLUGS["isafe_flip"],
    title="iSAFE and the Delaware Flip: What Happens to Your iSAFE (2026)",
    em="it is preference shares, so it is swapped, not simply carried over.",
    kicker="/ Startups &middot; iSAFE &middot; Delaware flip &middot; Updated 2026-12-12",
    lead=("<strong>An iSAFE in India is not a US-style SAFE contract: it is issued as compulsorily convertible preference shares (CCPS), because an Indian private company cannot hold investor money for future equity without allotting shares (Companies Act section 42) or creating a deposit. "
          "So when the company flips to Delaware, iSAFE holders do not simply carry their SAFE across: their CCPS are swapped into Delaware securities, or converted first, depending on the iSAFE terms and investor consent. "
          "The swap is a transfer: resident holders can owe Indian capital gains tax with no cash received, need ODI compliance, and the swap needs a SEBI-registered merchant banker valuation. "
          "Before agreeing to a flip because a US investor asked, compare it with staying Indian and issuing CCPS or convertible notes to that investor. "
          "CA Durgesh Chavda advises Indian founders on iSAFEs, flips and FEMA.</strong>"),
    sections=[
        ("/ What an iSAFE is in India", "A SAFE in name, preference shares in law.",
         table(["Point", "YC post-money SAFE (US)", "iSAFE (India)"], [
             ["Legal form", "A contract for future shares", "CCPS, allotted on investment"],
             ["Why", "US law allows it", "Money must be allotted as shares within 60 days (section 42(6)) or refunded with 12% interest; otherwise it can be a deposit"],
             ["Price", "Valuation cap and / or discount", "Valuation cap and / or discount, with a conversion formula fixed at issue for foreign investors (FEMA)"],
             ["Valuation report", "Not needed at signing", "Needed for foreign investors: CA, SEBI-registered merchant banker or cost accountant"],
             ["Angel tax", "-", "Section 56(2)(viib) no longer applies to shares issued from FY 2024-25"]])
         + "<p>The iSAFE format was launched by 100X.VC in 2019. More on Indian convertibles: " + L("ccps", "CCD and CCPS in India") + ". "
           "<strong>Convertible notes</strong> are the other route: only for DPIIT-recognised startups, INR 25 lakh or more per investor in one tranche, converted or repaid within 10 years.</p>"),
        ("/ What happens in a flip", "Your iSAFE holders, step by step.",
         ul("<strong>The swap:</strong> Indian shareholders, including CCPS (iSAFE) holders, transfer their Indian shares to the new Delaware parent for Delaware shares; the Indian company becomes a subsidiary. See " + L("flip", "the India-to-Delaware flip structure") + ".",
            "<strong>Convert first or swap as-is?</strong> There is no single rule. It depends on the iSAFE's reorganisation and conversion clauses and on each holder's consent: holders may convert to equity shares first, swap into mirror Delaware preferred stock, or receive a new US SAFE. Agree this in writing before the swap.",
            "<strong>Valuation:</strong> share swaps under FEMA need a valuation by a SEBI-registered merchant banker (or an investment banker outside India), whatever the amount.",
            "<strong>Resident holders - tax:</strong> the swap is a transfer; the gain is the fair value of the Delaware shares received less cost, taxed at 12.5% long-term (held over 24 months) or slab rates. Tax is due with no cash received. See " + L("flip_myth", "is the Delaware flip tax-free?") + ".",
            "<strong>Resident holders - FEMA:</strong> acquiring Delaware shares is overseas investment (ODI or portfolio investment) within the LRS limit of USD 250,000 a year for individuals. A resident individual with control (10% or more) of a foreign entity that has a subsidiary faces restrictions under the Overseas Investment rules - the common blocker for founders. See " + L("odi", "ODI for a US entity") + ".",
            "<strong>Foreign holders:</strong> they move from holding Indian FDI to holding the foreign parent; the transfer of Indian shares to the Delaware parent is still reported under FEMA.",
            "<strong>Cap table:</strong> rebuild the fully diluted cap table for both entities - see " + L("captable", "cap table management") + ".")),
        ("/ Before you say yes", "The founder checklist.",
         ul("Read every iSAFE for reorganisation, conversion and change-of-control clauses; list the consents you need.",
            "Map holders by residency: resident (ODI, LRS, Indian tax) and non-resident (FDI reporting, swap valuation).",
            "Check whether any resident founder would control a Delaware parent with an Indian subsidiary under the Overseas Investment rules.",
            "Get the merchant banker valuation and a written tax opinion before signing; model each resident holder's tax and the cash to pay it.",
            "Compare not flipping: CCPS to the foreign investor under the automatic route, or a convertible note. Some US funds invest only in US, Canadian, Cayman or Singapore companies - ask whether yours does.",
            "Remember reverse flips: Indian unicorns have paid heavily to come back - see " + L("rflip_2026", "reverse flip to India (2026)") + ".")
         + call_box("iSAFE holders and a Delaware flip", ["Reading your iSAFE terms", "Convert, swap or new SAFE for each holder", "Indian tax for resident holders", "ODI and FDI filings", "Flip vs staying Indian"],
                    "Cap table, iSAFE agreements, holder residency, term sheet or investor email asking for the flip.")
         + sources("Treelife - iSAFE notes in India and flip structure for Indian startups; Mondaq - Decoding iSAFE; Companies Act, 2013 section 42(6); RBI Master Direction - Foreign Investment in India (paras 6.14 convertible notes, 8.1 pricing, 8.4 swap valuation); Companies (Acceptance of Deposits) Amendment Rules, 2020 (10-year conversion); RBI Master Direction - Overseas Investment (2022); Income Tax Department - exemption from angel tax (Finance (No. 2) Act, 2024); Y Combinator - standard deal and SAFE documents; Inc42 on YC's flip requirement.")),
    ],
    faqs=[
        ("Is an iSAFE the same as a YC SAFE?", "No. An iSAFE is issued as compulsorily convertible preference shares, because Indian company law does not allow a bare contract for future equity."),
        ("What happens to my iSAFE if the company flips to Delaware?", "The CCPS are swapped into Delaware securities, or converted first, depending on the iSAFE terms and holder consent."),
        ("Do iSAFE holders pay tax in a flip?", "Resident holders can owe Indian capital gains tax on the fair value of the Delaware shares received, even though no cash is paid."),
        ("Do I have to flip to raise from US investors?", "Not always. Many foreign investors can buy CCPS in an Indian company under the automatic route; some US accelerators invest only in US, Canadian, Cayman or Singapore companies."),
        ("Can a startup issue convertible notes to foreign investors?", "Yes, if DPIIT-recognised: INR 25 lakh or more per investor in one tranche, converted or repaid within 10 years."),
        ("How do I start?", C5),
    ],
    related=[(P["flip"], "India-to-Delaware flip structure"), (P["flip_myth"], "Is the Delaware flip tax-free?"), (P["ccps"], "CCD and CCPS in India"), (P["odi"], "ODI for a US entity")],
    cta_h="Asked to flip? Check your iSAFEs first",
    cta_b="CA Durgesh Chavda works out what happens to each iSAFE holder, the tax and the FEMA filings, and whether you need to flip at all.",
    keywords="isafe delaware flip, what happens to isafe in flip, isafe ccps india, isafe vs yc safe, flip indian startup us investors, convertible note india startup fema, isafe tax, ca durgesh chavda",
    desc="iSAFEs are CCPS, so in a Delaware flip holders swap or convert. Capital gains, ODI, merchant banker valuation, and alternatives to flipping (2026).",
    howto={"name": "How to handle iSAFEs in a Delaware flip", "description": "Terms, holders, valuation, tax, filings.", "steps": [
        {"name": "Read the iSAFE terms", "text": "Find the reorganisation, conversion and change-of-control clauses and the consents needed."},
        {"name": "Map the holders", "text": "Split resident and non-resident holders; residents face ODI and Indian tax."},
        {"name": "Value and model tax", "text": "Get a SEBI-registered merchant banker valuation and model each resident holder's capital gains."},
        {"name": "Swap and file", "text": "Swap or convert as agreed, then complete ODI and FDI reporting."}]},
))

# ---------------------------------------------------------------- 2. TDS payment codes
P.update({"tdsrate": "tds-rate-chart-fy-2026-27-section-393-income-tax-act-2025-old-sections-194c-194j-194i-thresholds.html",
          "tdsret": "tds-return-filing-fy-2026-27-due-dates-form-138-140-144-143-process-late-fee.html",
          "tdscorr": "tds-return-correction-statement-online-traces-conso-file-rpu-fvu-two-year-time-limit-common-errors-2026.html",
          "f141": "buying-property-from-nri-no-tan-form-141-from-1-october-2026.html",
          "f131": "form-16a-now-form-131-tds-certificate-2026-download-traces-due-dates-form-130-vs-131.html",
          "f128": "nil-lower-tds-certificate-form-128-formerly-form-13-section-395-how-to-apply-2026.html"})
C2 = ("WhatsApp +91 78018 87130 or email info@bharatquantumprospera.com with the payments you deduct TDS on, a recent challan and your last TDS return. "
      "Or book a call directly.")
PAGES.append(dict(
    slug=SLUGS["tds_codes"],
    title="TDS Payment Codes 2026: New Codes for 194C, 194J, 194I (1001-1067)",
    em="pick the 4-digit code, not the old section number.",
    kicker="/ Businesses and employers &middot; TDS &middot; Updated 2026-12-12",
    lead=("<strong>For TDS on payments or credits made from 1 April 2026, the e-Pay Tax challan and TDS returns no longer take old section numbers like 194C or 194J. "
          "You choose the Income-tax Act, 2025, tax year 2026-27, and a 4-digit nature-of-payment code that points to the new section: 392 for salary, 393(1) for residents, 393(2) for non-residents, 393(3) for certain payments by any person. "
          "For example, contractors are 1023 (individual or HUF) or 1024 (others), professional fees 1027, technical fees 1026, rent on land or building 1009 and payments to non-residents 1039 to 1057. "
          "TDS for payments up to 31 March 2026, including March 2026 TDS paid by 30 April, stays under the 1961 Act and its old codes. "
          "CA Durgesh Chavda's team handles TDS payments, returns and corrections for companies and foreign-owned businesses in India.</strong>"),
    sections=[
        ("/ Common codes", "Old section to new code.",
         table(["Code", "Payment", "New section (2025 Act)", "Old section (1961 Act)"], [
             ["1001 / 1002", "Salary: government (other than Union) / non-government employees", "392", "192"],
             ["1004", "Accumulated PF balance", "392(7)", "192A"],
             ["1005 / 1006", "Commission: insurance / other commission or brokerage", "393(1) Table 1", "194D / 194H"],
             ["1008", "Rent: plant and machinery", "393(1) Table 2", "194-I(a)"],
             ["1009", "Rent: land, building, furniture", "393(1) Table 2", "194-I(b)"],
             ["1019", "Interest on securities", "393(1) Table 5", "193"],
             ["1020 to 1022", "Interest other than on securities (pick the line for your payer and payee)", "393(1) Table 5", "194A"],
             ["1023 / 1024", "Contractors: individual or HUF / others", "393(1) Table 6(i)", "194C"],
             ["1026", "Technical fees, certain royalties, call centre", "393(1) Table 6(iii)", "194J(a)"],
             ["1027 / 1028", "Professional fees / director fees (not salary)", "393(1) Table 6(iii)", "194J(b)"],
             ["1029", "Dividends", "393(1) Table 7", "194"],
             ["1031", "Purchase of goods", "393(1) Table 8", "194Q"],
             ["1035", "E-commerce participants", "393(1) Table 8", "194-O"],
             ["1039 to 1057", "Payments to non-residents (1057: any other sum)", "393(2)", "195 and related sections"],
             ["1064 / 1065", "Cash withdrawals", "393(3)", "194N"],
             ["1067", "Salary, interest, commission to partners", "393(3)", "194T"]])
         + "<p>TCS has its own codes from 1068 onwards under section 394 (old 206C). Rates and thresholds: " + L("tdsrate", "TDS rate chart FY 2026-27") + ". "
           "<strong>Always pick the code from the portal's dropdown</strong>: the codes are set by the e-Pay Tax system, and the list on the portal is the one that counts.</p>"),
        ("/ How to pay and report", "Challan, return, certificate.",
         ul("<strong>Choose the Act and year:</strong> on e-Pay Tax select the Income-tax Act, 2025 and tax year 2026-27 for payments or credits from 1 April 2026; for earlier ones choose the 1961 Act and assessment year 2026-27.",
            "<strong>One challan per deductee type:</strong> company or non-company, resident or non-resident; one challan can carry several payment codes.",
            "<strong>Quarterly returns:</strong> Form 138 (salary, old 24Q), Form 140 (residents, old 26Q), Form 144 (non-residents, old 27Q) and Form 143 (TCS, old 27EQ). See " + L("tdsret", "TDS return due dates") + ".",
            "<strong>Certificates:</strong> Form 130 replaces Form 16 and Form 131 replaces Form 16A - see " + L("f131", "Form 131") + ".",
            "<strong>Property, rent by individuals and payments to contractors by individuals</strong> (old 26QB, 26QC, 26QD) go through Form 141, a single challan-cum-statement - see " + L("f141", "Form 141") + ".",
            "<strong>Lower or nil TDS:</strong> the certificate is now under section 395 - see " + L("f128", "Form 128") + ".")),
        ("/ Mistakes and fixes", "What goes wrong in 2026.",
         ul("<strong>Old section for a new payment:</strong> quoting 194C or 194J for a payment after 1 April 2026 fails validation or needs a correction statement.",
            "<strong>Wrong Act tile:</strong> paying a 2026-27 TDS under the 1961 Act (or the reverse) - correct the challan before filing the return. See " + L("challan", "challan correction") + ".",
            "<strong>Mixing periods:</strong> March 2026 and earlier stay on the old forms and old codes, including corrections; the date of the payment or credit decides.",
            "<strong>Code chosen by hand:</strong> pick codes from the return utility's dropdown so the return matches the challan.",
            "<strong>Corrections:</strong> TDS returns can be corrected within two years from the end of the year in which the original was due - see " + L("tdscorr", "TDS return correction") + ".")
         + call_box("TDS payment codes and returns", ["Which code for each payment you make", "Challans already paid under the wrong Act or code", "Quarterly returns on Forms 138, 140, 144 and 143", "Payments to non-residents and treaty rates", "Corrections for earlier quarters"],
                    "Your TAN, list of payment types and payees, recent challans and last TDS return.")
         + sources("Income Tax Department e-filing portal - TDS compliance under the Income-tax Act, 2025 and tax payments FAQ (old section numbers for transactions from 1 April 2026 may fail validation; date of payment or credit decides the Act); TaxGuru and Tally Solutions - nature of payment codes under the Income-tax Act, 2025; TaxGuru and Taxscan - Forms 138, 140, 144 and 143; e-filing portal - Form 141 user manual; ClearTax - TDS challan correction on TRACES.")),
    ],
    faqs=[
        ("What is the TDS payment code for contractors under the new Act?", "1023 for payments to individuals or HUFs and 1024 for others, under section 393(1); this was section 194C."),
        ("What is the code for professional fees, old 194J?", "1027 for professional fees (1028 for director fees); technical fees are 1026."),
        ("Can I still use 194C or 194J on the challan?", "Only for payments or credits up to 31 March 2026. From 1 April 2026 use the 2025 Act and the 4-digit code."),
        ("Which code do I use for payments to non-residents?", "Codes 1039 to 1057 under section 393(2), by nature of payment; 1057 covers any other sum (old section 195)."),
        ("Which forms replaced 24Q and 26Q?", "Form 138 replaced 24Q and Form 140 replaced 26Q; Form 144 replaced 27Q and Form 143 replaced 27EQ."),
        ("How do I start?", C2),
    ],
    related=[(P["tdsrate"], "TDS rate chart FY 2026-27"), (P["tdsret"], "TDS return due dates and forms"), (P["map"], "Old vs new section mapping"), (P["tdscorr"], "TDS return correction")],
    cta_h="Get your TDS codes right from April 2026",
    cta_b="CA Durgesh Chavda's team pays TDS, files quarterly returns and fixes wrong challans for companies and foreign-owned businesses in India.",
    keywords="tds payment code, tds nature of payment code 2026, 1023 1024 tds code, 194c new section 393, 194j new code, tds challan income tax act 2025, form 140 replaces 26q, ca durgesh chavda",
    desc="TDS payment codes from April 2026: 1023/1024 contractors (194C), 1027 professional fees (194J), 1009 rent, 1039-1057 non-residents. Challan and returns.",
    howto={"name": "How to pay TDS with the new payment codes", "description": "Act, year, code, challan, return.", "steps": [
        {"name": "Check the date", "text": "Payments or credits from 1 April 2026 use the Income-tax Act, 2025; earlier ones stay under the 1961 Act."},
        {"name": "Pick the code", "text": "Choose the 4-digit nature-of-payment code from the e-Pay Tax dropdown."},
        {"name": "Pay by challan", "text": "One challan per company or non-company and resident or non-resident deductee type."},
        {"name": "File the return", "text": "Report in Form 138, 140, 144 or 143 with the same codes."}]},
))

# ---------------------------------------------------------------- 3. Contracts citing the 1961 Act
C3 = ("WhatsApp +91 78018 87130 or email info@bharatquantumprospera.com with the contracts in force (service, licence, SHA, JV, property) and the tax clauses that cite sections. "
      "Or book a call directly.")
PAGES.append(dict(
    slug=SLUGS["contracts"],
    title="Contracts Citing 1961 Act Sections: What to Change for the 2025 Act",
    em="most references carry over, but not thresholds, years or abolished sections.",
    kicker="/ Companies and foreign businesses &middot; Contracts &middot; Updated 2026-12-12",
    lead=("<strong>Contracts that cite Income-tax Act, 1961 sections - section 195 in a gross-up clause, 194J in a service agreement, Form 10F in a treaty clause - do not become void on 1 April 2026. "
          "Section 8 of the General Clauses Act, 1897 reads a reference to a repealed and re-enacted provision as a reference to the new one, and section 536 of the Income-tax Act, 2025 saves actions taken under the old Act. "
          "But that only goes so far: there is no successor for abolished provisions such as angel tax, rates and thresholds written into a contract do not update themselves, &ldquo;assessment year&rdquo; is now &ldquo;tax year&rdquo;, and periods up to March 2026 stay under the 1961 Act. "
          "A short amendment letter that maps the references fixes most contracts. "
          "CA Durgesh Chavda reviews tax clauses for companies, foreign businesses and their lawyers.</strong>"),
    sections=[
        ("/ Does the old reference still work?", "The law that carries references over.",
         ul("<strong>Repeal and savings:</strong> section 536 of the Income-tax Act, 2025 repeals the 1961 Act from 1 April 2026 and saves pending proceedings, carried-forward losses, approvals and other matters.",
            "<strong>General Clauses Act, section 8:</strong> where a Central Act repeals and re-enacts a provision, references to it in any instrument are read as references to the re-enacted provision, unless a different intention appears.",
            "<strong>Limits:</strong> a provision with no equivalent (angel tax, section 56(2)(viib), was abolished in 2024) leaves the clause pointing at nothing; fixed rates or thresholds in the contract can drift from the law; and &ldquo;previous year&rdquo; and &ldquo;assessment year&rdquo; are replaced by a single &ldquo;tax year&rdquo;.",
            "<strong>Both Acts apply for a while:</strong> tax for periods up to 31 March 2026 is still under the 1961 Act, so indemnities and tax clauses should cover both.")),
        ("/ Clauses to check", "Old reference, new reference.",
         table(["Clause in your contract", "1961 Act reference", "2025 Act reference"], [
             ["Withholding on payments to a foreign party; gross-up", "Section 195", "Section 393(2)"],
             ["TDS on contractors / professional or technical fees", "194C / 194J", "Section 393(1), Table entries 6(i) and 6(iii)"],
             ["Higher TDS without PAN", "206AA", "Section 397"],
             ["Lower or nil TDS certificate", "197 (Form 13)", "Section 395 (Form 128) - see " + L("f128", "Form 128")],
             ["Treaty relief, TRC and Form 10F", "Section 90, Form 10F", "Section 159, Form 41"],
             ["Transfers void during tax proceedings (property, M&amp;A)", "Section 281", "Section 499"],
             ["Losses lapse on change in shareholding (SHA, SPA)", "Section 79", "Section 119"],
             ["Angel tax protection in SHAs", "56(2)(viib)", "No equivalent - abolished from FY 2024-25"],
             ["Tax years in refund, survival or indemnity clauses", "Assessment year / previous year", "Tax year"]])
         + "<p>More section pairs: " + L("map", "Income-tax Act 2025 section mapping") + ". GST clauses need no change: GST is under the GST Acts, not the Income-tax Act.</p>"),
        ("/ How to fix it", "Drafting that survives the next change.",
         ul("<strong>Define the tax law:</strong> &ldquo;Tax Law means the Income-tax Act, 1961 (for periods up to 31 March 2026) and the Income-tax Act, 2025, the rules under each, and any statutory modification or re-enactment.&rdquo;",
            "<strong>Cite with a fallback:</strong> &ldquo;section 195 of the Income-tax Act, 1961 or the corresponding provision of the Income-tax Act, 2025, as amended or re-enacted from time to time&rdquo;.",
            "<strong>Replace years:</strong> &ldquo;tax year (or the corresponding previous year under the Income-tax Act, 1961)&rdquo;.",
            "<strong>Amendment letter, not a new contract:</strong> for long-running service, licence, JV and shareholder agreements a short supplemental letter mapping the references is usually enough; re-paper fully only if the commercial terms change.",
            "<strong>Stamp duty:</strong> a supplemental agreement may attract stamp duty under the state Stamp Act - check the state before signing.",
            "<strong>Foreign counterparties:</strong> update treaty clauses for Form 41 and the TRC, and the withholding mechanics for section 393(2) - see the " + L("tdsrate", "TDS rate chart") + ".")
         + call_box("tax clauses in our contracts after the 2025 Act", ["Which contracts cite 1961 Act sections", "Gross-up and withholding clauses for foreign parties", "Treaty, TRC and Form 41 wording", "SHA and SPA tax clauses", "A model amendment letter with your lawyer"],
                    "The contracts in force with tax clauses, the counterparties' countries, and any pending tax proceedings.")
         + sources("Income-tax Act, 2025 section 536 (repeal and savings) - Taxmann and GSTGyaan summaries; General Clauses Act, 1897 section 8 (India Code); Taxmann - section 393 TDS tables, section 395 and section 397; Income Tax Department - FAQs and guidance notes on forms under the Income-tax Rules, 2026 (Form 41); CAclubindia - section 499 of the Income-tax Act, 2025; Income Tax Department - exemption from angel tax; Taxmann - tax year under the Income-tax Act, 2025.")),
    ],
    faqs=[
        ("Are contracts that cite the Income-tax Act, 1961 still valid?", "Yes. The contract stands; under section 8 of the General Clauses Act a reference to a re-enacted provision is read as the new provision."),
        ("What replaced section 195 in withholding clauses?", "Section 393(2) of the Income-tax Act, 2025 covers TDS on payments to non-residents."),
        ("What replaced Form 10F?", "Form 41, under section 159 of the Income-tax Act, 2025, which also replaced section 90."),
        ("Do I need to sign new contracts?", "Usually not. A short amendment letter that maps the references and replaces assessment year with tax year is enough for most contracts."),
        ("Do GST clauses need changing?", "No. GST is levied under the GST Acts, which the new Income-tax Act does not affect."),
        ("How do I start?", C3),
    ],
    related=[(P["map"], "Old vs new section mapping"), (P["tdsrate"], "TDS rate chart FY 2026-27"), (P["tds_codes"], "TDS payment codes 2026"), (P["f128"], "Lower TDS certificate: Form 128")],
    cta_h="Make your contracts match the new Act",
    cta_b="CA Durgesh Chavda reviews the tax clauses in your contracts, maps old sections to new, and works with your lawyer on the amendment.",
    keywords="contracts income tax act 1961 reference, update contracts income tax act 2025, section 195 gross up clause new act, section 536 repeal savings, general clauses act section 8, form 10f now form 41, tax year assessment year contract, ca durgesh chavda",
    desc="Contracts citing 1961 Act sections stay valid, but map them: 195 is now 393(2), 197 is 395, Form 10F is Form 41, assessment year is tax year.",
    howto={"name": "How to update contracts for the Income-tax Act, 2025", "description": "Find, map, amend.", "steps": [
        {"name": "List the clauses", "text": "Find every clause citing a 1961 Act section, form, assessment year or previous year."},
        {"name": "Map each reference", "text": "Match each to its 2025 Act section, or note where none exists."},
        {"name": "Draft one amendment letter", "text": "Define Tax Law to cover both Acts and replace year references."},
        {"name": "Sign and stamp", "text": "Check state stamp duty on the supplemental agreement and sign."}]},
))

# ---------------------------------------------------------------- 4. Is the Delaware flip tax-free?
C4 = ("WhatsApp +91 78018 87130 or email info@bharatquantumprospera.com with your cap table, where each shareholder lives, your latest valuation and the investor's flip request. "
      "Or book a call directly.")
PAGES.append(dict(
    slug=SLUGS["flip_myth"],
    title="Is the Delaware Flip Tax-Free? Indian Tax on the Share Swap (2026)",
    em="no - the share swap is a taxable transfer for resident shareholders.",
    kicker="/ Founders &middot; Delaware flip &middot; Updated 2026-12-12",
    lead=("<strong>No. When Indian shareholders swap their Indian company shares for shares of a new Delaware parent, the swap is a &ldquo;transfer&rdquo; under Indian tax law, even though no cash changes hands. "
          "Each resident shareholder can owe capital gains on the fair value of the Delaware shares received minus their cost: 12.5% for unlisted shares held over 24 months, slab rates if held for 24 months or less. "
          "No general exemption covers a cross-border share swap. On top of the tax, founders taking Delaware shares make an overseas investment (ODI) with FEMA conditions, and moving to the US does not end Indian tax residency as easily as founders assume. "
          "And if you later come back, a reverse flip has cost Indian unicorns hundreds of crores. "
          "CA Durgesh Chavda models the flip tax and FEMA for Indian founders before they sign.</strong>"),
    sections=[
        ("/ The tax on the swap", "Why the flip is not tax-free.",
         ul("<strong>Transfer:</strong> exchanging Indian shares for Delaware shares is a transfer under section 2(47) of the Income-tax Act, 1961 (carried into the 2025 Act).",
            "<strong>Gain:</strong> fair market value of the Delaware shares received (valued under Rule 11UA and FEMA pricing) minus the cost of the Indian shares.",
            "<strong>Rate:</strong> unlisted shares held more than 24 months - 12.5% long-term capital gains without indexation (transfers from 23 July 2024), plus surcharge and cess; held 24 months or less - slab rates.",
            "<strong>No exemption:</strong> the section 47 reliefs cover amalgamations and specified mergers, not a plain cross-border share swap by resident shareholders. Get a written opinion before signing.",
            "<strong>Cash problem:</strong> the tax is due for the year of the swap, but nobody received cash. Budget for it.")
         + "<p>Estimate your own number with the " + L("flipcalc", "flip tax impact calculator") + ". The full mechanics: " + L("flip", "India-to-Delaware flip structure") + " and " + L("fliphow", "step-by-step flip structuring") + ".</p>"),
        ("/ FEMA and the residency trap", "The parts founders find out later.",
         ul("<strong>ODI:</strong> taking Delaware shares in a swap is overseas direct investment by a resident: Form ODI through your bank, then an Annual Performance Report every year by 31 December. See " + L("odi", "ODI for a US entity") + ".",
            "<strong>The control condition:</strong> under the Overseas Investment rules a resident individual can make ODI only in a foreign entity that does not have a subsidiary where that individual has control (10% or more of voting rights). A founder-controlled Delaware parent with an Indian subsidiary runs straight into this - plan the structure before the swap.",
            "<strong>Layers:</strong> a foreign entity owned by residents that invests back into India must not end up with more than two layers of subsidiaries.",
            "<strong>Still an Indian resident?</strong> Moving abroad does not end Indian residency by itself: 182 days, or 60 days plus 365 days in the four previous years, still make you resident (120 days for visiting citizens with Indian income above ₹15 lakh), and an Indian citizen with Indian income above ₹15 lakh who is not taxed anywhere else is deemed resident. In January 2026 the Bengaluru tribunal held Flipkart co-founder Binny Bansal resident in India for a year after his move to Singapore, and his share gains were taxed in India.",
            "<strong>US side:</strong> Delaware shares received in exchange for Indian shares will rarely qualify for the US QSBS (section 1202) gain exclusion, and once you are a US tax resident the US taxes your worldwide gains. Take US advice on both.")),
        ("/ The way back costs more", "What reverse flips have cost.",
         table(["Company", "Move", "Reported tax cost"], [
             ["PhonePe", "Singapore to India (2022-23)", "About ₹8,000 crore, paid by investors"],
             ["Groww", "US to India (2024)", "About USD 159 million of US tax"],
             ["Meesho", "US to India (2025)", "About USD 288 million (reported)"],
             ["Razorpay", "US to India (2025)", "About ₹1,245 crore (about USD 150 million), reported"]])
         + "<p>Indian unicorns come back to list on Indian exchanges, which a Delaware company cannot do. Before you flip, price the way back too: " + L("rflip_2026", "reverse flip to India (2026)") + ".</p>"
         + ul("<strong>Checklist:</strong> valuation under Rule 11UA and FEMA pricing; tax for each resident shareholder and the cash to pay it; a written section 47 opinion; ODI and the control condition for each founder; residency plan for the year of the swap and of any exit; US advice on QSBS; the reverse-flip cost; and the option of not flipping at all - see " + L("isafe_flip", "iSAFEs and the flip") + ".")
         + call_box("the tax on a Delaware flip", ["Capital gains for each resident shareholder", "Valuation and FEMA pricing", "ODI and the control condition", "Your residency plan if you move abroad", "Flip vs staying Indian vs GIFT City"],
                    "Cap table, shareholder residency, latest valuation, investor term sheet or flip request.")
         + sources("Treelife - flip structure for Indian startups (swap is a transfer; gain on fair value); India Briefing and BDO - capital gains rates from 23 July 2024; Income Tax Department - Rule 11UA and residential status; RBI - Overseas Investment Rules and Directions, 2022 (swap as ODI, control condition for resident individuals, two-layer limit); India Briefing - Binny Bansal v. DCIT, ITAT Bengaluru (9 January 2026); The Tax Adviser - QSBS trap for foreign entities restructuring into a US corporation; Business Today - PhonePe CEO on investors' ₹8,000 crore tax; TechCrunch and Treelife - Groww's US tax; Entrepreneur - Meesho; Inc42 and Entrackr - Razorpay.")),
    ],
    faqs=[
        ("Is the Delaware flip tax-free in India?", "No. The share swap is a transfer, so resident shareholders can owe capital gains tax on the fair value of the Delaware shares received."),
        ("What tax rate applies on a flip?", "12.5% long-term capital gains for unlisted shares held over 24 months, plus surcharge and cess; slab rates if held for 24 months or less."),
        ("Do founders need ODI approval to flip?", "Founders taking Delaware shares make overseas direct investment: Form ODI through their bank and yearly reports, subject to the Overseas Investment rules' control and layering conditions."),
        ("If I move to the US, does India stop taxing my gains?", "Not automatically. Day-count and deemed-residency rules can keep you an Indian resident, as the Binny Bansal ruling (January 2026) shows."),
        ("Why are Indian startups doing reverse flips?", "To list on Indian stock exchanges. The move has been expensive: PhonePe's investors paid about ₹8,000 crore and Groww about USD 159 million of US tax."),
        ("How do I start?", C4),
    ],
    related=[(P["flip"], "India-to-Delaware flip structure"), (P["flipcalc"], "Flip tax impact calculator"), (P["isafe_flip"], "iSAFEs and the Delaware flip"), (P["rflip_2026"], "Reverse flip to India (2026)")],
    cta_h="Before you flip, know the tax",
    cta_b="CA Durgesh Chavda models each shareholder's tax, the FEMA conditions and the cost of coming back - before you sign the swap.",
    keywords="is delaware flip tax free, delaware flip tax india, flip capital gains tax india, share swap tax indian startup, delaware flip odi, flip residency trap, reverse flip cost, ca durgesh chavda",
    desc="Is the Delaware flip tax-free? No: resident shareholders owe capital gains on the share swap with no cash received. Plus ODI rules and the residency trap.",
    howto={"name": "How to check the tax before a Delaware flip", "description": "Value, tax, FEMA, residency.", "steps": [
        {"name": "Value the shares", "text": "Get a Rule 11UA and FEMA pricing valuation of the Indian and Delaware shares."},
        {"name": "Compute each shareholder's gain", "text": "Fair value received minus cost, at 12.5% long-term or slab rates."},
        {"name": "Check FEMA", "text": "Confirm ODI, the control condition and layering for each resident founder."},
        {"name": "Plan residency and the way back", "text": "Plan day counts for the swap and exit years, and price a future reverse flip."}]},
))

# ---------------------------------------------------------------- 6. Reverse flip to India (2026)
P.update({"gaar": "gaar-india-rules-impermissible-avoidance-arrangement-3-crore-threshold-approving-panel-tiger-global-supreme-court-2026.html",
          "poem": "place-of-effective-management-poem-india-foreign-company-tax-residency-aboi-test-50-crore-indian-founder-2026.html"})
C6 = ("WhatsApp +91 78018 87130 or email info@bharatquantumprospera.com with your group structure, where the parent and shareholders are, your latest valuation and where you plan to list. "
      "Or book a call directly.")
PAGES.append(dict(
    slug=SLUGS["rflip_2026"],
    title="Reverse Flip to India (2026): Costs, Tiger Global TRC Ruling, GIFT City",
    em="the legal route is faster; the tax bill is what decides.",
    kicker="/ Founders &middot; Reverse flip &middot; Updated 2026-12-12",
    lead=("<strong>Moving a Delaware, Singapore or Mauritius parent back to India is now legally simpler: since 17 September 2024 a foreign holding company can merge into its wholly owned Indian subsidiary through the fast-track route (section 233, Regional Director instead of NCLT) with prior RBI approval. "
          "The cost is tax, mostly outside India: Groww paid about USD 159 million of US tax, Meesho about USD 288 million, and PhonePe's investors about ₹8,000 crore. "
          "Staying offshore has its own risk: on 15 January 2026 the Supreme Court held in the Tiger Global case that a Tax Residency Certificate is needed but not enough to claim treaty benefits, so holding companies without real substance face Indian tax at exit. "
          "GIFT City offers tax holidays but is not a tax-neutral home for an offshore startup parent today. "
          "CA Durgesh Chavda models reverse flips for Indian founders with their US and Singapore advisers.</strong>"),
    sections=[
        ("/ Two routes home", "Share swap or inbound merger.",
         table(["Route", "How it works", "Indian tax", "Approvals"], [
             ["Inbound merger (fast-track)", "Foreign parent merges into its wholly owned Indian subsidiary; shareholders get Indian shares", "Can be tax-neutral in India if it meets the amalgamation conditions", "Prior RBI approval; Regional Director under section 233 and Rule 25A; NCLT if not wholly owned"],
             ["Share swap", "Shareholders swap foreign-parent shares for shares of the Indian company", "Generally a taxable transfer for the shareholders", "FDI pricing and reporting; ODI for resident shareholders"]])
         + ul("<strong>Fast-track timelines (amended September 2025):</strong> the ROC and Official Liquidator have 30 days to object; the Regional Director confirms or refers to the NCLT within 60 days, and silence is treated as no objection.",
              "<strong>Outside India:</strong> the US can tax an outbound merger as a deemed sale at fair value (section 367), and inversion rules (section 7874) can apply if former shareholders keep 80% or more. This is where most of the cost sits - take US advice early.",
              "<strong>Losses:</strong> check whether accumulated losses survive; PhonePe reportedly put about USD 900 million of losses at risk.",
              "<strong>Step by step:</strong> " + L("rflip", "fast-track inbound merger") + " and " + L("rflipus", "US-India reverse flip by share swap") + ".")),
        ("/ What it has cost", "Reported reverse-flip tax.",
         table(["Company", "Move", "Reported cost"], [
             ["PhonePe", "Singapore to India (2022-23)", "About ₹8,000 crore, paid by investors"],
             ["Groww", "US to India (2024)", "About ₹1,340 crore (about USD 159 million) of US tax"],
             ["Meesho", "US to India (2025)", "About USD 288 million"],
             ["Razorpay", "US to India (2025)", "About ₹1,245 crore (about USD 150 million), reported"],
             ["Zepto, Pine Labs", "Singapore to India", "Not disclosed"]])
         + "<p>Why they pay it: a Delaware or Singapore parent cannot list on the NSE or BSE, and Indian listings have offered strong valuations and retail demand. A lower valuation at the time of the flip means a smaller tax bill, so timing matters. "
           "Why companies flipped out in the first place, and what it cost then: " + L("flip_myth", "is the Delaware flip tax-free?") + ".</p>"),
        ("/ Tiger Global and GIFT City", "Why staying offshore is riskier, and what GIFT City offers.",
         ul("<strong>Tiger Global (Supreme Court, 15 January 2026):</strong> the Court reversed the Delhi High Court and denied India-Mauritius treaty exemption on Tiger Global's 2018 Flipkart stake sale. A TRC is an eligibility condition, not conclusive proof; control and management sat outside Mauritius; and judicial anti-avoidance can deny treaty benefits even where GAAR does not apply. See " + L("gaar", "GAAR and the Tiger Global ruling") + ".",
            "<strong>After the ruling:</strong> on 31 March 2026 the CBDT amended the GAAR rules so that income from transferring investments made before 1 April 2017 is again outside GAAR. The TRC and substance findings still stand.",
            "<strong>For founders:</strong> an offshore parent needs real control, people and decisions where it is based; otherwise it risks Indian tax at exit and Indian tax residency through place of effective management - see " + L("poem", "POEM") + ".",
            "<strong>GIFT City (IFSC):</strong> units get a 100% tax deduction for 10 of 15 years, with sunset dates extended to 31 March 2030; Budget 2026 proposed extending the holiday to 20 of 25 years. An IFSC unit is an Indian company for tax but non-resident under FEMA.",
            "<strong>GIFT City limits:</strong> moving an offshore holding company to GIFT City is not tax-neutral for the company or its shareholders today (IFSCA expert committee, 2023); tax-neutral relocation is for funds. Listing on IFSC exchanges and investor familiarity are still developing.")
         + table(["If...", "Leans"], [
             ["You will list on NSE / BSE, investors are India-focused, valuation is lower now", "Reverse flip to India"],
             ["You will exit to a US acquirer or list on Nasdaq, and the parent has real US substance", "Stay in the US"],
             ["You run IFSC-permitted financial activities, or investors already use IFSC structures", "Consider GIFT City"]])
         + call_box("a reverse flip to India", ["Merger vs share swap for your structure", "Indian tax and the amalgamation conditions", "Coordinating with your US or Singapore tax adviser", "RBI, ROC and Regional Director steps", "Tiger Global risk if you stay offshore"],
                    "Group chart, shareholder list and residency, latest valuation, listing plan and timeline.")
         + sources("Khaitan & Co ERGO and DLA Piper - Supreme Court in Tiger Global (15 January 2026); SC Observer judgment summary; Business Standard, KPMG and Taxmann - CBDT GAAR grandfathering amendment (31 March 2026); AZB and Nishith Desai - Rule 25A fast-track inbound merger (G.S.R. 555(E), in force 17 September 2024); Taxmann - fast-track merger amendments (September 2025); Grant Thornton - reverse flip of US holding companies (sections 367 and 7874); Business Standard - PhonePe; Inc42 and Treelife - Groww; Entrepreneur - Meesho; Inc42 and Entrackr - Razorpay; Business Standard and TaxGuru - GIFT City in Budget 2026; Taxscan - Budget 2025 IFSC sunset extension; IFSCA expert committee report (2023).")),
    ],
    faqs=[
        ("What is a reverse flip?", "Moving a startup's parent company from the US, Singapore or elsewhere back to India, by inbound merger or share swap, so the Indian company becomes the parent."),
        ("How much does a reverse flip cost?", "Mostly foreign tax: Groww paid about USD 159 million of US tax, Meesho about USD 288 million and PhonePe's investors about ₹8,000 crore."),
        ("Can a foreign holding company merge into its Indian subsidiary without the NCLT?", "Yes, since 17 September 2024, through the fast-track route under section 233 with prior RBI approval, if the Indian company is wholly owned."),
        ("Is a Tax Residency Certificate enough to claim treaty benefits?", "No. In Tiger Global (15 January 2026) the Supreme Court held a TRC is necessary but not conclusive; substance and control matter."),
        ("Is GIFT City a tax-free alternative to Delaware?", "Not for moving an existing offshore parent: the move is not tax-neutral today, though IFSC units get long tax holidays on qualifying income."),
        ("How do I start?", C6),
    ],
    related=[(P["rflip"], "Fast-track inbound merger"), (P["rflipus"], "US-India reverse flip structure"), (P["gaar"], "GAAR and Tiger Global"), (P["flip_myth"], "Is the Delaware flip tax-free?")],
    cta_h="Thinking of coming home? Model it first",
    cta_b="CA Durgesh Chavda compares the merger and share-swap routes, the Indian tax and the Tiger Global risk, with your US or Singapore advisers.",
    keywords="reverse flip india 2026, reverse flip cost, tiger global supreme court trc, trc not conclusive, fast track inbound merger section 233, gift city vs delaware, groww reverse flip tax, ca durgesh chavda",
    desc="Reverse flip to India: fast-track merger, real costs (Groww, Meesho, PhonePe), the Tiger Global ruling that a TRC is not enough, and GIFT City.",
    howto={"name": "How to decide on a reverse flip to India", "description": "Route, tax, timing, approvals.", "steps": [
        {"name": "Pick the route", "text": "Fast-track inbound merger if the Indian company is wholly owned; otherwise NCLT merger or share swap."},
        {"name": "Model tax in both countries", "text": "Check Indian amalgamation conditions and foreign tax such as US section 367."},
        {"name": "Time it", "text": "A lower valuation at the time of the move reduces the tax."},
        {"name": "Get approvals", "text": "Prior RBI approval, ROC and Regional Director steps, then FDI and ODI reporting."}]},
))

for p in PAGES:
    html = page(slug=p["slug"], title=p["title"], description=p["desc"], keywords=p["keywords"], hero_kicker=p["kicker"],
                hero_title_html=f'{p["title"]}, <em>{p["em"]}</em>', hero_lead=p["lead"], sections=p["sections"], faqs=p["faqs"],
                related=[(h, "Related", t) for h, t in p["related"]], cta_headline=p["cta_h"], cta_body=p["cta_b"], howto=p["howto"])
    write_page(p["slug"], html)
print("Batch ZC6 complete:", len(PAGES), "pages")
